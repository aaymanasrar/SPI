"""The BOQ itself: lines grouped by system, descriptions from the spec, and the
workbook in the layout SPI's pre-sales team issues.

Quantities of drawn devices come from the Take-off sheet by formula, so a
recount on the take-off moves the BOQ. Derived lines carry the arithmetic in
Remarks. Rates are left blank for pricing; Total, subtotals and the grand total
are formulas. Only the functions in grid/formulas.py are written.
"""
from __future__ import annotations

import io
import math
import re
from collections import defaultdict

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from ..grid.formulas import guard
from . import vocab

SYSTEM_ORDER = ["fire_alarm", "public_address", "cctv", "access_control", "data", "intrusion"]
SYSTEM_TITLE = {"fire_alarm": "Fire Alarm System (FAS)", "public_address": "Public Address / Voice Alarm (PA/VA)",
                "cctv": "CCTV / Video Surveillance", "access_control": "Access Control System (ACS)",
                "data": "Structured Cabling (SCS)", "intrusion": "Intrusion Detection"}

#: Standard SPT wording when no spec says more (Mode A).
STANDARD = {
    "smoke_detector": "Optical smoke detector complete with mounting base",
    "heat_detector": "Heat detector (rate-of-rise/fixed) complete with mounting base",
    "multisensor_detector": "Multi-sensor (optical/heat) detector complete with base",
    "beam_detector": "Optical beam smoke detector with reflector",
    "duct_detector": "Duct smoke detector with sampling tubes",
    "manual_call_point": "Manual call point (break glass) with back box",
    "sounder": "Fire alarm sounder",
    "strobe": "Fire alarm visual alarm device (strobe)",
    "sounder_strobe": "Fire alarm sounder/strobe",
    "fire_alarm_panel": "Fire alarm control panel",
    "camera": "IP fixed camera with mounting accessories",
    "ptz_camera": "IP PTZ camera with mounting bracket",
    "recorder": "Network video recorder",
    "card_reader": "Proximity card reader",
    "exit_button": "Request-to-exit button",
    "door_contact": "Door position contact",
    "magnetic_lock": "Electromagnetic lock with bracket",
    "electric_strike": "Electric strike",
    "door_controller": "Door controller",
    "emergency_door_release": "Emergency door release (break glass)",
    "data_outlet": "Data outlet, single RJ45, with faceplate and back box",
    "wireless_access_point": "Wireless access point",
    "patch_panel": "Patch panel",
    "speaker": "Ceiling speaker with fire dome and tapping transformer",
    "volume_control": "Volume control / attenuator",
}

#: Derived items that are the system's main equipment, so take its approved make.
MAKE_FROM_SPEC = {"fa_panel", "isolator", "nvr", "door_controller", "amplifier", "patch_panel"}

ATTR_TEXT = {"technology": "{}", "resolution": "{}", "ip_rating": "{} rated", "cable_category": "{}",
             "standard": "to {}"}


def spec_attributes(reqs: list[dict], system: str, device: str | None) -> dict[str, tuple[list[str], list[dict]]]:
    """Attribute -> (values, requirements that stated them) for a device, falling
    back to what the spec says of its whole system."""
    out: dict = {}
    for r in reqs:
        if r["kind"] != "attribute":
            continue
        # A cable category with no system named can only be about the cabling.
        r_system = r.get("system") or ("data" if r["attribute"] == "cable_category" else None)
        if (device and r.get("device_type") == device) or (not r.get("device_type") and r_system == system):
            vals, srcs = out.setdefault(r["attribute"], ([], []))
            for v in r["values"]:
                if v not in vals:
                    vals.append(v)
            srcs.append(r)
    return out


def describe(system: str, device: str, reqs: list[dict]) -> tuple[str, str, list[str]]:
    """(description, make, spec refs). Mode A when the spec says nothing."""
    desc = STANDARD.get(device, vocab.label(device).capitalize())
    attrs = spec_attributes(reqs, system, device)
    bits, refs = [], []
    for name in ("technology", "resolution", "ip_rating", "cable_category", "standard"):
        if name in attrs:
            vals, srcs = attrs[name]
            if name == "technology" and "addressable" in vals and desc.lower().startswith(("optical", "heat", "multi", "manual", "fire alarm")):
                desc = "Addressable " + desc[0].lower() + desc[1:]
            else:
                bits.append(ATTR_TEXT[name].format(", ".join(vals)))
            refs += [f"{r.get('clause') or r['location']}" for r in srcs]
    make = ""
    if "brand" in attrs:
        vals, srcs = attrs["brand"]
        make = " / ".join(vals) + (" or approved equal" if any(r.get("approved_equal") for r in srcs) else "")
        refs += [f"{r.get('clause') or r['location']}" for r in srcs]
    if bits:
        desc += ", " + ", ".join(bits)
    return desc, make, list(dict.fromkeys(refs))


