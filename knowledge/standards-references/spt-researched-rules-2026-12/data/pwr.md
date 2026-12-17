# Power systems: draft rule research (SPT-LV, SPT-MV, SPT-GN, SPT-EV, SPT-CT)

Rules: `pwr.json` (44 draft rules). Everything is a DRAFT for engineer review. "Primary" means the standard's own text, or a regulator/SEC document. Several SEC documents were read from third-party hosts (evreporter.com).

## lv_distribution (SPT-LV, 11 rules)
- **Standards:** IEC 61439-1/-2 (forms, 35 °C temperature-rise basis, RDF Table 101, limits for verification by calculation), IEC 61439-6:2012 (busway; full text read), IEC 60364-4-41 411.3.3 (30 mA RCD), IEC 60947-2 (selectivity).
- **Saudi:** the SEC/Distribution Code voltage table is 400/230 V (380-420 V), with legacy 380/220 V and 220/127 V still listed, at 60 Hz. The power factor floor is 0.85 lagging at the interface, with 0.90 and then 0.95 targets; I saw these only in search excerpts. Saudi ambient temperatures are above the 35 °C IEC 61439 basis, so derating applies.
- **Gaps:** I did not find the SBC 401 clause for 30 mA RCDs. The Distribution Code power-factor text (DPC2.4) and which target is in force today are unverified. No code value exists for spare ways; it is owner practice only, 15-30%. I found no sourced generic selectivity ratio.

## mv_substations (SPT-MV, 8 rules)
- **Standards:** IEC 62271-200 (IAC designation), IEC 60076-2:2011 (60/65/78 K and the high-ambient correction table; sample text read), IEC 60076-7 (ageing; secondary only), IEC/BS EN 61936-1 8.8 (oil containment).
- **Saudi:** SEC SDCS-02 Part 10 gives a minimum metered RMU room of 5000 x 4000 mm and a 2500 x 3498 mm door. SEC 56-SDMS-07 Rev.02 sets unit substations at 500/1000/1500 kVA and 400/231 V, with an internal arc test on the cable box at 16 kA for 0.3 s. SEC mobile substation specs use a 55 °C ambient.
- **Gaps:** SAES-P-121 was found only as unofficial copies and was not used. I found no SBC/Civil Defence rules for transformer room clearance, ventilation or fire separation, and the IEC 61936-1 clause 8.7 separation table is missing. SEC DPS-01 demand factors and growth allowance were not sourced, so the sizing method has no numbers.

## generators (SPT-GN, 7 rules)
- **Standards:** ISO 8528-1 (ESP/PRP/LTP/COP, via Caterpillar), NFPA 110-2016 (Level, Type and Class; reprinted text), NFPA 110-2019 5.5.3 (main tank at 133%), NEC 700/701/702 (10 s / 60 s / no time limit), ISO 8528-5 G3 transient limits, IEC 60947-6-1 / UL 1008 for ATS.
- **Saudi:** the brief says SBC 801 adopts NFPA, but I did not verify that it cites NFPA 110 or NEC 700-702.
- **Gaps:** I could not source SBC 801 / Civil Defence limits on fuel quantity inside buildings or day-tank rules. IEC 60947-6-1 utilization categories (AC-31/33/35) are unverified. I found no authoritative motor-starting kVA multiplier.

## ev_charging (SPT-EV, 8 rules)
- **Standards:** IEC 60364-7-722 (RCD per charging point, at least Type A; Type B, or A/F plus an RDC-DD at 6 mA DC; read via the BS 7671 wording in IET), IEC 61851-1 modes, IEC 62196, OCPP 2.0.1 (not backward compatible with 1.6).
- **Saudi (primary):**
  - SEC guidelines: Mode 1 is prohibited. Mode 2 is allowed only at 1-phase 230 V 16 A. A Mode 3 wall box must include an RCD, a breaker and a dedicated socket.
  - SEC grid interface: EVCS over 11 kW need a communication provision. Voltage deviation must stay within ±5% and rapid voltage change within 3%. RCD sizing follows Id < 50/RE, and the charger must reduce power below 59.8 Hz.
  - MOMAH: 5% of parking spaces are allocated for EV charging, but the wording leaves it unclear whether this is mandatory. Connectors must be SASO-approved.
- **Gaps:** the SASO Technical Regulation for EVs v3 failed to download. I found no Saudi mandate for CCS2 or for a specific OCPP version, and the IEC 60364-7-722 clause text was not opened.

## cabling_containment (SPT-CT, 10 rules)
- **Standards:**
  - Fill: NEC Ch.9 Table 1 (53/31/40%, 60% for nipples); IET OSG/GN1 (35% conduit, 45% trunking).
  - Separation: EN 50174-2:2000 table, BS 6701 (50 mm), and ANSI/NECA/BICSI 568 / TIA-942. All are old editions via Connectix.
  - Tray: IEC 61537 SWL (L/100 deflection, W/20, 1.7x).
  - Fire performance: BS 8519 (30/60/120 min), IEC 60331-21 (750 °C, 90 min recommended; full text read), NFPA 72 survivability levels, NEC 700.10(D), and IBC 714 firestopping (F rating at least the wall rating).
- **Saudi:** SBC 801 adopts NFPA 72 (per brief), and SBC 201 is IBC-based. I verified neither mapping at clause level.
- **Gaps:** I did not obtain the current EN 50174-2 segregation-class table (2009/2018) or current TIA-569 values. There is no IEC limit for power-cable tray fill. The survival time Civil Defence requires for life-safety cables was not sourced.
