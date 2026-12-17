"""Local-law checks in review.check, and the guard that keeps their figures equal to the library."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from craft.review.jurisdiction import KSA_CCTV_RETENTION, cctv_retention_issue, is_saudi

ROOT = Path(__file__).resolve().parents[2]
MIGRATIONS = ROOT / "supabase" / "migrations"


def test_retention_figure_matches_the_rule_in_the_migration():
    text = (MIGRATIONS / KSA_CCTV_RETENTION["migration"]).read_text()
    row = text[text.index(f"('cctv','{KSA_CCTV_RETENTION['rule']}'"):]
    row = row[:row.index("\n\n")]
    m = re.search(r'"min_retention_days":(\d+)', row)
    assert m, "KSA-CCTV-04 no longer states min_retention_days"
    assert int(m.group(1)) == KSA_CCTV_RETENTION["min_days"]
    assert KSA_CCTV_RETENTION["source"] in row
    # The engine says the figure is unverified; so must the rule, until someone verifies it.
    assert ("'local', 'SA', '%s', 10, false" % KSA_CCTV_RETENTION["source"]) in row
    assert KSA_CCTV_RETENTION["verified"] is False


@pytest.mark.parametrize("j", ["SA", "KSA", "Saudi Arabia", "Riyadh, KSA", "kingdom of saudi arabia"])
def test_saudi_spellings(j):
    assert is_saudi(j)


@pytest.mark.parametrize("j", [None, "", "UAE", "Qatar", "Dubai", "USA", "Samoa"])
def test_not_saudi(j):
    assert not is_saudi(j)


def test_issue_only_for_saudi_projects_with_cameras_below_the_figure():
    assert cctv_retention_issue("UAE", 10, 30, "x") is None
    assert cctv_retention_issue("KSA", 0, 30, "x") is None
    assert cctv_retention_issue("KSA", 10, 90, "x") is None
    issue = cctv_retention_issue("KSA", 10, 30, "assumed default")
    assert issue and issue["code"] == "KSA-CCTV-04-RETENTION"
    assert issue["sources"][0]["name"] == "KSA-CCTV-04"
    assert "NOT been resized" in issue["detail"]


# ---- through review.check ----------------------------------------------------------------------

from test_review_boq import run, rules, st  # noqa: E402,F401  (fixtures)


def _issue_codes(res) -> list[str]:
    return [i["code"] for i in res.outputs["issues"]]


def _storage(res) -> list[dict]:
    return [l for l in res.outputs["boq_lines"] if "storage" in str(l.get("description", "")).lower()]


def test_saudi_project_with_default_retention_gets_the_issue_and_storage_is_unchanged(st, rules):
    plain = run(st, rules)
    ksa = run(st, rules, jurisdiction="KSA", output_key="o/k.xlsx", markup_key="o/k.dxf", client_boq_key="o/kc.xlsx")
    assert "KSA-CCTV-04-RETENTION" not in _issue_codes(plain)
    assert "KSA-CCTV-04-RETENTION" in _issue_codes(ksa)
    assert _storage(plain) and _storage(plain) == _storage(ksa)


def test_saudi_project_whose_spec_states_90_days_is_clean(st, rules):
    st.write("spec90.pdf", _pdf90())
    res = run(st, rules, jurisdiction="Saudi Arabia", specs=[{"document_id": "s", "storage_key": "spec90.pdf"}],
              output_key="o/n.xlsx", markup_key="o/n.dxf", client_boq_key="o/nc.xlsx")
    assert "KSA-CCTV-04-RETENTION" not in _issue_codes(res)


def _pdf90():
    from test_review import SPEC, _pdf
    return _pdf(SPEC + ["2.4 The NVR shall provide 90 days of recording."])