def build_lines(takeoff: list[dict], derived: list[dict], reqs: list[dict], scope: set[str] | None
                ) -> tuple[list[dict], list[str]]:
    """BOQ lines in system order with item numbers, and the systems excluded."""
    by_system: dict[str, list[dict]] = defaultdict(list)
    counted = sorted({(t["system"], t["device_type"]) for t in takeoff})
    unit = {(t["system"], t["device_type"]): t["unit"] for t in takeoff}
    for system, device in counted:
        desc, make, refs = describe(system, device, reqs)
        total = sum(t["count"] * t["multiplier"] for t in takeoff
                    if (t["system"], t["device_type"]) == (system, device))
        by_system[system].append({"key": f"{system}:{device}", "system": system, "device_type": device,
                                  "description": desc, "unit": _unit(unit[(system, device)]), "qty": total,
                                  "make": make, "source": "drawing",
                                  "remarks": "Counted on the drawings (Take-off)" + (
                                      f"; description per spec {', '.join(refs)}" if refs else "")})
        for r in reqs:
            if r["kind"] == "spare_percent" and r.get("device_type") == device and total:
                spare = math.ceil(total * r["value"] / 100)
                by_system[system].append({
                    "key": f"{system}:{device}:spare", "system": system, "device_type": device,
                    "description": f"Spare {desc[0].lower() + desc[1:]}", "unit": _unit(unit[(system, device)]),
                    "qty": spare, "make": make, "source": "spec",
                    "remarks": f"{r['value']:g}% of {total} per spec clause {r.get('clause') or r['location']}"})
                break
    for d in derived:
        brand = spec_attributes(reqs, d["system"], None).get("brand")
        make = (" / ".join(brand[0]) + (" or approved equal" if any(r.get("approved_equal") for r in brand[1]) else "")
                ) if brand and d["item"] in MAKE_FROM_SPEC else ""
        desc, note = d["description"], ""
        if d["system"] == "data" and "Cat6" in desc:
            cat = spec_attributes(reqs, "data", None).get("cable_category")
            if cat and len(cat[0]) == 1:
                desc = desc.replace("Cat6", cat[0][0])
                note = f"; category per spec {', '.join(r.get('clause') or r['location'] for r in cat[1])}"
            elif cat:
                note = f"; spec states {' and '.join(cat[0])} — see Discrepancies, category to confirm"
        by_system[d["system"]].append({"key": f"{d['system']}:{d['item']}", "system": d["system"],
                                       "device_type": None, "description": desc, "unit": d["unit"],
                                       "qty": d["qty"], "make": make, "source": "derived",
                                       "remarks": "Derived: " + d["basis"] + (
                                           f" (assumed: {', '.join(d['assumed'])})" if d["assumed"] else "") + note})
    excluded = sorted(s for s in by_system if scope is not None and s not in scope)
    systems = [s for s in SYSTEM_ORDER if s in by_system and s not in excluded] + \
              sorted(s for s in by_system if s not in SYSTEM_ORDER and s not in excluded)
    lines = []
    for i, system in enumerate(systems, 1):
        for j, line in enumerate(by_system[system], 1):
            lines.append({**line, "item_no": f"{i}.{j:02d}", "section": i})
    return lines, excluded


def _unit(u: str | None) -> str:
    return {"no": "No.", "nr": "No.", "m": "m", "set": "Set"}.get((u or "no").lower(), u or "No.")


# ---- workbook ------------------------------------------------------------------------

HEAD = PatternFill("solid", fgColor="1F2A24")
SECTION = PatternFill("solid", fgColor="E9E4D4")
WHITE = Font(bold=True, color="FFFFFF")
BOLD = Font(bold=True)
THIN = Border(bottom=Side(style="thin", color="CCCCCC"))
TONE = {"review": "FCE8C3", "info": "E8EEF4"}


def _header(ws, row: int, cols: list[str], widths: list[int]) -> None:
    for i, (c, w) in enumerate(zip(cols, widths), 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font, cell.fill = WHITE, HEAD
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(i)].width = w
    # A coordinate, not ws.cell(): touching the cell creates the row, and every
    # append after it lands one row lower than the formulas that refer to it.
    ws.freeze_panes = f"A{row + 1}"


def _wrap(ws, first_row: int) -> None:
    for row in ws.iter_rows(min_row=first_row):
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=True)


