"""The BOQ review.check writes: take-off by floor, spec wording, spares, derived
items with their arithmetic, scope, the supplier RFQ and the client's own sheet.

The pre-sales method it follows is SPI's BOQ-from-drawings skill: quantities from
the drawings, descriptions from the spec, every derived figure explained, every
assumption listed with what would confirm it.
"""
from __future__ import annotations

import io
import json
import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

from craft.core import LocalStorage
from craft.review import CheckInput, check
from craft.review.derive import DeriveSettings, _mst_length, derive

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engines" / "fixtures"))
from elv_office import DEVICE_LAYERS, elv_ground_floor_dxf  # noqa: E402
from test_review import SPEC, _boq, _pdf  # noqa: E402

EXTRA = ["2.4 The NVR shall provide 31 days of recording.", "1.5 Provide 5% spare smoke detectors.",
         "1.6 Batteries shall provide 24 hours standby."]


@pytest.fixture(scope="module")
def rules() -> dict:
    out = subprocess.run([sys.executable, str(ROOT / "simulator" / "rules.py"), "--device-rules"],
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


@pytest.fixture
def st(tmp_path):
    s = LocalStorage(tmp_path)
    s.write("gf.dxf", elv_ground_floor_dxf())
    s.write("typ.dxf", elv_ground_floor_dxf())
    s.write("spec.pdf", _pdf(SPEC + EXTRA))
    s.write("boq.xlsx", _boq())
    return s


FLOORS = [{"document_id": "g", "storage_key": "gf.dxf", "filename": "GF.dxf", "floor": "Ground floor"},
          {"document_id": "t", "storage_key": "typ.dxf", "filename": "TYP.dxf", "floor": "Typical floor",
           "multiplier": 3}]


def run(st, rules, **kw):
    base = dict(document_id="r", project_name="Fixture office", client="Demo client", reference="QTN-1-26.R0",
                drawings=FLOORS, layers=DEVICE_LAYERS, device_rules=rules, output_key="o/r.xlsx",
                markup_key="o/m.dxf", client_boq_key="o/c.xlsx")
    base.update(kw)
    return check(CheckInput(**base), st)


def lines(r):
    return {l["key"]: l for l in r.outputs["boq_lines"]}


def wb(st, key="o/r.xlsx"):
    return load_workbook(io.BytesIO(st.read(key)))


# ---- take-off ------------------------------------------------------------------------------
def test_typical_floors_multiply_and_the_boq_sums_the_take_off(st, rules):
    r = run(st, rules)
    smoke = lines(r)["fire_alarm:smoke_detector"]
    assert smoke["qty"] == 11 * 4          # ground + 3 typical
    book = wb(st)
    to, boq = book["Take-off"], book["BOQ"]
    row = next(row for row in boq.iter_rows(min_row=6) if row[0].value == smoke["item_no"])
    formula = row[3].value
    assert formula.startswith("=SUM('Take-off'!I")
    a, b = (int(x) for x in formula.split("!I")[1].rstrip(")").split(":I"))
    total = sum(to.cell(row=i, column=7).value * to.cell(row=i, column=8).value for i in range(a, b + 1))
    assert total == 44
    assert all(to.cell(row=i, column=2).value == "fire_alarm:smoke_detector" for i in range(a, b + 1))
    assert {to.cell(row=i, column=4).value for i in range(a, b + 1)} == {"Ground floor", "Typical floor"}


def test_every_formula_points_at_its_own_row(st, rules):
    """Line totals use their own row's qty and rate; take-off totals their own count."""
    run(st, rules)
    book = wb(st)
    for row in book["BOQ"].iter_rows(min_row=6):
        f = row[6].value
        if isinstance(f, str) and f.startswith("=IF(F"):
            assert f == f'=IF(F{row[0].row}="","",ROUND(D{row[0].row}*F{row[0].row},2))'
    for row in book["Take-off"].iter_rows(min_row=2):
        assert row[8].value == f"=G{row[0].row}*H{row[0].row}"
    assert book["Take-off"]["A2"].value is not None      # no blank first row


def test_totals_are_formulas_from_the_allowed_set(st, rules):
    run(st, rules)
    boq = wb(st)["BOQ"]
    formulas = [c.value for row in boq.iter_rows(min_row=6) for c in row
                if isinstance(c.value, str) and c.value.startswith("=")]
    assert any(f.startswith('=IF(F') and "ROUND(" in f for f in formulas)      # line totals
    assert any(f.startswith("=SUM(G") for f in formulas)                       # subtotals
    grand = next(row for row in boq.iter_rows(min_row=6) if row[1].value == "GRAND TOTAL")
    assert grand[6].value.startswith("=G")
    # Rates are left for pricing.
    assert all(row[5].value is None for row in boq.iter_rows(min_row=6) if row[0].value and "." in str(row[0].value)
               and not str(row[0].value).endswith(".0"))


# ---- descriptions --------------------------------------------------------------------------
def test_mode_b_descriptions_come_from_the_spec(st, rules):
    r = run(st, rules, specs=[{"document_id": "s", "storage_key": "spec.pdf", "filename": "spec.pdf"}])
    l = lines(r)
    assert l["fire_alarm:smoke_detector"]["description"].startswith("Addressable optical smoke detector")
    assert l["fire_alarm:smoke_detector"]["make"] == "Siemens or approved equal"
    cam = l["cctv:camera"]["description"]
    assert "4 MP" in cam and "IP66" in cam
    assert "spec 2.1" in l["cctv:camera"]["remarks"]


def test_mode_a_uses_standard_wording_and_assumes_nothing(st, rules):
    r = run(st, rules)
    d = lines(r)["fire_alarm:smoke_detector"]
    assert d["description"] == "Optical smoke detector complete with mounting base"
    assert d["make"] == ""


def test_spec_spares_are_their_own_line(st, rules):
    r = run(st, rules, specs=[{"document_id": "s", "storage_key": "spec.pdf"}])
    spare = lines(r)["fire_alarm:smoke_detector:spare"]
    assert spare["qty"] == 3 and "5% of 44" in spare["remarks"] and "1.5" in spare["remarks"]


# ---- derived items -------------------------------------------------------------------------
def test_derived_items_show_their_arithmetic(st, rules):
    r = run(st, rules, specs=[{"document_id": "s", "storage_key": "spec.pdf"}])
    l = lines(r)
    nvr = l["cctv:nvr"]
    assert "12 cameras + 20% spare" in nvr["remarks"] and "16-channel" in nvr["remarks"]
    storage = l["cctv:storage"]
    assert "31 days" in storage["remarks"] and "clause 2.4" in storage["remarks"]
    iso = l["fire_alarm:isolator"]
    assert iso["qty"] == 4 and "one per floor = 4" in iso["remarks"]
    assert l["access_control:door_controller"]["qty"] == 4          # 8 readers ÷ 2
    assert l["data:patch_panel"]["qty"] == 2                         # (24 + 12) × 1.2 ÷ 24
    bat = l["fire_alarm:fa_batteries"]
    assert "24 h standby" in bat["description"]


def test_spec_retention_replaces_the_assumption_and_its_absence_is_a_clarification(st, rules):
    with_spec = run(st, rules, specs=[{"document_id": "s", "storage_key": "spec.pdf"}])
    assert "retention_days" not in [a.key for a in with_spec.assumptions]
    without = run(st, rules, output_key="o/r2.xlsx", markup_key="o/m2.dxf")
    assert "retention_days" in [a.key for a in without.assumptions]
    assert any("recording period" in q["issue"].lower() for q in without.outputs["clarifications"])


def test_every_used_default_is_listed_with_what_confirms_it(st, rules):
    run(st, rules)
    sheet = wb(st)["Assumptions & Exclusions"]
    rows = {row[1].value: row for row in sheet.iter_rows(min_row=2)}
    assert "loop capacity" in rows and "datasheet" in rows["loop capacity"][4].value
    assert any(str(k).startswith("Excluded: 230 V") for k in rows)


def test_no_derivation_when_asked_not_to(st, rules):
    r = run(st, rules, derive_items=False)
    assert all(l["source"] != "derived" for l in r.outputs["boq_lines"])


# ---- scope, RFQ, client BOQ, legend ---------------------------------------------------------
def test_scope_leaves_systems_out_and_says_so(st, rules):
    r = run(st, rules, scope_systems=["fire_alarm"])
    assert {l["system"] for l in r.outputs["boq_lines"]} == {"fire_alarm"}
    assert set(r.outputs["excluded_systems"]) == {"access_control", "cctv", "data"}
    excl = [row[1].value for row in wb(st)["Assumptions & Exclusions"].iter_rows(min_row=2)]
    assert "Excluded: cctv" in excl


def test_supplier_rfq_has_only_its_systems_and_no_rates(st, rules):
    r = run(st, rules, rfq_systems=["cctv"])
    rq = wb(st)["Supplier RFQ"]
    items = [row for row in rq.iter_rows(min_row=4, values_only=True) if row[0]]
    cctv = {l["item_no"] for l in r.outputs["boq_lines"] if l["system"] == "cctv"}
    assert {row[0] for row in items} == cctv
    assert all(row[5] is None for row in items)
    assert "Remarks" not in [c.value for c in rq[3]]


def test_client_boq_is_filled_in_their_own_format(st, rules):
    run(st, rules, boq={"document_id": "b", "storage_key": "boq.xlsx", "filename": "boq.xlsx"})
    ws = wb(st, "o/c.xlsx").active
    head = [c.value for c in ws[1]]
    assert head[:5] == ["Item", "Description", "Unit", "Qty", "Rate"]      # theirs, untouched
    assert head[-3:] == ["SPI drawn qty", "Difference", "SPI note"]
    smoke = next(r for r in ws.iter_rows(min_row=2) if "smoke detector" in str(r[1].value).lower())
    assert smoke[-3].value == 44 and smoke[-2].value.startswith("=IF(D")
    sundries = next(r for r in ws.iter_rows(min_row=2) if "sundries" in str(r[1].value).lower())
    assert "not matched" in sundries[-1].value


def test_legend_lists_every_block_and_flags_the_unmapped(st, rules):
    run(st, rules)
    lg = wb(st)["Legend"]
    rows = list(lg.iter_rows(min_row=2, values_only=True))
    fd = next(r for r in rows if r[0] == "FD")
    assert fd[2] == "— not counted" and "not in the symbol map" in fd[5]
    smoke = next(r for r in rows if r[0] == "SMOKE-DETECTOR")
    assert "ASSUMED" in smoke[5] and smoke[6]


# ---- arithmetic ------------------------------------------------------------------------------
def test_mst_is_the_shortest_tree():
    assert _mst_length([(0, 0), (3, 0), (3, 4)]) == pytest.approx(7.0)
    assert _mst_length([(0, 0)]) == 0


def test_loops_split_at_the_fill_limit():
    from collections import Counter
    counts = Counter({("fire_alarm", "smoke_detector"): 201})
    floors = [{"name": "F", "multiplier": 1, "rooms": [],
               "drawn": [{"system": "fire_alarm", "device_type": "smoke_detector", "x_m": i, "y_m": 0}
                         for i in range(201)]}]
    lines_, used, _ = derive(floors, counts, DeriveSettings(loop_capacity=125, loop_fill=0.8), {})
    panel = next(l for l in lines_ if l["item"] == "fa_panel")
    assert "3 loop(s)" in panel["description"]            # 201 ÷ 100
    assert {"loop_capacity", "loop_fill"} <= {a.key for a in used}


def test_cable_category_follows_the_spec_or_says_it_cannot(st, rules, tmp_path):
    st.write("cat6a.pdf", _pdf(["3.2 Horizontal cabling shall be Cat6A."]))
    one = run(st, rules, specs=[{"document_id": "a", "storage_key": "cat6a.pdf"}])
    assert lines(one)["data:cat6_cable"]["description"].startswith("Cat6A")
    both = run(st, rules, specs=[{"document_id": "s", "storage_key": "spec.pdf"}],
               output_key="o/r3.xlsx", markup_key="o/m3.dxf")
    cable = lines(both)["data:cat6_cable"]
    assert "Cat6A and Cat6" in cable["remarks"] or "Cat6 and Cat6A" in cable["remarks"]
