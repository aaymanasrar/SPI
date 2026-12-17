# Building Technologies & Automation: draft rules (bt.json)

These are drafts. An engineer reviews every one before use. There are 41 rules: BMS 8, HVAC control 10, energy metering 4, lighting control 9, SCADA/PLC 3, system integration 7.

## Saudi context (applies to several systems)
- **SBC 601-2018** (Saudi Energy Conservation Code, non-residential) uses ASHRAE 90.1 section numbering. The ICC study companion quotes SBC 601-6.4.1.5.1, which refers to ASHRAE 90.1 labelling. SBC 601 chapter 8 is "Indoor Air Quality and Ventilation" and chapter 12 is "Power", so its chapters are not identical to 90.1. I could not get the English SBC 601 text. No 90.1 value in these rules has been confirmed in SBC 601. They are recorded as `jurisdiction_overlay` with an "unverified" note.
- **SBC 801** adopts NFPA 72. I did not verify which edition. The NFPA 72 rules come from the 2010 edition, the only full text available free.
- **NCA OTCC-1:2022** (primary, read) applies to OT/ICS in critical facilities and CNI. Other organizations are encouraged to apply it.

## bms (SPT-BM-01..08)
- **Standards:** ASHRAE 135 Clause 9 (MS/TP) and EIA-485; Modbus over Serial Line V1.02 (primary); BTL listing.
- **Key values:** MS/TP max 1200 m at 9.6 to 76.8 kbps and 1000 m at 115.2 kbps. Max 32 unit loads per segment. Over 32 nodes is allowed only when every transceiver is fractional-load and biasing is network-style. 120 Ω termination at both ends and 510 Ω network bias. Modbus: 32 devices, 247 addresses, 1000 m at ≤9600 baud on AWG26, drops ≤20 m, terminator 150 Ω (or 120 Ω + 1 nF), one 450–650 Ω polarization pair. Spare capacity of 10% with ≥2 per I/O type comes from an owner spec, not a code.
- **Gaps:**
  - I did not open the ASHRAE 135 text, so the MS/TP values are secondary (PolarSoft/SSPC author).
  - Manufacturer limits on practical devices per trunk are not sourced.
  - Guideline 36 points schedules for AHU, FCU and chiller are not sourced (preview not retrievable).
  - ISO 16484 is not covered.

## hvac_control (SPT-HV-01..10)
- **Standards:** ASHRAE 90.1-2019 §6.4.3 (Oregon BCD training slides, secondary) and 90.1-2019 Addendum b for DCV (primary). For smoke control: NFPA 72-2010 §21.7 (primary) and NFPA 92.
- **Gaps:**
  - **Economizer thresholds:** the Table 6.5.1-1 values for climate zones 0 and 1 were not found, so I wrote no rule.
  - **Setback values** vary by edition (10°F/5°F in 2019 against 55°F/90°F in older editions). This rule is marked critical_review.
  - **NFPA 92 weekly self-test:** seen only in a search snippet.
  - **ASHRAE 62.1 CO₂ sensor count and placement:** not sourced.
  - **SBC 601 climate zone for Khobar:** not confirmed.

## energy_metering (SPT-EM-01..04)
- **Standards:**
  - ASHRAE 90.1 §8.4.3 (Leviton summary). The 10% rule is backed by the primary ASHRAE interpretation IC 90.1-2013-23.
  - IEC 62053-21 and -22:2020 (primary scope abstracts only).
  - LEED v4/v4.1 Advanced Energy Metering (search excerpts only).
- **Gaps:**
  - The 90.1 §8.4.3 building-size applicability threshold is unknown. The 25,000 ft² figure seen belongs to IECC C405.12.
  - The edition of the 15-minute and 36-month values is uncertain.
  - CT ratio and CT class selection practice are not sourced.
  - MID (2014/32/EU) MI-003 classes: the EUR-Lex fetch failed.
  - Mostadam metering requirements and SBC 601 metering clause: not found.

## lighting_control (SPT-LC-01..09)
- **Standards:**
  - ASHRAE 90.1-2019 §9.4.1.1 and §8.4.2 (Lutron and Leviton summaries).
  - IEC 62386 DALI, from Wikipedia and Microchip; the DALI Alliance guide fetch failed.
  - NEC 700.26 / UL 924 for the emergency lighting interface (search summary).
- **Key values:**
  - Occupancy sensor off within ≤20 min.
  - Scheduled shutoff zones ≤25,000 ft² and one floor, with a 2 h override.
  - Partial-on ≤50%, partial-off ≥50% (30% in garages), bi-level step at 30–70%.
  - Daylight control exempt below 150 W or 20 ft² of glazing.
  - DALI: 64 gear, 16 groups, 250 mA, 2 V drop, 300 m.
- **Gaps:**
  - 90.1 Table 9.6.1 (space-by-space requirements) was not opened.
  - Occupancy sensor coverage per device is not sourced.
  - The IEC/Saudi equivalent of NEC 700.26 for emergency-luminaire bypass was not researched; SBC 401 is IEC-based.

## scada_plc (SPT-SP-01..03)
- **Standards:** NCA OTCC-1:2022 (primary, Saudi local); Modbus serial spec.
- **Gaps:** No sourced, quantity-driving rules were found for IEC 61131-3, IEC 62443-3-2/3-3 (zones and conduits, security levels), Modbus TCP or OPC UA. SCADA/PLC spare I/O practice is not sourced.

## system_integration (SPT-SI-01..07)
- **Standards:** NFPA 72-2010 §21.2 and §10.18 (primary, Public.Resource.Org copy); NFPA 4-2021 (IAEI summary).
- **Key values:**
  - Listed relay within 3 ft (1 m) of the controlled circuit.
  - FACP-to-relay wiring monitored (Class A/B/D/X).
  - Interconnection only by listed contacts, SLC, or other listed methods.
  - Network interfaces must not affect FA operation, with a heartbeat trouble signal within 200 s.
  - Input/output matrix.
  - Operational test of every emergency control function at acceptance.
  - NFPA 4: retest every 5 years unless the plan says otherwise; after changes, retest 10% of devices up to 50.
- **Gaps:**
  - NFPA 72-2025 reportedly changed the 3 ft rule (3 ft / 0.9 m, or 20 ft / 6 m in conduit), but I saw this only in a search summary.
  - The 2019+ Chapter 7 documentation text was not opened.
  - SBC 801 / Civil Defence adoption of NFPA 4 was not verified.
