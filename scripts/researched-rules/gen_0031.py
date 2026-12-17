"""Build knowledge/standards-references/spt-researched-rules-2026-12/*.md and
migration 0031 from the research JSON in that folder's data/ directory.

usage (from the repo root):
  python3 scripts/researched-rules/gen_0031.py knowledge/standards-references/spt-researched-rules-2026-12/data .
"""
import json, sys, pathlib, re, datetime

RES = pathlib.Path(sys.argv[1]); REPO = pathlib.Path(sys.argv[2])
DATE = "2026-12-15"
KDIR_REL = "standards-references/spt-researched-rules-2026-12"
KDIR = REPO / "knowledge" / KDIR_REL
DIVS = [("fls", "Fire & Life Safety"), ("elv1", "ELV & Smart Security"),
        ("ict", "ICT, AV & Data Centre"), ("bt", "Building Technologies & Automation"),
        ("pwr", "Electro-Mechanical & Power")]
SYSTEMS = set(re.findall(r"\('([a-z_]+)',\s+'", (REPO / "supabase/migrations/0030_spt_service_divisions.sql").read_text()))
SYSTEMS -= {"fire_life_safety", "elv_security", "ict_network", "building_tech", "power", "epc"}  # division codes
SEV = {"error", "critical_review", "warning"}; CONF = {"code", "spec", "local"}
SIGNALS = {"hardwired_relay", "monitored_input", "bacnet_ip", "bacnet_mstp", "modbus_tcp", "modbus_rtu",
           "snmp", "onvif", "osdp", "ocpp", "sip", "api", "dry_contact", "other"}


def q(v):
    if v is None: return "null"
    return "'" + str(v).replace("'", "''") + "'"


def qj(o):
    return q(json.dumps(o, ensure_ascii=False)) + "::jsonb"


problems, rules, seen = [], [], set()
for key, div in DIVS:
    f = RES / f"{key}.json"
    if not f.exists():
        problems.append(f"missing {f.name}"); continue
    for r in json.loads(f.read_text()):
        r["_file"], r["_div"] = key, div
        code = r.get("rule_code")
        bad = [k for k in ("system_code", "rule_code", "rule_name", "confidence", "standard_reference",
                           "value_limit", "severity", "source_url") if not r.get(k)]
        if bad: problems.append(f"{code}: missing {bad}"); continue
        if r["system_code"] not in SYSTEMS: problems.append(f"{code}: unknown system {r['system_code']}"); continue
        if r["confidence"] not in CONF or r["severity"] not in SEV:
            problems.append(f"{code}: bad confidence/severity"); continue
        if code in seen: problems.append(f"{code}: duplicate"); continue
        seen.add(code); rules.append(r)

ifaces = []
fi = RES / "interfaces.json"
if fi.exists():
    for i in json.loads(fi.read_text()):
        if i.get("from_system") not in SYSTEMS or i.get("to_system") not in SYSTEMS:
            problems.append(f"interface {i.get('from_system')}->{i.get('to_system')}: unknown system"); continue
        if i.get("signal") not in SIGNALS: i["signal"] = "other"
        if i["from_system"] == i["to_system"]:
            problems.append(f"interface {i['from_system']}->itself skipped (internal, not an interface): {i.get('function')}"); continue
        if not i.get("source_url"):
            i["note"] = "No source read: stated as industry practice; confirm before approval. " + (i.get("note") or "")
        ifaces.append(i)
else:
    problems.append("missing interfaces.json")

# ---- knowledge files --------------------------------------------------------
KDIR.mkdir(parents=True, exist_ok=True)
for key, div in DIVS:
    rs = [r for r in rules if r["_file"] == key]
    notes = (RES / f"{key}.md").read_text() if (RES / f"{key}.md").exists() else ""
    out = [f"# {div}: researched draft rules ({DATE})", "",
           "AI-researched from public sources. **Not approved, not verified against licensed standards.** "
           "Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.", "",
           "## Rules", ""]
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
    if notes: out += ["## Research notes", "", re.sub(r"^#", "###", notes, flags=re.M)]
    (KDIR / f"{key}.md").write_text("\n".join(out) + "\n")

