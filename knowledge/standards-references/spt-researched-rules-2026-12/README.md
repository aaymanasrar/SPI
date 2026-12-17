# SPT researched rules — 2026-12-15

Draft engineering rules for the systems registered in migration 0030, researched by an AI agent from public sources (standard excerpts, regulator pages, manufacturer design guides). Encoded by migration 0031.

## Status: draft, unverified

knowledge/README.md says nothing here may be invented and every value must come from SmartPage engineering, a manufacturer or a named authority document. These rules each cite the authority document and the page actually read, but **no licensed standard was opened**. So:

- every rule is `source_verified = false` with a note saying what was not checked;
- every rule version is `draft` and must be approved by an engineer before it can drive a BOQ;
- `spec` and `local` rules still need a SOW/drawing citation before they become scope (X-06).

## Counts (212 rules, 80 interfaces)

| System | Rules |
|---|---|
| `av_systems` | 4 |
| `bms` | 8 |
| `cabling_containment` | 10 |
| `clean_agent_suppression` | 9 |
| `data_centre` | 6 |
| `digital_signage` | 4 |
| `energy_metering` | 4 |
| `ev_charging` | 8 |
| `fibre_backbone` | 8 |
| `gas_flame_detection` | 8 |
| `generators` | 7 |
| `hvac_control` | 10 |
| `intercom` | 5 |
| `intrusion_detection` | 6 |
| `iptv` | 5 |
| `kitchen_suppression` | 6 |
| `lighting_control` | 9 |
| `lv_distribution` | 11 |
| `mv_substations` | 8 |
| `network_security` | 8 |
| `nurse_call` | 7 |
| `perimeter_protection` | 7 |
| `psim` | 4 |
| `public_address` | 4 |
| `scada_plc` | 3 |
| `servers_storage` | 3 |
| `system_integration` | 7 |
| `vehicle_access_anpr` | 5 |
| `voice_evacuation` | 11 |
| `water_firefighting` | 10 |
| `wlan` | 7 |

Files: `fls.md`, `elv1.md`, `ict.md`, `bt.md`, `pwr.md`, `interfaces.md`.

## Gap rules (migration 0032)

`gaps.md` holds 97 further draft rules closing the Company Profile gaps, plus the
three systems `knx_eib`, `aircraft_ground_power` and `mcc_panels`. Raw research:
`data/gaps/`. Regenerate with
`python3 scripts/researched-rules/gen_0032.py knowledge/standards-references/spt-researched-rules-2026-12/data/gaps .`
