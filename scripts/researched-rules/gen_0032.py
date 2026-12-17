"""Build knowledge/standards-references/spt-researched-rules-2026-12/gaps.md and
migration 0032 from the gap research JSON.

usage (from the repo root):
  python3 scripts/researched-rules/gen_0032.py knowledge/standards-references/spt-researched-rules-2026-12/data/gaps .

Expects in the data directory: fls.json, elvict.json, pwr.json (rules),
pwr_interfaces.json (interfaces) and optional <key>.md research notes.
"""
import json, sys, pathlib, re

RES = pathlib.Path(sys.argv[1]); REPO = pathlib.Path(sys.argv[2])
DATE = "2026-12-15"
KDIR_REL = "standards-references/spt-researched-rules-2026-12"
KFILE = REPO / "knowledge" / KDIR_REL / "gaps.md"
MIG = REPO / "supabase/migrations"
GROUPS = [("fls", "Fire & Life Safety gaps"), ("elvict", "ELV, ICT & Building Technologies gaps"),
          ("pwr", "Power testing gaps and the three new systems")]
NEW_SYSTEMS = {"knx_eib", "aircraft_ground_power", "mcc_panels"}
SYSTEMS = set(re.findall(r"\('([a-z_]+)',\s+'", (MIG / "0030_spt_service_divisions.sql").read_text()))
SYSTEMS -= {"fire_life_safety", "elv_security", "ict_network", "building_tech", "power", "epc"}
SYSTEMS |= NEW_SYSTEMS
SEV = {"error", "critical_review", "warning"}; CONF = {"code", "spec", "local"}
KINDS = {"agrees", "refines", "resolves", "supersedes", "conflicts"}
SIGNALS = {"hardwired_relay", "monitored_input", "bacnet_ip", "bacnet_mstp", "modbus_tcp", "modbus_rtu",
           "snmp", "onvif", "osdp", "ocpp", "sip", "api", "dry_contact", "other"}

# Every rule code already defined by an earlier migration.
EXISTING = set()
for f in sorted(MIG.glob("*.sql")):
    if f.name >= "0032": continue
    EXISTING |= set(re.findall(r"'((?:SPT|ELV|KSA)-[A-Z]+(?:-[A-Z]+)?-\d+)'", f.read_text()))


def q(v):
    if v is None: return "null"
    return "'" + str(v).replace("'", "''") + "'"


def qj(o):
    return q(json.dumps(o, ensure_ascii=False)) + "::jsonb"


problems, rules, seen = [], [], set()
for key, title in GROUPS:
    f = RES / f"{key}.json"
    if not f.exists():
        problems.append(f"missing {f.name}"); continue
    for r in json.loads(f.read_text()):
        r["_file"], r["_title"] = key, title
        code = r.get("rule_code")
        bad = [k for k in ("system_code", "rule_code", "rule_name", "confidence", "standard_reference",
                           "value_limit", "severity", "source_url") if not r.get(k)]
        if bad: problems.append(f"{code}: missing {bad}"); continue
        if r["system_code"] not in SYSTEMS: problems.append(f"{code}: unknown system {r['system_code']}"); continue
        if r["confidence"] not in CONF or r["severity"] not in SEV:
            problems.append(f"{code}: bad confidence/severity"); continue
        if code in seen or code in EXISTING: problems.append(f"{code}: duplicate rule code, skipped"); continue
        seen.add(code); rules.append(r)

rels = []
for r in rules:
    for rel in r.get("relationships") or []:
        to, kind = rel.get("to_rule_code"), rel.get("kind")
        if kind not in KINDS: problems.append(f"{r['rule_code']}->{to}: bad kind {kind}"); continue
        if to not in EXISTING and to not in seen: problems.append(f"{r['rule_code']}->{to}: unknown rule, skipped"); continue
        if to == r["rule_code"]: continue
        rels.append((r["rule_code"], to, kind, rel.get("note") or ""))

ifaces = []
fi = RES / "pwr_interfaces.json"
for i in (json.loads(fi.read_text()) if fi.exists() else []):
    if i.get("from_system") not in SYSTEMS or i.get("to_system") not in SYSTEMS:
        problems.append(f"interface {i.get('from_system')}->{i.get('to_system')}: unknown system"); continue
    if i["from_system"] == i["to_system"]: continue
    if i.get("signal") not in SIGNALS: i["signal"] = "other"
    if not i.get("source_url"):
        i["note"] = "No source read: stated as industry practice; confirm before approval. " + (i.get("note") or "")
    ifaces.append(i)

# ---- knowledge file ---------------------------------------------------------
out = [f"# Gap rules and three new systems ({DATE})", "",
       "Closes the gaps found when the SmartPage Company Profile 2026 was checked line by line against the "
       "rule library after migration 0031, and registers three systems from the completed-project list "
       "(`knx_eib`, `aircraft_ground_power`, `mcc_panels`). Encoded by migration 0032.", "",
       "AI-researched from public sources. **Not approved, not verified against licensed standards.** "
       "Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.", ""]
