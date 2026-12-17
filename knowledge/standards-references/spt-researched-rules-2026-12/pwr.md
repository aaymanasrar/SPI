# Electro-Mechanical & Power: researched draft rules (2026-12-15)

AI-researched from public sources. **Not approved, not verified against licensed standards.** Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.

## Rules

### SPT-LV-01 — Form of internal separation must be declared for every LV assembly

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** warning
- **Standard:** IEC 61439-2 (Table on forms of internal separation, reproduced as ABB Table 6.1) · **Saudi overlay:** SBC 401 adoption of IEC 61439 not verified
- **Applies when:** Every LV switchboard / MDB / SMDB in the BOQ
- **Requirement:** Form shall be one of: Form 1 (no internal segregation); Form 2a/2b (busbars separated from functional units; terminals not separated / separated from busbars); Form 3a/3b (plus functional units separated from each other; terminals not separated / separated from busbars); Form 4a/4b (plus terminals separated from each other; terminals in same compartment as associated functional unit / not in same compartment). Barriers/partitions give at least IP2X between parts.
- **Exceptions:** Selection of the form is by agreement between user and assembly manufacturer; the standard defines the forms but does not mandate one
- **Source read (secondary):** [ABB Technical Application Papers No.11 - Guidelines to the construction of a low-voltage assembly complying with IEC 61439 Part 1 and Part 2](https://library.e.abb.com/public/851c5f31e1c142e89adc271788b45bbb/1SDC007110G0203.pdf)
- **Not verified:** Form definitions read from ABB's reproduction of the IEC 61439-2 table; IEC 61439-2 text not opened. No Saudi rule found that mandates a minimum form.

### SPT-LV-02 — Assembly temperature-rise limits and 35 °C ambient basis

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-1 clause 9.2, Table 6 (temperature-rise limits), as reproduced by ABB Table 7.1 · **Saudi overlay:** Saudi site ambient normally exceeds 35 °C: limits must be adapted (see value_limit). SBC 401 adoption not verified
- **Applies when:** Rating / design verification of any LV assembly
- **Requirement:** Terminals for external insulated conductors: 70 K. Manual operating means: metal 15 K, insulating 25 K. Accessible external enclosures/covers: metal 30 K, insulating 40 K (+10 K if not touched in normal operation). Bare copper busbars/conductors: max 105 K. Limits apply for mean ambient air temperature up to 35 °C; if mean ambient is higher, limits are reduced so that ambient + temperature rise stays the same.
- **Calculation:** Allowed rise at site = table limit - (site mean ambient - 35 °C). Example: terminals at 45 °C mean ambient -> 70 - 10 = 60 K.
- **Exceptions:** Built-in components: per their product standard / manufacturer instructions
- **Source read (secondary):** [ABB Technical Application Papers No.11 - Guidelines to the construction of a low-voltage assembly complying with IEC 61439 Part 1 and Part 2](https://library.e.abb.com/public/851c5f31e1c142e89adc271788b45bbb/1SDC007110G0203.pdf)
- **Not verified:** Values read from ABB's reproduction of IEC 61439-1 Table 6 (ed.2 era); current IEC 61439-1:2020 table not opened. Derating example is arithmetic on the stated principle.

### SPT-LV-03 — Default rated diversity factor (RDF) for outgoing circuits

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-2 Table 101 (RDF by number of main circuits); identical values in IEC 61439-6:2012 Table 101 for tap-off units
- **Applies when:** Sizing an assembly's incomer/busbar when no agreed actual load currents exist
- **Requirement:** Distribution, 2-3 circuits: 0.9; 4-5 circuits: 0.8; 6-9 circuits: 0.7; 10 or more circuits: 0.6. (ABB also lists assumed loading: electric actuator 0.2; motors <=100 kW 0.8; motors >100 kW 1.0.)
- **Calculation:** RDF x In(circuit) >= assumed loading Ib of each outgoing circuit; RDF = sum(Ib)/sum(In).
- **Exceptions:** Where user and manufacturer agree actual load currents, those are used instead
- **Source read (primary):** [IEC 61439-6:2012 Low-voltage switchgear and controlgear assemblies - Part 6: Busbar trunking systems (busways), full text (public.resource.org)](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.61439-6.2012.pdf)
- **Not verified:** Values read in IEC 61439-6:2012 full text (Table 101) and in ABB's reproduction of IEC 61439-2 Table 101. IEC 61439-2:2020 edition not opened; confirm table unchanged.

### SPT-LV-04 — Limits on temperature-rise verification by calculation

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-1 clause 10.10 (verification methods), as summarised by ABB
- **Applies when:** Panel builder proposes to verify temperature rise by calculation instead of test
- **Requirement:** Calculation method permitted only for single-compartment assemblies with rated current not higher than 630 A, or for assemblies with rated current not exceeding 1600 A; above these, verification by test or derivation from a tested design.
- **Source read (secondary):** [ABB Technical Application Papers No.11 - Guidelines to the construction of a low-voltage assembly complying with IEC 61439 Part 1 and Part 2](https://library.e.abb.com/public/851c5f31e1c142e89adc271788b45bbb/1SDC007110G0203.pdf)
- **Not verified:** Thresholds read in ABB guide; IEC 61439-1 clause 10.10 text not opened.

### SPT-LV-05 — 30 mA RCD additional protection for socket-outlet circuits

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60364-4-41:2005+AMD1:2017 clause 411.3.3 · **Saudi overlay:** SBC 401 (Saudi Electrical Code) is IEC 60364-based; the specific SBC 401 clause was NOT found or verified
- **Applies when:** Final circuits feeding socket-outlets rated <=32 A, and circuits supplying mobile equipment for outdoor use rated <=32 A
- **Requirement:** Additional protection by RCD with rated residual operating current IΔn not exceeding 30 mA.
- **Exceptions:** Risk-assessed exceptions exist in national versions (e.g. BS 7671) for specific labelled sockets; nuisance tripping for high-leakage loads (e.g. server racks) must be considered
- **Source read (secondary):** [Search-result summaries of IEC 60364-4-41 411.3.3 (Bender, ETC, IET Wiring Matters 'Mythbusters 8')](https://electrical.theiet.org/wiring-matters/years/2022/91-july-2022/mythbusters-8-socket-outlets-must-be-protected-by-a-30-ma-rcd/)
- **Not verified:** IEC text not opened; requirement taken from secondary summaries seen in search results (pages not fully read). SBC 401 equivalent clause and any Saudi deviations unverified.

### SPT-LV-06 — SEC nominal LV/MV voltages and normal operating range

- **System:** `lv_distribution` · **Confidence:** local · **Severity:** error
- **Standard:** Saudi Arabian Distribution Code (voltage table) as reproduced in SEC Technical Standards for Unidirectional EVCS, 5.8.5.1 Table 4 · **Saudi overlay:** Saudi Electricity Company / Saudi Arabian Distribution Code
- **Applies when:** Design voltage, equipment rating and voltage-drop basis for any SEC-supplied installation
- **Requirement:** Nominal 400/230 V: range 380/218.5 V to 420/241.5 V; legacy 380/220 V: 360/209 to 400/231 V; legacy 220/127 V: 209/120 to 231/134 V; 13.8 kV: 13.1-14.5 kV; 33 kV: 31.4-34.7 kV (i.e. +/-5%). Connected equipment shall not cause voltage at the connection point to deviate more than +/-5% from rated. System frequency 60 Hz.
- **Exceptions:** Existing networks may still be 380/220 V or 220/127 V - confirm with SEC for each site
- **Source read (primary):** [SEC - Technical Standards for Unidirectional EVCS (connection of EV charging systems to SEC LV/MV distribution networks)](https://evreporter.com/wp-content/uploads/2023/04/EV_Charging_Systems_EVCS_Technical_Standard_Unidirectional.pdf)
- **Not verified:** SEC's own document read, but hosted on a third-party site (evreporter.com); Distribution Code itself not opened. 60 Hz from SEC planning standard snippet and SEC EVCS document (PMS acts below 59.8 Hz).

### SPT-LV-07 — Minimum power factor at the SEC interface

- **System:** `lv_distribution` · **Confidence:** local · **Severity:** critical_review
- **Standard:** Saudi Arabian Distribution Code DPC2.4 'Power Factor' / Saudi Arabian Grid Code connection conditions · **Saudi overlay:** Saudi Electricity Company / Water & Electricity Regulatory Authority
- **Applies when:** Sizing power-factor-correction capacitor banks for a consumer connection
- **Requirement:** Each User with Demand shall maintain a power factor of not less than 0.85 lagging at the interface with the DSP; later targets of 0.90 then 0.95 lagging were set (0.90 by 1438 H, 0.95 by 1443 H per secondary summary). Leading PF generally not permitted.
- **Calculation:** Qc (kvar) = P (kW) x [tan(acos PF1) - tan(acos PF_target)]
- **Source read (secondary):** [Search-result excerpts of Saudi Grid Code / Distribution Code copies (Scribd 'SAGC-4', SEC distribution code copies)](https://www.scribd.com/document/664154545/SAGC-4)
- **Not verified:** Only search-result excerpts seen; the official code text could not be opened (403/truncated). Whether 0.90 or 0.95 is the target in force today is NOT verified. Capacitor formula is the standard trigonometric relation, not from the code.

### SPT-LV-08 — Busway (BTS) rating basis and diversity

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-6:2012 clauses 5.3.1, 5.3.2, 5.4, Table 101
- **Applies when:** Selecting busbar trunking rating and tap-off units
- **Requirement:** Rated currents refer to 35 °C ambient (k1 = 1 at 35 °C) and reference mounting (horizontal, unless stated); manufacturer may state I'nc = k1c x k2c x Inc for other ambient/mounting. RDF of the whole BTS = 1 (all tap-offs loadable simultaneously within the run rating). Multi-circuit tap-off units use Table 101 (2-3: 0.9; 4-5: 0.8; 6-9: 0.7; >=10: 0.6). Significant harmonics require special agreement on reduction factor.
- **Calculation:** Required catalogue rating >= design current / (k1c x k2c) using manufacturer's factors for site ambient and orientation
- **Source read (primary):** [IEC 61439-6:2012 Low-voltage switchgear and controlgear assemblies - Part 6: Busbar trunking systems (busways), full text (public.resource.org)](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.61439-6.2012.pdf)
- **Not verified:** Read in IEC 61439-6:2012 full text. A 2nd edition (prEN IEC 61439-6:2025) is in draft; check for changes. k-factor values themselves are manufacturer data, not in the standard.

### SPT-LV-09 — Busway fire barrier units at wall/floor penetrations

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-6:2012 clause 9.102 (fire resistance in building penetration) and 10.102 · **Saudi overlay:** Required fire-resistance period follows the penetrated element's rating under SBC 201/801 (not verified)
- **Applies when:** Busway passes through a fire-rated wall or floor
- **Requirement:** A fire barrier BTU shall prevent fire propagation for a specified time; preferred times: 60, 90, 120, 180 or 240 min. Compliance by fire-resistance test per 10.102.
- **Source read (primary):** [IEC 61439-6:2012 Low-voltage switchgear and controlgear assemblies - Part 6: Busbar trunking systems (busways), full text (public.resource.org)](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.61439-6.2012.pdf)
- **Not verified:** Read in IEC 61439-6:2012. Matching of the barrier time to the wall rating is building-code practice, not stated in 61439-6.

### SPT-LV-10 — Spare ways / spare capacity in distribution boards

- **System:** `lv_distribution` · **Confidence:** spec · **Severity:** warning
- **Standard:** No IEC/SBC requirement found; owner design standards (e.g. Yale 26 24 04: >=25% spare space; Duke: 25% switchboard spare; UBC: 30%)
- **Applies when:** Sizing DB enclosures and incomers in the BOQ
- **Requirement:** Practice ranges 15-30% spare (50% in some research facilities); commonly 20-25%. Value must come from the project specification/client.
- **Exceptions:** Client/consultant specification overrides
- **Source read (secondary):** [Search-result excerpts of university design standards (Yale, Duke, UMsystem, UBC, Texas State)](https://facilities.yale.edu/sites/default/files/files/Design%20Standards/26%2024%2004%20Panelboards_20240901_FINAL.pdf)
- **Not verified:** Not a code requirement. Only search excerpts read; documents not opened. Do not quote as a standard.

### SPT-LV-11 — Selectivity between series protective devices must be proven from manufacturer tables

- **System:** `lv_distribution` · **Confidence:** spec · **Severity:** warning
- **Standard:** IEC 60947-2 Annex A (co-ordination between circuit-breakers / with fuses); IEC/TR 61912-2
- **Applies when:** Any upstream/downstream breaker or fuse pair where selectivity is specified
- **Requirement:** No generic rating-ratio rule (e.g. 1.6:1 or 2:1) could be sourced; selectivity limit current must be taken from the manufacturer's tested selectivity tables for the exact device pair.
- **Source read (secondary):** [Siemens selectivity tables per IEC 60947-2 (search-result listing); IEC 60947-2 ed.4.2 preview TOC](https://cache.industry.siemens.com/dl/files/621/109748621/att_993843/v1/Selektivitaetstabellen_09_2019_en_201908060659060402.pdf)
- **Not verified:** Ratio rules of thumb were NOT verified and are deliberately omitted. Tables not opened.

### SPT-MV-01 — Internal arc classification (IAC) must be specified for MV switchgear

- **System:** `mv_substations` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 62271-200:2021 (Ed.3.0, +AMD1:2024) clause 5.103 (IAC ratings), 7.105 (internal arc test) · **Saudi overlay:** SEC 56-SDMS-07 Rev.02 requires internal arc type test of transformer cable box 16 kA, 0.3 s for unit substations
- **Applies when:** Every metal-enclosed MV switchgear / RMU line in the BOQ
- **Requirement:** Designation format: IAC + accessibility type (A = authorized personnel only; B = unrestricted incl. general public; C = out of reach above public area) + classified sides (F front, L lateral, R rear; not for type C) + arc fault current (kA) + duration (s), e.g. 'IAC AFL 20 kA, 0.5 s'.
- **Calculation:** Check: IAC test current >= prospective MV fault current at the board, and IAC duration >= protection clearing time (engineering practice).
- **Source read (secondary):** [Schneider Electric FAQ FA239950: IEC 62271-200 internal arc accessibility types](https://www.se.com/sa/en/faqs/FA239950/)
- **Not verified:** Designation read in Schneider FAQ; IEC text not opened. The fault-current/clearing-time check comes from an IET forum discussion, not the standard.

### SPT-MV-02 — Liquid-immersed transformer temperature-rise limits

- **System:** `mv_substations` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 60076-2:2011 clause 6.2, Table 1
- **Applies when:** Specifying/accepting oil-immersed distribution transformers (mineral oil, class 105 °C insulation)
- **Requirement:** At continuous rated power and normal cooling conditions: top insulating liquid 60 K; average winding 65 K (ON../OF.. cooling, incl. ONAN) or 70 K (OD..); hot-spot winding 78 K. No plus tolerance on temperature-rise limits.
- **Exceptions:** Less-flammable liquids (code K/L) with high-temperature insulation: by agreement
- **Source read (primary):** [IEC 60076-2:2011 Power transformers - Part 2: Temperature rise for liquid-immersed transformers (iTeh sample pages incl. clauses 5, 6, Tables 1 and 2)](https://cdn.standards.iteh.ai/samples/15221/c6a77584aa9145539aadd9eb505ea4c1/IEC-60076-2-2011.pdf)
- **Not verified:** Read in iTeh sample pages of IEC 60076-2:2011.

### SPT-MV-03 — Transformer temperature-rise reduction for high ambient (Saudi sites)

- **System:** `mv_substations` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 60076-2:2011 clause 5.1 (normal ambient) and 6.3.2, Table 2 · **Saudi overlay:** SEC 56-SDMS-06 (mobile substations) specifies 55 °C ambient design; SEC general requirements 01-SDMS-01 not opened
- **Applies when:** Site ambient exceeds 40 °C max, 30 °C hottest-month average or 20 °C yearly average
- **Requirement:** Normal: <=40 °C any time, <=30 °C hottest-month average, <=20 °C yearly average. If exceeded, all Table 1 rises are reduced by the excess: (yearly/monthly/max) 25/35/45 °C -> -5 K; 30/40/50 °C -> -10 K; 35/45/55 °C -> -15 K (interpolation allowed). Reduced limits must be on the rating plate. Altitude >1000 m: -1 K per 400 m (ONAN).
- **Calculation:** Example: site 35/45/55 °C -> top oil 60-15 = 45 K, avg winding 65-15 = 50 K, hot-spot 78-15 = 63 K
- **Source read (primary):** [IEC 60076-2:2011 Power transformers - Part 2: Temperature rise for liquid-immersed transformers (iTeh sample pages incl. clauses 5, 6, Tables 1 and 2)](https://cdn.standards.iteh.ai/samples/15221/c6a77584aa9145539aadd9eb505ea4c1/IEC-60076-2-2011.pdf)
- **Not verified:** Read in IEC 60076-2:2011 sample. SEC mobile substation spec (56-SDMS-06) gives 55 °C ambient with oil rise 45 °C / winding 50 °C, consistent with the -15 K row. Actual site climate data for each Saudi city not sourced.

### SPT-MV-04 — Transformer insulation ageing rate vs hot-spot temperature

- **System:** `mv_substations` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60076-7:2018 (loading guide), relative ageing rate for non-thermally-upgraded paper
- **Applies when:** Checking overload / cyclic loading of ONAN distribution transformers
- **Requirement:** Unity ageing at continuous hot-spot 98 °C (non-upgraded paper); relative ageing rate V = 2^((θh - 98)/6).
- **Calculation:** Loss of life over period = sum(V x Δt)
- **Exceptions:** Thermally upgraded paper uses a different reference (110 °C per secondary source)
- **Source read (secondary):** [Electrical Engineering Portal articles on IEC 60076-7 loading guide (search excerpts); alliander transformer-thermal-model docs](https://electrical-engineering-portal.com/loading-issue-that-seriously-affects-transformer-operation)
- **Not verified:** Formula from secondary sources only; superscript formatting lost in snippet - verify exponent against IEC 60076-7. Normal life hours not verified.

### SPT-MV-05 — Insulating-oil containment for transformers

- **System:** `mv_substations` · **Confidence:** code · **Severity:** error
- **Standard:** IEC/BS EN 61936-1:2010 clause 8.8.1 · **Saudi overlay:** No SBC/Civil Defence containment threshold found
- **Applies when:** Liquid-immersed transformer installed indoors or outdoors
- **Requirement:** Guideline threshold (absent national rules): containment for equipment containing more than 1000 L (IEEE 980: 2500 L). Indoor: impermeable floor with thresholds or holding area sized for the equipment's liquid volume plus water discharged by any fire protection system. Sump with separate catchment tank: sump >=20% of transformer fluid. Common catchment tank: fluid of the largest transformer (+ rain water outdoors). Outdoor sump (CIGRE 23-07): transformer L and W + 20% of height each side; IEEE 980: >=1500 mm beyond liquid-filled parts.
- **Calculation:** Indoor holding volume >= V_oil(largest) + V_fire-water
- **Exceptions:** Smaller units below the threshold where no national rule applies
- **Source read (secondary):** [Power and Cables: Transformer Bunds & Oil Filled Substation Transformers - BS EN 61936-1:2010 (extract of clause 8.8)](https://www.powerandcables.com/wp-content/uploads/2019/03/Transformer-Bunds-Oil-Filled-Substation-Transformers-BS-EN-61936-1-2010.pdf)
- **Not verified:** Extract appears to reproduce clause text verbatim but is a third-party copy; IEC 61936-1 (2021 edition exists) not opened. Fire separation distances (clause 8.7) NOT found.

### SPT-MV-06 — SEC metered RMU (SF6) room minimum dimensions

- **System:** `mv_substations` · **Confidence:** local · **Severity:** error
- **Standard:** SEC Distribution Construction Standard SDCS-02 Part 10 (Nov 2016), clauses 4.1.1, 4.2 · **Saudi overlay:** Saudi Electricity Company
- **Applies when:** Customer-provided room for 13.8 kV / 33 kV metered ring main unit
- **Requirement:** Minimum inner room dimensions 5000 mm x 4000 mm; steel door 2500 mm wide x 3498 mm high (excl. frame), opening outward, with stoppers and heavy-duty lock; ventilation louvers per Fig. 5; 2400 x 1000 mm window with ventilation shown on Fig.
- **Exceptions:** Other substation types (unit, package, transformer rooms) have separate SDCS/SDMS parts not reviewed
- **Source read (primary):** [SEC SDCS-02 Construction Standard for Underground Distribution Network, Part 10: Installation of 13.8 & 33 kV Metered RMU SF6 Room Substations](https://www.se.com.sa/-/media/EC47B8C97D5B434BAF9155EA135EA2F8.ashx)
- **Not verified:** Read on se.com.sa. Check for a later revision; SDCS-02 parts are reissued (e.g. Part 1 Rev.01 2019).

### SPT-MV-07 — SEC standard unit-substation ratings

- **System:** `mv_substations` · **Confidence:** local · **Severity:** error
- **Standard:** SEC 56-SDMS-07 Rev.02 (03/2023) Unit Substations up to 36 kV, data schedule clause 4 · **Saudi overlay:** Saudi Electricity Company
- **Applies when:** Selecting MV/LV unit substation size for SEC-connected projects
- **Requirement:** Nominal ratings 500, 1000, 1500 kVA; MV 13.8 kV or 36 kV class; LV 400/231 V; main circuit breaker 800 A / 1600 A / 2500 A; 6, 12 or 14 distribution units; transformer cable box internal arc type test 16 kA for 0.3 s. (Older 56-SDMS-01 Rev.01, 2004, also listed 300 kVA.)
- **Calculation:** Pairing assumed by order: 500 kVA-800 A, 1000 kVA-1600 A, 1500 kVA-2500 A (full-load at 400 V: 722 A, 1443 A, 2165 A)
- **Source read (primary):** [SEC 56-SDMS-07 Rev.02 Unit Substations up to 36 kV, aluminium transformer, aluminium busbars, LVDP with main CB and outgoing MCCBs](https://www.se.com.sa/-/media/C85B0F49619A407C8CEFCFDDDAB32B0D.ashx)
- **Not verified:** Read on se.com.sa. Rating-to-breaker pairing is inferred from list order and full-load arithmetic; the data schedule does not tabulate pairs explicitly.

### SPT-MV-08 — Transformer kVA sizing method

- **System:** `mv_substations` · **Confidence:** spec · **Severity:** warning
- **Standard:** Practice; SEC DPS-01 'Estimation of Customer Load Guideline' (Rev.02, Sep 2015) holds SEC demand factors · **Saudi overlay:** SEC DPS-01 (not opened)
- **Applies when:** Sizing a customer transformer/unit substation
- **Requirement:** kVA_required = sum(connected load x demand/diversity factor) x (1 + growth allowance); choose next SEC standard rating (SPT-MV-07) and confirm against high-ambient derating (SPT-MV-03). Demand factors and growth allowance values are UNKNOWN (not sourced).
- **Calculation:** kVA_sel = next standard rating >= (sum(P_conn_i x DF_i) / PF) x (1+g)
- **Source read (secondary):** [Search-result listing of SEC DPS-01 Rev.02 (Scribd copy)](https://www.scribd.com/document/589735876/DPS-01-Rev02)
- **Not verified:** Method only. No demand factor or growth % has been verified; do not populate with assumed numbers.

### SPT-GN-01 — ISO 8528-1 generator rating must match the application

- **System:** `generators` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ISO 8528-1:2018 rating definitions (ESP, PRP, LTP, COP)
- **Applies when:** Selecting the rating basis of a generator set in the BOQ
- **Requirement:** ESP: max 200 h/year running; 24-h average output <=70% of ESP. PRP: unlimited hours, variable load, average <=70% of PRP; 10% overload for emergencies max 1 h in 12 h and <=25 h/year. LTP: max 500 h/year, up to 100% load, no 10% overload. COP: constant load, unlimited hours, 100% of rating.
- **Calculation:** Required rating >= peak demand; for ESP also check 24-h average load <= 0.7 x ESP
- **Exceptions:** 'Standby' (non-ISO manufacturer rating) may allow 500 h/yr
- **Source read (secondary):** [Caterpillar white paper: Demystifying Generator Set Ratings](https://www.cat.com/en_US/by-industry/electric-power/Articles/White-papers/demystifying-generator-set-ratings.html)
- **Not verified:** ISO text not opened. Some vendor pages state ESP 500 h/yr; ISO 8528-1 reportedly sets no run-time limit during an actual utility outage.

### SPT-GN-02 — NFPA 110 Level classification

- **System:** `generators` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 110-2016 clause 4.4, 4.4.1, 4.4.2 · **Saudi overlay:** SBC 801 adopts NFPA standards by reference (per brief); specific SBC 801 citation of NFPA 110 not verified
- **Applies when:** Any emergency/standby power supply system (EPSS)
- **Requirement:** Level 1: where failure of the equipment to perform could result in loss of human life or serious injuries. Level 2: where failure of the EPSS to perform is less critical to human life and safety.
- **Source read (primary):** [Cummins PowerHour webinar 'NFPA 110 Type 10 Requirements for Emergency Power Systems' (Feb 2019), with NFPA 110-2016 text reprinted with permission](https://www.cummins.com/sites/default/files/2019-03/PowerHour_NFPA110.pdf)
- **Not verified:** NFPA 110-2016 text reprinted with permission in Cummins material (published excerpt). Newer editions (2019/2022/2025) not opened.

### SPT-GN-03 — NFPA 110 Type (transfer time) and Class (run time)

- **System:** `generators` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 110-2016 clauses 4.2, 4.3, Tables 4.1(a)/(b); 6.2.5 and A.6.2.5
- **Applies when:** Specifying generator start/transfer performance and minimum run time
- **Requirement:** Type = maximum time in seconds the load terminals of the transfer switch may be without acceptable power: Type 10 = 10 s (also Type 60, Type 120, Type M). Class = minimum hours at rated load without refuelling (Class 0.083, 0.25, 2, 6, 48, X). A time-delay on start is required (6.2.5); A.6.2.5: nominal 1 s is adequate, which effectively leaves ~9 s for start and transfer under Type 10.
- **Source read (primary):** [Cummins PowerHour webinar 'NFPA 110 Type 10 Requirements for Emergency Power Systems' (Feb 2019), with NFPA 110-2016 text reprinted with permission](https://www.cummins.com/sites/default/files/2019-03/PowerHour_NFPA110.pdf)
- **Not verified:** Definitions read in NFPA 110-2016 reprint. Class list values come from search-result summaries (Table 4.1(a) not seen directly). The 9 s remark is from Consulting-Specifying Engineer.

### SPT-GN-04 — Emergency vs legally required vs optional standby transfer times

- **System:** `generators` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 70 (NEC) 700.12 (emergency, <=10 s), 701.12 (legally required standby, <=60 s), Article 702 (optional standby, no time defined) · **Saudi overlay:** SBC 401 adoption of NEC Articles 700-702 NOT verified
- **Applies when:** Classifying generator-backed loads (life safety vs standby)
- **Requirement:** Emergency systems: power available within the time required for the application but not more than 10 s. Legally required standby: within 60 s. Optional standby: no defined start-up time. Level 1 maps to Art. 700, Level 2 to Art. 701; Art. 702 systems are outside NFPA 110.
- **Source read (secondary):** [EC&M 'NEC Requirements for Emergency and Standby Systems'; IEEE Atlanta IAS presentation; CSE 'Role of NFPA 110'](https://www.csemag.com/role-of-nfpa-110-and-interaction-with-other-codes/)
- **Not verified:** NEC text not opened; values consistent across secondary sources. Saudi applicability depends on SBC 401/801 adoption, not confirmed.

### SPT-GN-05 — Main fuel tank sizing for EPSS

- **System:** `generators` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 110-2019 clause 5.5.3 · **Saudi overlay:** Required run hours (Class) come from other codes/AHJ; SBC 801 / Civil Defence fuel storage limits NOT sourced
- **Applies when:** Diesel generator main fuel tank in the BOQ
- **Requirement:** Main tank minimum capacity = 133% of the fuel needed for full rated load for the Class duration. Based on rated (not calculated) load; applies to the main tank only (day tank and piping not counted). NFPA 110 itself sets no minimum hours; e.g. healthcare uses Class X (typically 48-96 h per NFPA 99 practice).
- **Calculation:** V_main (L) >= 1.33 x fuel consumption at 100% rated load (L/h, from generator datasheet) x Class hours
- **Source read (secondary):** [Consulting-Specifying Engineer: The role of NFPA 110 and its interaction with other codes](https://www.csemag.com/role-of-nfpa-110-and-interaction-with-other-codes/)
- **Not verified:** Clause and 133% read in CSE article (NFPA 110-2019); also stated by Portland Fire and Bell Performance search excerpts. Standard not opened. Saudi Civil Defence/SBC 801 fuel quantity limits inside buildings remain a gap.

### SPT-GN-06 — Generator transient performance class for step loads / motor starting

- **System:** `generators` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ISO 8528-5:2018 performance classes G1-G4
- **Applies when:** Generators feeding motor starting, UPS, VFD or large step loads
- **Requirement:** G3 (most stringent of G1-G3): transient voltage -15% / +20%, voltage recovery <=4 s; frequency -7% / +10% (diesel), frequency recovery <=3 s. Load acceptance in BMEP-based steps; rejection 100% in one step. If the specification defines load steps other than ISO 8528-5 BMEP steps, G1-G3 do not apply (G4 by agreement).
- **Calculation:** Motor-start voltage dip must be checked with manufacturer sizing software against the selected class limit
- **Source read (secondary):** [Kohler (Rehlko) white paper: ISO 8528-5 and Generator Transient Performance](https://techcomm.kohler.com/techcomm/pdf/ISO%208528-5%20and%20Generator%20Transient%20Performance_WP.pdf)
- **Not verified:** G3 values read in Kohler paper; G1/G2 columns garbled in extraction. ISO text not opened. No authoritative generic motor-start kVA multiplier was found.

### SPT-GN-07 — ATS ratings and standards

- **System:** `generators` · **Confidence:** code · **Severity:** warning
- **Standard:** IEC 60947-6-1 (Ed.3.0 2021; Ed.4.0 2026) transfer switching equipment; UL 1008
- **Applies when:** Automatic transfer switch selection
- **Requirement:** ATS shall be rated to IEC 60947-6-1 (or UL 1008). UL 1008 withstand and closing ratings are established by mandatory tests and must be marked; they must be coordinated with the specific upstream protective device. IEC 60947-6-1 Annex F (normative) covers TSE used with electric fire-pump controllers. Utilization category values not verified.
- **Source read (secondary):** [ASCO technical brief: The Transfer Switch Ratings; IEC 60947-6-1:2026 sample TOC (iTeh)](https://www.ascopower.com/us/en/resources/technical-briefs/the-transfer-switch-ratings.jsp)
- **Not verified:** ASCO page seen only via search excerpt; IEC sample TOC read. AC-31/AC-33/AC-35 category definitions NOT verified.

### SPT-EV-01 — Individual RCD per charging point

- **System:** `ev_charging` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 60364-7-722 (RCD requirement for each connecting point); BS 7671 Reg 722.531.3.101 · **Saudi overlay:** Saudi adoption via SBC 401 not verified; SEC requires Mode 3 wall box to include an RCD (see SPT-EV-03)
- **Applies when:** Each charging point with a socket-outlet or vehicle connector to IEC 62196
- **Requirement:** Individually protected by an RCD of Type A, Type F or Type B, IΔn not exceeding 30 mA, disconnecting all live conductors. RCD may be in the DB or inside the EVSE.
- **Exceptions:** Circuits protected by electrical separation
- **Source read (secondary):** [IET Wiring Matters Issue 100 (May 2024): RCDs for electric vehicle supply equipment (EVSE)](https://electrical.theiet.org/wiring-matters/years/2024/100-may-2024/rcds-for-electric-vehicle-supply-equipment-evse/)
- **Not verified:** Read in IET article (BS 7671 wording). IEC 60364-7-722 clause text not opened; secondary sources (Bender) say IEC 60364-7-722:2015 requires an RCD per charging point, at least Type A.

### SPT-EV-02 — DC fault-current protection (6 mA smooth DC)

- **System:** `ev_charging` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 60364-7-722; IEC 62955 (RDC-DD); BS 7671 722.531.3.101
- **Applies when:** AC charging points (Mode 3)
- **Requirement:** Where the EVSE does not provide DC residual current protection: Type B RCD. Where it does: Type A or F RCD with RDC-DD to IEC 62955 (or RDC-PD) that disconnects at smooth DC residual current >= 6 mA.
- **Exceptions:** Mode 4 DC chargers: DC side outside this rule
- **Source read (secondary):** [IET Wiring Matters Issue 100 (May 2024): RCDs for electric vehicle supply equipment (EVSE)](https://electrical.theiet.org/wiring-matters/years/2024/100-may-2024/rcds-for-electric-vehicle-supply-equipment-evse/)
- **Not verified:** Read in IET article and search summaries; IEC texts not opened. Verify charger datasheet/certificate for integral 6 mA DC detection.

### SPT-EV-03 — Dedicated circuit and components for Mode 3 charging

- **System:** `ev_charging` · **Confidence:** local · **Severity:** error
- **Standard:** SEC EVCS Guidelines (charging modes per SASO IEC 61851-1); IET Wiring Matters · **Saudi overlay:** Saudi Electricity Company
- **Applies when:** Each Mode 3 AC charger
- **Requirement:** Mode 3 is supplied from a dedicated circuit; the wall box shall consist of a communication module, an RCD, a circuit breaker and a dedicated charging socket. SEC allows a separate main switch/circuit dedicated to the EVCS if agreed; each EV unit shall have an EV Unit Switch as close as possible to its terminals.
- **Calculation:** BOQ per charging point: 1 dedicated final circuit + 1 MCB/MCCB + 1 RCD (+RDC-DD if needed) + 1 isolator/EV unit switch
- **Source read (primary):** [SEC - Integration of EVCS to SEC LV and MV Distribution Network: Guidelines for Consumers to Connect EV Charging System to SEC Distribution Networks](https://evreporter.com/wp-content/uploads/2023/04/EV_Charging_Systems_EVCS_Guidelines.pdf)
- **Not verified:** SEC documents read via third-party host (evreporter.com). BOQ line is a derivation from the stated components.

### SPT-EV-04 — Permitted charging modes in KSA

- **System:** `ev_charging` · **Confidence:** local · **Severity:** error
- **Standard:** SEC EVCS Guidelines Table 1, citing SASO IEC 61851-1 · **Saudi overlay:** SASO / Saudi Electricity Company
- **Applies when:** Any EV charging provision
- **Requirement:** Mode 1 prohibited. Mode 2 restricted to single-phase 230 V 16 A (3.7 kVA); three-phase Mode 2 prohibited. Mode 3: up to 63 A 3-phase 400 V AC (44 kVA). Mode 4: DC, up to ~350 A, 300-1000 V DC.
- **Source read (primary):** [SEC - Integration of EVCS to SEC LV and MV Distribution Network: Guidelines for Consumers to Connect EV Charging System to SEC Distribution Networks](https://evreporter.com/wp-content/uploads/2023/04/EV_Charging_Systems_EVCS_Guidelines.pdf)
- **Not verified:** Read in SEC guideline (third-party host). SASO IEC 61851-1 text itself not opened.

### SPT-EV-05 — EV parking allocation (MOMAH)

- **System:** `ev_charging` · **Confidence:** local · **Severity:** critical_review
- **Standard:** MOMAH 'Technical Requirements for Electric Vehicles Charging' (1442 H / 2020 G), clause 3 item 9 and Table 2-3 · **Saudi overlay:** Ministry of Municipal, Rural Affairs and Housing
- **Applies when:** Parking at residential buildings, offices, airports, stations (Level 1); malls, theatres, hotels (Level 2); street parking and class A/B fuel stations (Level 3)
- **Requirement:** Allocate 5% of the total available parking spaces, according to municipal regulations, for EV charging. Charging bays floor-marked green with sign; shading umbrellas in open areas; parking areas with EV charging need fire protection per SBC 801.
- **Calculation:** Charging bays >= ceil(0.05 x total parking spaces)
- **Exceptions:** Wording is 'for those who wish to add electric charging' - mandatory status for every project is unclear
- **Source read (primary):** [MOMAH Technical Requirements for Electric Vehicles Charging](https://momah.gov.sa/sites/default/files/2023-06/technical-requirements-for-electric-vehicles-charging.pdf)
- **Not verified:** Primary Saudi document read. The 5% clause wording leaves applicability ambiguous; confirm with municipality. Rounding up is an assumption.

### SPT-EV-06 — SEC grid-interface requirements for EVCS

- **System:** `ev_charging` · **Confidence:** local · **Severity:** error
- **Standard:** SEC Technical Standards for Unidirectional EVCS, 5.8.5 and Table 3 · **Saudi overlay:** Saudi Electricity Company / Saudi Arabian Distribution Code
- **Applies when:** EV charging installation connected to SEC LV/MV network
- **Requirement:** EVCS >11 kW: provision for bidirectional communication with SEC. Power factor per Distribution Code at the connection point. Voltage deviation caused <= +/-5%; rapid voltage change on connect/disconnect <= 3% of rated. RCD rated residual current to satisfy Id < 50/RE (RE = installation earthing resistance). Power management system to reduce absorbed power when frequency drops below 59.8 Hz.
- **Calculation:** Max RCD IΔn (A) < 50 / RE (ohm)
- **Source read (primary):** [SEC - Technical Standards for Unidirectional EVCS (connection of EV charging systems to SEC LV/MV distribution networks)](https://evreporter.com/wp-content/uploads/2023/04/EV_Charging_Systems_EVCS_Technical_Standard_Unidirectional.pdf)
- **Not verified:** Read in SEC document (third-party host). Check for a newer SEC/WERA revision.

### SPT-EV-07 — OCPP version must be specified explicitly

- **System:** `ev_charging` · **Confidence:** spec · **Severity:** warning
- **Standard:** Open Charge Alliance: OCPP 1.6 / OCPP 2.0.1 ('New in OCPP 2.0.1' v1.0)
- **Applies when:** Networked chargers and charge-point management system (CSMS) in the BOQ
- **Requirement:** OCPP 2.0.1 is not backwards compatible with OCPP 1.6; charger firmware and CSMS must support the same version. 2.0.1 fully supports ISO 15118-2 (Plug & Charge) and defines 3 security profiles.
- **Source read (primary):** [Open Charge Alliance - New in OCPP 2.0.1 (v1.0)](https://www.openchargealliance.org/wp-content/uploads/2024/01/new_in_ocpp_201-v10.pdf)
- **Not verified:** No Saudi requirement for a specific OCPP version was found; SEC only requires a communication provision for >11 kW.

### SPT-EV-08 — Connector types

- **System:** `ev_charging` · **Confidence:** local · **Severity:** warning
- **Standard:** IEC 62196-2 (Type 2 AC), IEC 62196-3 (CCS/CHAdeMO DC); SEC EVCS Guidelines; MOMAH requirement 4.1 item 4 · **Saudi overlay:** SASO approval of plugs/connectors required (MOMAH)
- **Applies when:** Selecting charger outlets
- **Requirement:** All plugs, receptacles, connectors or adapters shall be SASO-approved (MOMAH). SEC guideline lists Type 2 (IEC 62196-2) for AC, CCS Combo and CHAdeMO for DC.
- **Source read (primary):** [MOMAH Technical Requirements for EV Charging; SEC EVCS Guidelines](https://momah.gov.sa/sites/default/files/2023-06/technical-requirements-for-electric-vehicles-charging.pdf)
- **Not verified:** No Saudi document found that mandates CCS2 specifically for DC; a 2022 press report said phase one uses AC Type 2. SASO Technical Regulation for EVs v3 could not be downloaded.

### SPT-CT-01 — Conduit fill limits (NEC Chapter 9 Table 1)

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 70 (NEC) Chapter 9, Table 1 and Note 4 · **Saudi overlay:** SBC 401 adoption of NEC Chapter 9 not verified; for IEC/BS-based projects see SPT-CT-02
- **Applies when:** Conduit/raceway sizing where NEC-based design is used
- **Requirement:** Maximum fill of raceway cross-section: 1 conductor/cable 53%; 2 conductors 31%; over 2 conductors 40%. Nipples not exceeding 24 in (600 mm) between boxes/enclosures: 60%. Raceway internal area from Chapter 9 Table 4.
- **Calculation:** Sum(cable OD^2 x pi/4) <= fill% x conduit internal area (Table 4)
- **Source read (secondary):** [Study guides / EC&M summaries of NEC Chapter 9 Table 1 (search excerpts)](https://www.ecmweb.com/content/article/20891686/size-raceways-for-a-successful-installation)
- **Not verified:** NEC text not opened; percentages consistent across several secondary sources.

### SPT-CT-02 — Conduit and trunking space factor (IET guidance to BS 7671)

- **System:** `cabling_containment` · **Confidence:** spec · **Severity:** warning
- **Standard:** IET On-Site Guide Appendix E and Guidance Note 1 (BS 7671 itself has no capacity tables)
- **Applies when:** Conduit/trunking sizing on BS 7671-style projects where cables are not in the cable-factor tables
- **Requirement:** Space factor not to exceed 35% for conduit and 45% of the internal CSA for trunking; otherwise use cable factor x number <= conduit/trunking factor (Tables E5/E6).
- **Calculation:** Sum(cable factors) <= conduit or trunking factor
- **Source read (secondary):** [IET Wiring Matters Issue 88 (Nov 2021): The history of cable capacities for conduit and trunking](https://electrical.theiet.org/wiring-matters/years/2021/88-november-2021/the-history-of-cable-capacities-for-conduit-and-trunking/)
- **Not verified:** IET guidance, not a BS 7671 regulation. On-Site Guide tables not opened.

### SPT-CT-03 — Power/data separation per EN 50174-2:2000 table

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** critical_review
- **Standard:** EN 50174-2:2000 (separation table; clause 6.5.2 relaxation for last 15 m)
- **Applies when:** Parallel runs of LV power and balanced (copper) IT cabling
- **Requirement:** Unscreened power + unscreened IT: 200 mm (no/non-metallic divider), 100 mm (aluminium divider), 50 mm (steel divider). Unscreened power + screened IT: 50/20/5 mm. Screened power + unscreened IT: 30/10/2 mm. Both screened: 0. No separation required for the final 15 m of horizontal cable. IT cables >=130 mm from fluorescent lamps.
- **Exceptions:** Later editions (EN 50174-2:2009/2018) use segregation classes x power cabling factor; values differ
- **Source read (secondary):** [Connectix 'Electrical Distance' technical information v3.0 (tables reproducing EN 50174-2:2000, BS 6701, ANSI/NECA/BICSI 568-2001, TIA-942)](https://www.cablemonkey.co.uk/img/cms/ElectricalDistance.pdf)
- **Not verified:** Values are from the superseded 2000 edition as reproduced by Connectix. Current EN 50174-2 segregation-class table NOT obtained.

### SPT-CT-04 — Minimum power/telecom separation per BS 6701

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** critical_review
- **Standard:** BS 6701 clause 7.7.4.1 (as quoted by Connectix)
- **Applies when:** Power and telecom cables in shared routes (UK-based specifications)
- **Requirement:** Power <=600 V AC: at least 50 mm separation or a non-conducting divider; >600 V AC: 150 mm. Exemptions where power cables are in earthed metallic conduit, mineral insulated, double-insulated flexible, or earthed armoured.
- **Source read (secondary):** [Connectix 'Electrical Distance' technical information v3.0 (tables reproducing EN 50174-2:2000, BS 6701, ANSI/NECA/BICSI 568-2001, TIA-942)](https://www.cablemonkey.co.uk/img/cms/ElectricalDistance.pdf)
- **Not verified:** BS 6701 not opened; edition of quoted clause unknown. Applicability in KSA depends on project specification.

### SPT-CT-05 — Power/data separation per ANSI/NECA/BICSI 568 and TIA-942

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ANSI/NECA/BICSI 568-2001 (TIA-569 lineage); TIA-942 Table 4 (data centres)
- **Applies when:** US-standard-based structured cabling designs
- **Requirement:** Unshielded power near open/non-metal pathways: 127 mm (<2 kVA), 305 mm (2-5 kVA), 610 mm (>5 kVA); near grounded metal conduit pathway: 64/152/305 mm; power in grounded metal conduit near grounded conduit pathway: -/76/152 mm; motors/transformers: 1220 mm. TIA-942 (shielded 20 A circuits): 16-30 circuits 50 mm, 31-60 100 mm, 61-90 150 mm, 91+ 300 mm; 100 A 415 V 3-ph shielded feeder 300 mm; double for unshielded power.
- **Exceptions:** Current TIA-569-E/TIA-942-B values may differ
- **Source read (secondary):** [Connectix 'Electrical Distance' technical information v3.0 (tables reproducing EN 50174-2:2000, BS 6701, ANSI/NECA/BICSI 568-2001, TIA-942)](https://www.cablemonkey.co.uk/img/cms/ElectricalDistance.pdf)
- **Not verified:** Old editions as reproduced by Connectix; current TIA texts not opened.

### SPT-CT-06 — Cable tray SWL and support spacing per IEC 61537

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61537 (Ed.2 2006 cited; Ed.3 2023 exists) load test criteria
- **Applies when:** Selecting tray/ladder size and support spacing
- **Requirement:** SWL = uniformly distributed load at which mid-span deflection <= 1/100 of support spacing and transverse deflection <= 1/20 of nominal width (brackets <=30 mm transverse); at 1.7 x SWL the system must not collapse. Support spacing and SWL limits are those declared in the manufacturer's instructions/load diagrams.
- **Calculation:** Total cable weight per metre (kg/m) <= manufacturer SWL at the chosen support span
- **Source read (secondary):** [OBO Bettermann: Load values, product standard IEC 61537:2006](https://www.obo-bettermann.com/en-xi/know-how/guide/kts-guide/load-values)
- **Not verified:** Read in OBO guide; IEC 61537 text not opened; confirm unchanged in Ed.3 (2023). Tray fill % for power cables not sourced (no IEC limit found).

### SPT-CT-07 — Fire-resistant cable survival time for life-safety circuits

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** critical_review
- **Standard:** BS 8519:2020 (categories 1/2/3 = 30/60/120 min); IEC 60331-21:1999 clause on flame application · **Saudi overlay:** SBC 801/Civil Defence required survival time NOT sourced
- **Applies when:** Cables feeding fire alarm, emergency lighting, smoke control, fire pumps, firefighting lifts
- **Requirement:** BS 8519 categories: Cat 1 = 30 min, Cat 2 = 60 min, Cat 3 = 120 min (power cables tested to BS 8491; control cables BS EN 50200 PH30/60/120 + annexes). Typical: life safety 60 min in large/complex buildings, 30 min others; firefighting 60 or 120 min per evacuation strategy. IEC 60331-21: flame >=750 °C, recommended flame application 90 min (marked 'IEC 60331-21 (90)'), plus 15 min cooling.
- **Source read (secondary):** [IEC 60331-21:1999 (public.resource.org full text) and manufacturer summaries of BS 8519 (Prysmian, Eland, Voltimum - search excerpts)](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.60331-21.1999.pdf)
- **Not verified:** IEC 60331-21 read in full (primary for that part). BS 8519 category times and building-type recommendations from secondary excerpts only.

### SPT-CT-08 — NFPA 72 pathway survivability levels

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 72 Chapter 12 (survivability levels 0-4), triggers in Chapter 24 · **Saudi overlay:** SBC 801 adopts NFPA 72 (per brief); edition adopted not verified
- **Applies when:** Fire alarm / EVAC / mass-notification circuits in buildings using partial evacuation or relocation
- **Requirement:** Level 0: none. Level 1: fully sprinklered building, cables in metal raceway or metal-armoured cable. Level 2: 2-hour fire-rated circuit-integrity (CI) cable, 2-hour cable system, or 2-hour rated enclosure/protected area (or AHJ-approved alternative). Level 3: Level 2 plus fully sprinklered per NFPA 13. Level 4 (2022 ed.): 1-hour rated cable/enclosure.
- **Source read (secondary):** [Consulting-Specifying Engineer: Surviving survivability - a guide to life safety pathway survivability (search excerpts)](https://www.csemag.com/surviving-survivability-a-guide-to-life-safety-pathway-survivability/)
- **Not verified:** NFPA 72 not opened; article page not fully read (search excerpts). Trigger conditions by occupancy not verified.

### SPT-CT-09 — Fire protection of emergency feeders (NEC 700.10(D))

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 70 700.10(D) (edition-dependent) · **Saudi overlay:** SBC 401 adoption not verified
- **Applies when:** Emergency system feeders in assembly occupancies >=1000 persons or buildings above 23 m (75 ft) (2023-era text; 2026 reframes the high-rise trigger)
- **Requirement:** Feeder circuit wiring protected by one of: listed 2-hour electrical circuit protective system (e.g. MI cable), listed 2-hour fire-rated assembly containing only emergency wiring, installed in spaces fully sprinklered or 2-hour rated, or concrete encasement (cover depth differs by edition).
- **Source read (secondary):** [Electrical License Renewal NEC content summaries and Mike Holt forum threads (search excerpts)](https://forums.mikeholt.com/threads/2-hour-rated-em-feeders-per-700-10-d.2591340/)
- **Not verified:** Secondary/forum sources only; trigger and concrete-cover values vary by NEC edition. Verify adopted edition.

### SPT-CT-10 — Through-penetration firestopping of cable/containment penetrations

- **System:** `cabling_containment` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IBC section 714 (714.4.1.2 walls; floor penetrations require T rating); ASTM E814 / UL 1479 · **Saudi overlay:** SBC 201 is IBC-based; equivalent SBC clause not verified
- **Applies when:** Cables, trays, conduits or busway passing through fire-rated walls or floors
- **Requirement:** Penetrations sealed with an approved through-penetration firestop system tested to ASTM E814 / UL 1479 (min. 0.01 in water / 2.49 Pa positive pressure); F rating not less than the required fire-resistance rating of the penetrated wall; floor/ceiling penetrations also need T rating (equal to F rating per secondary source).
- **Exceptions:** Busway: use manufacturer fire barrier unit (see SPT-LV-09)
- **Source read (secondary):** [ICC CodeNotes: Firestopping (search excerpts); NYC code text excerpt](https://www.iccsafe.org/wp-content/uploads/18-15019_PMG_CodeNotes_Firestopping-final.pdf)
- **Not verified:** IBC clause text not opened; clause numbering varies by edition. SBC 201 mapping unverified.

## Research notes

### Power systems: draft rule research (SPT-LV, SPT-MV, SPT-GN, SPT-EV, SPT-CT)

Rules: `pwr.json` (44 draft rules). Everything is a DRAFT for engineer review. "Primary" means the standard's own text, or a regulator/SEC document. Several SEC documents were read from third-party hosts (evreporter.com).

#### lv_distribution (SPT-LV, 11 rules)
- **Standards:** IEC 61439-1/-2 (forms, 35 °C temperature-rise basis, RDF Table 101, limits for verification by calculation), IEC 61439-6:2012 (busway; full text read), IEC 60364-4-41 411.3.3 (30 mA RCD), IEC 60947-2 (selectivity).
- **Saudi:** the SEC/Distribution Code voltage table is 400/230 V (380-420 V), with legacy 380/220 V and 220/127 V still listed, at 60 Hz. The power factor floor is 0.85 lagging at the interface, with 0.90 and then 0.95 targets; I saw these only in search excerpts. Saudi ambient temperatures are above the 35 °C IEC 61439 basis, so derating applies.
- **Gaps:** I did not find the SBC 401 clause for 30 mA RCDs. The Distribution Code power-factor text (DPC2.4) and which target is in force today are unverified. No code value exists for spare ways; it is owner practice only, 15-30%. I found no sourced generic selectivity ratio.

#### mv_substations (SPT-MV, 8 rules)
- **Standards:** IEC 62271-200 (IAC designation), IEC 60076-2:2011 (60/65/78 K and the high-ambient correction table; sample text read), IEC 60076-7 (ageing; secondary only), IEC/BS EN 61936-1 8.8 (oil containment).
- **Saudi:** SEC SDCS-02 Part 10 gives a minimum metered RMU room of 5000 x 4000 mm and a 2500 x 3498 mm door. SEC 56-SDMS-07 Rev.02 sets unit substations at 500/1000/1500 kVA and 400/231 V, with an internal arc test on the cable box at 16 kA for 0.3 s. SEC mobile substation specs use a 55 °C ambient.
- **Gaps:** SAES-P-121 was found only as unofficial copies and was not used. I found no SBC/Civil Defence rules for transformer room clearance, ventilation or fire separation, and the IEC 61936-1 clause 8.7 separation table is missing. SEC DPS-01 demand factors and growth allowance were not sourced, so the sizing method has no numbers.

#### generators (SPT-GN, 7 rules)
- **Standards:** ISO 8528-1 (ESP/PRP/LTP/COP, via Caterpillar), NFPA 110-2016 (Level, Type and Class; reprinted text), NFPA 110-2019 5.5.3 (main tank at 133%), NEC 700/701/702 (10 s / 60 s / no time limit), ISO 8528-5 G3 transient limits, IEC 60947-6-1 / UL 1008 for ATS.
- **Saudi:** the brief says SBC 801 adopts NFPA, but I did not verify that it cites NFPA 110 or NEC 700-702.
- **Gaps:** I could not source SBC 801 / Civil Defence limits on fuel quantity inside buildings or day-tank rules. IEC 60947-6-1 utilization categories (AC-31/33/35) are unverified. I found no authoritative motor-starting kVA multiplier.

#### ev_charging (SPT-EV, 8 rules)
- **Standards:** IEC 60364-7-722 (RCD per charging point, at least Type A; Type B, or A/F plus an RDC-DD at 6 mA DC; read via the BS 7671 wording in IET), IEC 61851-1 modes, IEC 62196, OCPP 2.0.1 (not backward compatible with 1.6).
- **Saudi (primary):**
  - SEC guidelines: Mode 1 is prohibited. Mode 2 is allowed only at 1-phase 230 V 16 A. A Mode 3 wall box must include an RCD, a breaker and a dedicated socket.
  - SEC grid interface: EVCS over 11 kW need a communication provision. Voltage deviation must stay within ±5% and rapid voltage change within 3%. RCD sizing follows Id < 50/RE, and the charger must reduce power below 59.8 Hz.
  - MOMAH: 5% of parking spaces are allocated for EV charging, but the wording leaves it unclear whether this is mandatory. Connectors must be SASO-approved.
- **Gaps:** the SASO Technical Regulation for EVs v3 failed to download. I found no Saudi mandate for CCS2 or for a specific OCPP version, and the IEC 60364-7-722 clause text was not opened.

#### cabling_containment (SPT-CT, 10 rules)
- **Standards:**
  - Fill: NEC Ch.9 Table 1 (53/31/40%, 60% for nipples); IET OSG/GN1 (35% conduit, 45% trunking).
  - Separation: EN 50174-2:2000 table, BS 6701 (50 mm), and ANSI/NECA/BICSI 568 / TIA-942. All are old editions via Connectix.
  - Tray: IEC 61537 SWL (L/100 deflection, W/20, 1.7x).
  - Fire performance: BS 8519 (30/60/120 min), IEC 60331-21 (750 °C, 90 min recommended; full text read), NFPA 72 survivability levels, NEC 700.10(D), and IBC 714 firestopping (F rating at least the wall rating).
- **Saudi:** SBC 801 adopts NFPA 72 (per brief), and SBC 201 is IBC-based. I verified neither mapping at clause level.
- **Gaps:** I did not obtain the current EN 50174-2 segregation-class table (2009/2018) or current TIA-569 values. There is no IEC limit for power-cable tray fill. The survival time Civil Defence requires for life-safety cables was not sourced.

