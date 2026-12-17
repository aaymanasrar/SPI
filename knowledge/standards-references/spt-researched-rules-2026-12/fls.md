# Fire & Life Safety: researched draft rules (2026-12-15)

AI-researched from public sources. **Not approved, not verified against licensed standards.** Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.

## Rules

### SPT-VE-01 — Voice intelligibility acceptance per acoustically distinguishable space

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 72-2010 18.4.10 (ADS identification) and Annex D, D.2.4.1 (acceptability criteria); BS 5839-8 draft 2021 cl. 23.3; IEC 60268-16 (STI method) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Every ADS the designer identifies as requiring voice intelligibility (NFPA 72 18.4.10.1/18.4.10.2 require each ADS to be identified as requiring or not requiring intelligibility).
- **Requirement:** At least 90 percent of measurement locations in each ADS STI >= 0.45 (0.65 CIS) AND average STI >= 0.50 (0.70 CIS). BS 5839-8 draft: average STI of all measurement points 0.50 or greater; at least 90% of points >= 0.45.
- **Exceptions:** ADS designated as not requiring intelligibility (e.g. AHJ-agreed areas); NFPA annex notes bedrooms may be audibility-only by agreement; BS 5839-8: very reverberant/very noisy spaces where an alternative level is agreed and documented
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference; Draft BS 5839-8:2021 for public comment (BSI, 2021-12-21), hosted by ISCVE](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Values read in NFPA 72-2010 Annex D, which is an informative annex (not mandatory text) in that edition; confirm whether the edition adopted under SBC 801 makes it mandatory. BS text is a 2021 consultation draft, not the published BS 5839-8:2023.

### SPT-VE-02 — Audibility of public-mode alarm/alert signals above ambient

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 18.4.3.1 (2019+ editions: 18.4.4.1) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Audible public-mode signals (alert tone preceding voice message) in areas served by the system.
- **Requirement:** At least 15 dB above the average ambient sound level or 5 dB above the maximum sound level having a duration of at least 60 seconds, whichever is greater, measured 5 ft (1.5 m) above the floor, dBA.
- **Calculation:** Required SPL at listener = max(L_avg_ambient + 15, L_max60s + 5) dBA; size speaker tap from SPL at 1 m minus distance loss (~6 dB per doubling of distance).
- **Exceptions:** Reduced or eliminated where approved by AHJ and visible signalling is provided (18.4.3.2); Elevator cars may use private-mode criteria (18.4.3.3)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Clause text read in the 2010 edition; numbering differs in 2019/2022/2025 editions (e.g. 18.4.3.1 became 18.4.4.1). Current edition text not opened.

### SPT-VE-03 — Maximum sound pressure level

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 18.4.1.2; BS 5839-8 draft 2021 cl. 22.1 d) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** All audible notification appliances operating together with ambient noise.
- **Requirement:** NFPA 72: total SPL (ambient + all appliances) shall not exceed 110 dBA at the minimum hearing distance. BS 5839-8 draft: at any normally accessible point, no greater than 120 dBA.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference; Draft BS 5839-8:2021 for public comment (BSI, 2021-12-21), hosted by ISCVE](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Clause text read in the 2010 edition; numbering differs in 2019/2022/2025 editions (e.g. 18.4.3.1 became 18.4.4.1). Current edition text not opened. NFPA and BS limits differ; use the one for the design basis adopted.

### SPT-VE-04 — Secondary power (battery) duration for voice evacuation

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 10.5.6.3.1(1) and (2) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** In-building fire emergency voice/alarm communication system secondary power supply.
- **Requirement:** Operate under quiescent load for a minimum of 24 hours, then operate the system during a fire or other emergency for 15 minutes at maximum connected load. Battery calculations shall include a 20 percent safety margin to the calculated amp-hour rating.
- **Calculation:** Ah_required = 1.2 x (I_quiescent x 24 h + I_alarm_max x 0.25 h) (NFPA basis).
- **Exceptions:** Non-voice fire alarm: 24 h + 5 min alarm (10.5.6.3.1)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Clause text read in the 2010 edition; numbering differs in 2019/2022/2025 editions (e.g. 18.4.3.1 became 18.4.4.1). Current edition text not opened. 2025 draft renumbers this into Chapter 4 (4.5.6.x) per NFPA committee report.

### SPT-VE-05 — Standby battery duration - BS 5839-8 basis

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** critical_review
- **Standard:** BS 5839-8 (draft 2021) cl. 27.3.5 and Annex C
- **Applies when:** Projects designed to BS 5839-8 / EN 54 basis instead of NFPA 72.
- **Requirement:** Standby batteries: at least 24 h operation, then capacity to broadcast an evacuate message in all alarm zones for at least 30 min; extend the 30 min by an agreed margin where total evacuation time is likely to exceed 20 min; with an automatically started standby generator serving the VAS: at least 6 h then 30 min evacuate broadcast.
- **Calculation:** Cmin = 1.25 x [(D1 x T1 x I1) + (D2 x T2 x I2)] (Annex C, VRLA at 20 C); T1 = 24 h, T2 = 0.5 h normally; amplifier efficiency ~50% class AB, ~80% class D where unknown.
- **Source read (primary):** [Draft BS 5839-8:2021 for public comment (BSI, 2021-12-21), hosted by ISCVE](https://iscve.org.uk/wp-content/uploads/BS-5839-8-PUBLIC-CONSULTATION-.pdf)
- **Not verified:** Read in the 2021 public-consultation draft, not the published BS 5839-8:2023; clause numbers and values could have changed at publication.

### SPT-VE-06 — Amplifier rated power margin over loudspeaker load

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** critical_review
- **Standard:** BS 5839-8 (draft 2021) cl. 17.4
- **Applies when:** Sizing each voice alarm power amplifier/channel.
- **Requirement:** The amplifier's rated power output should be at least 20% greater than the initial design for the loudspeaker load.
- **Calculation:** P_amp_min = 1.2 x sum(loudspeaker tap watts on the circuit/zone). Example in Gent guide: 12x1.5 W + 5x3 W + 1x6 W = 39 W; +20% = 47 W.
- **Exceptions:** Additional spare capacity for future expansion is a specification choice, not part of this rule
- **Source read (primary):** [Draft BS 5839-8:2021 for public comment (BSI, 2021-12-21), hosted by ISCVE; Gent by Honeywell VA Design Guide (GEN085, 2016)](https://iscve.org.uk/wp-content/uploads/BS-5839-8-PUBLIC-CONSULTATION-.pdf)
- **Not verified:** Draft BS text; published 2023 text not opened. Gent guide (secondary) gives the same +20% rule as practice.

### SPT-VE-07 — Loudspeaker spacing in simple acoustic spaces (prescriptive route)

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** critical_review
- **Standard:** BS 5839-8 (draft 2021) cl. 15.1 a)/b) and 3.23 (simple acoustic space)
- **Applies when:** Simple acoustic space as defined in BS 5839-8 (includes reference ambient noise level less than 65 dBA; other definition criteria not fully transcribed).
- **Requirement:** Distance between loudspeaker centres not greater than 6 m (unidirectional) / 12 m (bi-directional); unobstructed distance loudspeaker to any listener not greater than 4.5 m (unidirectional) / 7.5 m (bi-directional); voice message SPL greater than 70 dB LAeq measured over >= 10 s or message length.
- **Calculation:** Ceiling speaker count (grid) ~ ceil(L/6) x ceil(W/6) for unidirectional ceiling speakers.
- **Exceptions:** Non-simple acoustic spaces need acoustic design/assessment by a specialist
- **Source read (primary):** [Draft BS 5839-8:2021 for public comment (BSI, 2021-12-21), hosted by ISCVE; Gent VA Design Guide (states ceiling loudspeakers max 6 m spacing at 3 m ceiling height to comply with BS 5839-8:2013)](https://iscve.org.uk/wp-content/uploads/BS-5839-8-PUBLIC-CONSULTATION-.pdf)
- **Not verified:** Draft 2021 text; full definition of 'simple acoustic space' not transcribed; published 2023 text not verified. Not an NFPA 72 requirement.

### SPT-VE-08 — Pathway survivability for partial evacuation / relocation

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 24.3.5.4.1 and 12.4.3 (2025: 24.3.14) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** In-building fire emergency voice/alarm systems employing relocation or partial (phased) evacuation.
- **Requirement:** Level 2 or Level 3 pathway survivability required. Level 2 = 2-hour fire-rated circuit integrity (CI) cable, 2-hour fire-rated cable system, 2-hour fire-rated enclosure/protected area, or AHJ-approved 2-hour alternative. Level 3 = Level 2 pathways in buildings fully sprinklered.
- **Exceptions:** Systems not using relocation/partial evacuation: Level 0, 1, 2 or 3 permitted (24.3.5.4.2)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Clause text read in the 2010 edition; numbering differs in 2019/2022/2025 editions (e.g. 18.4.3.1 became 18.4.4.1). Current edition text not opened. Level 3 definition partially transcribed.

### SPT-VE-09 — Fire-resisting cable category (BS basis)

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** critical_review
- **Standard:** BS 5839-8 (draft 2021) cl. 28.4-28.7
- **Applies when:** Critical signal paths of a voice alarm system designed to BS 5839-8.
- **Requirement:** At least standard fire-resisting cable (PH30 to BS EN 50200 + 30 min BS EN 50200 Annex E). Enhanced fire-resisting cable (PH120 to BS EN 50200 + 120 min BS 8434-2) in: unsprinklered buildings evacuated in four or more phases; unsprinklered buildings > 30 m height; unsprinklered sites where remote-area cables could be affected while people remain; or where the fire risk assessment requires.
- **Exceptions:** Networked systems where each self-contained VAS serves parts evacuated in fewer than four phases (network may still need enhanced cable)
- **Source read (primary):** [Draft BS 5839-8:2021 for public comment (BSI, 2021-12-21), hosted by ISCVE](https://iscve.org.uk/wp-content/uploads/BS-5839-8-PUBLIC-CONSULTATION-.pdf)
- **Not verified:** Draft 2021 text, published 2023 edition not opened.

### SPT-VE-10 — Interleaved loudspeaker circuits in large public spaces

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** critical_review
- **Standard:** BS 5839-8 (draft 2021) cl. 12.2.3, 12.2.4
- **Applies when:** Uncompartmented public space in buildings accommodating the public in large numbers.
- **Requirement:** Multiple loudspeaker circuits where the space is greater than 4 000 m2 or designed for more than 500 members of the public; adjacent loudspeakers on different circuits (or protected loop); not more than half the coverage lost on a single open/short circuit fault; circuits not in a common cable sheath.
- **Calculation:** Minimum 2 circuits (A/B) per such space; BOQ cable runs doubled accordingly.
- **Source read (primary):** [Draft BS 5839-8:2021 for public comment (BSI, 2021-12-21), hosted by ISCVE](https://iscve.org.uk/wp-content/uploads/BS-5839-8-PUBLIC-CONSULTATION-.pdf)
- **Not verified:** Draft 2021 text; not an NFPA 72 requirement.

### SPT-VE-11 — Stairway speakers on separate manual-paging zone; selective/all-call paging

- **System:** `voice_evacuation` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 24.4.1.8.1, 24.4.1.8.3 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Systems used for relocation or partial evacuation.
- **Requirement:** Manual voice transmission selectively to one or more zones or all-call; where provided, speakers in each enclosed stairway shall be connected to a separate notification zone for manual paging only.
- **Calculation:** Add one stair paging zone per enclosed stair to the zone count / amplifier channel schedule.
- **Exceptions:** Systems not used for relocation/partial evacuation
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Clause text read in the 2010 edition; numbering differs in 2019/2022/2025 editions (e.g. 18.4.3.1 became 18.4.4.1). Current edition text not opened.

### SPT-WF-01 — Max protection area per standard spray sprinkler by hazard

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 13-2010 Tables 8.6.2.2.1(a)-(d), 8.6.2.2.2 (2022/2025: Tables 10.2.4.2.1(a)-(d)) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Standard pendent/upright spray sprinklers.
- **Requirement:** Light hazard: 225 ft2 (20.9 m2) hydraulically calculated, noncombustible or combustible unobstructed; 200 ft2 (18.6 m2) pipe schedule; 168 ft2 combustible obstructed; 130 ft2 combustible members <3 ft o.c. Ordinary hazard: 130 ft2 (12.1 m2). Extra hazard: 90 ft2 (8.4 m2) pipe schedule; 100 ft2 (9.3 m2) hydraulic density >=0.25 gpm/ft2; 130 ft2 hydraulic density <0.25. High-piled storage: 100 ft2 (density >=0.25) / 130 ft2 (<0.25). In any case max 225 ft2 (21 m2).
- **Calculation:** N_sprinklers >= ceil(room_area / max_area_per_sprinkler), then check spacing and wall distance.
- **Exceptions:** Small rooms (3.3.17): area per sprinkler = room area / number of sprinklers; Extended coverage, residential, ESFR, CMSA sprinklers have their own tables/listings
- **Source read (primary):** [Public.Resource.Org copy of NFPA 13-2010 (Installation of Sprinkler Systems); LADBS NFPA 13 (2025) plan check correction sheet](https://archive.org/download/gov.law.nfpa.13.2010/gov.law.nfpa.13.2010.pdf)
- **Not verified:** Values read in 2010 edition; LADBS checklist confirms OH 130 ft2 and 15 ft in 2025 edition table numbering 10.2.4.2.1; other values in current edition not re-checked.

### SPT-WF-02 — Max spacing between sprinklers and to walls

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 13-2010 8.6.3.1, 8.6.3.2.1, Tables 8.6.2.2.1(a)-(d) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Standard pendent/upright spray sprinklers.
- **Requirement:** Max distance between sprinklers: 15 ft (4.6 m) light and ordinary hazard; 12 ft (3.7 m) extra hazard (pipe schedule or density >=0.25) and high-piled storage density >=0.25 (12 ft 6 in where structural bays up to 25 ft wide); 15 ft for extra hazard/storage with density <0.25. Distance to walls shall not exceed one-half the allowable distance between sprinklers, measured perpendicular.
- **Calculation:** Per direction: n >= ceil(L / S_max) where first/last sprinkler <= S_max/2 from wall.
- **Exceptions:** Small rooms: up to 9 ft from any single wall (8.6.3.2.4); Angled/irregular walls: any floor point within 0.75 x S_max (8.6.3.2.3)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 13-2010 (Installation of Sprinkler Systems)](https://archive.org/download/gov.law.nfpa.13.2010/gov.law.nfpa.13.2010.pdf)
- **Not verified:** 2010 edition; renumbered to Chapter 10 in 2019+.

### SPT-WF-03 — Minimum distances: wall and between sprinklers

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 13-2010 8.6.3.3, 8.6.3.4.1 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Standard pendent/upright spray sprinklers.
- **Requirement:** Sprinklers a minimum of 4 in. (102 mm) from a wall; spaced not less than 6 ft (1.8 m) on center.
- **Exceptions:** Closer than 6 ft permitted with baffles or per 8.6.3.4.2-8.6.3.4.4 (in-rack, etc.)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 13-2010 (Installation of Sprinkler Systems); LADBS NFPA 13 (2025) plan check correction sheet (item 32, 10.2.6.4.2 baffles)](https://archive.org/download/gov.law.nfpa.13.2010/gov.law.nfpa.13.2010.pdf)
- **Not verified:** 2010 edition.

### SPT-WF-04 — Max floor area per sprinkler system riser

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 13-2010 8.2.1 (2025: 4.4.1) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Floor area on any one floor served by one sprinkler system riser or combined riser.
- **Requirement:** Light hazard 52,000 ft2 (4831 m2); ordinary hazard 52,000 ft2 (4831 m2); extra hazard pipe schedule 25,000 ft2 (2323 m2), hydraulically calculated 40,000 ft2 (3716 m2); high-piled storage 40,000 ft2 (3716 m2).
- **Calculation:** N_risers_per_floor >= ceil(floor_area / limit).
- **Exceptions:** Mezzanine area not included (8.2.2)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 13-2010 (Installation of Sprinkler Systems); LADBS NFPA 13 (2025) checklist items 66-67](https://archive.org/download/gov.law.nfpa.13.2010/gov.law.nfpa.13.2010.pdf)
- **Not verified:** Values match in 2010 text and LADBS 2025 checklist.

### SPT-WF-05 — Hose stream allowance and water supply duration

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 13-2010 Table 11.2.3.1.2 (2025: Table 19.2.3.1.2) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Hydraulically calculated sprinkler systems - water supply / tank sizing.
- **Requirement:** Light hazard: total inside+outside hose 100 gpm (379 L/min), duration 30 min. Ordinary hazard: 250 gpm (946 L/min), 60-90 min. Extra hazard: 500 gpm (1893 L/min), 90-120 min. Inside hose 0, 50 or 100 gpm.
- **Calculation:** Tank volume >= (sprinkler demand gpm + hose allowance gpm) x duration min.
- **Exceptions:** Storage occupancies use Chapters 12-20 tables
- **Source read (primary):** [Public.Resource.Org copy of NFPA 13-2010 (Installation of Sprinkler Systems); LADBS NFPA 13 (2025) checklist items 51-52](https://archive.org/download/gov.law.nfpa.13.2010/gov.law.nfpa.13.2010.pdf)
- **Not verified:** Design density/area curve values (Figure 11.2.3.1.1) are a graph and were not extracted; not included.

### SPT-WF-06 — Class I standpipe hose connection locations

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 14-2003 7.3.1, 7.3.2, 7.3.2.2, 7.3.2.3 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Class I (2-1/2 in.) and Class III standpipe systems.
- **Requirement:** 2-1/2 in. hose connections at each intermediate landing between floor levels in every required exit stairway; each side of horizontal exits; exit passageway entrances; highest landing/roof; plus one at the hydraulically most remote point for testing. Additional connections where most remote point exceeds 150 ft (45.7 m) travel (nonsprinklered) or 200 ft (61 m) (sprinklered) from an exit with a hose connection, where required by AHJ. Mounted 3 ft (0.9 m) to 5 ft (1.5 m) above floor.
- **Calculation:** Count = stairs x landings + horizontal exits x 2 + roof + 1 test + travel-distance extras.
- **Exceptions:** Main floor landings permitted where approved by AHJ (7.3.2.1); LADBS/IBC 905.4 uses floor landings and 150 ft rule - local amendment
- **Source read (primary):** [Public.Resource.Org copy of NFPA 14-2003 (Installation of Standpipe and Hose Systems); LADBS NFPA 14 (2024) plan check correction sheet](https://archive.org/download/gov.law.nfpa.14.2003/gov.law.nfpa.14.2003.pdf)
- **Not verified:** 2003 edition; current NFPA 14 edition uses main floor landings by default - verify edition adopted under SBC 801.

### SPT-WF-07 — Class II hose station coverage

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 14-2003 7.3.3 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Class II (1-1/2 in. occupant hose) systems.
- **Requirement:** All portions of each floor within 130 ft (39.7 m) of a hose connection with 1-1/2 in. hose, or 120 ft (36.6 m) with hose smaller than 1-1/2 in., measured along path of travel.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 14-2003 (Installation of Standpipe and Hose Systems)](https://archive.org/download/gov.law.nfpa.14.2003/gov.law.nfpa.14.2003.pdf)
- **Not verified:** 2003 edition.

### SPT-WF-08 — Standpipe flow, residual pressure and pressure limits

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 14-2003 7.8.1.1, 7.10.1.1.1-7.10.1.1.3, 7.6.1; NFPA 14-2024 10.2.6.1/10.6.1.1.1 per LADBS · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Hydraulically designed Class I/III standpipes.
- **Requirement:** 500 gpm (1893 L/min) for the most remote standpipe; 250 gpm (946 L/min) per additional standpipe; total not to exceed 1250 gpm (4731 L/min), or 1000 gpm (3785 L/min) for buildings sprinklered throughout. Residual 100 psi (6.9 bar) at most remote 2-1/2 in. outlet; 65 psi (4.5 bar) at most remote 1-1/2 in. station. Pressure-regulating device where outlet static exceeds 175 psi (12.1 bar). Class I/III standpipes at least 4 in. (100 mm).
- **Calculation:** Q_total = 500 + 250 x (n_standpipes - 1), capped at 1000 (sprinklered) / 1250 gpm.
- **Exceptions:** Horizontal standpipe with 3+ connections on a floor: 750 gpm (7.10.1.1.2)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 14-2003 (Installation of Standpipe and Hose Systems); LADBS NFPA 14 (2024) checklist item 29](https://archive.org/download/gov.law.nfpa.14.2003/gov.law.nfpa.14.2003.pdf)
- **Not verified:** 2003 values; LADBS 2024 checklist confirms 250 gpm/1000 gpm/100 psi/175 psi.

### SPT-WF-09 — Fire pump performance points

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 20-2016 4.9.1, 6.2.1, 6.2.2 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Centrifugal fire pump selection.
- **Requirement:** Greatest single fire-protection demand <= 150% of pump rated flow; pump shall furnish not less than 150% of rated capacity at not less than 65% of total rated head; shutoff (churn) head shall not exceed 140% of rated head. Rated net pressure 40 psi (2.7 bar) or more; ratings over 5000 gpm subject to individual review.
- **Calculation:** Rated_flow >= max_system_demand / 1.5; check pump curve: H(150%) >= 0.65 x H_rated, H(0) <= 1.40 x H_rated.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 20-2016 (Installation of Stationary Pumps for Fire Protection)](https://archive.org/download/gov.law.nfpa.20.2016/gov.law.nfpa.20.2016.pdf)
- **Not verified:** 2016 edition; standard capacity list (Table 4.9.2) not transcribed.

### SPT-WF-10 — Jockey (pressure maintenance) pump sizing

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 20-2016 4.26.1-4.26.4, A.4.26.2.1 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Pressure-actuated fire pump installations.
- **Requirement:** Means to maintain system pressure required (jockey pump or other approved means, not the main fire pump). Sized to replenish pressure due to allowable leakage and normal drops; rated capacity not less than normal leakage rate. Annex guideline: make up allowable leakage in 10 minutes or 1 gpm (3.8 L/min), whichever is larger; for aboveground-only systems flow less than a single sprinkler.
- **Exceptions:** Annex guidance is advisory, not mandatory
- **Source read (primary):** [Public.Resource.Org copy of NFPA 20-2016 (Installation of Stationary Pumps for Fire Protection)](https://archive.org/download/gov.law.nfpa.20.2016/gov.law.nfpa.20.2016.pdf)
- **Not verified:** The commonly quoted '1% of main pump flow' and '+10 psi above main pump start' are practitioner rules (CSE magazine), not code; not included as values.

### SPT-CA-01 — Minimum design concentration safety factor

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 2001-2004 5.4.2.3-5.4.2.5, 5.4.3.3 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Total flooding clean agent design concentration.
- **Requirement:** Class B fuel or manually-actuated-only system: extinguishing (cup-burner) concentration x 1.3. Class A surface fire: listed extinguishing concentration x 1.2. Class C: at least that for Class A (2004). Inerting: inerting concentration x 1.1.
- **Calculation:** C_design = C_ext x SF (SF 1.2 A, 1.3 B; later editions SF 1.35 for Class C per CSE magazine).
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems); CSE magazine 'Selecting the correct clean agent suppression system'](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** 2004 edition read. Later editions (per CSE magazine, secondary) apply 1.35 to Class C. Task brief's 'x1.3 Class A' matches ISO 14520 practice, not NFPA 2001-2004 (which says 1.2); ISO 14520 text not opened.

### SPT-CA-02 — Halocarbon agent quantity formula

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 2001-2004 5.5.1 (Eq. 3.1) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Halocarbon total flooding (FM-200/HFC-227ea, FK-5-1-12, HFC-125 etc.).
- **Requirement:** W = (V / S) x [C / (100 - C)]; W agent mass (kg), V net hazard volume (m3, gross minus impervious fixed structures), S specific vapour volume at minimum anticipated temperature t (m3/kg, S = k1 + k2 x t with agent constants), C design concentration (vol %).
- **Calculation:** W = V/S x C/(100-C). Includes allowance for normal leakage from a tight enclosure (5.5.1.1). Apply altitude correction and design factors (tee count etc., 5.5.3).
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems)](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** Equation verified in 2004 edition; k1/k2 agent constants not transcribed - take from NFPA 2001 tables/agent listing.

### SPT-CA-03 — Inert gas agent quantity formula

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 2001-2004 5.5.2 (Eq. 3.2-3.4) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Inert gas total flooding (IG-541, IG-55, IG-01, IG-100).
- **Requirement:** X = 2.303 x (Vs / s) x log10[100 / (100 - C)]; X = volume of inert gas at 21 C/1.013 bar per volume of hazard (m3/m3). Alternative SI: X = 2.303 x [294.4 / (273 + t)] x log10[100/(100 - C)].
- **Calculation:** Agent volume = X x V_net.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems)](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** Equation text partly garbled in PDF extraction; structure confirmed against Eq. 3.4 layout. Verify against current edition.

### SPT-CA-04 — Discharge time

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 2001-2004 5.7.1.2.1-5.7.1.2.3 (2018: 9.9.2.x; 2025: 7.5.1.x) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Total flooding systems.
- **Requirement:** Halocarbon: discharge time to achieve 95% of minimum design concentration shall not exceed 10 seconds. Inert gas (2004): shall not exceed 60 seconds. Discharge period = time to discharge 95% of agent mass at 21 C. Search results indicate 2025 edition: inert 60 s for Class B hazards, 120 s for other hazards.
- **Exceptions:** Or as otherwise required by the AHJ
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems)](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** 2004 values read in primary. 2025 inert 60/120 s split seen only in a search-engine summary of a preview copy; not opened.

### SPT-CA-05 — Hold (retention) time and room integrity test

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 2001-2004 5.6, 6.7.2.3, Annex C; SFPE FPE Extra article on clean agent enclosure design · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Every total flooding enclosure.
- **Requirement:** Design concentration must be maintained for the specified period to allow response by trained personnel (5.6). SFPE article: 'NFPA 2001 requires a hold time of 10 minutes or a time period to allow for response by trained personnel'; final concentration at top of protected equipment not less than 85% of design concentration. Enclosure must be tested (door fan per Annex C) with quantitative results recorded (6.7.2.3).
- **Calculation:** Include door-fan integrity test per enclosure in BOQ/commissioning.
- **Source read (secondary):** [SFPE FPE Extra article "Clean Agent Enclosure Design"; Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems)](https://sfpe.connectedcommunity.org/publications/fpeextra/etarchives3/fpeetissue74)
- **Not verified:** 10-minute figure and 85% criterion from SFPE article (secondary); 2004 primary text gives no fixed minutes in 5.6. Current edition clause not opened.

### SPT-CA-06 — Occupied space exposure limits

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 2001-2004 1.5.1.2.1, Table 1.5.1.2.1(a), 1.5.1.3 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Normally occupied or occupiable protected spaces.
- **Requirement:** Halocarbon: design up to NOAEL permitted in normally occupied spaces; exposure max 5 min. NOAEL/LOAEL (2004 table): HFC-227ea 9.0%/>10.5%; FK-5-1-12 10.0%/>10.0%; HFC-125 7.5%/10.0%; HFC-23 30%/>50%. Inert gas: <43% (O2 12%) with exposure limited to 5 min; 43-52% (O2 12-10%) limited to 3 min; 52-62% only normally unoccupied with exposure <30 s; >62% unoccupied only.
- **Exceptions:** Above NOAEL permitted with PBPK exposure-time tables and approved egress analysis
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems); CSE magazine (later editions: HFC-227ea 10.5%, HFC-125 11.5% via PBPK)](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** Table values from 2004; later editions revised limits (CSE magazine, secondary).

### SPT-CA-07 — Pre-discharge alarm, time delay and abort switch

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 2001-2004 4.3.5.2, 4.3.5.3, 4.3.5.6.1 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** All clean agent total flooding systems.
- **Requirement:** Audible and visual pre-discharge alarms within the protected area; pre-discharge alarm and time delay sufficient to allow evacuation. Abort switches, where provided: inside protected area near the egress, dead-man (constant pressure) type, overridden by manual release, give audible and visual impairment indication. Warning/instruction signs at entrances and inside.
- **Calculation:** BOQ per room: >=1 audible+visual pre-discharge device, >=1 manual release, abort switch (if specified) at each exit, warning signs at each entrance.
- **Exceptions:** Time delay may be eliminated for fast-growth fire hazards where delay increases threat (4.3.5.6.1)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems)](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** No fixed delay seconds in the code; 30 s is common practice but not sourced here.

### SPT-CA-08 — Manual release

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 2001-2004 4.3.3.5-4.3.3.7 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** All clean agent systems.
- **Requirement:** Means of manual release required (mechanical, or electrical where battery is monitored); distinct appearance; pull not more than 40 lb (178 N), movement not more than 14 in. (356 mm); at least one manual control not more than 4 ft (1.2 m) above floor.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems)](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** 2004 edition.

### SPT-CA-09 — Reserve agent supply

- **System:** `clean_agent_suppression` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 2001-2004 4.1.1.2, 4.1.1.3 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Where the AHJ requires reserve or uninterrupted protection.
- **Requirement:** Reserve = as many multiples of primary supply as AHJ considers necessary; where uninterrupted protection is required, primary and reserve permanently connected with easy changeover.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 2001-2004 (Clean Agent Fire Extinguishing Systems)](https://ia800503.us.archive.org/18/items/gov.law.nfpa.2001.2004/gov.law.nfpa.2001.2004.pdf)
- **Not verified:** Whether Saudi Civil Defence routinely requires 100% reserve not verified.

### SPT-GD-01 — Detector elevation by gas density

- **System:** `gas_flame_detection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60079-29-2 (IS/IEC 60079-29-2:2007) 8.2.1; current IEC 60079-29-2:2015
- **Applies when:** Fixed flammable gas detectors in buildings/enclosures.
- **Requirement:** Sensors should be sited above the level of ventilation openings and close to the ceiling for gases lighter than air, and below the ventilation openings and close to the floor for gases heavier than air. Heavier-than-air gases accumulate in cellars, pits and trenches; lighter-than-air gases in overhead cavities.
- **Calculation:** Relative density = M/29 (air ~29). <1 lighter, >1 heavier.
- **Exceptions:** Final locations by gas-dispersion/area-classification study recorded in a safety dossier (8.2)
- **Source read (primary):** [IS/IEC 60079-29-2:2007 (Indian adoption of IEC 60079-29-2 Ed.1), Public.Resource.Org](https://law.resource.org/pub/in/bis/S05/is.iec.60079.29.2.2007.pdf)
- **Not verified:** Standard uses 'should' (recommended practice). Ed.1 2007 read; Ed.2 2015 text not opened. No mm mounting heights are given in the text read.

### SPT-GD-02 — Gases of similar density to air

- **System:** `gas_flame_detection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60079-29-2:2007 (relative density discussion, Clause 4/5)
- **Applies when:** Gases with relative density 0.8-1.2 (e.g. CO, H2S, HCN, ethane, ethylene, acetylene per the standard).
- **Requirement:** Gases with relative density between 0.8 and 1.2 can generally be considered as having a similar density to air and capable of propagating in all directions; hot releases may rise initially even if relative density > 1.
- **Source read (primary):** [IS/IEC 60079-29-2:2007 (Indian adoption of IEC 60079-29-2 Ed.1), Public.Resource.Org](https://law.resource.org/pub/in/bis/S05/is.iec.60079.29.2.2007.pdf)
- **Not verified:** No specific mounting height for H2S given; Saudi Aramco SAES-J-505 not found publicly.

### SPT-GD-03 — Additional detectors at ventilation openings and per compartment

- **System:** `gas_flame_detection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60079-29-2:2007 8.2.1
- **Applies when:** Where ingress from an external source must be detected, or ceilings/floors are compartmentalized.
- **Requirement:** Sensors adjacent to ventilation openings to detect ingress, in addition to those for internal releases; if ceilings or floors are compartmentalized by equipment or obstructions, sensors in each compartment.
- **Calculation:** Detector count += n_ventilation_intakes (if ingress risk) + n_compartments not otherwise covered.
- **Source read (primary):** [IS/IEC 60079-29-2:2007 (Indian adoption of IEC 60079-29-2 Ed.1), Public.Resource.Org](https://law.resource.org/pub/in/bis/S05/is.iec.60079.29.2.2007.pdf)
- **Not verified:** Recommended practice ('should').

### SPT-GD-04 — Lowest practical flammable gas alarm setting

- **System:** `gas_flame_detection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60079-29-2:2007 (catalytic sensors clause, p.19)
- **Applies when:** Setting alarm levels on %LFL flammable gas detectors.
- **Requirement:** To prevent false alarms, alarm level should not be set below 5% LFL for methane, 10% LFL for propane and butane, and 20% LFL for gasoline vapours. Set point (or lowest set point) as low as possible commensurate with avoiding false alarms (8.9.3).
- **Source read (primary):** [IS/IEC 60079-29-2:2007 (Indian adoption of IEC 60079-29-2 Ed.1), Public.Resource.Org](https://law.resource.org/pub/in/bis/S05/is.iec.60079.29.2.2007.pdf)
- **Not verified:** Recommended practice; Ed.2 2015 values not checked.

### SPT-GD-05 — Typical two-stage flammable gas alarm setpoints 20%/40% LEL

- **System:** `gas_flame_detection` · **Confidence:** spec · **Severity:** warning
- **Standard:** Manufacturer default practice (Crowcon Flamgard Plus manual); not a code value
- **Applies when:** Fixed catalytic/IR flammable gas detectors with two alarm relays.
- **Requirement:** As standard, AL1 = 20% LEL and AL2 = 40% LEL.
- **Exceptions:** Project/client specification (e.g. Saudi Aramco SAES) or risk assessment overrides
- **Source read (secondary):** [Crowcon Flamgard Plus Manual Issue 8 (Apr 2018)](https://www.heatingandprocess.com/wp-content/uploads/2016/03/M07192-Flamgard-Plus-Manual-Issue-8-Apr-2018.pdf)
- **Not verified:** Factory default of one manufacturer; ISA TR84.00.07 and SAES-J-505 not accessed. H2S ppm setpoints not sourced.

### SPT-GD-06 — Flame detector quantity by field of view

- **System:** `gas_flame_detection` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 17.8.3.1.1, 17.8.3.1.2 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Radiant energy-sensing (UV/IR/multi-IR) flame detectors.
- **Requirement:** Employed consistent with listing/approval and the inverse square law (fire size vs distance). Quantity such that no point requiring detection is obstructed or outside the field of view of at least one detector.
- **Calculation:** Coverage from listed cone of vision (angle) and range for specified fire size/fuel; reduce range off-axis per manufacturer.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Clause text read in the 2010 edition; numbering differs in 2019/2022/2025 editions (e.g. 18.4.3.1 became 18.4.4.1). Current edition text not opened. No generic spacing distance exists in NFPA 72; values come from each product listing (e.g. FM 3260).

### SPT-GD-07 — Flame detector design basis must state fire size and fuel

- **System:** `gas_flame_detection` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 17.8.3.2.1-17.8.3.2.5 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Flame detector layout design.
- **Requirement:** Location/spacing from an engineering evaluation (fire size, fuel, sensitivity, field of view, distance, atmospheric absorption, extraneous radiation, purpose, response time); design shall specify size of flaming fire of given fuel; reduce distance or add detectors for off-axis fires and for fuels differing from listing test fuel; no intervening opaque obstructions.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (National Fire Alarm and Signaling Code), incorporated by reference](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Clause text read in the 2010 edition; numbering differs in 2019/2022/2025 editions (e.g. 18.4.3.1 became 18.4.4.1). Current edition text not opened.

### SPT-GD-08 — Gas detection power supply and fail-safe contacts

- **System:** `gas_flame_detection` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 60079-29-2:2007 8.7.3
- **Applies when:** Fixed gas detection systems.
- **Requirement:** Main power supply on a separate circuit with specially marked fuse used only for gas detection; failure detectable; emergency supply maintained until normal supply restored or monitoring no longer required; failure indication contacts closed in non-activated state (fail-safe) strongly recommended.
- **Calculation:** BOQ: dedicated fused supply/UPS for gas detection controller.
- **Source read (primary):** [IS/IEC 60079-29-2:2007 (Indian adoption of IEC 60079-29-2 Ed.1), Public.Resource.Org](https://law.resource.org/pub/in/bis/S05/is.iec.60079.29.2.2007.pdf)
- **Not verified:** Recommended practice; no battery duration stated.

### SPT-KS-01 — Manual actuation (pull station) location and height

- **System:** `kitchen_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** IFC 904.13.1 (2021) as quoted by Thornton FD; NFPA 96 / NFPA 17A (clause not opened) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Each commercial cooking hood suppression system.
- **Requirement:** Manual actuation device in a readily accessible, unobstructed location near a means of egress from the cooking area; minimum 10 ft and maximum 20 ft from the kitchen exhaust system(s); not more than 48 in. nor less than 42 in. above the floor; clearly identifying the hazard protected. Seattle FD: at least one per Type 1 hood.
- **Calculation:** BOQ: 1 manual pull station per hood system (per interconnected hood per Seattle checklist).
- **Exceptions:** Some local AHJs use different heights (Carlsbad <=4 ft, Seattle top <=5 ft historically); verify Civil Defence requirement
- **Source read (secondary):** [Thornton (CO) Fire Dept FPD #034 General Requirements for Commercial Cooking Fire Suppression Systems; Seattle Fire Marshal range hood inspection checklist (rev 09/30/2025)](https://www.thorntonco.gov/sites/default/files/2024-06/TFD-FPD%23034%20Gen%20Req%20for%20Com%20Cooking%20Fire%20Supres%20Syst%20REVISED.pdf)
- **Not verified:** IFC text quoted by AHJ documents; NFPA 96/17A original clauses not opened. SBC 801 equivalent section not checked.

### SPT-KS-02 — Automatic fuel and power shutoff interlock

- **System:** `kitchen_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** IFC 904.13 / NFPA 96 (as quoted by Thornton FD; Seattle FD acceptance test) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Actuation of any cooking equipment fire-extinguishing system.
- **Requirement:** All sources of fuel and electric power that produce heat to all equipment protected by the system shut down; gas appliances under the same ventilation equipment not requiring protection also shut down; shutdown devices require manual reset. Seattle acceptance test also checks make-up air shutdown and exhaust fan continues to run.
- **Calculation:** BOQ: gas solenoid/mechanical gas valve + electrical shunt-trip/contactor interlock per hood; FACP monitor module where building fire alarm exists.
- **Source read (secondary):** [Thornton FD FPD #034; Seattle Fire Marshal range hood inspection checklist](https://www.thorntonco.gov/sites/default/files/2024-06/TFD-FPD%23034%20Gen%20Req%20for%20Com%20Cooking%20Fire%20Supres%20Syst%20REVISED.pdf)
- **Not verified:** NFPA 96 clause numbers (10.4) not verified.

### SPT-KS-03 — Class K portable extinguisher travel distance

- **System:** `kitchen_suppression` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 10-2010 6.6.1-6.6.3 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Hazards with combustible cooking media (vegetable/animal oils and fats).
- **Requirement:** Class K extinguishers required; maximum travel distance shall not exceed 30 ft (9.15 m) from the hazard. Solid fuel cooking appliances with fire boxes <=5 ft3: at least a 2-A water-type or 1.6 gal (6 L) Class K wet chemical extinguisher. Placard near extinguisher (5.5.5.3).
- **Calculation:** N_K_ext >= number of 30 ft travel-distance zones covering fryers/cooking oil hazards (min 1).
- **Source read (primary):** [Public.Resource.Org copy of NFPA 10-2010 (Portable Fire Extinguishers); Seattle/Thornton AHJ checklists](https://archive.org/download/gov.law.nfpa.10.2010/gov.law.nfpa.10.2010.pdf)
- **Not verified:** 2010 edition; Class K size by fryer area (NFPA 10 later editions) not extracted.

### SPT-KS-04 — Wet chemical system listed to UL 300; nozzle coverage per listing

- **System:** `kitchen_suppression` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 17A (pre-engineered wet chemical), UL 300; NFPA 17A 7.3 (nozzle/appliance diagram) per Seattle checklist · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Pre-engineered wet chemical systems protecting hoods, ducts, plenums and cooking appliances.
- **Requirement:** System/agent tanks labelled UL 300; nozzle type, quantity and position per manufacturer's listed design manual for each appliance (no generic coverage value exists); appliances kept in position under nozzles (wheel stops/floor marks).
- **Calculation:** Nozzle count = sum over appliances of listed nozzles per appliance type/size + duct + plenum nozzles per manufacturer manual.
- **Source read (secondary):** [Seattle Fire Marshal range hood inspection checklist; Thornton FD FPD #034](https://www.seattle.gov/documents/Departments/Fire/Business/Range%20Hood%20SFD%20Inspector%20Checklist.pdf)
- **Not verified:** NFPA 17A/UL 300 texts not opened; coverage values are product-specific.

### SPT-KS-05 — Fryer separation from open flame appliances

- **System:** `kitchen_suppression` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 96 (as stated in Seattle FD checklist; clause not given) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Deep fat fryer adjacent to surface-flame cooking equipment.
- **Requirement:** At least 16 in. space between fryer and surface flames of adjacent cooking equipment, or a steel or tempered glass baffle at least 8 in. high.
- **Source read (secondary):** [Seattle Fire Marshal range hood inspection checklist](https://www.seattle.gov/documents/Departments/Fire/Business/Range%20Hood%20SFD%20Inspector%20Checklist.pdf)
- **Not verified:** Requirement as paraphrased by AHJ; NFPA 96 clause not opened.

### SPT-KS-06 — Interconnection with building fire alarm

- **System:** `kitchen_suppression` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IFC 904.3.5 / NFPA 72 (as stated in Thornton/Seattle AHJ documents) · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA standards; adopted edition and any Saudi amendments not verified
- **Applies when:** Buildings with a fire alarm system.
- **Requirement:** Kitchen suppression system shall be connected to/interconnected with the building fire alarm system; where no fire alarm, a visible indicator at the control head when activated (Seattle).
- **Calculation:** BOQ: 1 monitor/input module per hood system release circuit.
- **Source read (secondary):** [Thornton FD FPD #034; Seattle Fire Marshal range hood inspection checklist](https://www.thorntonco.gov/sites/default/files/2024-06/TFD-FPD%23034%20Gen%20Req%20for%20Com%20Cooking%20Fire%20Supres%20Syst%20REVISED.pdf)
- **Not verified:** Code clause numbers not verified.

## Research notes

### Fire & Life Safety: draft rule research notes (fls.json)

These are draft rules for engineer review. Most primary text comes from older NFPA editions that Public.Resource.Org has posted because they are incorporated by reference into law (archive.org): NFPA 13-2010, 14-2003, 20-2016, 72-2010, 2001-2004 and 10-2010. Clause numbers and some values have changed in the current editions. Check them against the editions adopted under SBC 801.

Saudi overlay: SBC 801 (Saudi Fire Code) is IFC-based and references the NFPA standards. I did not open the SBC 801 text, so the adopted editions, Saudi amendments and the Chapter 9 triggers for when sprinklers or voice systems are required are **not verified**.

#### voice_evacuation (SPT-VE-01..11)
- **Governing standards:** NFPA 72 Ch.18 (audibility, intelligibility, ADS), Ch.24 (ECS, relocation/partial evacuation, survivability), Ch.10 (secondary power) and Ch.12 (survivability levels). BS 5839-8 (UK/EN basis, read as the 2021 consultation draft). IEC 60268-16 (STI method).
- **Key values:**
  - STI: at least 90% of points ≥0.45, average ≥0.50. NFPA puts this in Annex D, which is informative in 2010.
  - Audibility: 15 dB above average ambient, or 5 dB above the maximum lasting 60 s.
  - Maximum level: 110 dBA (NFPA); 120 dBA (BS).
  - Battery, NFPA: 24 h standby + 15 min at maximum load, with a 20% Ah margin.
  - Battery, BS: 24 h + 30 min, with the Annex C formula.
  - Amplifier: rated output ≥1.2 × loudspeaker load (BS 17.4).
  - BS simple-space spacing: 6 m / 12 m.
  - Survivability: Level 2/3 for partial evacuation. Level 2 means 2-h CI cable.
  - BS cable: PH30 standard / PH120 enhanced.
  - BS circuits: interleaved for spaces >4000 m² or >500 people.
- **Gaps:**
  - Published BS 5839-8:2023 not read; the draft may differ.
  - EN 54-16 and EN 54-24 product requirements not sourced.
  - Text of the current NFPA 72 edition (2022/2025) not opened.
  - SBC 801 triggers for when voice evacuation is required not sourced.

#### gas_flame_detection (SPT-GD-01..08)
- **Governing standards:** IEC 60079-29-2 (read as the IS/IEC 2007 Ed.1 text; Ed.2 2015 is current). NFPA 72-2010 17.8 for flame detectors.
- **Key values:**
  - Placement by gas density: close to the ceiling above ventilation openings for lighter-than-air gases; close to the floor below them for heavier-than-air gases.
  - Relative density 0.8–1.2 counts as similar to air.
  - Minimum alarm settings: 5% LFL methane, 10% propane/butane, 20% gasoline.
  - 20%/40% LEL appears only as a manufacturer default (spec).
  - Flame detectors: no generic spacing. Quantity follows the listed field of view, the inverse-square law, and the specified fire size and fuel.
- **Saudi:** Saudi Aramco SAES-J-505 is not publicly accessible and was not found.
- **Gaps:**
  - No H2S alarm setpoints (ppm) sourced.
  - No numeric detector spacing or mounting heights (mm) in the text I read.
  - ISA TR84.00.07 not accessed.

#### water_firefighting (SPT-WF-01..10)
- **Governing standards:**
  - NFPA 13-2010, cross-checked against the LADBS NFPA 13-2025 plan-check sheet.
  - NFPA 14-2003, cross-checked against the LADBS NFPA 14-2024 sheet.
  - NFPA 20-2016.
- **Key values:**
  - Area per sprinkler: LH 225/200/168/130 ft² by construction type; OH 130 ft²; EH 90/100/130 ft²; maximum 225 ft² in any case.
  - Spacing: 15 ft (LH/OH), 12 ft (EH); wall distance ≤ S/2.
  - Minimums: 4 in from a wall; 6 ft between sprinklers.
  - Riser limit: 52,000 ft² (LH/OH).
  - Hose allowance and duration: 100 gpm/30 min (LH); 250 gpm/60–90 min (OH); 500 gpm/90–120 min (EH).
  - Standpipe flow: 500 + 250 gpm, capped at 1000 gpm (sprinklered) or 1250 gpm; 100 psi residual at 2½ in outlets, 65 psi at 1½ in stations; PRV above 175 psi.
  - Hose connections at stair landings; extra connections beyond 150/200 ft travel.
  - Fire pump: ≥65% of rated head at 150% of rated flow; churn ≤140%; jockey makes up leakage in 10 min or 1 gpm (annex guidance).
- **Gaps:**
  - Density/area curve values (a graph) not extracted.
  - NFPA 24 hydrant spacing/flow not sourced.
  - SBC 801 Ch.9 sprinkler thresholds not verified.
  - Current-edition clause numbers vary (2010 Ch.8 became Ch.10 in 2019+).

#### clean_agent_suppression (SPT-CA-01..09)
- **Governing standards:** NFPA 2001-2004 (read as primary text). ISO 14520 not opened.
- **Key values:**
  - Safety factor: Class A ×1.2, Class B ×1.3. Class C equals Class A in 2004; it is ×1.35 in later editions (secondary source).
  - Agent quantity: W = V/S × C/(100−C) for halocarbons; logarithmic formula for inert gases.
  - Discharge time: 95% of the agent in ≤10 s (halocarbon); ≤60 s for inert in 2004 (the 2025 edition reportedly splits this into 60 s for Class B and 120 s otherwise).
  - Hold time: 10 min, with ≥85% concentration at the top of the protected equipment. This comes from the SFPE article (secondary).
  - NOAEL table values; inert gas thresholds at 43/52/62%.
  - Manual release: ≤40 lb pull, at least one control ≤4 ft above the floor.
  - Abort switches must be the dead-man type.
- **Note:** The brief says "×1.3 Class A". NFPA 2001-2004 states 1.2 for Class A. 1.3 is the ISO 14520 figure, which I did not verify.
- **Gaps:**
  - No pre-discharge delay in seconds is set by the code.
  - The Saudi Civil Defence reserve requirement is unknown.
  - ISO 14520 values are unverified.

#### kitchen_suppression (SPT-KS-01..06)
- **Governing standards:** NFPA 96, NFPA 17A, UL 300, NFPA 10, and IFC 904.13 (SBC 801 equivalent assumed). NFPA 96 and 17A were not opened. Rules rely on US fire-department documents that quote IFC/NFPA, plus NFPA 10-2010 as primary.
- **Key values:**
  - Pull station: 10–20 ft from the exhaust system, near egress, 42–48 in above the floor.
  - Interlocks: automatic fuel and power shutoff with manual reset.
  - Class K extinguisher: within 30 ft travel distance.
  - Fryer: 16 in from adjacent flames, or an 8 in baffle.
  - Agent tanks labelled UL 300; nozzle coverage per the product listing only.
- **Gaps:**
  - NFPA 17A/96 clause numbers not verified.
  - No generic nozzle coverage values (they are product-specific).
  - The Saudi Civil Defence pull-station height is not confirmed.

