# ELV & Smart Security: researched draft rules (2026-12-15)

AI-researched from public sources. **Not approved, not verified against licensed standards.** Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.

## Rules

### SPT-ID-01 — I&HAS power supply standby duration by security grade

- **System:** `intrusion_detection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** EN 50131-6:2017 (+A1:2021) clause 9.2 / standby requirements referenced from EN 50131-1
- **Applies when:** Every intruder & hold-up alarm system (CIE and each auxiliary PSU) sized for EN 50131 grade 1, 2 or 3.
- **Requirement:** Grade 1 and 2: standby time 12 h. Grade 3: standby time 30 h if faults of the primary (mains) source are reported to an ARC; 60 h if primary-source faults are NOT reported to an ARC.
- **Calculation:** Battery Ah >= total standby load current (A) x required standby hours (12 / 30 / 60 h). No ageing/derating factor was found in the source; apply manufacturer's factor separately.
- **Exceptions:** Grade 4 values not obtained; Type C (non-rechargeable/finite) supplies follow different rules
- **Source read (secondary):** [Pulsar HPSG3 Grade 3 PSU datasheet v1.1 (cites EN 50131-6:2017 clause 9.2)](https://osec.nl/documents/download/5698)
- **Not verified:** Values are a manufacturer datasheet's statement of EN 50131-6:2017; EN 50131-6 / EN 50131-1 standby table itself not opened (iTeh preview of EN 50131-6:2018 says standby requirements are 'as specified in EN 50131-1'). Grade 4 value unknown.

### SPT-ID-02 — Detector masking detection mandatory at grade 3 and 4

- **System:** `intrusion_detection` · **Confidence:** code · **Severity:** error
- **Standard:** EN 50131-2-2:2021 (PIR detectors) Table 1 and Table 4
- **Applies when:** Passive infrared intrusion detectors specified for an I&HAS of a given grade.
- **Requirement:** Masking detection: Grade 1 Optional / Not required, Grade 2 Optional / Not required, Grade 3 Mandatory/Required, Grade 4 Mandatory/Required. Masking shall be signalled as Intrusion + Fault (Table 2).
- **Exceptions:** Applies to PIR detectors (EN 50131-2-2); other detector technologies are covered by other EN 50131-2-x parts not checked
- **Source read (primary):** [SIST EN 50131-2-2:2022 (= EN 50131-2-2:2021) iTeh preview pages 9-13](https://cdn.standards.iteh.ai/samples/70569/92402ede2d424283872f49b1e10876fb/SIST-EN-50131-2-2-2022.pdf)
- **Not verified:** Read the standard's own preview pages (Tables 1, 2, 4). Requirements for dual-tech / microwave / contacts (other 2-x parts) not checked.

### SPT-ID-03 — Detector tamper security requirements by grade

- **System:** `intrusion_detection` · **Confidence:** code · **Severity:** error
- **Standard:** EN 50131-2-2:2021 Table 4 (Tamper security requirements), clauses 4.5.1-4.5.5
- **Applies when:** PIR detectors selected for a declared system grade.
- **Requirement:** Detection of access to inside of detector: required Grade 2, 3, 4 (not Grade 1). Removal from mounting surface: wired detectors required Grade 3 and 4; wire-free detectors required Grade 2, 3, 4. Resistance to/detection of re-orientation: required Grade 2-4 with applied torque 2 Nm (G2), 5 Nm (G3), 10 Nm (G4), max 5 deg rotation. Magnetic field immunity: required Grade 2-4 (magnet Type 1 for G2, Type 2 for G3/G4).
- **Exceptions:** Re-orientation requirement only applies to detectors on adjustable mountings (brackets)
- **Source read (primary):** [SIST EN 50131-2-2:2022 (= EN 50131-2-2:2021) iTeh preview page 13](https://cdn.standards.iteh.ai/samples/70569/92402ede2d424283872f49b1e10876fb/SIST-EN-50131-2-2-2022.pdf)
- **Not verified:** Primary text read for PIR detectors only.

### SPT-ID-04 — PIR walk-test detection performance by grade (detector selection)

- **System:** `intrusion_detection` · **Confidence:** code · **Severity:** error
- **Standard:** EN 50131-2-2:2021 Table 3 (General walk test velocity and attitude requirements)
- **Applies when:** Selecting PIR detectors by grade; validating that the detector datasheet claims the project grade.
- **Requirement:** Detection within boundary: 0,3 m/s (G1, G2), 0,2 m/s (G3), 0,1 m/s (G4). High-velocity detection: not required G1; 2,0 m/s G2; 2,5 m/s G3; 3,0 m/s G4. Close-in detection (coverage <=180 deg): 2,0 m upright (G1, G2); 0,5 m crawling (G3, G4). Intermittent movement detection required only G3 and G4.
- **Exceptions:** These are product test criteria; they do not set device spacing on drawings - use the manufacturer's certified coverage pattern for layout
- **Source read (primary):** [SIST EN 50131-2-2:2022 (= EN 50131-2-2:2021) iTeh preview page 11](https://cdn.standards.iteh.ai/samples/70569/92402ede2d424283872f49b1e10876fb/SIST-EN-50131-2-2-2022.pdf)
- **Not verified:** Primary. No standard-derived room-coverage/spacing rule was found; coverage must come from certified detector patterns.

### SPT-ID-05 — Wire-free detector maximum re-signal interval by grade

- **System:** `intrusion_detection` · **Confidence:** code · **Severity:** error
- **Standard:** EN 50131-2-2:2021 clause 4.3.1
- **Applies when:** Wire-free (radio) PIR detectors proposed for an I&HAS.
- **Requirement:** Wired detectors: able to give a new intrusion signal not more than 15 s after the previous one. Wire-free: Grade 1 300 s, Grade 2 180 s, Grade 3 30 s, Grade 4 15 s.
- **Source read (primary):** [SIST EN 50131-2-2:2022 (= EN 50131-2-2:2021) iTeh preview page 12](https://cdn.standards.iteh.ai/samples/70569/92402ede2d424283872f49b1e10876fb/SIST-EN-50131-2-2-2022.pdf)
- **Not verified:** Primary. Use as a validation check on wireless detector datasheets against project grade.

### SPT-ID-06 — Alarm transmission system (ATS) category - failure reporting time

- **System:** `intrusion_detection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** EN 50136-1:2012/2018 ATS categories; grade-to-category mapping in EN 50131-1 Table 10/11 (not obtained)
- **Applies when:** I&HAS connected to an alarm receiving centre (ARC) / remote monitoring.
- **Requirement:** Catastrophic ATS failure reporting time: SP2/DP1 = 25 hours; SP3/DP2 = 31 min; DP3 = 4 min; DP4 = 3 min (vendor table, from 1 June 2019). The ATS category REQUIRED for each security grade was NOT found.
- **Exceptions:** Systems with local (bells-only) notification only
- **Source read (secondary):** [CSL Group - Alarm Signalling Standards (DualCom Pro range)](https://www.csl-group.com/?p=5389)
- **Not verified:** Vendor table of EN 50136-1 categories. EN 50131-1 Table 10 (notification options A-D per grade) and Table 11 were not opened, so which SP/DP category each grade needs is unknown; engineer must confirm.

### SPT-PP-01 — Perimeter fence clear zones

- **System:** `perimeter_protection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** UFC 4-022-03 Security Fences and Gates (1 Oct 2013) para 2-12.1 · **Saudi overlay:** Saudi Aramco SAES-O-201/205 and HCIS SEC-02 may set mandatory values - not obtained
- **Applies when:** Security fence lines where detection/assessment around the fence is required.
- **Requirement:** Clear zones are areas established around the fence to provide an unobstructed view. Dimensions vary with asset and protection level; 'for example, outer clear zones may be 30 feet (9 m) wide and inner clear zones may be 20 feet (6 m) wide.' Consult owner policy to determine if required and dimensions.
- **Exceptions:** Where owner/regulator security directive sets different clear-zone widths
- **Source read (primary):** [UFC 4-022-03 Security Fences and Gates, 1 October 2013](https://www.wbdg.org/FFC/DOD/UFC/ufc_4_022_03_2013.pdf)
- **Not verified:** Primary text read; the 9 m / 6 m figures are given as an EXAMPLE, not a mandatory minimum. Saudi (Aramco/HCIS) clear-zone values not found.

### SPT-PP-02 — Double fence: no sensors on outer fence; isolation zone kept clear

- **System:** `perimeter_protection` · **Confidence:** code · **Severity:** error
- **Standard:** UFC 4-022-03 (2013) paras 2-12.2.1 and 2-12.2.2
- **Applies when:** Perimeters using a double fence line with perimeter ESS.
- **Requirement:** No sensors should be placed on the outer fence of a double fence line. The isolation zone (between fences, the detection zone) must meet clear zone requirements and be free of all vegetation and above-ground obstructions except the ESS and its supporting infrastructure.
- **Exceptions:** Single fence perimeters
- **Source read (primary):** [UFC 4-022-03 Security Fences and Gates, 1 October 2013](https://www.wbdg.org/FFC/DOD/UFC/ufc_4_022_03_2013.pdf)
- **Not verified:** Primary. Isolation-zone width not stated beyond 'meet clear zone requirements'.

### SPT-PP-03 — PIDS performance acceptance: Pd, false and nuisance alarm rates

- **System:** `perimeter_protection` · **Confidence:** spec · **Severity:** warning
- **Standard:** US Dept of Veterans Affairs master spec Section 28 31 00 Intrusion Detection (03-01-18) para 2.1.A · **Saudi overlay:** Saudi Aramco SAES-O-205 / HCIS SEC-05 may set Pd/NAR - not obtained
- **Applies when:** Specifying/accepting a perimeter or intrusion detection system where no owner standard gives values.
- **Requirement:** System success probability: minimum 95 percent. False alarm: maximum one per 30 days per sensor zone (averaged over all zones). Nuisance alarm: max one per 7 days per zone during first 60 days after acceptance; max one per 30 days after sensor adjustment.
- **Exceptions:** Owner security standard with its own Pd/NAR overrides
- **Source read (primary):** [VA Section 28 31 00 Intrusion Detection (guide specification, 03-01-18)](https://www.wbdg.org/FFC/VA/VANCAS/VANCA283100.pdf)
- **Not verified:** Primary read of a US federal guide spec - it is a procurement spec, not a code; use only as default practice.

### SPT-PP-04 — Fence-mounted strain-sensitive cable zone length

- **System:** `perimeter_protection` · **Confidence:** spec · **Severity:** warning
- **Standard:** VA Section 28 31 00 (03-01-18) para 2.x C 'Strain-Sensitive Cable Sensors' item 5 and 7
- **Applies when:** Fence-mounted (strain/vibration cable) PIDS on chain-link fence; used to count zones/processors for BOQ.
- **Requirement:** Divide fence into 100 m (300 ft) long zones. Sensor cable attached directly to fence fabric with plastic ties every 300 to 450 mm (12 to 18 in), or in EMT conduit on the fence. Sensing units adjustable to compensate for winds up to 40 km/h.
- **Calculation:** Number of zones = ceil(fence length m / 100); tie count ~= cable length / 0.3-0.45 m.
- **Exceptions:** Manufacturer zone limits or site geometry (gates, corners) may require shorter zones
- **Source read (primary):** [VA Section 28 31 00 Intrusion Detection (03-01-18)](https://www.wbdg.org/FFC/VA/VANCAS/VANCA283100.pdf)
- **Not verified:** Guide spec practice, not a code.

### SPT-PP-05 — Buried RF / leaky-coax sensor zone limits

- **System:** `perimeter_protection` · **Confidence:** spec · **Severity:** warning
- **Standard:** VA Section 28 31 00 (03-01-18) para 2.x item 11 (Buried Electromagnetic Cable Sensor)
- **Applies when:** Buried (ported coax / RF) perimeter sensors.
- **Requirement:** Detection coverage maximum 200 m (656 ft) per zone; zone length minimum 10 m (33 ft); detection field approx. 1000 mm high, 2000 mm wide (single cable) / 3000 mm (double cable); detection probability (human >=34 kg) 99 percent with 95 percent confidence; corner bend radius 6.5 m; detect within max 2 m of cable.
- **Calculation:** Zones = ceil(perimeter length / 200 m).
- **Exceptions:** Manufacturer-specific limits differ
- **Source read (primary):** [VA Section 28 31 00 Intrusion Detection (03-01-18)](https://www.wbdg.org/FFC/VA/VANCAS/VANCA283100.pdf)
- **Not verified:** Guide spec values (product characteristics), not a code.

### SPT-PP-06 — Bistatic microwave link maximum length

- **System:** `perimeter_protection` · **Confidence:** spec · **Severity:** warning
- **Standard:** VA Section 28 31 00 (03-01-18) Microwave Sensor System Technical Characteristics
- **Applies when:** Outdoor microwave (X-band) perimeter links; used to count Tx/Rx pairs.
- **Requirement:** Single receiver/transmitter pair: 457 m (1500 ft) maximum per zone (spec also lists 10 m as zone length lower bound). Detection success probability 99 percent with 95 percent confidence (34 kg). Operating frequency X-band 10.525 GHz.
- **Calculation:** Tx/Rx pairs per straight run = ceil(run length / zone length), with zone length <= 457 m and <= manufacturer limit.
- **Exceptions:** Overlap at zone ends/corners required by manufacturer is not stated in source
- **Source read (primary):** [VA Section 28 31 00 Intrusion Detection (03-01-18)](https://www.wbdg.org/FFC/VA/VANCAS/VANCA283100.pdf)
- **Not verified:** Source text reads 'Maximum zone length 10 m (33 feet) and a maximum of 457 m' - the 10 m is assumed to be a minimum; dead-zone overlap at link ends not sourced.

### SPT-PP-07 — Saudi Aramco / HCIS perimeter intrusion requirements

- **System:** `perimeter_protection` · **Confidence:** local · **Severity:** critical_review
- **Standard:** Saudi Aramco SAES-O-205 Security Systems for Industrial Facilities (Sep 2017 rev seen in listing); HCIS SEC-02 Security Fencing, SEC-05 Integrated Security Systems · **Saudi overlay:** SAES-O-205 / HCIS SEC directives (mandatory for Aramco / HCIS-regulated facilities)
- **Applies when:** Any Saudi Aramco facility classified per SAES-O-201, or HCIS-regulated industrial site.
- **Requirement:** Values (Pd, nuisance alarm rate, zone length, clear zone) UNKNOWN - documents not publicly readable.
- **Source read (secondary):** [Scribd listing 'SAES-O-205: Security Systems For Industrial Facilities' (title page only)](https://www.scribd.com/document/494847103/SAES-O-205)
- **Not verified:** Only the document title was visible. Obtain controlled copies of SAES-O-205 and HCIS SEC-02/SEC-05 from the client before quoting.

### SPT-VA-01 — ANPR camera total angle to direction of travel below 30 degrees

- **System:** `vehicle_access_anpr` · **Confidence:** spec · **Severity:** warning
- **Standard:** Axis Communications white paper 'License plate capture - key factors for successful LPR' (June 2021) sections 7.1 and Appendix
- **Applies when:** Positioning ANPR/LPR cameras at gates and lanes.
- **Requirement:** Minimize the angle between the camera and the travel direction of the car; a total angle of less than 30 deg is recommended.
- **Calculation:** Transversal distance d_t = sqrt(h^2 + d_r^2); angle = atan(d_t / d_c), with h = mounting height (m), d_r = lateral road distance (m), d_c = capture distance (m). Check: h=1.5, d_r=5, d_c=10 gives 28 deg (matches Axis Table); h=3, d_r=5, d_c=10 gives 30 deg (limit).
- **Exceptions:** Other LPR engines publish different tolerances (not verified)
- **Source read (secondary):** [Axis white paper: License plate capture (June 2021)](https://www.axis.com/dam/public/f4/76/27/license-plate-capture-en-US-335780.pdf)
- **Not verified:** Manufacturer guidance. Formula reconstructed from Axis equations + verified against two values in its angle tables.

### SPT-VA-02 — ANPR pixel density across plate

- **System:** `vehicle_access_anpr` · **Confidence:** spec · **Severity:** warning
- **Standard:** Axis white paper 'License plate capture' (June 2021) section 5 Pixel density
- **Applies when:** Selecting ANPR camera resolution/lens and field of view per lane.
- **Requirement:** At least two pixels across the smallest structure to resolve; a European standard plate should cover at least 75 pixels (74 px theoretical minimum) across its width; most LPR software require 100-150 pixels over the width of the plate. Resolution typically not higher than 2 MP when LPR runs on camera.
- **Calculation:** Required horizontal pixels across scene = (scene width at capture point / plate width) x 100-150 px.
- **Exceptions:** Saudi plates differ in size/layout from EU plates - pixel targets should be confirmed with the LPR software vendor
- **Source read (secondary):** [Axis white paper: License plate capture (June 2021)](https://www.axis.com/dam/public/f4/76/27/license-plate-capture-en-US-335780.pdf)
- **Not verified:** Manufacturer guidance; based on EU plate. No pixels-per-character figure verified from an opened source.

### SPT-VA-03 — Vehicle barrier crash rating designation (ASTM F2656)

- **System:** `vehicle_access_anpr` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ASTM F2656/F2656M (rating scheme; edition per spec)
- **Applies when:** Hostile vehicle mitigation barriers, bollards, wedges, crash-rated gates where a crash rating is specified.
- **Requirement:** Standard test truck 'M' = 15,000 lb (6,800 kg); speed designation 30-60 mph (e.g. M30, M40, M50). Penetration: P1 <= 1 m (3.3 ft); P2 = 1.01-7 m; P3 = 7.01-30 m. Example: M50-P1 stops the 6,800 kg truck at 50 mph with <= 1 m penetration.
- **Exceptions:** Search results indicate the 2023 edition may only use the 1 m penetration criterion and the 2015 edition removed P4 - unverified
- **Source read (secondary):** [BNP Media CE course 'Designed to Protect' (page 3)](https://continuingeducation.bnpmedia.com/courses/formssurfaces/designed-to-protect/3)
- **Not verified:** ASTM F2656 text not opened (iTeh samples 404). Confirm edition and penetration categories against the standard or the barrier's test certificate.

### SPT-VA-04 — IWA 14-1 / PAS 68 equivalence is not one-to-one

- **System:** `vehicle_access_anpr` · **Confidence:** spec · **Severity:** warning
- **Standard:** IWA 14-1 (ISO), PAS 68:2013 (BSI), ASTM F2656
- **Applies when:** Spec calls for ASTM rating but product offered with IWA 14-1 / PAS 68 certificate (or vice-versa).
- **Requirement:** Article correlation example: ASTM M50-P1 approx. equals IWA 14 'Bollard V/7200[N2G]/80/90:1.0'. For PAS 68 the article states direct correlations with ASTM ratings 'are not possible'.
- **Source read (secondary):** [BNP Media CE course 'Designed to Protect' (page 3)](https://continuingeducation.bnpmedia.com/courses/formssurfaces/designed-to-protect/3)
- **Not verified:** IWA 14-1 and PAS 68 texts not opened; designation field meanings (vehicle mass/class, speed km/h, angle, penetration m) inferred from example only - require engineer review of test certificate.

### SPT-VA-05 — Security bollard spacing

- **System:** `vehicle_access_anpr` · **Confidence:** spec · **Severity:** warning
- **Standard:** Industry practice reported in BNP Media CE course (not an ASTM requirement)
- **Applies when:** Laying out fixed/automatic crash-rated bollard lines.
- **Requirement:** Distance between security bollards 40 in minimum up to 60 in maximum, center-to-center, depending on foundation design; ASTM standards do not dictate spacing; spacing must ensure a vehicle has to contact a bollard.
- **Calculation:** Bollard count per line = floor(line length / c-c spacing) + 1, with c-c 1.016-1.524 m (40-60 in), and per the tested product's certified spacing.
- **Exceptions:** Tested product certificate spacing governs
- **Source read (secondary):** [BNP Media CE course 'Designed to Protect' (page 3)](https://continuingeducation.bnpmedia.com/courses/formssurfaces/designed-to-protect/3)
- **Not verified:** Practice value from a CE article; check against the crash-test report of the selected bollard.

### SPT-PS-01 — Control room / SCC ergonomics per ISO 11064

- **System:** `psim` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ISO 11064-3 (control room layout, incl. off-workstation shared displays), ISO 11064-4:2013 (workstation layout and dimensions), ISO 11064-5 (displays and controls) · **Saudi overlay:** Saudi Aramco SAES-O-205 may add SCC requirements - not obtained
- **Applies when:** Design of security control centre (SCC) layout, operator consoles and video wall.
- **Requirement:** Viewing distance, viewing angle to video wall, character height and workstation dimensions: VALUES UNKNOWN - standard text not obtained.
- **Source read (secondary):** [Search-engine listings of ISO 11064 parts (ISO/BSI/DIN catalogue pages)](https://www.iso.org/standard/54419.html)
- **Not verified:** ISO page returned 403; no ISO 11064 numeric value was verified. Do not use vendor rules of thumb until checked against ISO 11064-3/-4/-5.

### SPT-PS-02 — Operators per screens / camera views

- **System:** `psim` · **Confidence:** spec · **Severity:** critical_review
- **Standard:** EN IEC 62676-4:2025 control room section (number of images per operator) - text not obtained; NPSA 'Human factors in CCTV control rooms'
- **Applies when:** Sizing operator positions and monitors for an SCC.
- **Requirement:** VALUE UNKNOWN - no authoritative screens-per-operator figure found.
- **Source read (secondary):** [Search-engine listings only (NPSA guide returned 403)](https://www.npsa.gov.uk/system/files/documents/aa/e6/human-factors-in-CCTV-control-rooms-a-best-practice-guide.pdf)
- **Not verified:** NPSA guide not readable (403). SINTEF review notes experimental evidence is thin; decide per operational requirement.

### SPT-PS-03 — Lift-alarm reception at the SCC (if SCC is the rescue service)

- **System:** `psim` · **Confidence:** spec · **Severity:** warning
- **Standard:** EN 81-28:2018 Annex B.3 (informative) and 4.2.1
- **Applies when:** Where the SCC / command centre is designated as the rescue service receiving EN 81-28 lift alarms.
- **Requirement:** Time from reception of alarm information to acknowledgement by the rescue service should be no longer than five minutes under normal conditions; time to intervention on site not more than one hour under normal conditions. Reception equipment must accept automatic test calls at least every 3 days per lift.
- **Exceptions:** National rules may require rescue in less than 1 h
- **Source read (primary):** [BS EN 81-28:2018 (third-party hosted copy)](https://nobelcert.com/DataFiles/FreeUpload/EN%2081-28-2018.pdf)
- **Not verified:** Annex B is informative ('should'). Text read from a copy hosted by a third party, not from BSI/CEN.

### SPT-PS-04 — Aramco SCC UPS and voice/event recording

- **System:** `psim` · **Confidence:** local · **Severity:** critical_review
- **Standard:** Saudi Aramco SAES-O-205 sections 6.8-6.9 (as referenced in task) · **Saudi overlay:** SAES-O-205
- **Applies when:** Saudi Aramco facilities: security control centre power and recording.
- **Requirement:** UPS autonomy, voice/event recording and retention VALUES UNKNOWN - SAES-O-205 not publicly readable.
- **Source read (secondary):** [Scribd listing 'SAES-O-205' (title only)](https://www.scribd.com/document/494847103/SAES-O-205)
- **Not verified:** Obtain controlled copy from client.

### SPT-NC-01 — Call release at every bed; corridor lamp outside every room

- **System:** `nurse_call` · **Confidence:** code · **Severity:** critical_review
- **Standard:** DIN VDE 0834-1 (as summarised by ZVEI guide, 2017, section 1.3/1.4) · **Saudi overlay:** Saudi MOH hospital design guidance not obtained
- **Applies when:** Hospitals, care homes and similar facilities with a nurse call system to DIN VDE 0834.
- **Requirement:** Every bed must have a call release assigned to it, easily reached by bed-ridden patients, with a reassurance lamp. Outside every room a corridor indicator lamp is essential, indicating call (red) and presence (green) as a minimum, clearly recognisable at 500 lux ambient; call indicated within 1 s. Corridor text displays readable at 20 m between 5 and 500 lux. Rooms that cannot be looked into (e.g. bathrooms) need a separate call cancellation.
- **Calculation:** Min. qty: bed call points = number of beds; corridor lamps = number of rooms (+ repeaters where not visible from main corridor - see SPT-NC-03).
- **Exceptions:** Mental health / ligature-risk areas may need special devices
- **Source read (secondary):** [ZVEI 'Call Systems according to DIN VDE 0834' (2017)](https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2017/Juli/Rufanlagen_nach_DIN_VDE_0834/Rufanlagen_Call_Systems_DIN_VDE_0834_Online.pdf)
- **Not verified:** Industry association summary of DIN VDE 0834 (2016 ed.); DIN VDE 0834-1:2026-08 has since been published - not checked.

### SPT-NC-02 — Bathroom/WC/shower pull-cord call: red cord, bangles, reachable from floor

- **System:** `nurse_call` · **Confidence:** code · **Severity:** error
- **Standard:** HTM 08-03 Bedhead services (2013) para 10.44 and Table 1 note; DIN VDE 0834 (ZVEI guide)
- **Applies when:** Every patient shower, bathroom and toilet (incl. en-suites) served by the nurse call system.
- **Requirement:** HTM 08-03: ceiling-mounted pull-cord unit, coloured red, located as close to the wall as possible, with two red 50 mm diameter bangles set at different heights; momentary action; reassurance that the call operated. DIN VDE 0834 (ZVEI): pull cord should end 10-20 cm from the floor so persons lying on the floor can reach it; call switches in shower cubicles minimum 20 cm above highest possible shower-head position.
- **Calculation:** Min. qty: 1 pull-cord unit per WC/bath/shower compartment.
- **Exceptions:** Mental illness units: careful consideration of ligature risk, low breaking strain cord (HTM 08-03 10.44); FGI 2022: cords at patient call stations in behavioural/mental health areas detachable and max 6 in (15.24 cm)
- **Source read (primary):** [Health Technical Memorandum 08-03: Bedhead services (Crown copyright 2013)](https://www.england.nhs.uk/wp-content/uploads/2021/05/HTM_08-03.pdf)
- **Not verified:** HTM text read directly (primary). VDE floor-reach figures are from the ZVEI secondary guide.

### SPT-NC-03 — Over-door lamp at each calling location and follow-the-light repeaters

- **System:** `nurse_call` · **Confidence:** code · **Severity:** error
- **Standard:** HTM 08-03 (2013) paras 10.14, 10.15, 10.19, 10.68
- **Applies when:** Every ward, single room, bay, WC/bathroom group served by nurse call.
- **Requirement:** A lamp outside and above the door of the ward/cubicle should illuminate steadily; where no door exists (bays) mount in the corridor ceiling at the bay entrance. Where the calling location is off a side corridor/passage, repeat the lamp at the main corridor and intermediate places so a follow-the-light procedure applies. For grouped calling points (multibed wards, WCs, bathrooms) a single over-door lamp may indicate the group.
- **Calculation:** Over-door lamps = rooms/bays (+ 1 per WC/bath group if not within a room) + corridor repeaters at each junction to a side corridor.
- **Source read (primary):** [Health Technical Memorandum 08-03: Bedhead services (2013)](https://www.england.nhs.uk/wp-content/uploads/2021/05/HTM_08-03.pdf)
- **Not verified:** Primary.

### SPT-NC-04 — Staff emergency switch at bedhead; cardiac call switch where required

- **System:** `nurse_call` · **Confidence:** code · **Severity:** error
- **Standard:** HTM 08-03 (2013) paras 10.23, 9.1-9.4, 5.22, Table 1, Table 2
- **Applies when:** Bed spaces and other clinical areas where assistance may be required (e.g. treatment rooms).
- **Requirement:** A staff-to-staff emergency switch should be incorporated on the bedhead services and in any other area where assistance may be required. Where a cardiac alarm system is required it should be initiated by a special switch at the bed position (pull-on/push-off, blue, marked 'Cardiac Pull'); cardiac call overrides all other calls. Colours: patient call orange/amber, emergency red, cardiac blue. Audible tones within 500-1000 Hz; priority order cardiac > intruder/attack > staff emergency > bathroom/WC > patient call.
- **Calculation:** Min. qty per bed space: 1 patient call + 1 staff emergency switch; + 1 cardiac switch where clinical brief requires (HTM matrix section 15 lists per-location provision).
- **Exceptions:** Cardiac switch only 'where required' by clinical brief
- **Source read (primary):** [Health Technical Memorandum 08-03: Bedhead services (2013)](https://www.england.nhs.uk/wp-content/uploads/2021/05/HTM_08-03.pdf)
- **Not verified:** Primary. The per-location matrix (HTM 08-03 section 15) exists but tick marks were lost in text extraction - use the PDF table directly.

### SPT-NC-05 — Call reset only at calling location; sanitary-space reset near room entrance

- **System:** `nurse_call` · **Confidence:** code · **Severity:** error
- **Standard:** HTM 08-03 (2013) paras 3.17, 10.18, 10.20
- **Applies when:** Nurse call reset units, especially for en-suite/WC calls in patient accommodation.
- **Requirement:** Lamps remain steady until the call is cancelled at the associated reset unit; it should not be possible to cancel at any other position. In patient accommodation, call reset units for sanitary spaces should be located near the room entrance door for clinical staff to operate on entry. Staff communications base audible signal: night volume reduction allowed, no means of switching tone off altogether (10.21).
- **Exceptions:** Non-clinical public area WCs (HTM 3.18) differ
- **Source read (primary):** [Health Technical Memorandum 08-03: Bedhead services (2013)](https://www.england.nhs.uk/wp-content/uploads/2021/05/HTM_08-03.pdf)
- **Not verified:** Primary.

### SPT-NC-06 — Nurse call emergency power, supervision and SELV limits

- **System:** `nurse_call` · **Confidence:** code · **Severity:** critical_review
- **Standard:** DIN VDE 0834-1 (as summarised by ZVEI guide 2017, section 1.4)
- **Applies when:** Nurse call power supplies and system design.
- **Requirement:** Emergency power must take over within 15 s of mains failure and maintain operation for minimum one hour; existing calls stored for at least 30 s during power failure. Faults in devices/transmission affecting calls must be reported after 30 s. System supply not to exceed 30 V r.m.s. or 60 V d.c.; this supply not to be used for other systems. Caller protected by 2 x MOPP per EN 60601-1. Transmission paths of other systems must not be used for the call system (except with risk analysis between organisational groups).
- **Calculation:** Battery/UPS autonomy >= 1 h x full system load.
- **Source read (secondary):** [ZVEI 'Call Systems according to DIN VDE 0834' (2017)](https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2017/Juli/Rufanlagen_nach_DIN_VDE_0834/Rufanlagen_Call_Systems_DIN_VDE_0834_Online.pdf)
- **Not verified:** Secondary summary of DIN VDE 0834:2016; 2026 edition not checked. UL 1069 (US) power requirements not obtained.

### SPT-NC-07 — FGI 2022 nurse call locations - staff assist no longer in table

- **System:** `nurse_call` · **Confidence:** code · **Severity:** critical_review
- **Standard:** FGI Guidelines for Design and Construction of Hospitals 2022, Table 2.1-2
- **Applies when:** US-standard (FGI) healthcare projects.
- **Requirement:** 2022 Table 2.1-2 lists only REQUIRED nurse call device locations; staff assistance call stations no longer appear in the table. In behavioral/mental health patient areas, cords at patient call stations must be detachable and no longer than 6 inches (15.24 cm). Per-room required devices: NOT obtained.
- **Source read (primary):** [FGI 2022 Hospital Guidelines - Major additions and revisions](https://fgicodes.org/wp-content/uploads/2022/10/2022-Hosp-Major-additions-and-revisions.pdf)
- **Not verified:** Read FGI's own summary of changes; Table 2.1-2 itself not opened. UL 1069 compliance is cited by UL as the route to NFPA 99 compliance (not opened).

### SPT-IC-01 — Two-way communication at elevator landings (accessible floors)

- **System:** `intercom` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IBC section 1009.8 (as adopted by Washington WAC 51-50/51-54A) · **Saudi overlay:** SBC 201 is IBC-based; corresponding SBC clause not verified
- **Applies when:** Buildings with elevators: each accessible floor one or more stories above or below the story/level of exit discharge.
- **Requirement:** A two-way communication system shall be provided at the landing serving each elevator or bank of elevators on such floors.
- **Calculation:** Qty: 1 station per elevator landing/bank on every qualifying accessible floor.
- **Exceptions:** Located within an area of refuge that already has two-way communication; Floors with ramps giving direct egress to grade/exit discharge; Landings serving only freight elevators; Private residence elevators; Service elevators not part of accessible means of egress (edition dependent); Group I-2 / I-3 (some editions)
- **Source read (secondary):** [Search-result excerpts of Washington WAC 51-54A-1009 / 51-50-1009 (IBC adoption)](https://lawfilesext.leg.wa.gov/Law/WACArchive/2024/htm/WAC%20%2051%20-%2054A%20CHAPTER/WAC%20%2051%20-%2054A-1009.htm)
- **Not verified:** WAC page not opened; text from search snippets. Confirm against SBC 201 / IBC edition adopted.

### SPT-IC-02 — Area-of-refuge / elevator-landing two-way system: central point, dial-out, listing

- **System:** `intercom` · **Confidence:** code · **Severity:** error
- **Standard:** IBC/CBC 1009.8.1; NFPA 72 Chapter 24 (area of refuge two-way ECS); UL 2525 · **Saudi overlay:** SBC 201 / SBC 801 (NFPA 72 adoption) - clause not verified
- **Applies when:** Every two-way communication system required by the building code (areas of refuge, elevator landings).
- **Requirement:** Communication between each required location and the fire command center or a central control point approved by the fire department. Where the central control point is not constantly attended, timed automatic telephone dial-out to an approved supervising station or emergency services. Both audible and visible signals. Listed to UL 2525 and installed per NFPA 72.
- **Source read (primary):** [2025 California Building Code (Corada) section 1009.8.1](https://www.corada.com/documents/2025CBCPG/1009-8-1-system-requirements)
- **Not verified:** Read CBC text via Corada (California amendment of IBC). NFPA 72 Ch. 24 clause numbers (e.g. 24.10.x) differ by edition and were not opened.

### SPT-IC-03 — Lift car emergency communication (ASME A17.1 2.27.1.1)

- **System:** `intercom` · **Confidence:** code · **Severity:** error
- **Standard:** ASME A17.1-2016/CSA B44-16 clause 2.27.1.1
- **Applies when:** Passenger/freight elevators to ASME A17.1 (US-practice projects).
- **Requirement:** Two-way communication between car and a location staffed by authorized personnel. If not acknowledged within 45 s, call automatically directed to an alternate on- or off-site location. No handset in the car. Not to be transmitted to an automated answering system. Operating instructions at the 'PHONE' button. Line monitored (2.27.1.1.6): on line failure, visual and audible signal at the main elevator lobby. Separate on-site intercom for emergency personnel required when elevator rise is 18 m (60 ft) or more.
- **Exceptions:** Freight elevators typically not ADA
- **Source read (primary):** [Washington L&I Elevator Technical Clarification TC 18-04 (21 Dec 2018), quoting ASME A17.1-2016 2.27.1](https://lni.wa.gov/licensing-permits/_docs/elevatorcommunicationdevices.pdf)
- **Not verified:** Regulator document quoting the code text; the 18 m intercom clause number not given in the source. Later A17.1 editions (2019+) add video/visual requirements not checked.

### SPT-IC-04 — Lift remote alarm emergency power: 1 h including 15 min voice

- **System:** `intercom` · **Confidence:** code · **Severity:** error
- **Standard:** EN 81-28:2018 clause 4.1.4
- **Applies when:** Lift remote alarm / two-way communication systems to EN 81-28 (EN 81-20 lifts).
- **Requirement:** Any alarm shall not be impeded or lost on power switching or failure. Where an emergency electrical power supply is used, failure is deemed to occur when it cannot provide one hour of function of the alarm system including 15 minutes voice communication; failure shall be reported automatically to the rescue service and indicated at the installation. Applies to integrated transmitter (e.g. GSM module).
- **Calculation:** Battery capacity >= (standby current x 1 h) + (talk current - standby current) x 0.25 h, per lift alarm unit (derived).
- **Source read (primary):** [BS EN 81-28:2018 (third-party hosted copy)](https://nobelcert.com/DataFiles/FreeUpload/EN%2081-28-2018.pdf)
- **Not verified:** Text read from a copy hosted by a third party. EN 81-28:2022 supersedes 2018 - changes not checked.

### SPT-IC-05 — Lift remote alarm: auto test every 3 days, car signals, filtering

- **System:** `intercom` · **Confidence:** code · **Severity:** error
- **Standard:** EN 81-28:2018 clauses 4.1.5, 4.1.6, 4.2.1
- **Applies when:** Lift remote alarm systems to EN 81-28.
- **Requirement:** Automatic test call to reception equipment at least every 3 days. In-car signals: yellow symbol (alarm validated), green symbol (voice communication), audible signal 35-65 dB(A) at 1 m, adjustable. Filtering must not initiate alarm when car in unlocking zone with doors fully open, or car running; may filter presses shorter than 3 s; filter bypassed when button held up to an adjustable time not longer than 30 s. Failed auto-test indicated by symbols flashing within one hour.
- **Source read (primary):** [BS EN 81-28:2018 (third-party hosted copy)](https://nobelcert.com/DataFiles/FreeUpload/EN%2081-28-2018.pdf)
- **Not verified:** As SPT-IC-04.

### SPT-PA-01 — Ceiling loudspeaker spacing vs mounting height (BGM/paging)

- **System:** `public_address` · **Confidence:** spec · **Severity:** warning
- **Standard:** EAW/Loud Technologies application note 'How to approximate ceiling loudspeakers for an installation'
- **Applies when:** Non-life-safety ceiling loudspeakers with min. 90 deg conical coverage, square grid layout.
- **Requirement:** Spacing (speaker-to-speaker) = (mounting height - ear height) x 1.5 for 1.5 dB direct-field variation (voice-only, excellent intelligibility); x 2.0 for 3 dB (good/very good, multipurpose); x 2.5 for 6 dB (background music with light paging). Ear height 3.5 ft (1.07 m) seated, 5 ft (1.52 m) standing. First speaker at half spacing from walls; may shift a speaker 2 ft to avoid fixtures.
- **Calculation:** N_speakers ~= ceil(room length / S) x ceil(room width / S), S = k x (H_mount - H_ear), k = 1.5/2.0/2.5.
- **Exceptions:** Asymmetric coverage patterns need a staggered layout; Voice alarm (EN 54 / BS 5839-8 / NFPA 72) systems follow their own standards
- **Source read (secondary):** [EAW - How to approximate ceiling loudspeakers for an installation (Scott Jordan)](https://eaw.com/wp-content/uploads/2020/12/HOW_TO_APPROXIMATE_CEILING_LOUDSPEAKERS_FOR_AN_INSTALLATION.pdf)
- **Not verified:** Manufacturer rule of thumb, not a standard.

### SPT-PA-02 — 100 V line amplifier sizing: sum of taps plus headroom

- **System:** `public_address` · **Confidence:** spec · **Severity:** warning
- **Standard:** Manufacturer practice (Harman constant-voltage guide; SoundPro contractor guide)
- **Applies when:** Each 100 V (or 70 V) amplifier channel/zone.
- **Requirement:** Sum of all speaker transformer tap wattages on a line shall not exceed the amplifier power output (Harman). Contractor practice: add roughly 20% headroom above the total tap wattage before choosing the amplifier channel rating (SoundPro).
- **Calculation:** P_amp >= 1.2 x sum(P_tap). Example: 6 x 15 W = 90 W -> 108 W minimum channel rating.
- **Exceptions:** Some designers use larger headroom for music programmes - not sourced
- **Source read (secondary):** [Harman 'Guide to constant voltage systems'; SoundPro '70V vs Low Impedance: How to spec a commercial ceiling speaker zone'](https://soundpro.com/blogs/contractor-integrator/70v-vs-low-impedance-ceiling-speaker-zone)
- **Not verified:** Harman (https://harman.helpjuice.com/en_US/guide-to-constant-voltage-systems) gives no headroom figure; 20% is a contractor blog value.

### SPT-PA-03 — Speech intelligibility measured to IEC 60268-16 (STI)

- **System:** `public_address` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60268-16:2020 (Ed.5) Objective rating of speech intelligibility by speech transmission index
- **Applies when:** Paging/PA systems where intelligibility is specified.
- **Requirement:** Measure/predict intelligibility as STI (or STIPA) per IEC 60268-16. Minimum STI target for non-life-safety PA: VALUE UNKNOWN (an older BS 7443 overview reportedly cites >= 0.5 - not opened).
- **Exceptions:** Voice alarm systems have their own STI criteria in their standards
- **Source read (secondary):** [Search-engine listings (IEC webstore / BSI)](https://webstore.iec.ch/en/publication/26771)
- **Not verified:** IEC page not opened; no STI threshold verified. SPL-above-ambient margin for BGM/paging also not sourced.

### SPT-PA-04 — KSA mosque external loudspeakers: adhan/iqama only, max one-third volume

- **System:** `public_address` · **Confidence:** local · **Severity:** critical_review
- **Standard:** Saudi Ministry of Islamic Affairs circular (late May 2021) · **Saudi overlay:** Saudi Ministry of Islamic Affairs directive
- **Applies when:** Mosque PA systems in Saudi Arabia with external (minaret) loudspeakers.
- **Requirement:** Use of loudspeakers limited mainly to the call to prayer (and iqama) rather than broadcasting full sermons; loudspeakers should be set at no more than one-third of their maximum volume.
- **Calculation:** Provide separate internal/external zones with independent volume control so external zone can be limited.
- **Source read (secondary):** [Al Jazeera, 'Saudi minister defends volume limit on mosque loudspeakers' (1 June 2021)](https://www.aljazeera.com/news/2021/6/1/saudi-minister-defends-volume-limit-on-mosque-loudspeakers)
- **Not verified:** News report of the circular; circular text not seen; current status after 2021 not checked. The zoning 'calculation' is a design implication, not part of the directive.

## Research notes

### ELV & Security part 1: draft rules (elv1.json)

These are draft rules for engineer review. None of them is approved. 38 rules in total.

#### intrusion_detection (SPT-ID-01..06)
- **Standards:** EN 50131-1 (system requirements, notification Table 10/11), EN 50131-2-2:2021 (PIR detectors; I read the primary preview), EN 50131-6:2017+A1:2021 (power supplies), EN 50136-1 (ATS categories), PD 6662:2017 / BS 8243 (UK), NFPA 731 (US).
- **Saudi:** No Saudi overlay found. Aramco or HCIS site directives may override.
- **Gaps:**
  - The standby times (12 h for G1/2; 30 h or 60 h for G3, depending on ARC reporting) come only from a PSU datasheet. The Grade 4 value is unknown.
  - The ATS category each grade needs (EN 50131-1 Table 10) was not found.
  - Environmental class temperature ranges were not found.
  - The detector coverage and spacing rule must come from the certified pattern of the chosen detector.
  - Nothing usable was found for NFPA 731 secondary power (a 24 h to 4 h change was proposed; outcome unknown).

#### perimeter_protection (SPT-PP-01..07)
- **Standards:** UFC 4-022-03 (2013; primary, clear zones and double fence), VA guide spec 28 31 00 (Pd ≥95%, false/nuisance alarm rates, zone lengths: fence 100 m, buried ≤200 m, microwave ≤457 m, taut-wire 61 m sections), NPSA/CPNI PIDS guidance.
- **Saudi:** Saudi Aramco SAES-O-201/205 and HCIS SEC-02 (fencing) and SEC-05 (integrated security) govern regulated sites. No public text could be read, so SPT-PP-07 is a placeholder.
- **Gaps:**
  - Aramco/HCIS Pd, nuisance alarm rate, zone length and clear-zone values.
  - NPSA PIDS zone and performance values.
  - The UFC 9 m / 6 m clear zones are an *example*, not a minimum.

#### vehicle_access_anpr (SPT-VA-01..05)
- **Standards:** Axis LPR white paper 2021 (total angle <30°; plate width 75 px minimum, 100–150 px typical; angle formula), ASTM F2656 (M = 6,800 kg truck; P1 ≤1 m, P2 1.01–7 m, P3 7.01–30 m; from a secondary source), IWA 14-1 / PAS 68 (not directly comparable), bollard spacing 40–60 in centre-to-centre (practice).
- **Saudi:** Saudi plate size differs from the EU plate the pixel figures assume. Confirm pixel targets with the LPR vendor.
- **Gaps:**
  - The ASTM F2656, IWA 14-1 and PAS 68 texts were not opened.
  - No sourced pixels-per-character figure.
  - Safety-loop size and distance from the barrier arm are not sourced (manufacturer manuals only).
  - Per-space parking guidance sensor practice: nothing authoritative found.

#### psim (SPT-PS-01..04)
- **Standards:** ISO 11064-3/-4/-5 (control-room layout, workstations, displays), EN IEC 62676-4:2025 (control-room section), NPSA *Human factors in CCTV control rooms*, EN 81-28 Annex B (lift-alarm reception: acknowledge ≤5 min, rescue ≤1 h; informative).
- **Saudi:** SAES-O-205 §6.8–6.9 (SCC UPS and recording) could not be obtained.
- **Gaps:** This is the weakest system. No values were verified for:
  - viewing distance or angle to the video wall
  - character height
  - screens per operator
  - SCC UPS autonomy
  - voice/event recording retention

#### nurse_call (SPT-NC-01..07)
- **Standards:** HTM 08-03 (2013; primary): red ceiling pull cord with two 50 mm bangles; over-door lamp plus follow-the-light repeaters; staff emergency switch at the bedhead; blue "Cardiac Pull" switch where required; tone 500–1000 Hz with a priority order; reset only at the call location.
- **DIN VDE 0834** (via the ZVEI guide):
  - a call point at every bed and a corridor lamp outside every room
  - the pull cord ends 10–20 cm above the floor
  - emergency power within 15 s, lasting at least 1 h
  - faults reported within 30 s
  - supply ≤30 V AC or ≤60 V DC
- **FGI 2022:** Table 2.1-2 now lists only required locations, and staff-assist stations are no longer in it. Behavioural-health cords must be ≤6 in.
- **Saudi:** The MOH hospital design guide's nurse-call clauses were not found. The UAE DHA guideline reportedly says pull cords are "not acceptable", which conflicts with HTM. I did not open it; check it.
- **Gaps:**
  - UL 1069 requirements (paywalled).
  - The FGI per-room device table itself.
  - The HTM 08-03 per-location matrix (the ticks were lost in text extraction; read the PDF table).
  - ADA mounting heights.
  - The DIN VDE 0834:2026 changes.

#### intercom (SPT-IC-01..05)
- **Standards:**
  - IBC 1009.8: two-way communication at the elevator landing of accessible floors not at exit discharge, with exceptions.
  - CBC/IBC 1009.8.1: link to the fire command centre or central control point; automatic dial-out if that point is unattended; audible and visible signals; UL 2525; NFPA 72.
  - ASME A17.1-2016 2.27.1.1: alarm re-routed if not acknowledged within 45 s; no handset; no automated answering; line monitoring; separate intercom when the rise is ≥18 m.
  - EN 81-28:2018: 1 h emergency power including 15 min of voice; auto-test at least every 3 days; yellow and green pictograms; 35–65 dB(A); filtering rules.
- **Saudi:** SBC 201 is IBC-based and SBC 801 adopts NFPA 72, but the matching SBC clause numbers were not verified.
- **Gaps:**
  - EN 62820 (building intercom) and IP intercom PoE practice: nothing sourced.
  - NFPA 72 Chapter 24 clause numbers by edition (not opened).
  - Changes in EN 81-28:2022.

#### public_address (SPT-PA-01..04)
- **Standards:**
  - EAW spacing rule: spacing = k × (mounting height − ear height), with k = 1.5, 2.0 or 2.5 for 1.5, 3 or 6 dB variation.
  - Amplifier sizing: sum of taps ≤ amplifier rating (Harman), plus about 20% headroom (contractor practice).
  - IEC 60268-16:2020 for STI.
- **Saudi:** A 2021 Ministry of Islamic Affairs circular limits external mosque speakers mainly to the adhan and iqama, at no more than one-third of maximum volume. I have it from a news report only, and its current status is unverified.
- **Gaps:**
  - No sourced STI minimum for non-life-safety PA.
  - No sourced SPL-above-ambient margin.
  - The 20% headroom is a blog figure, not a standard.

#### Note on sources
- I read the text of HTM 08-03, EN 50131-2-2 (preview), UFC 4-022-03, the VA 28 31 00 spec, the Axis white paper, the ZVEI guide, the EAW note and the WA L&I clarification myself.
- The EN 81-28:2018 text came from a copy hosted by a third party (nobelcert.com), not from BSI or CEN.
- Where a rule's source_url could not be opened, its verification_note says so.

