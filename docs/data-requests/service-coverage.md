# Data requests — full service coverage

Migration `0030_spt_service_divisions` registers every service in the SmartPage
Company Profile 2026 (p.4–8) as a selectable project system, grouped under its
division. A project can now record any of them as in scope.

**Update, 2026-12-15 (migration 0031).** Every new system now has draft rules:
212 in total, researched from public sources and loaded as unverified drafts,
plus an 80-entry `interface_library` of how the systems connect. See
`knowledge/standards-references/spt-researched-rules-2026-12/`. They do not
close the requests below: no licensed standard was opened, so every rule still
needs an engineer to confirm its clause, edition and value before approval.
The "Needed first" column now reads as "what review must confirm or fill".

**Registering a system is not the same as supporting it.** A new system has no
engineering rules, no catalogue products, no prices and no standards. Until those
arrive, the platform records the scope and does nothing else with it: no
quantities, no BOQ lines, no validation. That is the supported state, not a gap
to fill with plausible values (knowledge/README.md, "Nothing in this directory
may be invented").

## Where each system stands

"Have" means source material already in the repo that could be encoded after
engineering review. It does not mean encoded rules exist.

| Division | System (code) | Have | Needed first |
|---|---|---|---|
| Fire & Life Safety | Voice Evacuation (`voice_evacuation`) | Saudi practice "Fire alarm / voice" rows (3) | Zoning, speaker coverage/SPL and intelligibility rules; amplifier sizing basis |
| | Gas & Flame Detection (`gas_flame_detection`) | — | Detector selection and placement rules; FA interface rules |
| | Sprinklers, Hydrants & Fire Pumps (`water_firefighting`) | — | Design basis (NFPA 13/14/20 or SBC 801 adoption); is this SPT design or subcontracted? |
| | Clean Agent Suppression (`clean_agent_suppression`) | — | Agent quantity method and room-integrity basis |
| | Kitchen Hood Suppression (`kitchen_suppression`) | — | Listed-system selection basis |
| ELV & Smart Security | Intrusion Detection (`intrusion_detection`) | Saudi practice LP-01 (IDAS) | Detector selection/coverage rules; grading standard used |
| | Perimeter Protection (`perimeter_protection`) | Saudi practice LP-01 | Zone length, sensor-type rules (LP-01 values need engineering sign-off) |
| | Vehicle Access, ANPR & Parking (`vehicle_access_anpr`) | Saudi practice LP-05 (ALPR) | Lane equipment rules; barrier/bollard scope |
| | Command-Centre Integration (`psim`) | Saudi practice LP-09 | Integration scope template; video-wall sizing basis |
| | Nurse Call (`nurse_call`) | Saudi practice LP-29 (MOH) | Device-per-bed/room rules; system topology |
| | Intercom (`intercom`) | Saudi practice LP-34 (mentions) | Station placement rules |
| | Public Address (`public_address`) | Saudi practice LP-36 (mosque PA / prayer call) | Coverage/SPL rules; zoning |
| | IPTV (`iptv`) | Saudi practice LP-34 (MATV mention) | Outlet-per-room rules; headend scope |
| | AV Systems (`av_systems`) | — | Room-type AV templates |
| | Digital Signage (`digital_signage`) | — | Screen/player placement rules |
| ICT & Network | Fibre-Optic Backbone (`fibre_backbone`) | Saudi practice LP-26 (Aramco OSP); TIA-568 rules under `structured_cabling` | Decide whether backbone rules stay under `structured_cabling` or move here |
| | Wireless LAN (`wlan`) | Wi-Fi AP modelled in the 3D viewer | AP coverage/density rule (needed for the coverage overlay) |
| | Network Security (`network_security`) | — | Firewall/segmentation scope template |
| | Data Centre & Server Rooms (`data_centre`) | Saudi practice "Room design" and telecom-room rows | Rack, cooling, power-density rules |
| | Servers, Storage & Virtualisation (`servers_storage`) | CCTV storage calculator (video only) | Sizing basis for general IT |
| Building Technologies | BMS / BAS (`bms`) | Siemens KB: 3 Desigo records | Points-schedule rules per equipment type |
| | HVAC Control (`hvac_control`) | — | Control point templates |
| | Energy Metering (`energy_metering`) | — | Metering-point rules |
| | Lighting Control (`lighting_control`) | — | Zoning and occupancy rules |
| | SCADA / PLC Interfaces (`scada_plc`) | — | Interface scope template |
| | Cross-System Integration (`system_integration`) | ELV guide Part X cross-discipline rules | Cause-and-effect matrix template |
| Electro-Mechanical & Power | LV Power Distribution (`lv_distribution`) | Siemens KB: 8 LV records; `cable_sizing`, `load_schedule`, `voltage_drop` calculators | Board and protection selection rules |
| | MV Substations (`mv_substations`) | — | Scope template; is design in-house? |
| | Backup Generators (`generators`) | Saudi practice "Generator" quick-ref row | Sizing basis |
| | EV Charging (`ev_charging`) | — | Charger selection and load-management rules |
| | Cabling & Containment (`cabling_containment`) | Structured-cabling pathway rules | Containment sizing/fill rules |
| EPC & Turnkey | *(delivery model, no systems)* | Pricing: T&C and labour rate containers | Nothing new: design, supply, install, T&C and AMC are priced per system |

## For every new system, eventually

1. Engineering rules, each with a source document (`knowledge/<system>/rules/`).
2. Authorised products and vendors (`knowledge/products/`, `knowledge/vendors/`).
3. Prices with a source and date (`knowledge/pricing/`).
4. At least one approved historical project BOQ (`knowledge/historical-projects/`).

The order above is the order the platform can use them in. Rules come first: a
product cannot be selected and a price cannot be applied to a quantity that
nothing computed.

## Update 2026-12-15: gap rules and three new systems (migration 0032)

The Company Profile was checked line by line against the rule library after 0031.
Migration 0032 adds 97 draft rules for the items that still had none, and three
systems taken from the completed-project list (profile p.16):

| New system | Division | Evidence in the profile |
|---|---|---|
| `knx_eib` KNX / EIB Building Bus | Building Technologies | SICA Factory, supply and installation of EIB |
| `aircraft_ground_power` Aircraft Ground Power (400 Hz) | Power | Dhahran Air Base frequency converter and GPU |
| `mcc_panels` Motor Control Centres & Power Panels | Power | KAFD MCC and power panels |

Rules added: hydrants, deluge, linear heat cable, aspirating detection; turnstiles,
visitor management (Saudi PDPL), virtualisation, remote monitoring, MQTT;
thermography, insulation resistance, generator load-bank tests, synchronising; and
six rules each for the three new systems. Source of record:
`knowledge/standards-references/spt-researched-rules-2026-12/gaps.md`.

Like 0031, all are drafts with `source_verified = false`. Two pairs are registered
as conflicts and cannot be approved until an engineer resolves them: turnstile egress
credit (SPT-TS-02 NFPA 101 vs SPT-TS-04 IBC) and LV insulation resistance minimum
(SPT-IR-01 IEC 60364-6 1 MΩ vs SPT-IR-02 NETA 100 MΩ).
