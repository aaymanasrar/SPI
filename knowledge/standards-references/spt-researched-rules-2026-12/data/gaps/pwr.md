# Power testing gaps + KNX, aircraft ground power, MCC: draft rule research (SPT-TG, SPT-IR, SPT-LB, SPT-SY, SPT-KX, SPT-GP, SPT-MC)

Rules are in `pwr.json` (38 draft rules) and interfaces in `pwr_interfaces.json` (8). Everything is a draft for engineer review. "Primary" means the authority's own text, a government guide spec, or a manufacturer's own document. No licensed standard was available.

## Thermography (lv_distribution, SPT-TG, 5 rules)
- **Standards:**
  - NFPA 70B-2023 9.2.2 / Table 9.2.2: infrared thermography for all equipment at 12 / 12 / 6 months for Condition 1 / 2 / 3. Read in NFPA's own Second Correlating Revision report, where the table is still numbered 10.1.2.1.
  - NFPA 70B 7.4.1-7.4.6 (method; normal load, with a 40 % fallback): read only as quoted in trade articles (FLIR, irinfo/JM Test Systems).
  - NETA MTS-2007 Table 100.18, read in a Fluke reprint:
    - Similar components: 1-3 / 4-15 / >15 °C.
    - Over ambient: 1-10 / 11-20 / 21-40 / >40 °C.
- **Gaps:**
  - The published 70B-2023 text was not opened, and neither were the equipment-condition definitions.
  - NETA ATS/MTS-2023/2025 was not checked, and NFPA 70B-2026 changes to 7.4.5 were not checked.
  - No Saudi instrument was found.

## Insulation resistance (SPT-IR, 5 rules)
- **Standards:**
  - IEC 60364-6:2006 Table 6A (primary, full clause read):
    - SELV/PELV: 250 V, ≥0.5 MΩ.
    - Up to 500 V: 500 V, ≥1.0 MΩ.
    - Above 500 V: 1000 V, ≥1.0 MΩ.
    - Where an SPD cannot be disconnected, a 250 V test is allowed but the minimum is still 1 MΩ.
  - NETA ATS-2017/MTS-2015 Tables 100.1 and 100.5, from a TestGuy reproduction (secondary).
  - PI/DAR bands from AEMC: PI below 2 is a problem; above 5000 MΩ PI is not used, per IEEE 43-2013.
  - University of Michigan owner spec, as an example: 100 MΩ and a 20 % balance requirement.
- **Conflict recorded:** for the same LV circuit, IEC requires 1 MΩ and NETA recommends 100 MΩ. The ITP must say which one governs.
- **Gaps:**
  - IEC 60364-6:2016 and the ATS-2025 tables were not opened. The 5 kV row reads 1500 MΩ on TestGuy but 1000 MΩ in a search snippet.
  - IEEE 43 class-based minimum PI was not sourced.
  - SBC 401 verification clause was not opened.

## Generator load bank (generators, SPT-LB, 5 rules)
- **Existing rules checked:** SPT-GN-01..07 have no test or maintenance rules, so these rules link to GN-01/02/03.
- **NFPA 110-2019 values (archive.org copy):**
  - 8.4.2 monthly exercise: 30 min at ≥30 % of nameplate kW, or the manufacturer's minimum exhaust temperature.
  - 8.4.2.3 annual test for diesel that does not meet 8.4.2: 50 % for 30 min plus 75 % for 60 min, 1.5 h total. The brief's 25/50/75 % over 2 h is the older wording.
  - 8.4.9 Level 1: at least every 36 months, for the Class duration capped at 4 h, at ≥30 %.
  - 7.13.4.3 acceptance: 2 h full load stepped 30 % → 50 % → 100 %.
- **Doubt:** the archive.org file is a licensed NFPA copy that someone re-posted, not a Public.Resource.Org legal posting. The values should be checked against an official copy.
- **Gaps:** ISO 8528-6 acceptance test values were not sourced, and no Saudi Civil Defence testing regime was found.

## Synchronising (generators, SPT-SY, 5 rules)
- **IEEE 1547 sync table,** read only via arXiv:2511.05779 Table I:
  - Below 500 kVA: 0.3 Hz / 10 % / 20°.
  - 500-1500 kVA: 0.2 Hz / 5 % / 15°.
  - Above 1500 kVA: 0.1 Hz / 3 % / 10°.
  - This table covers utility (DER) interconnection only, not generator-to-generator paralleling.