def write_workbook(meta: dict, lines: list[dict], takeoff: list[dict], issues: list[dict], rfi: list[dict],
                   assumptions: list, exclusions: list[str], legend: list[dict], extra_sheets, rfq_systems: set[str] | None
                   ) -> bytes:
    wb = Workbook()

    # ---- Take-off: one row per drawing/floor/room/device, grouped by BOQ item ---------
    to = wb.active
    to.title = "Take-off"
    _header(to, 1, ["BOQ item", "Item key", "Device", "Floor / area", "Drawing", "Room", "Count", "× floors", "Total"],
            [9, 26, 26, 18, 26, 22, 8, 9, 9])
    rows_of: dict[str, tuple[int, int]] = {}
    item_of = {l["key"]: l["item_no"] for l in lines}
    r = 2
    for key in sorted({f"{t['system']}:{t['device_type']}" for t in takeoff}, key=lambda k: item_of.get(k, "~")):
        first = r
        for t in sorted((t for t in takeoff if f"{t['system']}:{t['device_type']}" == key),
                        key=lambda t: (t["floor"], t["room"] or "")):
            to.append([item_of.get(key, "excluded"), key, vocab.label(t["device_type"]), t["floor"], t["drawing"],
                       t["room"] or "outside any room", t["count"], t["multiplier"], guard(f"=G{r}*H{r}")])
            r += 1
        rows_of[key] = (first, r - 1)
    _wrap(to, 2)

    # ---- BOQ ---------------------------------------------------------------------------
    ws = wb.create_sheet("BOQ", 0)
    ws["A1"] = f"BILL OF QUANTITIES — {meta['project']}"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = " · ".join(x for x in (meta.get("client"), meta.get("reference"), meta.get("date")) if x)
    ws["A3"] = "Quantities counted on the drawings and derived as stated in Remarks. Rates to be priced."
    ws["A3"].font = Font(italic=True, color="666666")
    _header(ws, 5, ["Item No.", "Description", "Unit", "Qty", "Make / Model", "Unit Rate", "Total", "Remarks"],
            [9, 60, 7, 8, 24, 12, 14, 70])
    r = 6
    subtotal_cells: list[str] = []
    for section in sorted({l["section"] for l in lines}):
        sec = [l for l in lines if l["section"] == section]
        ws.cell(row=r, column=1, value=f"{section}.0")
        ws.cell(row=r, column=2, value=SYSTEM_TITLE.get(sec[0]["system"], sec[0]["system"].replace("_", " ").title()))
        for c in range(1, 9):
            ws.cell(row=r, column=c).fill = SECTION
            ws.cell(row=r, column=c).font = BOLD
        r += 1
        first = r
        for l in sec:
            qty = l["qty"]
            span = rows_of.get(l["key"]) if l["source"] == "drawing" else None
            if span:
                qty = guard(f"=SUM('Take-off'!I{span[0]}:I{span[1]})")
            ws.append([l["item_no"], l["description"], l["unit"], qty, l["make"] or None, None,
                       guard(f'=IF(F{r}="","",ROUND(D{r}*F{r},2))'), l["remarks"]])
            r += 1
        ws.cell(row=r, column=2, value=f"Subtotal — {SYSTEM_TITLE.get(sec[0]['system'], sec[0]['system'])}").font = BOLD
        ws.cell(row=r, column=7, value=guard(f"=SUM(G{first}:G{r - 1})")).font = BOLD
        subtotal_cells.append(f"G{r}")
        r += 2
    ws.cell(row=r, column=2, value="GRAND TOTAL").font = Font(bold=True, size=12)
    ws.cell(row=r, column=7, value=guard("=" + "+".join(subtotal_cells)) if subtotal_cells else 0).font = Font(bold=True, size=12)
    _wrap(ws, 6)

    # ---- Discrepancies / clarifications (RFI) -------------------------------------------
    ds = wb.create_sheet("Discrepancies", 1)
    _header(ds, 1, ["No.", "Severity", "Ref (drawing / spec clause / BOQ row)", "Issue", "Proposed action"],
            [6, 9, 50, 70, 50])
    n = 0
    for i in sorted(issues, key=lambda i: (i["severity"] != "review", i["code"])):
        n += 1
        ds.append([n, i["severity"], "\n".join(f"{s['doc']}: {s['name'] or ''} — {s['ref']}" for s in i["sources"]),
                   f"{i['title']}. {i['detail']}", i["action"]])
        for c in ds[ds.max_row]:
            c.fill = PatternFill("solid", fgColor=TONE.get(i["severity"], "FFFFFF"))
    for q in rfi:
        n += 1
        ds.append([n, "clarify", q["ref"], q["issue"], q["action"]])
    _wrap(ds, 2)

    # ---- Assumptions & exclusions --------------------------------------------------------
    asx = wb.create_sheet("Assumptions & Exclusions", 2)
    _header(asx, 1, ["No.", "Assumption / exclusion", "Value", "Why", "Confirm from"], [6, 34, 14, 60, 44])
    k = 0
    for a in assumptions:
        k += 1
        asx.append([k, a.key.replace("_", " "), f"{a.value}{' ' + a.unit if a.unit else ''}", a.basis, a.verify_from])
    for e in exclusions:
        k += 1
        asx.append([k, f"Excluded: {e.replace('_', ' ')}", "", "outside the scope chosen for this BOQ", ""])
    for e in meta.get("standing_exclusions", []):
        k += 1
        asx.append([k, f"Excluded: {e}", "", "not part of an ELV BOQ unless stated", ""])
    _wrap(asx, 2)

    # ---- Legend --------------------------------------------------------------------------
    lg = wb.create_sheet("Legend", 3)
    _header(lg, 1, ["Block", "Layer", "Read as", "System", "Count", "Mapping", "BOQ item"], [26, 16, 26, 16, 8, 30, 10])
    for x in legend:
        lg.append([x["block"], x["layer"], vocab.label(x["device_type"]) if x["device_type"] else "— not counted",
                   (x["system"] or "").replace("_", " "), x["count"], x["mapping"],
                   item_of.get(f"{x['system']}:{x['device_type']}", "") if x["device_type"] else ""])
        if not x["device_type"]:
            for c in lg[lg.max_row]:
                c.fill = PatternFill("solid", fgColor="FCE8C3")
    _wrap(lg, 2)

    # ---- Supplier RFQ (no rates, no internal remarks) --------------------------------------
    if rfq_systems:
        rq = wb.create_sheet("Supplier RFQ")
        rq["A1"] = f"REQUEST FOR QUOTATION — {meta['project']}"
        rq["A1"].font = Font(bold=True, size=13)
        _header(rq, 3, ["Item No.", "Description", "Unit", "Qty", "Make / Model", "Unit Price", "Lead time"],
                [9, 60, 7, 8, 24, 12, 12])
        for l in lines:
            if l["system"] in rfq_systems:
                rq.append([l["item_no"], l["description"], l["unit"], l["qty"], l["make"] or None, None, None])
        _wrap(rq, 4)

    for title, header, widths, rows in extra_sheets:
        es = wb.create_sheet(title)
        _header(es, 1, header, widths)
        for row in rows:
            es.append(row)
        _wrap(es, 2)

    out = io.BytesIO()
    wb.save(out)
    return out.getvalue()


