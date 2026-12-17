"""Local-law checks the review applies from the project's jurisdiction.

The figures here are COPIES of rules in the library, not engineering values of
this package: each names the rule and migration it comes from, and
tests/test_review_jurisdiction.py reads that migration and fails if the text no
longer states the value used here (the same guard simulator/rules.py uses).

A check here never changes a quantity. It raises an issue citing the rule, so
the person deciding sees the gap; KSA-CCTV-04 itself says storage must not be
sized from its figure until the figure is confirmed.
"""
from __future__ import annotations

import re

#: KSA-CCTV-04, migration 0016_tia568b_verification_and_ksa_cctv.sql.
#: The 90 days is reported by secondary sources and NOT yet read in the
#: Implementing Regulation (rule source_verified = false).
KSA_CCTV_RETENTION = {
    "rule": "KSA-CCTV-04",
    "code": "KSA-CCTV-04-RETENTION",
    "min_days": 90,
    "verified": False,
    "source": "Ministerial Decision 22688/1444 (Implementing Regulation)",
    "migration": "0016_tia568b_verification_and_ksa_cctv.sql",
}

_SAUDI = re.compile(r"\b(sa|ksa|sau|saudi(\s+arabia)?|kingdom\s+of\s+saudi\s+arabia)\b", re.I)


def is_saudi(jurisdiction: str | None) -> bool:
    """True for 'SA', 'KSA', 'Saudi Arabia', 'Riyadh, KSA' and the like."""
    return bool(jurisdiction and _SAUDI.search(jurisdiction))


def cctv_retention_issue(jurisdiction: str | None, cameras: float, days: float,
                         days_from: str) -> dict | None:
    """The issue to raise when a Saudi project records for less than KSA-CCTV-04 reports.

    days_from: where `days` came from, e.g. "spec clause 2.4" or "assumed default".
    """
    rule = KSA_CCTV_RETENTION
    if not is_saudi(jurisdiction) or cameras <= 0 or days >= rule["min_days"]:
        return None
    return {
        "code": rule["code"],
        "severity": "review",
        "title": f"CCTV retention {days:g} days is below the {rule['min_days']} days reported for Saudi Arabia",
        "detail": (f"Storage is sized for {days:g} days ({days_from}). {rule['rule']} reports a "
                   f"{rule['min_days']}-day minimum under {rule['source']}; the figure comes from secondary "
                   "sources and has not been read in the regulation, so storage has NOT been resized."),
        "action": (f"Confirm the retention period against {rule['source']} with the client or authority, "
                   "then re-run with that figure as the retention setting."),
        "sources": [{"doc": "rules", "name": rule["rule"],
                     "ref": f"migration {rule['migration']} · unverified",
                     "text": f"min_retention_days {rule['min_days']}, retention_source secondary_unconfirmed"}],
    }