- **Cummins white paper:** 0.1 Hz, 0.1 Hz/s, <1 % voltage, "<10 %" phase (printed as %, probably meaning degrees), and closing transient ≤50 % of FLC.
- **IEEE SF IAS slides:** typical ANSI 25 settings of 5 % / 10° for generators and 0.1 Hz / 5° / 3 % for utility; ANSI 32 at 5 % with 2 s delay.
- **Gaps:**
  - The IEEE 1547-2018 text and table number were not verified.
  - No IEEE 67 / C50.12 values.
  - No numeric load-sharing tolerance was found.
  - The SEC/SERA DG interconnection rules were not opened.

## knx_eib (SPT-KX, 6 rules)
- **KNX Association (2019 news):** TP1-64 allows 64 devices per segment and TP1-256 allows 256. For mixed lines, use (4M + N) < 257.
- **Gira coupler documentation:**
  - Up to 4 segments, using at most 3 line repeaters.
  - 15 lines × 15 areas.
  - Physical address A.L.D with A, L from 0 to 15 and D from 1 to 255.
  - Telegrams pass at most 6 couplers.
  - Rated bus voltage is DC 21-32 V SELV.
- **Distance limits (MEAN WELL PSU manual and Siemens PXC):**
  - 350 m from PSU to device.
  - 700 m between devices.
  - 1000 m per line.
  - 200 m between two PSUs.
- **Mains separation:** Siemens requires 4 mm between bus and 230 V conductors, and bus and mains terminals must not share a box.
- **Gaps:**
  - The KNX Association installation specification and EN 50090-2-2 SELV clause were not opened.
  - ISO/IEC 14543-3 is cited by name only.
  - KNX guidance on sheathing bus cable in shared DBs was seen only on Scribd.

## aircraft_ground_power (SPT-GP, 6 rules)
- **MIL-STD-704F Table I, 400 Hz (emilspec mirror, layout flattened):**
  - 108-118 V.
  - Unbalance 3 V.
  - Phase 116-124°.
  - DF 0.05.
  - Crest factor 1.31-1.51.
  - Frequency 393-407 Hz.
- **UFGS 26 35 43 (Aug 2021, Chg 1 05/24; primary, read in full):**
  - THD 3 % linear and 5 % non-linear; 4 % at 15 % unbalance.
  - Frequency ±0.5 %.
  - Phase 120 ±2° / ±4°.
  - Line-drop compensation 0-10 %.
  - Banded cables prohibited.
  - Output removed within 100 ms on interlock loss; trip levels for OV/UV/frequency.
  - Remote dry-contact terminal blocks.
- **Dynapower datasheet:** confirms the compliance list (MIL-STD-704F, ARP5015, BS 2G 219).
- **Gaps:**
  - ISO 6858, SAE ARP5015/AS5132 and BS 2G 219 were not opened (paywalled).
  - No numeric maximum cable voltage drop was found, and UFC 3-501-01 was not opened.
  - GACA requirements were not checked.

## mcc_panels (SPT-MC, 6 rules)
- **Existing rules checked:** SPT-LV-01..11 already cover forms, temperature rise, RDF, calculation limits and selectivity, so the MC rules link to them instead of repeating them.
- **ABB MNS Safety Aspects:**
  - Design verification items, clause 10.x.
  - Routine verification on every assembly, clauses 11.2-11.10.
  - The rule on assemblers.
- **ABB TAP 11:**
  - Icw/Icc must be at least Icp, with the compatibility flow.
  - Short-circuit verification is exempt at ≤10 kA or ≤17 kA cut-off.
  - Enclosed assemblies must be at least IPXXB, and IP2X must be kept when withdrawable parts are removed.
- **Siemens UL 60947-4-1 white paper:** gives the Type 1 / Type 2 definitions.
- **Gaps:**
  - IEC 61439-1:2020 and IEC 60947-4-1 text were not opened.
  - The test voltages for 11.9 are missing.
  - No Saudi IP or ambient requirement was found.
  - TAP 11's transformer exemption text reads "≥110 V" twice, which is probably an extraction error.

## Interfaces (pwr_interfaces.json, 8)
- knx_eib → bms, lighting_control, hvac_control.
- mcc_panels → fire_alarm (NFPA 72 21.2.4: relay within 1 m; code, life safety), bms, scada_plc.
- aircraft_ground_power → bms, scada_plc (UFGS 2.3 dry contacts).
- **Doubt:** the "2010" NFPA 72 archive text uses Class D/X wording, so it may be a later edition.
- **Gap:** protocol-level integration (BACnet/Modbus) for MCC and GPU was not sourced.