# ---- the client's own BOQ, filled in -------------------------------------------------------

def annotate_client_boq(raw: bytes, sheet: str | None, header_row: int, colmap: dict, rows: list[dict],
                        drawn: dict, notes: dict) -> bytes:
    """A copy of the client's workbook with SPI's figures in three new columns
    beside their own, keeping their layout and item numbering."""
    wb = load_workbook(io.BytesIO(raw))
    ws = wb[sheet] if sheet else next((s for s in wb.worksheets if s.sheet_state == "visible"), wb.worksheets[0])
    last = max(ws.max_column, *(colmap.values() or [1]))
    c_qty, c_diff, c_note = last + 1, last + 2, last + 3
    for c, title in ((c_qty, "SPI drawn qty"), (c_diff, "Difference"), (c_note, "SPI note")):
        cell = ws.cell(row=header_row, column=c, value=title)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F2A24")
        ws.column_dimensions[get_column_letter(c)].width = 14 if c != c_note else 60
    qcol = colmap.get("quantity")
    for r in rows:
        key = (r["system"], r["device_type"]) if r.get("device_type") else None
        row = r["source_row"]
        if key and key in drawn:
            ws.cell(row=row, column=c_qty, value=drawn[key])
            if qcol:
                q = get_column_letter(qcol)
                ws.cell(row=row, column=c_diff, value=guard(f'=IF({q}{row}="","",{get_column_letter(c_qty)}{row}-{q}{row})'))
        ws.cell(row=row, column=c_note, value=notes.get(row) or ("" if key else "not matched to a drawn device"))
    out = io.BytesIO()
    wb.save(out)
    return out.getvalue()


def safe_sheet_rows(rows):
    """Strip characters openpyxl refuses in cells."""
    bad = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    return [[bad.sub("", v) if isinstance(v, str) else v for v in row] for row in rows]