for key, title in GROUPS:
    rs = [r for r in rules if r["_file"] == key]
    out += [f"## {title}", ""]
    for r in rs:
        out += [f"### {r['rule_code']} — {r['rule_name']}", "",
                f"- **System:** `{r['system_code']}` · **Confidence:** {r['confidence']} · **Severity:** {r['severity']}",
                f"- **Standard:** {r['standard_reference']}" + (f" · **Saudi overlay:** {r['jurisdiction_overlay']}" if r.get('jurisdiction_overlay') else ""),
                f"- **Applies when:** {r.get('condition_text') or '—'}",
                f"- **Requirement:** {r['value_limit']}"]
        if r.get("calculation"): out.append(f"- **Calculation:** {r['calculation']}")
        if r.get("exceptions"): out.append(f"- **Exceptions:** {'; '.join(r['exceptions'])}")
        out += [f"- **Source read ({r.get('source_kind','?')}):** [{r.get('source_title') or r['source_url']}]({r['source_url']})",
                f"- **Not verified:** {r.get('verification_note') or '—'}", ""]
    notes = RES / f"{key}.md"
    if notes.exists():
        out += ["#### Research notes", "", re.sub(r"^#+", "#####", notes.read_text(), flags=re.M), ""]
if rels:
    out += ["## Relationships to existing rules", "", "| From | To | Kind | Note |", "|---|---|---|---|"]
    out += [f"| {a} | {b} | {k} | {n.replace('|', '/')} |" for a, b, k, n in rels]
    out.append("")
if ifaces:
    out += ["## Interfaces for the new systems", "", "| From | To | Function | Signal | Life safety | Basis |", "|---|---|---|---|---|---|"]
    out += [f"| {i['from_system']} | {i['to_system']} | {(i.get('function') or '').replace('|','/')} | {i['signal']}"
            f" | {'yes' if i.get('life_safety') else ''} | {(i.get('standard_reference') or '').replace('|','/')} |" for i in ifaces]
KFILE.write_text("\n".join(out) + "\n")

# ---- migration --------------------------------------------------------------
PRI = {"code": 50, "local": 60, "spec": 100}
rows = []
for r in rules:
    note = (f"AI-researched {DATE} from a {r.get('source_kind','unstated')} source "
            f"({r.get('source_title') or r['source_url']}). {r.get('verification_note') or ''} "
            "Confirm clause, edition and value against the licensed standard before approval.").strip()
    calc = {"kind": "researched_rule", "evaluator": "unassigned", "value_limit": r["value_limit"],
            "calculation": r.get("calculation"), "source_title": r.get("source_title"),
            "source_url": r["source_url"], "source_kind": r.get("source_kind")}
    rows.append("(" + ", ".join([
        q(r["system_code"]), q(r["rule_code"]), q(r["rule_name"]), q(r["confidence"]),
        q("SA" if r["confidence"] == "local" else None), q(r["standard_reference"]), str(PRI[r["confidence"]]),
        q(note), q(r.get("jurisdiction_overlay")), q(f"{KDIR_REL}/gaps.md"),
        qj({"applies_when": [], "condition_text": r.get("condition_text")}), qj({"required": []}), qj(calc),
        qj({"emits": "validation", "severity": r["severity"], "code": r["rule_code"]}),
        qj({"notes": r.get("exceptions") or []})]) + ")")

irows = ["(" + ", ".join([
    q(i["from_system"]), q(i["to_system"]), q(i.get("function")), q(i["signal"]), q(i.get("signal_detail")),
    q(i.get("direction") or "one_way"), "true" if i.get("life_safety") else "false",
    q(i.get("requirement") if i.get("requirement") in ("code", "spec") else "spec"),
    q(i.get("standard_reference")), q(i.get("source_url")), q(i.get("source_kind")), q(i.get("note"))]) + ")"
    for i in ifaces]
# A VALUES list cannot be empty: an all-null row joins to nothing.
if not irows:
    irows = ["(null::text, null::text, null::text, null::text, null::text, null::text, null::boolean, "
             "null::text, null::text, null::text, null::text, null::text)"]
relrows = [f"({q(a)}, {q(b)}, {q(k)}, {q(n)})" for a, b, k, n in rels] or ["(null::text, null::text, 'agrees', null::text)"]

sql = (pathlib.Path(sys.argv[0]).parent / "0032_template.sql").read_text()
sql = (sql.replace("--RULE_ROWS--", ",\n".join(rows)).replace("--IFACE_ROWS--", ",\n".join(irows))
          .replace("--REL_ROWS--", ",\n".join(relrows))
          .replace("--N_RULES--", str(len(rules))).replace("--N_IFACES--", str(len(ifaces)))
          .replace("--N_RELS--", str(len(rels))))
(MIG / "0032_gap_rules_and_new_systems.sql").write_text(sql)

by_sys = {}
for r in rules: by_sys.setdefault(r["system_code"], []).append(r["rule_code"])
print(f"{len(rules)} rules, {len(rels)} relationships, {len(ifaces)} interfaces")
for s, v in sorted(by_sys.items()): print(f"  {s}: {len(v)}")
for p in problems: print("PROBLEM:", p)
print("new systems with no rules:", sorted(NEW_SYSTEMS - set(by_sys)))