io = [f"# System interfaces: how SPT systems integrate ({DATE})", "",
      "AI-researched from public sources. Not approved. Loaded into `interface_library` unapproved.", "",
      "| From | To | Function | Signal | Life safety | Basis |", "|---|---|---|---|---|---|"]
for i in ifaces:
    io.append(f"| {i['from_system']} | {i['to_system']} | {i.get('function','').replace('|','/')} | {i['signal']}"
              f" | {'yes' if i.get('life_safety') else ''} | {(i.get('standard_reference') or '').replace('|','/')} |")
if (RES / "interfaces.md").exists(): io += ["", "## Principles", "", re.sub(r"^#", "###", (RES / "interfaces.md").read_text(), flags=re.M)]
(KDIR / "interfaces.md").write_text("\n".join(io) + "\n")

by_sys = {}
for r in rules: by_sys.setdefault(r["system_code"], []).append(r)
readme = [f"# SPT researched rules — {DATE}", "",
          "Draft engineering rules for the systems registered in migration 0030, researched by an AI agent "
          "from public sources (standard excerpts, regulator pages, manufacturer design guides). Encoded by "
          "migration 0031.", "",
          "## Status: draft, unverified", "",
          "knowledge/README.md says nothing here may be invented and every value must come from SmartPage "
          "engineering, a manufacturer or a named authority document. These rules each cite the authority "
          "document and the page actually read, but **no licensed standard was opened**. So:", "",
          "- every rule is `source_verified = false` with a note saying what was not checked;",
          "- every rule version is `draft` and must be approved by an engineer before it can drive a BOQ;",
          "- `spec` and `local` rules still need a SOW/drawing citation before they become scope (X-06).", "",
          f"## Counts ({len(rules)} rules, {len(ifaces)} interfaces)", "", "| System | Rules |", "|---|---|"]
readme += [f"| `{s}` | {len(v)} |" for s, v in sorted(by_sys.items())]
readme += ["", "Files: " + ", ".join(f"`{k}.md`" for k, _ in DIVS) + ", `interfaces.md`."]
(KDIR / "README.md").write_text("\n".join(readme) + "\n")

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
        q(note), q(r.get("jurisdiction_overlay")), q(f"{KDIR_REL}/{r['_file']}.md"),
        qj({"applies_when": [], "condition_text": r.get("condition_text")}), qj({"required": []}), qj(calc),
        qj({"emits": "validation", "severity": r["severity"], "code": r["rule_code"]}),
        qj({"notes": r.get("exceptions") or []})]) + ")")

irows = []
for i in ifaces:
    irows.append("(" + ", ".join([
        q(i["from_system"]), q(i["to_system"]), q(i.get("function")), q(i["signal"]), q(i.get("signal_detail")),
        q(i.get("direction") or "one_way"), "true" if i.get("life_safety") else "false",
        q(i.get("requirement") if i.get("requirement") in ("code", "spec") else "spec"),
        q(i.get("standard_reference")), q(i.get("source_url")), q(i.get("source_kind")), q(i.get("note"))]) + ")")

sql = (pathlib.Path(sys.argv[0]).parent / "0031_template.sql").read_text()
sql = sql.replace("--RULE_ROWS--", ",\n".join(rows)).replace("--IFACE_ROWS--", ",\n".join(irows))
sql = sql.replace("--N_RULES--", str(len(rules))).replace("--N_IFACES--", str(len(ifaces)))
(REPO / "supabase/migrations/0031_researched_rules_and_interfaces.sql").write_text(sql)

print(f"{len(rules)} rules, {len(ifaces)} interfaces, {len(by_sys)} systems")
for p in problems: print("PROBLEM:", p)
missing = sorted(SYSTEMS - set(by_sys) - {"fire_alarm", "cctv", "acs", "structured_cabling", "network", "ups", "outdoor_infrastructure"})
print("systems with no rules:", missing)
