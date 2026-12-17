# Gap rules and three new systems (2026-12-15)

Closes the gaps found when the SmartPage Company Profile 2026 was checked line by line against the rule library after migration 0031, and registers three systems from the completed-project list (`knx_eib`, `aircraft_ground_power`, `mcc_panels`). Encoded by migration 0032.

AI-researched from public sources. **Not approved, not verified against licensed standards.** Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.

## Fire & Life Safety gaps

### SPT-HY-01 — When on-site (private yard) hydrants and mains are required

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IFC 2012 §507.5.1 (Where required), with Exceptions 1 and 2 · **Saudi overlay:** SBC 801 (2018) is IFC-based and its Chapter 5 covers fire service features including hydrants (ICC SBC 801 Study Companion sample, https://shop.iccsafe.org/media/wysiwyg/material/4407S18SBC-Sample.pdf); the Saudi section text and values were not opened, so they are not verified
- **Applies when:** Any portion of a new facility or building is more than the trigger distance from a hydrant on a fire apparatus access road, measured by an approved route around the exterior of the facility or building.
- **Requirement:** Trigger distance 400 ft (122 m). It becomes 600 ft (183 m) for Group R-3 and Group U occupancies, and for buildings sprinklered throughout per IFC 903.3.1.1 or 903.3.1.2. Beyond the trigger, on-site fire hydrants and mains shall be provided where required by the fire code official.
- **Calculation:** Trace the hose-lay route from the nearest access-road hydrant around the building exterior to the farthest point of the building; if it exceeds 122 m (183 m sprinklered / R-3 / U), add private yard hydrants and a private fire main to the BOQ.
- **Exceptions:** Group R-3 and Group U: 600 ft (183 m); Building sprinklered throughout per 903.3.1.1/903.3.1.2: 600 ft (183 m); Provision is 'where required by the fire code official'; AHJ may also remove the requirement (e.g. tanker shuttle areas, per NC OSFM interpretation of the same clause)
- **Source read (primary):** [Public.Resource.Org copy of 2012 International Fire Code (archive.org gov.law.icc.ifc.2012)](https://archive.org/download/gov.law.icc.ifc.2012/icc.ifc.2012_djvu.txt)
- **Not verified:** Read in IFC 2012 (superseded by IFC 2015/2018/2021/2024). The SBC 801 equivalent clause was not opened. Civil Defense (HCDC) may set its own hydrant rules; not checked.

### SPT-HY-02 — Hydrant within 100 ft of the fire department connection on standpipe buildings

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** IFC 2012 §507.5.1.1 (Hydrant for standpipe systems) · **Saudi overlay:** SBC 801 (2018) is IFC-based and its Chapter 5 covers fire service features including hydrants (ICC SBC 801 Study Companion sample, https://shop.iccsafe.org/media/wysiwyg/material/4407S18SBC-Sample.pdf); the Saudi section text and values were not opened, so they are not verified
- **Applies when:** Building equipped with a standpipe system installed per IFC Section 905.
- **Requirement:** A fire hydrant within 100 ft (30 m) of the fire department connections.
- **Exceptions:** Distance may exceed 100 ft (30 m) where approved by the fire code official
- **Source read (primary):** [Public.Resource.Org copy of 2012 International Fire Code (archive.org gov.law.icc.ifc.2012)](https://archive.org/download/gov.law.icc.ifc.2012/icc.ifc.2012_djvu.txt)
- **Not verified:** IFC 2012 text; SBC 801 clause and current IFC edition not opened.

### SPT-HY-03 — Number and spacing of hydrants by required fire flow

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IFC 2009 Appendix C, §C103.1, §C105.1 and Table C105.1 (same table appears in IFC 2012 Appendix C; renumbered Table C102.1 in later editions) · **Saudi overlay:** SBC 801 (2018) is IFC-based and its Chapter 5 covers fire service features including hydrants (ICC SBC 801 Study Companion sample, https://shop.iccsafe.org/media/wysiwyg/material/4407S18SBC-Sample.pdf); the Saudi section text and values were not opened, so they are not verified. IFC Appendix C is not mandatory unless specifically adopted; whether SBC 801 adopts its appendix C was not checked.
- **Applies when:** Hydrants along fire apparatus access roads and adjacent public streets serving a building, complex or subdivision, once the required fire flow is known.
- **Requirement:** Fire flow (gpm) : min. hydrants / avg spacing ft / max distance from any point on street or road frontage to a hydrant ft — <=1,750: 1 / 500 / 250; 2,000-2,250: 2 / 450 / 225; 2,500: 3 / 450 / 225; 3,000: 3 / 400 / 225; 3,500-4,000: 4 / 350 / 210; 4,500-5,000: 5 / 300 / 180; 5,500: 6 / 300 / 180; 6,000: 6 / 250 / 150; 6,500-7,000: 7 / 250 / 150; >=7,500: 8 or more (one per 1,000 gpm or fraction) / 200 / 120. Footnotes: avg spacing reduce by 100 ft and max distance reduce by 50 ft for dead-end streets/roads; median-divided or 4+ lane >30,000 veh/day arterials: avg 500 ft each side alternating (up to 7,000 gpm) and 400 ft for higher flows; mains along streets where hydrants are not needed for structures: hydrants at <=1,000 ft for transportation hazards.
- **Calculation:** Required hydrant count = max(table minimum, ceil(fire flow gpm / 1,000) for >=7,500 gpm); check both average spacing and max distance from every point of road frontage adjacent to the building. 1 gpm = 3.785 L/min, 1 ft = 0.3048 m.
- **Exceptions:** Fire chief may accept a deficiency of up to 10 percent where existing hydrants provide all or part of the required service (C105.1 Exception); Existing hydrants on adjacent properties count only where access roads extend between properties and easements prevent obstruction (C104.1)
- **Source read (primary):** [Public.Resource.Org copy of 2009 International Fire Code (archive.org gov.law.icc.ifc.2009), Appendix C](https://archive.org/download/gov.law.icc.ifc.2009/icc.ifc.2009_djvu.txt)
- **Not verified:** Table read from OCR text of IFC 2009 (the IFC 2012 OCR of the same table was garbled but showed the same numbers). Appendix is optional unless adopted. Not checked against current IFC or SBC 801.

### SPT-HY-04 — Fire flow measured at 20 psi residual, and sprinklered-building reduction floor

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IFC 2009 Appendix B §B102.1 (definition of Fire-flow), §B105.2 and Exception; IFC 2012 §507.3 · **Saudi overlay:** SBC 801 (2018) is IFC-based and its Chapter 5 covers fire service features including hydrants (ICC SBC 801 Study Companion sample, https://shop.iccsafe.org/media/wysiwyg/material/4407S18SBC-Sample.pdf); the Saudi section text and values were not opened, so they are not verified
- **Applies when:** Sizing the water supply / private fire main that feeds yard hydrants for a building other than one- and two-family dwellings.
- **Requirement:** Fire flow is the flow available measured at 20 psi (138 kPa) residual pressure. Minimum fire flow and duration per Table B105.1. For buildings with an approved automatic sprinkler system per 903.3.1.1 or 903.3.1.2, a reduction of up to 75 percent is allowed as approved, but the resulting fire flow shall not be less than 1,500 gpm (5678 L/min) for the prescribed duration. One- and two-family dwellings <=3,600 ft2 (344.5 m2): 1,000 gpm (3785 L/min) for 1 hour.
- **Calculation:** Take Table B105.1 flow for construction type and fire-flow calculation area; apply sprinkler reduction (<=75 %); floor at 1,500 gpm; verify by flow test that the main delivers it at >=20 psi residual (IFC 507.4 test witnessed or documented to the fire code official).
- **Exceptions:** IFC 507.3: fire flow determined by an approved method, so the AHJ may use another method; Table B105.1 values themselves were not transcribed in this research
- **Source read (primary):** [Public.Resource.Org copies of 2009 and 2012 International Fire Code (archive.org)](https://archive.org/download/gov.law.icc.ifc.2009/icc.ifc.2009_djvu.txt)
- **Not verified:** Table B105.1 (flow vs area and construction type) not transcribed. Appendix B optional unless adopted. SBC 801 not opened.

### SPT-HY-05 — Hydrant clear space, impact protection and access

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** IFC 2012 §507.5.4, §507.5.5, §507.5.6 (refers to §312); NFPA 1-2006 §18.3.4, §18.3.6 · **Saudi overlay:** SBC 801 (2018) is IFC-based and its Chapter 5 covers fire service features including hydrants (ICC SBC 801 Study Companion sample, https://shop.iccsafe.org/media/wysiwyg/material/4407S18SBC-Sample.pdf); the Saudi section text and values were not opened, so they are not verified. The ICC SBC 801 2018 Study Companion sample lists 'required clear space around a fire hydrant' as a Chapter 5 study question, so the topic exists in SBC 801; value not read.
- **Applies when:** Every fire hydrant (public or private yard hydrant).
- **Requirement:** A 3-foot (914 mm) clear space maintained around the circumference of fire hydrants; unobstructed access maintained at all times; where subject to vehicle impact, guard posts or other approved means per Section 312.
- **Exceptions:** Clear space 'except as otherwise required or approved'; NFPA 1-2006 18.3.6: protection not required for hydrants within a public right of way
- **Source read (primary):** [Public.Resource.Org copies of 2012 International Fire Code and NFPA 1-2006 (archive.org)](https://archive.org/download/gov.law.icc.ifc.2012/icc.ifc.2012_djvu.txt)
- **Not verified:** IFC 312 guard-post dimensions not transcribed. SBC 801 value not read.

### SPT-HY-06 — Private yard hydrant set-back from the building (collapse zone)

- **System:** `water_firefighting` · **Confidence:** local · **Severity:** critical_review
- **Standard:** San Diego Fire-Rescue policy on private fire hydrants, §IV.F (based on 2025 California Fire Code §507, Appendices B and C, and NFPA 24-2025) · **Saudi overlay:** Not a Saudi instrument. One US jurisdiction's policy; NFPA 24 clause itself not opened. Saudi adoption not verified.
- **Applies when:** Private fire hydrants on the project site.
- **Requirement:** Hydrants located at least 40 feet from any building or portion of a building; may be closer as approved by the fire code official where nearby walls have no openings and the hydrant cannot be rendered inoperable by collapsed walls or debris.
- **Exceptions:** Closer location as approved by the fire code official under the stated conditions
- **Source read (secondary):** [San Diego Fire-Rescue Community Risk Reduction Division, Private Fire Hydrants standard](https://www.sandiego.gov/sites/default/files/hydrants.pdf)
- **Not verified:** The 40 ft (12.2 m) figure is widely attributed to NFPA 24 §7.2.3 but no NFPA 24 text was available (no Public.Resource.Org copy found on archive.org). Treat as practice until NFPA 24 is read.

### SPT-HY-07 — Private hydrant and fire main inspection/test intervals

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** warning
- **Standard:** IFC 2012 §507.5.3 (refers to NFPA 25); NFPA 1-2006 §18.3.5 · **Saudi overlay:** SBC 801 (2018) is IFC-based and its Chapter 5 covers fire service features including hydrants (ICC SBC 801 Study Companion sample, https://shop.iccsafe.org/media/wysiwyg/material/4407S18SBC-Sample.pdf); the Saudi section text and values were not opened, so they are not verified
- **Applies when:** Handover O&M schedule for private fire service mains, yard hydrants and strainers.
- **Requirement:** Private fire hydrants (all types): inspection annually and after each operation; flow test and maintenance annually. Fire service main piping: inspection of exposed piping annually; flow test every 5 years. Main piping strainers: inspection and maintenance after each use.
- **Source read (primary):** [Public.Resource.Org copy of 2012 International Fire Code (archive.org gov.law.icc.ifc.2012)](https://archive.org/download/gov.law.icc.ifc.2012/icc.ifc.2012_djvu.txt)
- **Not verified:** NFPA 25 itself not opened for current intervals. SBC 801 not opened.

### SPT-DL-01 — Transformer water spray (deluge) density and hose allowance

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 15-2001 §7.4.4.1, 7.4.4.3.1-7.4.4.3.6, 7.4.4.4-7.4.4.7 · **Saudi overlay:** SBC 801 references NFPA 15 for water spray fixed systems (IFC 904 lineage); adopted edition and Saudi amendments not verified
- **Applies when:** Fixed water spray protection of oil-filled transformers (exposure protection).
- **Requirement:** Complete impingement on all exposed exterior surfaces. Net rate not less than 10.2 (L/min)/m2 (0.25 gpm/ft2) of projected area of the rectangular prism envelope of the transformer and appurtenances, and not less than 6.1 (L/min)/m2 (0.15 gpm/ft2) on the expected nonabsorbing ground surface area of exposure. Spaces between components wider than 305 mm (12 in.) protected individually. Water supply for design flow plus 946 L/min (250 gpm) hose streams for at least 1 hour. Piping not routed across top of tank or face of cabinet (unless impingement impossible otherwise and electrical clearance kept). Nozzles shall not envelop energized bushings or lightning arresters by direct impingement unless authorized by manufacturer and owner.
- **Calculation:** Q_nozzles >= 10.2 L/min/m2 x (sum of the 6 faces' projected areas of the prism envelope, bottom by horizontal projection where needed) + 6.1 L/min/m2 x exposed nonabsorbing ground area; supply = Q_nozzles(hydraulic) + 946 L/min for 60 min.
- **Exceptions:** Underneath surfaces may be protected by horizontal projection or by nozzles cooling the area below the projections where clearance is insufficient (7.4.4.2 / 7.4.4.3.5)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 15-2001 Water Spray Fixed Systems for Fire Protection (archive.org gov.law.nfpa.15.2001)](https://archive.org/download/gov.law.nfpa.15.2001/gov.law.nfpa.15.2001_djvu.txt)
- **Not verified:** 2001 edition; current is NFPA 15-2022/2025 with renumbered clauses. Values from OCR text. Utility (SEC) specifications may require more; not checked.

### SPT-DL-02 — Belt conveyor water spray protection and interlock

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 15-2001 §7.2.3.1.1-7.2.3.1.4, 7.2.3.2.1-7.2.3.2.2, 7.2.3.3.1-7.2.3.3.2 · **Saudi overlay:** SBC 801 references NFPA 15 for water spray fixed systems (IFC 904 lineage); adopted edition and Saudi amendments not verified
- **Applies when:** Water spray protection of belt conveyors (drive unit, belt, return belt, structure).
- **Requirement:** Drive unit (drive rolls, take-up rolls, power units, hydraulic-oil unit): not less than 10.2 (L/min)/m2 (0.25 gpm/ft2) of roll and belt. Belt: automatically wet top belt, contents and bottom return belt; discharge envelops at not less than 10.2 (L/min)/m2 (0.25 gpm/ft2) the top and bottom belt surface, surfaces where combustibles accumulate, structural parts and idler rolls. Interlocks between detection and machinery to shut down the conveyor including upstream feed. Water supply for design flow plus 946 L/min (250 gpm) hose streams for at least 1 hour.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 15-2001 (archive.org gov.law.nfpa.15.2001)](https://archive.org/download/gov.law.nfpa.15.2001/gov.law.nfpa.15.2001_djvu.txt)
- **Not verified:** 2001 edition; clause 7.2.3.3.3 (extension onto transfer belts/equipment) only partly read. Current edition not checked.

### SPT-DL-03 — General water spray design density range and cable tray density

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 15-2001 §7.2.1.3, 7.2.1.4, 7.2.2.1-7.2.2.3 · **Saudi overlay:** SBC 801 references NFPA 15 for water spray fixed systems (IFC 904 lineage); adopted edition and Saudi amendments not verified
- **Applies when:** Water spray for extinguishment of ordinary combustible solids/liquids; and open-nozzle protection of cable trays/cable runs.
- **Requirement:** General range 6.1 to 20.4 (L/min)/m2 (0.15 to 0.50 gpm/ft2) of protected surface; the specific density shall be based on test data or knowledge of similar conditions. Cable trays: hydraulically designed to impinge directly on each tray or group at a net 6.1 (L/min)/m2 (0.15 gpm/ft2) on the projected plane containing the tray; detection shall detect smoldering or slow-to-develop flames.
- **Exceptions:** Other densities/methods permitted for cable trays where verified by tests and acceptable to the AHJ (7.2.2.2); Where flammable liquid or molten material spills can expose cables, design as exposure protection (7.4.3.8)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 15-2001 (archive.org gov.law.nfpa.15.2001)](https://archive.org/download/gov.law.nfpa.15.2001/gov.law.nfpa.15.2001_djvu.txt)
- **Not verified:** 2001 edition; current edition not checked.

### SPT-DL-04 — Minimum electrical clearance from water spray equipment to live parts

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 15-2001 §6.1.2.1-6.1.2.3, 6.1.3, Table 6.1.2.2 · **Saudi overlay:** SBC 801 references NFPA 15 for water spray fixed systems (IFC 904 lineage); adopted edition and Saudi amendments not verified
- **Applies when:** Deluge/water spray pipework and nozzles near uninsulated energized electrical components (substations, transformers), altitude <=1000 m.
- **Requirement:** Nominal kV (BIL kV) : min clearance mm (in.) — to 13.8 (110): 178 (7); 23 (150): 254 (10); 34.5 (200): 330 (13); 46 (250): 432 (17); 69 (350): 635 (25); 115 (550): 1067 (42); 138 (650): 1270 (50); 161 (750): 1473 (58); 230 (900/1050): 1930/2134 (76/84); 345 (1050/1300): 2134/2642 (84/104); 500 (1500/1800): 3150/3658 (124/144); 765 (2050): 4242 (167). Above 1000 m altitude add 1 percent per 100 m. Where BIL is unknown, use the highest clearance listed for the voltage group.
- **Calculation:** Interpolate for BIL values not listed (table note).
- **Source read (primary):** [Public.Resource.Org copy of NFPA 15-2001 (archive.org gov.law.nfpa.15.2001)](https://archive.org/download/gov.law.nfpa.15.2001/gov.law.nfpa.15.2001_djvu.txt)
- **Not verified:** 2001 edition. Clearances up to 161 kV come from NFPA 70 and above from ANSI C2 per the table note. Saudi utility/SEC clearance rules not checked.

### SPT-DL-05 — Deluge detection and release: heat detector and pilot sprinkler spacing

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 15-2001 §6.5.2.2.1-6.5.2.2.2, 6.5.2.3.1-6.5.2.3.4, 6.5.2.4.3-6.5.2.4.9, 6.5.2.5, 6.5.2.6, 7.7.1 · **Saudi overlay:** SBC 801 references NFPA 15 for water spray fixed systems (IFC 904 lineage); adopted edition and Saudi amendments not verified
- **Applies when:** Automatic detection that releases a water spray/deluge system (fixed temperature, rate-of-rise or pilot sprinklers).
- **Requirement:** Detection per NFPA 72; detect up to highest protected equipment level; no part of the hazard beyond the detector perimeter line. Outdoors or in the open: fixed-temperature or rate-of-rise detector spacing reduced by at least 50 percent from listed smooth-ceiling spacing (unless tested/listed otherwise). Pilot sprinklers: indoors max 3.7 m (12 ft) horizontal; outdoors max 2.5 m (8 ft) horizontal, levels max 5.2 m (17 ft) apart; 3 m (10 ft) permitted outdoors where first level <=4.6 m (15 ft), levels <=3.7 m (12 ft) apart and staggered. Open-sided buildings: indoor rules plus a line of outdoor-spaced detectors along open sides. Under open gratings: outdoor rules. Adjacent systems: space each as if the dividing line were a wall.
- **Exceptions:** Spacings shown by testing or in the listing for outdoor detectors are permitted (6.5.2.3.2, 6.5.2.3.4); Pilot sprinklers spaced per 6.5.2.4 do not need the 50 % reduction
- **Source read (primary):** [Public.Resource.Org copy of NFPA 15-2001 (archive.org gov.law.nfpa.15.2001)](https://archive.org/download/gov.law.nfpa.15.2001/gov.law.nfpa.15.2001_djvu.txt)
- **Not verified:** 2001 edition. Current edition not checked.

### SPT-DL-06 — Deluge valve manual release, alarms and response time

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 15-2001 §5.7.2.1, 5.7.2.3, 5.7.2.5, 6.4.1.2, 6.4.1.3, 6.4.2.1-6.4.2.5, 7.7.4.1-7.7.4.2, 10.4.2.1 · **Saudi overlay:** SBC 801 references NFPA 15 for water spray fixed systems (IFC 904 lineage); adopted edition and Saudi amendments not verified
- **Applies when:** Every automatic water spray/deluge system.
- **Requirement:** Listed system actuation (deluge) valve with manual actuation independent of automatic release and detection; manual control pull not more than 178 N (40 lbf) or movement not more than 356 mm (14 in.). At least one remote manual actuation device independent of the one at the valve, accessible during an emergency and identified by a permanent weatherproof metal or rigid plastic sign. Waterflow from the smallest nozzle or any group of open nozzles gives an audible alarm on the premises within 90 seconds; a separate detection system gives its own alarm independent of waterflow. Detection actuates the valve without delay. Acceptance test: heat detection (or pilot line test valve opened) operates the actuation valve within 40 seconds.
- **Exceptions:** Remote manual device not required where the manual release at the valve meets 6.4.2.4 accessibility (6.4.2.2); Systems protecting normally unoccupied areas need no separate manual activation (6.4.2.3); Delays permitted where ambient conditions cause false operation (7.7.4.2)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 15-2001 (archive.org gov.law.nfpa.15.2001)](https://archive.org/download/gov.law.nfpa.15.2001/gov.law.nfpa.15.2001_djvu.txt)
- **Not verified:** 2001 edition; OCR text. Current edition not checked.

### SPT-DL-07 — Hydraulic calculation and minimum nozzle pressure for water spray

- **System:** `water_firefighting` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 15-2001 §8.1.1-8.1.4; §7.6.2.1-7.6.2.2 (combined systems) · **Saudi overlay:** SBC 801 references NFPA 15 for water spray fixed systems (IFC 904 lineage); adopted edition and Saudi amendments not verified
- **Applies when:** Design of deluge/water spray piping.
- **Requirement:** Hydraulic calculations required to show required pressure and flow at each nozzle. Minimum operating pressure of any nozzle protecting an outdoor hazard 1.4 bar (20 psi); interior-hazard nozzles per their listing. Velocity pressure correction included. Combined sprinkler + spray systems: demand includes simultaneous flow of all sprinklers and spray nozzles; spray component shall not reduce the required sprinkler density.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 15-2001 (archive.org gov.law.nfpa.15.2001)](https://archive.org/download/gov.law.nfpa.15.2001/gov.law.nfpa.15.2001_djvu.txt)
- **Not verified:** 2001 edition; §8.1.5 (when velocity pressure may be ignored) not fully read.

### SPT-LH-01 — Linear heat alarm temperature vs maximum ambient

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 §17.6.2.3 (with Table 17.6.2.1); Protectowire DS 7877R-0211 selection chart · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Selecting a fixed-temperature linear heat detector (cable) model for a space, tray, conveyor or equipment.
- **Requirement:** NFPA 72: rating at least 20°F (11°C) above the maximum expected ambient ceiling temperature. Protectowire max recommended ambient by alarm rating: 135°F (57°C) -> 100°F (38°C); 155°F (68°C) -> 115°F (46°C); 190°F (88°C) -> 150°F (66°C); 220°F (105°C) -> 175°F (79°C); 280°F (138°C) -> 200°F (93°C); 356°F (180°C) -> 221°F (105°C) EPC / 250°F (121°C) EPR & XCR.
- **Calculation:** Choose the lowest rating whose (a) rating - max ambient >= 11°C and (b) manufacturer max recommended ambient >= the site maximum (include solar gain for outdoor runs).
- **Exceptions:** Outdoors, direct sunlight may exceed the max ambient limit; shielding may be required (Protectowire §3)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (archive.org); The Protectowire Co. 'Installing Protectowire Linear Heat Detector' DS 7877R-0211](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** NFPA 72-2010 edition. Protectowire chart is one manufacturer (2011 issue, on distributor site https://fire-protection.com.au/wp-content/uploads/2021/11/ds-7877_Installing-Protectowire.pdf); other brands differ. Saudi summer ambient for outdoor/roof runs not sourced.

### SPT-LH-02 — Linear heat open-area spacing and mounting position

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 §17.6.3.1.1, §17.6.3.1.3.2, §17.6.3.2.1; Protectowire DS 7877R-0211 §4 and listing table · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Linear heat detector used for area (ceiling) protection.
- **Requirement:** Distance between runs not to exceed listed spacing, with a run within one-half the listed spacing of walls, or all ceiling points within 0.7 x listed spacing. Line-type heat detectors on the ceiling or on sidewalls not more than 20 in. (510 mm) from the ceiling. Solid joists: spacing at right angles to joists max 50 % of listed. Example listings (Protectowire): UL/cUL 50 ft (15.2 m); FM 30 ft (9.1 m) for 135/155/190°F, 25 ft (7.6 m) for 220/280°F; 220°F UL N/A.
- **Exceptions:** Reduced spacing may be required for ceiling height, construction, obstructions, air movement or AHJ (Protectowire §4; NFPA 72 17.6.3.5 height derating not transcribed here)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (archive.org); Protectowire DS 7877R-0211](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** NFPA 72-2010. Listed spacing is product-specific; use the listing of the cable actually supplied. EN 54-28 / UL 521 / FM 3210 test documents not opened.

### SPT-LH-03 — Linear heat in cable trays: sine-wave layout and quantity take-off

- **System:** `fire_alarm` · **Confidence:** spec · **Severity:** warning
- **Standard:** Protectowire DS 7877R-0211 §4 'Cable Trays', Figure 1 and estimating chart
- **Applies when:** Linear heat cable protecting horizontal cable trays.
- **Requirement:** Run in a sine-wave pattern on top of all power and control cables in the tray (new cables pulled in later go below the detector); Figure 1 shows a 6 ft (1.8 m) pitch with clips. Cable length multiplier by tray width: 4 ft (1.2 m) 1.75; 3 ft (0.9 m) 1.50; 2 ft (0.6 m) 1.25; 1 ft 6 in (0.5 m) 1.15.
- **Calculation:** Detector length = tray length x multiplier; number of clips = tray length (ft) / 3 + 1 (approx. 1.1 clips per metre of tray + 1).
- **Source read (primary):** [The Protectowire Co., 'Installing Protectowire Linear Heat Detector' DS 7877R-0211](https://fire-protection.com.au/wp-content/uploads/2021/11/ds-7877_Installing-Protectowire.pdf)
- **Not verified:** One manufacturer's guide (2011 issue) hosted on an Australian distributor site; other brands publish their own patterns. NFPA 15 7.2.2.3 requires cable-tray detection to detect smoldering/slow fires, which linear heat may not; not resolved.

### SPT-LH-04 — Linear heat on belt conveyors

- **System:** `fire_alarm` · **Confidence:** spec · **Severity:** warning
- **Standard:** Protectowire DS 7877R-0211 §4 'Conveyors' (a) overhead, (b) idler arm, belt-side; Figures 2-4
- **Applies when:** Linear heat cable protecting belt conveyors.
- **Requirement:** Overhead: fasten to a covering not more than 7.5 ft (2.3 m) above the belt where possible; messenger wire tensioned by turnbuckles at max 250 ft (75.7 m), intermediate fasteners every 15-20 ft (4.5-6.0 m). Idler arm: run on both sides between idler and roller, fastened at each idler. Belt side: beneath a 3x3x1/8 in angle iron 3-4 in (7.6-10.2 cm) above the belt over the outboard roller bearings; without messenger, clip to the angle every 5-10 ft (1.5-3.0 m).
- **Source read (primary):** [The Protectowire Co., 'Installing Protectowire Linear Heat Detector' DS 7877R-0211](https://fire-protection.com.au/wp-content/uploads/2021/11/ds-7877_Installing-Protectowire.pdf)
- **Not verified:** Manufacturer practice, one brand. Pair with SPT-DL-02 interlock requirement where the cable releases a spray system.

### SPT-LH-05 — Linear heat circuit topology and maximum zone length

- **System:** `fire_alarm` · **Confidence:** spec · **Severity:** warning
- **Standard:** Protectowire DS 7877R-0211 circuit wiring section and §6 (fitting and fastening)
- **Applies when:** Wiring of linear heat detection circuits.
- **Requirement:** Run circuits as series loops, no T or Y branches. Class A (4-wire) leaves and returns to the panel; Class B may end in a remote end-of-line resistor or at the panel. Maximum circuit length limited by the control panel, usually 3,500 to 5,000 ft (1,067 to 1,524 m) depending on model. Only detector cable in parts intended to detect; copper wire only for lead-in/crossing sections, spliced in enclosures. Bends formed by fingers, rounded, no 90° bends.
- **Source read (primary):** [The Protectowire Co., 'Installing Protectowire Linear Heat Detector' DS 7877R-0211](https://fire-protection.com.au/wp-content/uploads/2021/11/ds-7877_Installing-Protectowire.pdf)
- **Not verified:** Maximum length is panel/brand specific; the fire alarm zone-size limits of the governing code (e.g. BS 5839-1 zone area) were not checked for linear heat.

### SPT-LH-06 — Linear heat acceptance and periodic test: loop resistance record

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** warning
- **Standard:** NFPA 72-2010 Record of Completion item (11) 'Loop resistance for all fixed-temperature, line-type heat detectors'; Table 14.4.2.2 item (d)(2) Fixed-temperature, nonrestorable line type · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Commissioning and periodic testing of fixed-temperature nonrestorable linear heat cable.
- **Requirement:** Heat test shall not be performed. Functionality tested mechanically and electrically. Loop resistance measured and recorded; changes from the acceptance test investigated. Loop resistance recorded on the record of completion.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (archive.org gov.law.nfpa.72.2010)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** Table read from OCR; the alignment of the test-method text to row (d)(2) was inferred from row order. Confirm against the PDF table.

### SPT-AS-01 — Each ASD sampling hole spaced as a spot smoke detector

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 §17.7.3.6.1 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Air sampling-type smoke detection designed to NFPA 72 (secondary/area sampling).
- **Requirement:** Each sampling port shall be treated as a spot-type detector for location and spacing.
- **Calculation:** Lay out sampling holes on the spot-smoke grid (ELV-B-01 / listed spacing, geometry per ELV-B-04); then count holes per pipe for the manufacturer calculation.
- **Exceptions:** Primary (return-air/grille) sampling and performance-based designs follow the manufacturer/COP method (Xtralis guide to FIA COP: about one hole per 0.4 m2 of AHU grille, ideally 0.2 m2)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (archive.org gov.law.nfpa.72.2010)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** NFPA 72-2010. BS 6266:2011 high-airflow hole spacing (base 25 m2 per hole, adjusted) was only seen as described in the Xtralis guide, not read.

### SPT-AS-02 — Maximum ASD transport time (NFPA)

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 §17.7.3.6.2 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Any air sampling-type smoke detection designed to NFPA 72.
- **Requirement:** Maximum air sample transport time from the farthest sampling port to the detector shall not exceed 120 seconds.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (archive.org gov.law.nfpa.72.2010)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** NFPA 72-2010; value unchanged in later editions not verified.

### SPT-AS-03 — ASD transport time by EN 54-20 / ISO 7240-20 sensitivity class

- **System:** `fire_alarm` · **Confidence:** local · **Severity:** critical_review
- **Standard:** Standards New Zealand Fire Formal Interpretation FI-121 (09/08/2016) on NZS 4512:2010 cl. 216.2 and 603.12, citing AS 7240.20-2012 = ISO 7240-20:2010; Xtralis 'Guide to the FIA Code of Practice' (COP issue 3, Feb 2012) §9.3.3 · **Saudi overlay:** Not a Saudi instrument (NZ interpretation; UK FIA COP). EN 54-20 itself not opened.
- **Applies when:** ASD designed to EN 54-20 / ISO 7240-20 classes.
- **Requirement:** Max transport time: Class A (very high sensitivity) 60 s; Class B (enhanced) 90 s; Class C (normal) 120 s (NZ FI-121, for ISO 7240-20 detectors). FIA COP via Xtralis guide: maximum allowed 120 s, ideally below 60 s; software applies a class-specific limit (e.g. <90 s to operate as Class B).
- **Exceptions:** Product approvals may set lower limits per model (check detector EN 54-20 certificate)
- **Source read (secondary):** [Standards NZ FI-121; Xtralis 'A Guide to the FIA Code of Practice' for ASD](https://standards.govt.nz/assets/documents/about/fire-formal-interpretations-v2/alarms-and-detection-group/FI-121-Aspirating-Smoke-Detectors-to-AS-7240-part-20.pdf)
- **Not verified:** EN 54-20 and the FIA COP text were not opened (FIA PDF access denied). The class-based limits come from an NZ interpretation of AS/ISO 7240-20.

### SPT-AS-04 — ASD pipe network calculation, airflow supervision and balance

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 §17.7.3.6.3, 17.7.3.6.4, 17.7.3.6.5, 17.7.3.6.7, A.17.7.3.6.3; Xtralis Guide to FIA COP §9.3.4; Honeywell FAAST FLEX Aspire pipe network design instructions · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Every ASD sampling pipe network.
- **Requirement:** Pipe networks designed on sound fluid-dynamic principles with calculations showing flow characteristics of the network and each sample port; trouble signal if airflow is outside the manufacturer's specified range; piping and fittings airtight and permanently fixed. Balance (lowest/highest hole flow) ideally close to 100 %, minimum 70 % (Xtralis guide; Honeywell guide 'ideal minimum is 70%'). Annex: multi-pipe faster than single pipe of the same total length; more holes increase transport time; keep branch lengths nearly equal.
- **Calculation:** Submit manufacturer software output (transport time per hole, balance, relative sensitivity) with the shop drawings.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010; Xtralis guide to FIA COP; Honeywell FAAST FLEX Aspire design instructions](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** 70 % balance is manufacturer practice, not code. Max pipe length and hole count are product-specific and not recorded.

### SPT-AS-05 — ASD sampling pipe identification labels

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** warning
- **Standard:** NFPA 72-2010 §17.7.3.6.8 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Installed ASD sampling pipework.
- **Requirement:** Conspicuously identified 'SMOKE DETECTOR SAMPLING TUBE — DO NOT DISTURB' at changes in direction or branches, at each side of penetrations of walls, floors or other barriers, and at intervals visible within the space but no greater than 20 ft (6.1 m).
- **Calculation:** Labels per pipe run ~= ceil(run length m / 6.1) + bends/branches + 2 x penetrations.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010 (archive.org gov.law.nfpa.72.2010)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** NFPA 72-2010.

### SPT-AS-06 — ASD commissioning: end-hole transport time and flow checks

- **System:** `fire_alarm` · **Confidence:** code · **Severity:** warning
- **Standard:** NFPA 72-2010 Table 14.4.2.2 (air sampling smoke detector test method); Xtralis Guide to FIA COP §14.2.3.1-14.2.3.2 · **Saudi overlay:** SBC 801 (Saudi Fire Code) references NFPA 72; adopted edition and Saudi amendments not verified
- **Applies when:** Acceptance and periodic testing of ASD.
- **Requirement:** NFPA: verify detector alarm response through the end sampling port on each pipe run per the manufacturer's method; verify airflow through all other ports. FIA COP practice: smoke into the furthest hole of each pipe/branch, time to detector reaction with alarm delays set to zero; must not exceed the specified time or 120 s (ideally <60 s); record results; test high-airflow (broken pipe) and low-airflow (blocked) faults and record flow readings.
- **Source read (primary):** [Public.Resource.Org copy of NFPA 72-2010; Xtralis 'A Guide to the FIA Code of Practice'](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010_djvu.txt)
- **Not verified:** Row placement in NFPA 72 Table 14.4.2.2 read from OCR; test frequency not transcribed.

### SPT-AS-07 — Select EN 54-20 class for the application

- **System:** `fire_alarm` · **Confidence:** spec · **Severity:** warning
- **Standard:** Xtralis 'EN 54-20 the new European product standard for ASD' (Doc 13609_03, June 2021) Table 1; Xtralis Guide to FIA COP §4.1, §10.1.2
- **Applies when:** Specifying ASD to EN 54-20.
- **Requirement:** Class A very high sensitivity (earliest warning; business-critical, high-airflow, e.g. computer rooms); Class B enhanced (early detection in challenging environments/critical equipment, large open spaces); Class C normal (general detection, equivalent to EN 54-7 point detectors, inaccessible spaces). Where one ASD covers several rooms, search guidance: Class C inspection within 1 min, Class B within 2 min, Class A within 5 min, travel distance under 60 m (reflects BS 5839-1:2008 for non-addressable detectors). Specify class and area coverage (number of holes) since the class alone does not define capability.
- **Source read (primary):** [Xtralis EN 54-20 product note 13609_03; Xtralis guide to FIA COP](https://xtralis.com/file/539)
- **Not verified:** Manufacturer documents; EN 54-20 and BS 5839-1 not opened.

#### Research notes

##### Fire & Life Safety gap topics: draft rule research notes (fls.json, research32)

These are draft rules for engineer review. Primary text comes from Public.Resource.Org copies on archive.org of standards incorporated by reference: IFC 2009 and 2012 (gov.law.icc.ifc.*), NFPA 1-2006, NFPA 15-2001 and NFPA 72-2010. All of these are superseded. Clause numbers and some values may have changed. Manufacturer guides were also used: Protectowire DS 7877R-0211, Xtralis's guide to FIA COP issue 3, the Xtralis EN 54-20 note and the Honeywell FAAST design instructions.

**Saudi overlay:** SBC 801 (2018) is IFC-based. An ICC Study Companion sample confirms that its Chapter 5 covers hydrants, including hydrant clear space. The SBC 801 section text, the adopted NFPA editions and any Civil Defense (HCDC) amendments were **not opened**, so they are **not verified**.

##### water_firefighting: hydrants (SPT-HY-01..07)
- **Governing standards:**
  - IFC §507 (on-site hydrants, FDC hydrant, clear space, ITM).
  - IFC Appendix B (fire flow) and Appendix C (hydrant number and spacing). Both appendices are optional unless adopted.
  - NFPA 1 §18.3.
  - NFPA 24 (private mains) is referenced by IFC 507.2.1 but was not read.
- **Key values:**
  - On-site hydrants are required when any part of the building is more than 400 ft (122 m) from an access-road hydrant. The distance becomes 600 ft (183 m) for sprinklered buildings and for R-3/U occupancies.
  - A hydrant is required within 100 ft (30 m) of the FDC.
  - Clear space around hydrants: 3 ft (914 mm).
  - Fire flow is measured at 20 psi residual. Sprinklered buildings may reduce fire flow by up to 75%, but not below 1,500 gpm.
  - Table C105.1 sets hydrant numbers and spacing: from 1 hydrant / 500 ft / 250 ft up to 8+ hydrants / 200 ft / 120 ft.
  - ITM: hydrants are inspected and flow-tested annually; the main is flow-tested every 5 years.
- **Gaps:**
  - No NFPA 24 text was available (no archive.org copy found). This covers:
    - the 40 ft building set-back, sourced only from a San Diego policy and marked "local" (HY-06);
    - minimum hydrant main size;
    - outlet height;
    - hydrant valve and drain details.
  - IFC Table B105.1 (fire flow by construction type and area) was not transcribed.
  - Yard hose houses and hose station requirements were not sourced (NFPA 24 territory).

##### water_firefighting: deluge / water spray (SPT-DL-01..07)
- **Governing standards:** NFPA 15-2001.
- **Key values:**
  - Transformers: 0.25 gpm/ft² over the prism envelope plus 0.15 gpm/ft² on the ground, with 250 gpm of hose for 1 h.
  - Conveyors: 0.25 gpm/ft², with an interlock that shuts the conveyor down.
  - Cable trays: 0.15 gpm/ft².
  - General density range: 0.15–0.50 gpm/ft².
  - Electrical clearance: per the BIL table, e.g. 178 mm up to 13.8 kV and 1,067 mm at 115 kV.
  - Detection: outdoor heat detector spacing is cut to 50% of listed spacing. Pilot sprinklers: 3.7 m indoors; 2.5 m outdoors with levels no more than 5.2 m apart.
  - Manual release: no more than 40 lbf pull or 14 in of movement, plus a remote manual station.
  - Alarm within 90 s of flow; valve trip within 40 s on acceptance test.
  - Minimum nozzle pressure for outdoor hazards: 20 psi.
- **Gaps:**
  - The current NFPA 15 edition was not read.
  - NFPA 13 deluge clauses were not extracted.
  - Vessel and structure exposure densities (§7.4.2/7.4.3) were seen but not written as rules.
  - The water spray duration table was not read.

##### fire_alarm: linear heat detection (SPT-LH-01..06)
- **Governing standards:**
  - NFPA 72-2010 §17.6: temperature margin, spacing, and mounting no more than 510 mm below the ceiling.
  - NFPA 72 test table: loop resistance.
  - Protectowire installation guide: ambient-temperature chart, listings, tray sine-wave pattern, conveyor methods, circuit length.
- **Key values:**
  - Alarm rating must be at least 11 °C (20 °F) above the maximum ambient temperature.
  - Protectowire listings: UL 50 ft; FM 30 ft for ratings up to 190 °F and 25 ft for 220/280 °F.
  - Tray cable-length multiplier: 1.15–1.75.
  - Conveyor runs: cable no more than 2.3 m above the belt; messenger wire with turnbuckles at most 75.7 m apart.
  - Circuit length: 1,067–1,524 m, depending on the panel.
- **Gaps:**
  - UL 521, EN 54-28 and FM 3210 were not opened.
  - No second manufacturer guide was read (Safe Fire Detection, Patol, Thermocable).
  - The NFPA 72 height derating for line-type detectors was not transcribed.
  - Saudi outdoor design ambient and solar gain were not sourced.

##### fire_alarm: aspirating smoke detection (SPT-AS-01..07)
- **Governing standards:**
  - NFPA 72-2010 §17.7.3.6: each hole counts as a spot detector; 120 s maximum transport time; calculations required; airflow trouble signal; labels at least every 20 ft.
  - Class-based transport times from Standards NZ FI-121 (ISO 7240-20).
  - Xtralis guide to FIA COP 2012.
- **Relation to ELV-B-05:**
  - AS-02 resolves the missing max_transport_time value.
  - AS-01, AS-03, AS-04 and AS-07 refine the rule.
- **Gaps:**
  - EN 54-20 and the FIA COP were not opened (the FIA PDF returned access denied).
  - BS 6266 hole spacing for high-airflow areas was not read.
  - Product maximum pipe length and hole counts were not recorded.


## ELV, ICT & Building Technologies gaps

### SPT-TS-01 — Turnstiles must not obstruct a required means of egress

- **System:** `acs` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 101-2012 7.2.1.11.1 and 7.2.1.11.1.1; 12.2.2.2.9, 12.2.2.2.10 and 13.2.2.2.9, 13.2.2.2.10 (assembly occupancies) · **Saudi overlay:** SBC 201 (Saudi Building Code, IBC-based) and SBC 801 (Saudi Fire Code) reference these provisions; adopted edition and Saudi text not verified
- **Applies when:** Any turnstile, speed gate or similar device that restricts travel to one direction or collects fares/admission, placed in or across a path that forms part of a required means of egress.
- **Requirement:** Shall not be placed so as to obstruct any required means of egress, unless (a) approved turnstiles not exceeding 39 in. (990 mm) high that turn freely in the direction of egress travel, where the occupancy chapter permits revolving doors, or (b) turnstiles credited under 7.2.1.11.1.2. In new and existing assembly occupancies the 7.2.1.11.1.1 allowance does not apply and no turnstile or device restricting movement may interfere with required means of egress.
- **Exceptions:** Turnstiles credited for egress under 7.2.1.11.1.2 (see SPT-TS-02); Occupancy chapters 11-43 may restrict further; assembly occupancies (Ch. 12/13) prohibit the allowance
- **Source read (primary):** [Public.Resource.Org copy of NFPA 101 Life Safety Code 2012 Edition (incorporated by reference), archive.org item gov.law.nfpa.101.bis.2012](https://archive.org/details/gov.law.nfpa.101.bis.2012)
- **Not verified:** Read in NFPA 101-2012 (OCR text of the archive.org scan). Clause numbering is 7.2.1.11 in 2012; later editions may renumber. Saudi adoption via SBC 201/801 and their own turnstile clauses not opened. Speed gates with glass panels taller than 39 in. fall under SPT-TS-03.

### SPT-TS-02 — Egress capacity credit for turnstiles (50 persons each, max 50 % of egress)

- **System:** `acs` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 101-2012 7.2.1.11.1.2 (1)-(3) · **Saudi overlay:** SBC 201 (Saudi Building Code, IBC-based) and SBC 801 (Saudi Fire Code) reference these provisions; adopted edition and Saudi text not verified
- **Applies when:** Where the AHJ approves and the occupancy chapter permits turnstiles to be counted as part of the egress capacity.
- **Requirement:** Each turnstile credited with 50 persons, only if ALL: (1) freewheels in the egress direction when primary power is lost, and freewheels in the egress direction on manual release by an employee assigned in the area; (2) not given credit for more than 50 % of the required egress width; (3) not more than 39 in. (990 mm) high with clear width not less than 16-1/2 in. (420 mm).
- **Calculation:** Credited capacity = 50 x (number of qualifying turnstiles), capped so turnstiles supply no more than 50 % of the required egress width/capacity; the balance must come from doors or other egress components.
- **Exceptions:** Not available where the occupancy chapter does not permit turnstiles, or without AHJ approval
- **Source read (primary):** [Public.Resource.Org copy of NFPA 101 Life Safety Code 2012 Edition (incorporated by reference), archive.org item gov.law.nfpa.101.bis.2012](https://archive.org/details/gov.law.nfpa.101.bis.2012)
- **Not verified:** 2012 edition text; OCR showed '164%' which is the scan of 16-1/2 in. (420 mm), confirmed by the metric value. Not checked against the edition adopted under SBC 801/201.

### SPT-TS-03 — High turnstiles (>39 in./990 mm) treated as revolving doors; clear widths

- **System:** `acs` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 101-2012 7.2.1.11.2, 7.2.1.11.3 and 7.2.1.10.1 · **Saudi overlay:** SBC 201 (Saudi Building Code, IBC-based) and SBC 801 (Saudi Fire Code) reference these provisions; adopted edition and Saudi text not verified
- **Applies when:** Full-height turnstiles and speed gates whose barrier or panels exceed 39 in. (990 mm), and any turnstile located in, or furnishing access to, a required exit.
- **Requirement:** Turnstiles exceeding 39 in. (990 mm) high shall meet the revolving door assembly requirements of 7.2.1.10 (wings collapsible to book-fold giving aggregate 36 in. (915 mm) parallel egress paths; not within 10 ft (3050 mm) of foot/top of stairs or escalators; conforming side-hinged swinging door in the same wall within 10 ft (3050 mm) unless an exception applies). Turnstiles in or furnishing access to required exits: clear width not less than 16-1/2 in. (420 mm) at and below 39 in. (990 mm) and at least 22 in. (560 mm) above 39 in.
- **Exceptions:** 7.2.1.10.1(6)(a): street-floor elevator lobby without adjacent swinging door under stated conditions; Existing revolving doors approved by the AHJ (book-fold not required)
- **Source read (primary):** [Public.Resource.Org copy of NFPA 101 Life Safety Code 2012 Edition (incorporated by reference), archive.org item gov.law.nfpa.101.bis.2012](https://archive.org/details/gov.law.nfpa.101.bis.2012)
- **Not verified:** Whether a glass-panel speed gate counts as a 'turnstile exceeding 39 in.' is an AHJ interpretation; most speed gate panels are taller than 990 mm. 2012 edition; Saudi adoption not verified.

### SPT-TS-04 — IBC security access turnstiles: sprinklers, 22 in. lane, auto-open on power loss and fire alarm, 30 s manual release

- **System:** `acs` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IBC 2018 and later, Chapter 10 turnstile provisions (security access turnstiles), as summarised by iDigHardware; clause number not read (reported as 1010.1.11 / 1010.3 depending on edition) · **Saudi overlay:** SBC 201 is IBC-based; whether the adopted SBC 201 edition contains the security access turnstile provisions was not verified
- **Applies when:** Security access turnstiles (speed gates/optical turnstiles) taller than a conventional turnstile that are counted as part of the means of egress under the IBC.
- **Requirement:** Building protected throughout by an approved, supervised automatic sprinkler system; minimum clear width 22 in. per turnstile line; egress capacity 50 occupants where clear passage width is less than 32 in. (32 in. or more calculated like a door/gate); physical barrier automatically opens on loss of power, on activation of the fire alarm, detection or sprinkler system (and remains open until manually reset), and on actuation of a clearly identified manual release on the egress side that keeps barriers open at least 30 seconds, with an employee assigned to the area while the building is occupied.
- **Exceptions:** Pre-2018 IBC editions do not contain these provisions (code modification needed)
- **Source read (secondary):** [iDigHardware (Lori Greene, Allegion), 'Decoded: Turnstiles in a Means of Egress', June 2022](https://idighardware.com/2022/06/decoded-turnstiles-in-a-means-of-egress/)
- **Not verified:** Values are a secondary summary of IBC text; the ICC code page returned HTTP 403 and was not read. Confirm clause number, exact wording and that a manual fire alarm box is or is not required to open the barrier, against the adopted SBC 201 edition.

### SPT-TS-05 — Turnstiles are not part of an accessible route; provide an accessible gate/door

- **System:** `acs` · **Confidence:** code · **Severity:** error
- **Standard:** 2010 ADA Standards for Accessible Design 404.2.1, 404.3.7 and 404.2.3 · **Saudi overlay:** Saudi accessibility requirements (SBC 201 accessibility chapter / ICC A117.1 basis) not verified
- **Applies when:** Every turnstile or speed gate line on a route that must be accessible (entrances, lobbies, security lines).
- **Requirement:** Revolving doors, revolving gates and turnstiles shall not be part of an accessible route (404.2.1 manual; 404.3.7 automatic). The accessible door/gate shall provide clear width 32 in. (815 mm) minimum; openings more than 24 in. (610 mm) deep shall provide 36 in. (915 mm) minimum; no projections below 34 in. (865 mm), and max 4 in. (100 mm) between 34 in. and 80 in.
- **Exceptions:** 404.2.3 exceptions: 5/8 in. latch-side stop in alterations; closers/stops at 78 in. min
- **Source read (primary):** [U.S. Access Board, 2010 ADA Standards for Accessible Design (online guide)](https://www.access-board.gov/ada/)
- **Not verified:** US federal standard used as the reference; Saudi adoption not verified. Applying the 36 in. deep-opening value to a wide-lane speed gate is an interpretation (speed gate lane depth usually exceeds 24 in.). Wide lanes of 900-1000 mm are offered by manufacturers (e.g. PERCo ST-01 ATG-425/475 panels).

### SPT-TS-06 — Speed gate fire alarm input and power-failure behaviour (manufacturer)

- **System:** `acs` · **Confidence:** spec · **Severity:** warning
- **Standard:** PERCo ST-01 speed gate Operation manual, sections 5.3.2 Fire Alarm device and 9.4.2 Fire Alarm mode
- **Applies when:** Speed gates with motorised swing panels interfaced to the fire alarm system.
- **Requirement:** Fire Alarm input is fail-safe: the control signal is removal of the low-level signal (normally-closed to GND; a jumper is fitted when unused). Signal held at least 2 s switches to Fire Alarm mode: panels open in the direction set by FA_Dir, green indicators flash both ways, all other commands ignored. After the signal is removed panels stay open a further 3 s, then close. On power supply failure or disconnection the panels can be opened manually (not locked). Manufacturer warns that separate emergency exits complying with safety requirements must be provided.
- **Exceptions:** Other manufacturers differ: some wing-type speed gates hold position on power loss unless a UPS or spring-return option is fitted; check the selected model
- **Source read (primary):** [PERCo ST-01, STD-01 Speed gate and double-sided section, Operation manual (English)](https://www.perco.com/download/documentation/eng/ST-01_Operation_manual.pdf)
- **Not verified:** One manufacturer only. Boon Edam and Gunnebo manuals were requested but the hosting sites returned 403/404, so their fire-alarm and power-loss behaviour is not verified. The FA input is a dry contact, so the FACP relay and its monitoring follow SPT-SI-01/02.

### SPT-TS-07 — Speed gate intrusion/tailgating detection and obstacle response

- **System:** `acs` · **Confidence:** spec · **Severity:** warning
- **Standard:** PERCo ST-01 Operation manual, section 3 Technical specifications and 9.4.1 Emergency mode
- **Applies when:** Specification of optical speed gates where anti-tailgating and user safety (panels closing on a person) are required.
- **Requirement:** ST-01: 14 upper-level and 28 lower-level built-in intrusion detectors; throughput up to 60 persons/min. If an obstacle blocks the panels, 3 rotation attempts are made at 3 s intervals, then Emergency mode lets the panels turn freely +/-90 deg with a local alarm. An Emergency signal is also raised if the passage zone is occupied for more than 30 s. Passage widths 650 / 900 / 1000 / 1200 mm by panel type.
- **Exceptions:** Values are model-specific
- **Source read (primary):** [PERCo ST-01, STD-01 Speed gate and double-sided section, Operation manual (English)](https://www.perco.com/download/documentation/eng/ST-01_Operation_manual.pdf)
- **Not verified:** No published standard for tailgating-detection performance was found; EN 16005 / IEC 60839-11 performance clauses not opened. Treat as a specification template, not a code requirement.

### SPT-VM-01 — Do not photocopy or scan official ID documents of visitors unless required by law

- **System:** `acs` · **Confidence:** local · **Severity:** critical_review
- **Standard:** PDPL Article 28; PDPL Implementing Regulation Article 31 · **Saudi overlay:** Saudi Arabia - PDPL and its Implementing Regulation (SDAIA); applies to processing of personal data in the Kingdom
- **Applies when:** Visitor management kiosks, ID scanners and reception procedures that image or copy national ID, Iqama, passport or other documents issued by public entities.
- **Requirement:** Copying official documents where Data Subjects are identifiable is not permissible except where required by law or requested by a competent public authority (Law Art. 28). The Controller shall refrain from photographing or copying such documents except on request of a public Competent Authority or when required by Law, shall protect any such documents, and destroy them once the purpose ends unless a legal requirement to keep them exists (IR Art. 31).
- **Exceptions:** A law or a competent public authority requires the copy (e.g. a sector regulator, HCIS or site security directive) - record the legal basis
- **Source read (primary):** [Personal Data Protection Law (Royal Decree M/19 of 9/2/1443H, amended by M/148 of 5/9/1444H), SDAIA English translation V2 (April 2023); SDAIA: The Implementing Regulation of the Personal Data Protection Law (English, bundled with the Regulation on Personal Data Transfer outside the Kingdom)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulation.pdf)
- **Not verified:** English translations, not the authoritative Arabic. SDAIA consulted on amendments to the Implementing Regulation in Oct-Nov 2026; adoption status not checked. Whether industrial-site security directives (e.g. HCIS) supply the 'required by law' basis was not verified. Default the visitor system to capture only needed text fields, image capture off.

### SPT-VM-02 — Collect the minimum visitor data needed for the stated purpose

- **System:** `acs` · **Confidence:** local · **Severity:** warning
- **Standard:** PDPL Article 11 (1)-(3); PDPL Implementing Regulation Article 19 · **Saudi overlay:** Saudi Arabia - PDPL and its Implementing Regulation (SDAIA); applies to processing of personal data in the Kingdom
- **Applies when:** Design of visitor registration forms, pre-registration portals, kiosks and badge templates.
- **Requirement:** Content of personal data shall be appropriate and limited to the minimum amount necessary to achieve the purpose (Law 11(3)). Controller collects only data directly related to the purpose, determined by appropriate means including data maps linking each data item to a purpose, and retains the minimal personal data necessary (IR 19).
- **Calculation:** Produce a data map: one row per visitor field (name, ID number, photo, host, vehicle, etc.) with the purpose it serves; delete fields with no purpose.
- **Source read (primary):** [Personal Data Protection Law (Royal Decree M/19 of 9/2/1443H, amended by M/148 of 5/9/1444H), SDAIA English translation V2 (April 2023); SDAIA: The Implementing Regulation of the Personal Data Protection Law (English, bundled with the Regulation on Personal Data Transfer outside the Kingdom)](https://sdaia.gov.sa/en/SDAIA/about/Documents/Personal%20Data%20English%20V2-23April2023-%20Reviewed-.pdf)
- **Not verified:** English translation; amendment status of the Implementing Regulation after the 2026 consultation not checked.

### SPT-VM-03 — Privacy notice at or before visitor data collection, including retention period

- **System:** `acs` · **Confidence:** local · **Severity:** warning
- **Standard:** PDPL Article 12; PDPL Implementing Regulation Article 4(1) · **Saudi overlay:** Saudi Arabia - PDPL and its Implementing Regulation (SDAIA); applies to processing of personal data in the Kingdom
- **Applies when:** Any point where visitor data is collected directly from the visitor (kiosk screen, web pre-registration, reception form).
- **Requirement:** A privacy policy available before collection stating purpose, data collected, means of collection, processing, storage and destruction, and data subject rights (Law 12). Before or when collecting, inform the subject of: controller identity and contacts; DPO contacts where applicable; legal basis and specific purpose; the storage period or the criteria used to set it; rights and how to exercise them; how to withdraw consent; whether providing the data is mandatory or optional (IR 4(1)).
- **Source read (primary):** [Personal Data Protection Law (Royal Decree M/19 of 9/2/1443H, amended by M/148 of 5/9/1444H), SDAIA English translation V2 (April 2023); SDAIA: The Implementing Regulation of the Personal Data Protection Law (English, bundled with the Regulation on Personal Data Transfer outside the Kingdom)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulation.pdf)
- **Not verified:** IR Article 4 list read only to item (g); later items not transcribed. English translation.

### SPT-VM-04 — Automatic destruction of visitor records when purpose ends, including backups

- **System:** `acs` · **Confidence:** local · **Severity:** critical_review
- **Standard:** PDPL Articles 11(4) and 18; PDPL Implementing Regulation Article 8 · **Saudi overlay:** Saudi Arabia - PDPL and its Implementing Regulation (SDAIA); applies to processing of personal data in the Kingdom
- **Applies when:** Visitor management databases, badge-printer caches, kiosk logs, exported reports and their backups.
- **Requirement:** Destroy personal data without undue delay when no longer necessary for the purpose (Law 18(1), 11(4)); data may be kept after the purpose only if it cannot identify the subject (anonymised). Must be retained where a legal basis sets a specific period (destroy at the later of that period or purpose end) or where linked to a judicial case (Law 18(2)). When destroying, destroy all copies in the controller's systems including backups, and notify parties it was disclosed to (IR 8(2)).
- **Calculation:** Configure a defined retention period per field in the visitor system with scheduled auto-purge or anonymisation; align backup retention so purged records age out of backups.
- **Exceptions:** Legal retention requirement (e.g. security-incident investigation, sector regulator) - document the basis and period; Anonymised statistics (IR Art. 9: anonymised data is not personal data)
- **Source read (primary):** [Personal Data Protection Law (Royal Decree M/19 of 9/2/1443H, amended by M/148 of 5/9/1444H), SDAIA English translation V2 (April 2023); SDAIA: The Implementing Regulation of the Personal Data Protection Law (English, bundled with the Regulation on Personal Data Transfer outside the Kingdom)](https://sdaia.gov.sa/en/SDAIA/about/Documents/Personal%20Data%20English%20V2-23April2023-%20Reviewed-.pdf)
- **Not verified:** The PDPL sets no numeric retention period for visitor data; the period must come from the owner's policy or another law. No Saudi visitor-log retention period was found.

### SPT-VM-05 — Visitor system security per NCA controls and 72-hour breach notification

- **System:** `acs` · **Confidence:** local · **Severity:** critical_review
- **Standard:** PDPL Articles 19-20; PDPL Implementing Regulation Articles 23 and 24 · **Saudi overlay:** Saudi Arabia - PDPL and its Implementing Regulation (SDAIA); applies to processing of personal data in the Kingdom; NCA ECC-2:2024 where the entity is in scope
- **Applies when:** Visitor management servers, kiosks, cloud services and integrations holding visitor personal data.
- **Requirement:** Controller implements organisational, administrative and technical measures and complies with NCA controls, standards and rules (or recognised best practice where not obliged to follow NCA) (IR 23). Notify the Competent Authority within 72 hours of becoming aware of an incident that may harm personal data or the data subject, with the stated content; late information supplied as soon as possible with justification; keep copies of reports (IR 24).
- **Source read (primary):** [SDAIA: The Implementing Regulation of the Personal Data Protection Law (English, bundled with the Regulation on Personal Data Transfer outside the Kingdom)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulation.pdf)
- **Not verified:** SDAIA's 2026 draft amendments reportedly remove the harm threshold for 72-hour notification (secondary reports); adoption not verified.

### SPT-VM-06 — Keep the visitor-processing record for the processing period plus 5 years

- **System:** `acs` · **Confidence:** local · **Severity:** warning
- **Standard:** PDPL Implementing Regulation Article 33 · **Saudi overlay:** Saudi Arabia - PDPL and its Implementing Regulation (SDAIA); applies to processing of personal data in the Kingdom
- **Applies when:** The owner/operator acting as Controller of the visitor management system (handover documentation).
- **Requirement:** Retain the written record of processing activities during processing plus five years from completion; record includes purposes, categories of data and subjects, retention periods for each category where possible, recipients, transfers outside the Kingdom and security measures.
- **Source read (primary):** [SDAIA: The Implementing Regulation of the Personal Data Protection Law (English, bundled with the Regulation on Personal Data Transfer outside the Kingdom)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulation.pdf)
- **Not verified:** This is the record ABOUT processing, not the visitor data itself. Contractor role is to supply the inputs at handover; Controller obligation sits with the owner.

### SPT-VZ-01 — Virtualisation cluster sized N+1 (one host of spare capacity)

- **System:** `servers_storage` · **Confidence:** spec · **Severity:** warning
- **Standard:** Microsoft Failover Clustering team, 'Virtual Machine Density Flexibility in Windows Server 2008 R2 Failover Clustering' (Steven Ekren, 2010)
- **Applies when:** Hyper-V/VMware clusters hosting ELV, BMS, VMS, ACS and integration servers where loss or maintenance of one host must not stop services.
- **Requirement:** No dedicated passive node required; all nodes can host VMs while the cluster keeps the equivalent of 1 node of capacity unallocated (total across all nodes), so VMs can be placed if a node fails or is taken out of membership (e.g. patching), avoiding memory over-commitment.
- **Calculation:** Sum of VM memory (and CPU) demand <= usable capacity of (N - 1) hosts, using the largest host as the one removed. In vSphere use HA admission control (host failures cluster tolerates = 1).
- **Exceptions:** Single-host edge deployments where the owner accepts downtime
- **Source read (primary):** [Microsoft Tech Community - Failover Clustering blog (originally MSDN, 28 Jun 2010)](https://techcommunity.microsoft.com/blog/failoverclustering/virtual-machine-density-flexibility-in-windows-server-2008-r2-failover-clusterin/371629)
- **Not verified:** Windows Server 2008 R2-era vendor guidance. VMware vSphere 8 admission-control pages (techdocs.broadcom.com) were not readable (JavaScript site), so the vSphere percentage formula is not quoted. No standard mandates N+1; it is design practice.

### SPT-VZ-02 — Dedicated, firewalled management network for hypervisors

- **System:** `servers_storage` · **Confidence:** code · **Severity:** warning
- **Standard:** NIST SP 800-125 (2011) section 4.1 hypervisor recommendations; NIST SP 800-125A Rev.1 (2018) HY-SR-19 and HY-SR-20 · **Saudi overlay:** NCA ECC-2:2024 2-5-3-1 segmentation applies in KSA (see SPT-NS-01); ECC does not name hypervisor management networks
- **Applies when:** Every hypervisor host and its management interfaces (vCenter/SCVMM, iDRAC/iLO, host management NICs).
- **Requirement:** Restrict administrative access to hypervisor management interfaces; protect management channels with a dedicated management network or authenticated and encrypted (FIPS 140-2 validated) communications (800-125). Allocate a dedicated physical NIC, or if not feasible a dedicated virtual network segment, for hypervisor management, with firewall rules defining the subnets allowed in (HY-SR-20). Administer all hypervisors centrally (EVMS) with enforced gold-standard configurations (HY-SR-19).
- **Source read (primary):** [NIST SP 800-125 Guide to Security for Full Virtualization Technologies; NIST SP 800-125A Rev.1 Security Recommendations for Server-based Hypervisor Platforms](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-125Ar1.pdf)
- **Not verified:** NIST guidance ('should'), not a mandatory code in KSA. FIPS 140-2 reference is US-specific; in KSA cryptography follows NCA National Cryptographic Standards (not opened).

### SPT-VZ-03 — Live migration on a dedicated, authenticated network segment

- **System:** `servers_storage` · **Confidence:** code · **Severity:** warning
- **Standard:** NIST SP 800-125A Rev.1 (2018) HY-SR-13
- **Applies when:** Clusters using vMotion / Hyper-V Live Migration.
- **Requirement:** Use a secure authentication protocol; pass administrator credentials only to the destination host; migrate memory and processor state over a secure network connection; use a dedicated virtual network segment in both source and destination hosts for this traffic.
- **Calculation:** Allow one migration VLAN/NIC pair per host in the network port count.
- **Source read (primary):** [NIST SP 800-125A Rev.1 Security Recommendations for Server-based Hypervisor Platforms (June 2018)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-125Ar1.pdf)
- **Not verified:** Guidance, not KSA-mandated.

### SPT-VZ-04 — Hypervisor patching, tested before production (vendor-certified in OT)

- **System:** `servers_storage` · **Confidence:** local · **Severity:** critical_review
- **Standard:** NIST SP 800-125 section 4.1; NCA ECC-2:2024 2-3-3-3 and 2-10-3-4; NCA OTCC-1:2022 2-3-1-3 and 2-4-1-15 · **Saudi overlay:** NCA ECC-2:2024 and OTCC-1:2022 (KSA)
- **Applies when:** Hypervisors, host firmware and management servers; OTCC clauses apply where the cluster hosts OT/ICS (BMS, SCADA, fire/ELV supervisory) workloads.
- **Requirement:** Install all hypervisor updates as released by the vendor; centralised patch management may be used (800-125). Patch management for systems, applications and devices (ECC 2-3-3-3), with integrity and effectiveness of updates verified in a non-production environment before applying (ECC 2-10-3-4). In OT: periodic patches per vendor guidance and change management (OTCC 2-3-1-3); patches for production assets certified by the vendor and tested in a separate environment first (OTCC 2-4-1-15).
- **Calculation:** Include a test/staging host or nested lab in the BOQ where OTCC applies.
- **Source read (primary):** [NCA Essential Cybersecurity Controls ECC-2:2024 (English translation); NCA Operational Technology Cybersecurity Controls OTCC-1:2022 (English); NIST SP 800-125](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- **Not verified:** No patch interval (days) is given in ECC or OTCC for hypervisors; OTCC vulnerability-assessment intervals (3/6/12 months by level) appear in a table whose column mapping was not reliable in the text extract.

### SPT-VZ-05 — Do not mix OT/ELV and corporate VMs on one resource pool unless same security level

- **System:** `servers_storage` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NIST SP 800-125 (2011) section 3.2 partitioning and isolation; NCA OTCC-1:2022 2-4-1-1, 2-4-1-9; NCA ECC-2:2024 4-2-3-2 (separation of virtual servers in hosting) · **Saudi overlay:** NCA OTCC-1:2022 / ECC-2:2024 (KSA)
- **Applies when:** Shared virtualisation platforms proposed to host both OT/ELV (BMS, ACS, VMS, fire graphics, SCADA) and corporate IT workloads.
- **Requirement:** Logical partitioning may share processors/RAM across guests in a pool of resources with the same security impact level categorisation; physical partitioning gives stronger security (800-125). OT/ICS must be segmented logically or physically from other networks and direct corporate-OT communication prevented (OTCC 2-4-1-1, 2-4-1-9). Hosting providers must separate the entity's environment, especially virtual servers, from others (ECC 4-2-3-2).
- **Calculation:** Default: separate OT/ELV cluster (or at least separate hosts, vSwitches and physical uplinks per zone). Co-hosting needs a documented zone/conduit assessment.
- **Source read (primary):** [NIST SP 800-125; NCA Operational Technology Cybersecurity Controls OTCC-1:2022 (English); NCA Essential Cybersecurity Controls ECC-2:2024 (English translation)](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-125.pdf)
- **Not verified:** No source states outright 'OT VMs shall not share a hypervisor with IT VMs'; this rule is the combination of 800-125 same-impact-level pooling and OTCC segmentation. Engineer review required.

### SPT-VZ-06 — Backup scope, offline copy and recovery testing (ECC/OTCC)

- **System:** `servers_storage` · **Confidence:** local · **Severity:** critical_review
- **Standard:** NCA ECC-2:2024 2-9-3 (2.9.3.1-2.9.3.3); NCA OTCC-1:2022 2-8-1-1 to 2-8-1-4 · **Saudi overlay:** NCA ECC-2:2024 and OTCC-1:2022 (KSA)
- **Applies when:** VM backups for ELV/BMS/OT servers and their controllers' configuration.
- **Requirement:** Backups cover critical technology and information assets; ability to recover quickly after incidents; periodic testing of backup recovery (ECC 2-9-3). In OT: backups of all OT/ICS assets stored in centralised and offline locations; critical configuration files and engineering files included; periodic backups per asset classification; access, storage and transfer of backups secured (OTCC 2-8-1).
- **Source read (primary):** [NCA Essential Cybersecurity Controls ECC-2:2024 (English translation); NCA Operational Technology Cybersecurity Controls OTCC-1:2022 (English)](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** No backup frequency or retention number is given in either document.

### SPT-VZ-07 — 3-2-1 backup copies with rollback of at least 7 days

- **System:** `servers_storage` · **Confidence:** spec · **Severity:** warning
- **Standard:** CISA 'Back Up Business Data' guidance (3-2-1 rule)
- **Applies when:** Backup storage sizing for virtualised ELV/ICT platforms.
- **Requirement:** 3 copies of important files; 2 different types of storage media; 1 copy stored off-site. Automate regular backups; protect backups (physical security, encryption, offline copies); test full and partial restores and confirm data can be rolled back at least seven days.
- **Calculation:** Backup capacity >= protected data x retention points (>= 7 daily restore points) x copies, with one copy on a different medium and one off-site/offline.
- **Source read (primary):** [CISA, Back Up Business Data (web page)](https://www.cisa.gov/back-business-data)
- **Not verified:** US agency guidance, not a KSA requirement; the 7-day rollback figure is from the same page. Sizing formula is SPT's derivation, not CISA's.

### SPT-RM-01 — No direct internet exposure of BMS/OT/ELV systems

- **System:** `system_integration` · **Confidence:** local · **Severity:** error
- **Standard:** NCA OTCC-1:2022 2-4-1-7, 2-4-1-9, 2-4-1-12; CISA/FBI/EPA/DOE OT fact sheet (May 2025) · **Saudi overlay:** NCA OTCC-1:2022 (KSA)
- **Applies when:** BMS head-ends, SCADA, fire alarm graphics, ACS/VMS servers, IoT gateways and dashboards that would be reachable from outside the site.
- **Requirement:** Direct exposure of remote authentication and access management services on external-facing hosts must be prevented (OTCC 2-4-1-7); no direct corporate-OT communication - route through a dedicated, hardened jump host/solution in the DMZ (2-4-1-9); dedicated gateways segment OT from corporate (2-4-1-12). CISA: remove OT connections to the public internet; identify public-facing assets and remove unintentional exposure.
- **Calculation:** BOQ: DMZ firewall pair + jump host/remote access gateway; no port-forwards or public IPs on OT devices.
- **Source read (primary):** [NCA Operational Technology Cybersecurity Controls OTCC-1:2022 (English); CISA/FBI/EPA/DOE fact sheet: Primary Mitigations to Reduce Cyber Threats to Operational Technology (TLP:CLEAR, 6 May 2025)](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** OTCC applies to entities NCA designates; for private commercial buildings it is practice, not law. CISA is US guidance.

### SPT-RM-02 — Remote access only via secure gateway with MFA, time-limited, recorded

- **System:** `system_integration` · **Confidence:** local · **Severity:** error
- **Standard:** NCA OTCC-1:2022 2-2-1-7, 2-4-1-10, 2-11-1-6; NCA ECC-2:2024 2.2.3.2; CISA OT fact sheet (May 2025) · **Saudi overlay:** NCA ECC-2:2024 and OTCC-1:2022 (KSA)
- **Applies when:** Vendor/contractor or operator remote access to BMS, ELV, SCADA and integration platforms, including remote dashboards with control capability.
- **Requirement:** Remote access restricted and enabled only when necessary and justified, after risk assessment; through trusted multi-factor authenticated and encrypted channel, for a defined period, least privilege; sessions monitored and recorded (OTCC 2-2-1-7). DMZ remote access point not connected to OT unless needed; session MFA, recorded, time-limited (2-4-1-10). MFA required for remote access (ECC 2.2.3.2). CISA: private IP connection/VPN with phishing-resistant MFA; least-privilege remote access; disable dormant accounts.
- **Source read (primary):** [NCA Operational Technology Cybersecurity Controls OTCC-1:2022 (English); NCA Essential Cybersecurity Controls ECC-2:2024 (English translation); CISA/FBI/EPA/DOE fact sheet: Primary Mitigations to Reduce Cyber Threats to Operational Technology (TLP:CLEAR, 6 May 2025)](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** IEC 62443-3-3 SR 1.13 (access via untrusted networks) is named in the ISA table of contents but its text was not read (licensed).

### SPT-RM-03 — Outsourced monitoring centres using remote access must be in KSA

- **System:** `system_integration` · **Confidence:** local · **Severity:** critical_review
- **Standard:** NCA ECC-2:2024 4.1.3.2 · **Saudi overlay:** NCA ECC-2:2024 (KSA)
- **Applies when:** Contracts where a third party provides monitoring and operations services by remote access (e.g. remote BMS/ELV monitoring, managed SOC/NOC) for an ECC-scope entity.
- **Requirement:** Cybersecurity managed service centres for monitoring and operations which use remote access shall be fully located in the Kingdom of Saudi Arabia; risk assessment and mitigation before signing (4.1.3.1).
- **Source read (primary):** [NCA Essential Cybersecurity Controls ECC-2:2024 (English translation)](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- **Not verified:** Text says 'cybersecurity managed service centers'; whether a building-systems remote monitoring centre falls under it is an interpretation for the client's cybersecurity function.

### SPT-RM-04 — Central time synchronisation to a trusted source for all servers and ELV/OT systems

- **System:** `system_integration` · **Confidence:** local · **Severity:** warning
- **Standard:** NCA ECC-2:2024 2.3.3.4; NIST SP 800-125 section 4.1 · **Saudi overlay:** NCA ECC-2:2024 (KSA)
- **Applies when:** Servers, hypervisors, NVRs/VMS, ACS controllers, BMS, fire alarm network graphics and historians whose events must correlate.
- **Requirement:** Centralised clock synchronisation with an accurate and trusted source, such as sources provided by SASO (ECC 2.3.3.4). Synchronise the virtualised infrastructure to a trusted authoritative time server (800-125).
- **Calculation:** BOQ: site NTP servers (redundant pair) referenced to SASO or GNSS; NTP allowed through each zone conduit.
- **Source read (primary):** [NCA Essential Cybersecurity Controls ECC-2:2024 (English translation); NIST SP 800-125](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- **Not verified:** No accuracy figure (ms) is stated. IEC 62443-3-3 SR 2.11 (timestamps) text not read.

### SPT-RM-05 — Dashboards/historians fed from OT via DMZ and proxies, not direct

- **System:** `system_integration` · **Confidence:** local · **Severity:** critical_review
- **Standard:** NCA OTCC-1:2022 2-4-1-11, 2-4-1-13, 2-4-1-6, 2-4-1-14 · **Saudi overlay:** NCA OTCC-1:2022 (KSA)
- **Applies when:** Enterprise dashboards, reporting servers, energy/analytics platforms and historian replicas that read BMS/SCADA/ELV data.
- **Requirement:** Proxies must be employed between corporate and OT/ICS zones for all machine-to-machine traffic (2-4-1-11); any system that needs services from the corporate zone resides in a dedicated DMZ (2-4-1-13); connections between zones limited to the minimum (2-4-1-6); industrial protocols and ports limited to the minimum (2-4-1-14).
- **Calculation:** Place the reporting/dashboard server or historian mirror in the DMZ; OT pushes outbound to it.
- **Source read (primary):** [NCA Operational Technology Cybersecurity Controls OTCC-1:2022 (English)](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** 'Historian mirror in DMZ' is SPT's design reading of 2-4-1-11/13, not wording from OTCC. Alarm-historian retention period: no source found.

### SPT-RM-06 — Change default passwords on all remotely reachable OT/IoT devices before handover

- **System:** `system_integration` · **Confidence:** spec · **Severity:** error
- **Standard:** CISA/FBI/EPA/DOE fact sheet 'Primary Mitigations to Reduce Cyber Threats to OT' (May 2025) [CPG 2.A-2.C]; NCA OTCC-1:2022 2-2-1-8 · **Saudi overlay:** NCA OTCC-1:2022 2-2-1-8 (secure and complex password standards) (KSA)
- **Applies when:** Controllers, gateways, cameras, NVRs, IoT edge devices and web HMIs commissioned by SPT.
- **Requirement:** Change default passwords immediately and use strong, unique passwords, especially on devices that can control OT systems or processes (CISA). Secure and complex password standards must be implemented (OTCC 2-2-1-8).
- **Source read (primary):** [CISA/FBI/EPA/DOE fact sheet: Primary Mitigations to Reduce Cyber Threats to Operational Technology (TLP:CLEAR, 6 May 2025); NCA Operational Technology Cybersecurity Controls OTCC-1:2022 (English)](https://www.cisa.gov/sites/default/files/2025-05/fact-sheet-primary-mitigations-to-reduce-cyber-threats-to-operational-technology-508c.pdf)
- **Not verified:** No password length/complexity number is given in either source read.

### SPT-MQ-01 — MQTT over TLS (port 8883); no plain 1883 across zones

- **System:** `system_integration` · **Confidence:** code · **Severity:** warning
- **Standard:** OASIS MQTT v5.0 section 4.2 (non-normative port note), 5.4.5 and 5.4.12.3; NCA ECC-2:2024 2-8-3 · **Saudi overlay:** NCA ECC-2:2024 2-8 cryptography (National Cryptographic Standards) (KSA)
- **Applies when:** Any MQTT link between field gateways/IoT devices and a broker, and broker-to-platform links, especially crossing a zone boundary or untrusted network.
- **Requirement:** TCP ports 8883 and 1883 are registered with IANA for MQTT TLS and non-TLS communication respectively (non-normative). TLS can provide encryption; avoid TLS cipher suites with NULL encryption (5.4.5). Secured transport profile: MQTT over TLS providing authentication, integrity and privacy (5.4.12.3). In KSA, cryptography shall follow NCA National Cryptographic Standards at the level suited to data sensitivity (ECC 2-8-3).
- **Calculation:** Firewall rules: allow 8883/tcp (or 443 for MQTT over WebSocket/TLS) between defined zones only; block 1883 at zone boundaries.
- **Exceptions:** Plain 1883 inside a single trusted zone or over a VPN may be accepted after risk assessment (MQTT 5.4.5 notes VPNs can provide privacy)
- **Source read (primary):** [OASIS Standard MQTT Version 5.0 (7 March 2019); NCA Essential Cybersecurity Controls ECC-2:2024 (English translation)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)
- **Not verified:** The 8883 statement is a non-normative comment in the MQTT spec. MQTT v3.1.1 text was not opened (port assignment assumed identical but not verified). NCA National Cryptographic Standards (NCS-1:2020) not opened, so no TLS version/cipher list is given.

### SPT-MQ-02 — Broker authentication and per-topic ACLs; restrict '#' wildcard

- **System:** `system_integration` · **Confidence:** code · **Severity:** warning
- **Standard:** OASIS MQTT v5.0 sections 5.4.1, 5.4.2, 5.4.3, 5.4.7 · **Saudi overlay:** NCA ECC-2:2024 2.2.3.3 least-privilege principle (KSA)
- **Applies when:** MQTT brokers used for BMS/IoT/ELV integration.
- **Requirement:** Clear-text, obfuscated or absent authentication can give rise to man-in-the-middle and replay attacks; TLS client certificates can authenticate clients (5.4.1). After authentication the server should check authorisation, including that the client may use its Client Identifier; provide access controls restricting which Topics a client may publish to and which Topic Filters it may subscribe to; consider limiting broad Topic Filters such as '#' (5.4.2). With basic authentication the client cannot authenticate the server; TLS certificates should be checked against the hostname (5.4.3, 5.4.7).
- **Calculation:** Deliver an ACL matrix: one row per client ID with allowed publish topics and subscribe filters.
- **Source read (primary):** [OASIS Standard MQTT Version 5.0 (7 March 2019)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)
- **Not verified:** Spec language is 'should'; brokers differ in ACL syntax. Anonymous access is not explicitly forbidden by the spec.

### SPT-MQ-03 — Choose MQTT QoS per message type

- **System:** `system_integration` · **Confidence:** code · **Severity:** warning
- **Standard:** OASIS MQTT v5.0 sections 3.3.1.2 (Table 3-2) and 4.3.1-4.3.3
- **Applies when:** Integration design (points list / topic map) for telemetry, alarms and commands carried over MQTT.
- **Requirement:** QoS 0 = at most once: no response, no retry; message arrives once or not at all. QoS 1 = at least once: acknowledged by PUBACK; duplicates possible. QoS 2 = exactly once: for use when neither loss nor duplication is acceptable; two-step acknowledgement with increased overhead. QoS value 3 (both bits set) is malformed.
- **Calculation:** Topic map must state QoS for each topic; alarms/events that must not be lost need QoS >= 1 with duplicate-tolerant handling, or QoS 2.
- **Exceptions:** Sparkplug B fixes QoS per message type (see SPT-MQ-06)
- **Source read (primary):** [OASIS Standard MQTT Version 5.0 (7 March 2019)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)
- **Not verified:** The QoS definitions are normative; the assignment of alarms to QoS >= 1 is SPT design guidance derived from them, not spec text.

### SPT-MQ-04 — Retained messages for last-known state only; clear with zero-byte payload

- **System:** `system_integration` · **Confidence:** code · **Severity:** warning
- **Standard:** OASIS MQTT v5.0 section 3.3.1.3 [MQTT-3.3.1-5 to -8]
- **Applies when:** Topics published with the RETAIN flag (status, setpoints, availability).
- **Requirement:** RETAIN=1: server replaces any existing retained message for the topic and stores it for future subscribers. A retained publish with a zero-byte payload removes the retained message and is not itself stored. RETAIN=0: server neither stores nor removes the retained message.
- **Calculation:** Commissioning/decommissioning checklist: publish zero-byte retained messages to clear topics of removed devices.
- **Exceptions:** Sparkplug B data and command messages must not be retained (SPT-MQ-06)
- **Source read (primary):** [OASIS Standard MQTT Version 5.0 (7 March 2019)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)
- **Not verified:** 'Do not retain commands' is SPT practice consistent with Sparkplug NCMD retain=false; MQTT itself does not forbid it.

### SPT-MQ-05 — Non-zero Keep Alive and Will message to supervise IoT gateways

- **System:** `system_integration` · **Confidence:** code · **Severity:** warning
- **Standard:** OASIS MQTT v5.0 section 3.1.2.10 Keep Alive and section 1.2 Terminology (Will Message)
- **Applies when:** Field gateways and edge devices whose communication loss must be detected by the platform (comms-fail alarm).
- **Requirement:** Keep Alive is a two-byte value in seconds; if no packet arrives within one and a half times the Keep Alive period the server must close the connection as if the network had failed. Keep Alive 0 turns the mechanism off. Typical values are a few minutes (non-normative); maximum 65,535 s (18 h 12 min 15 s). A Will Message is published by the server when the connection is not closed normally.
- **Calculation:** Comms-fail detection time = 1.5 x Keep Alive; set Keep Alive so 1.5 x KA meets the project's comms-fail alarm time.
- **Source read (primary):** [OASIS Standard MQTT Version 5.0 (7 March 2019)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)
- **Not verified:** No standard gives a required comms-fail time for building systems; take it from the client spec.

### SPT-MQ-06 — Sparkplug B QoS/retain settings and birth/death certificates

- **System:** `system_integration` · **Confidence:** code · **Severity:** warning
- **Standard:** Eclipse Sparkplug 3.0.0 (2022-11-16): tck-id-payloads-nbirth-qos/-retain, -ndata-qos/-retain, -ddata-qos, -ncmd-qos/-retain, -ndeath-will-message(-qos, -retain), tck-id-host-topic-phid-birth/death-qos/-retain
- **Applies when:** Integrations that specify Sparkplug B (spBv1.0 namespace) between edge nodes and SCADA/host applications.
- **Requirement:** NBIRTH, NDATA, DDATA, NCMD: MQTT QoS 0, retain false. NDEATH: registered as the Will Message in CONNECT with Will QoS 1 and Will retain false, carrying the same bdSeq as the NBIRTH. Host application STATE birth and death (spBv1.0/STATE/<host_id>): QoS 1, retain true, JSON payload {online, timestamp}. NDATA only after NBIRTH/DBIRTH published.
- **Source read (primary):** [Eclipse Sparkplug Specification Version 3.0.0 (2022-11-16)](https://sparkplug.eclipse.org/specification/version/3.0/documents/sparkplug-specification-3.0.0.pdf)
- **Not verified:** Sparkplug 3.0 has no normative security statements (section 1.7); security comes from MQTT/TLS (SPT-MQ-01/02). Sparkplug 2.2 (older) differs on STATE topic/payload. ISO/IEC adoption of Sparkplug not checked.

#### Research notes

##### ELV/ICT: draft rule research notes (elvict.json)

These are draft rules for engineer review, researched 2026-12-15. Every value comes from a document opened in this session. Licensed standards (IEC 62443-3-3, the current NFPA 101, IBC/SBC 201) were not available. Where a public copy was used, its edition is named, and that edition may have been superseded.

##### Turnstiles and speed gates: acs (SPT-TS-01..07)
- **Governing standards:**
  - NFPA 101-2012, 7.2.1.11 (turnstiles) and 7.2.1.10 (revolving doors). Public.Resource.Org copy on archive.org.
  - IBC 2018+ security access turnstiles. Secondary source only: iDigHardware.
  - 2010 ADA Standards 404.2.1, 404.3.7 and 404.2.3 (U.S. Access Board).
  - PERCo ST-01 speed gate operation manual.
- **Key values:**
  - No obstruction of required egress. Allowed only for free-turning units at or below 39 in./990 mm where revolving doors are permitted. Never in assembly occupancies (12/13.2.2.2.9-10).
  - Egress credit: 50 persons per turnstile, at most 50 % of egress width. The unit must freewheel on loss of power and on staff release, be at or below 990 mm high, and have at least 420 mm clear width.
  - Units over 990 mm count as revolving doors: book-fold to 915 mm, and a swing door within 3050 mm.
  - Clear width in or to exits: 420 mm up to 990 mm height, 560 mm above.
  - IBC (secondary):
    - Building must be sprinklered.
    - Lanes at least 22 in. wide.
    - 50 persons per lane if the lane is under 32 in.
    - Barriers open on power loss and on fire alarm, detection or sprinkler activation, and stay open until reset.
    - Manual release holds barriers open for at least 30 s, with staff assigned.
  - ADA: a turnstile is never part of an accessible route. The accessible gate needs 32 in./815 mm clear, or 36 in./915 mm if the opening is more than 24 in. deep.
  - PERCo fire alarm input:
    - Normally-closed contact, held at least 2 s to trigger.
    - Panels open and all other commands are ignored.
    - Panels close 3 s after the signal clears.
    - On power loss the panels are unlocked and can be pushed open.
    - The manufacturer says separate emergency exits are still needed.
- **Conflict flagged:** TS-04 conflicts with TS-02. NFPA 101 credits only low turnstiles, while the IBC credits tall security turnstiles.
- **Gaps:**
  - The ICC/UpCodes text of IBC 1010.3 (403/404).
  - The SBC 201/801 turnstile clauses.
  - Boon Edam Speedlane and Gunnebo SpeedStile manuals: specifiedby, manuals.online, all-guidesbox and hansab all returned 403/404. A search snippet says Gunnebo FP wings *hold position* on power loss, which would conflict with NFPA. This is not verified, so no rule was written.
  - No standard for anti-tailgating detection performance. EN 16005 and IEC 60839-11 were not opened.

##### Visitor management: acs (SPT-VM-01..06), confidence local
- **Governing standards:**
  - PDPL (M/19 1443H, amended by M/148 1444H), SDAIA English V2.
  - The PDPL Implementing Regulation, SDAIA English.
  - NCA ECC-2:2024, referenced through IR Art. 23.
- **Key values:**
  - No copying or imaging of official ID documents unless law or a public authority requires it (Law 28, IR 31).
  - Collect the minimum data, with a data map (Law 11(3), IR 19).
  - Privacy notice before collection, including the storage period (Law 12, IR 4).
  - Destroy the data when its purpose ends, including backups (Law 18, IR 8).
  - Notify SDAIA of a breach within 72 h (IR 24).
  - Keep the processing record for the processing period plus 5 years (IR 33).
- **Gaps:**
  - The PDPL sets no numeric retention period for visitor logs.
  - No Saudi source for badge expiry or visitor-credential lifetime. ECC 2-2 covers logical access only.
  - No visitor-management standard found.
  - The adoption status of SDAIA's Oct-Nov 2026 draft IR amendments (which reportedly remove the harm threshold for the 72 h notice) is unchecked.
  - Whether HCIS or sector directives supply a "required by law" basis for ID copying is unchecked.

##### Server virtualisation: servers_storage (SPT-VZ-01..07)
- **Governing standards:**
  - NIST SP 800-125 (2011).
  - NIST SP 800-125A Rev.1 (2018), HY-SR-13, -19 and -20.
  - NCA ECC-2:2024: 2-3-3-3, 2-9-3, 2-10-3-4 and 4-2-3-2.
  - NCA OTCC-1:2022: 2-3-1-3, 2-4-1-15 and 2-8-1.
  - Microsoft Failover Clustering blog (2010, Windows Server 2008 R2).
  - CISA "Back Up Business Data".
- **Key values:**
  - N+1: keep one node's capacity unallocated across the cluster.
  - Management traffic on a dedicated NIC, or a VLAN plus a firewall allow-list.
  - Live migration on a dedicated segment.
  - Patches tested in a non-production environment first (ECC). In OT they must also be vendor-certified (OTCC).
  - Share a resource pool only between guests of the same security impact level.
  - OT backups centralised and offline, including configuration and engineering files.
  - 3-2-1 copies, with rollback of at least 7 days.
- **Gaps:**
  - The vSphere 8 HA admission-control text: techdocs.broadcom.com is a JavaScript site and download3.vmware.com did not resolve.
  - No current Microsoft Learn page on N+1.
  - No mandated patch interval.
  - No backup frequency or retention number in ECC or OTCC.
  - The NCA National Cryptographic Standards (NCS-1:2020) were not opened.

##### Dashboards and remote monitoring: system_integration (SPT-RM-01..06)
- **Governing standards:**
  - NCA OTCC-1:2022: 2-2-1-7, 2-2-1-8, 2-4-1-6/7/9/10/11/12/13/14 and 2-11-1-6.
  - NCA ECC-2:2024: 2.2.3.2, 2.3.3.4 and 4.1.3.2.
  - CISA/FBI/EPA/DOE OT fact sheet (May 2025).
- **Key values:**
  - No internet exposure of OT.
  - Remote access through a DMZ jump host, with MFA, time limits, recording and least privilege.
  - Remote monitoring centres located in KSA. Applies to cybersecurity managed services; extending it to building systems is an interpretation.
  - Central time sync to a trusted source such as SASO.
  - Proxies and a DMZ for OT-to-corporate machine-to-machine data, such as dashboards and historians.
  - Change default passwords.
- **Gaps:**
  - The IEC 62443-3-3 SR 1.13 and SR 2.11 text is licensed and was not read (the BIS mirror is blocked).
  - No source for alarm-historian retention. The only retention figure is ECC 12 months for security event logs (SPT-NS-04).
  - No time-accuracy figure.

##### MQTT: system_integration (SPT-MQ-01..06)
- **Governing standards:**
  - OASIS MQTT v5.0 (7 Mar 2019).
  - Eclipse Sparkplug 3.0.0 (2022-11-16).
  - NCA ECC-2:2024 2-8-3.
- **Key values:**
  - Port 8883 is TLS and 1883 is non-TLS. This is an IANA registration, mentioned only in a non-normative note.
  - Avoid NULL cipher suites.
  - Broker authorisation, per-topic ACLs, and limits on the `#` wildcard.
  - QoS 0, 1 and 2 definitions.
  - Retained-message semantics: a zero-byte payload clears the retained message.
  - Keep Alive: the server disconnects at 1.5 × Keep Alive; the maximum is 65,535 s.
  - Sparkplug: data and command messages at QoS 0, not retained. NDEATH is the Will message at QoS 1, not retained. STATE messages are QoS 1 and retained.
- **Gaps:**
  - The MQTT v3.1.1 text was not opened.
  - NCA NCS (TLS versions and ciphers) not opened.
  - Sparkplug has no normative security clauses.
  - The ISO/IEC status of Sparkplug was not checked.


## Power testing gaps and the three new systems

### SPT-TG-01 — Infrared thermography interval for electrical equipment (condition-based)

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 70B-2023 9.2.2 and Table 9.2.2 (numbered Table 10.1.2.1 in the Second Correlating Revision report SCR-4, 2022); row "All equipment - Infrared thermography", reference 11.17 · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Energized electrical equipment in an electrical maintenance program where manufacturer recommendations are not provided or available and failure would present unacceptable risk to personnel or environment (NFPA 70B 9.2.2).
- **Requirement:** Infrared thermography at intervals not greater than: Condition 1 = 12 months; Condition 2 = 12 months; Condition 3 = 6 months (equipment condition per the 70B condition assessment).
- **Exceptions:** Manufacturer recommendations, where provided, govern the interval (70B 9.2.1).; Interval may be modified per 70B 9.1.2 (maintenance frequency modifications) - not read in detail.
- **Source read (primary):** [NFPA 70B-2022 cycle, Second Correlating Revision report (Second Correlating Revision No. 4, revising Table 9.2.2)](https://docinfofiles.nfpa.org/files/AboutTheCodes/70B/70B_F2022_NEC_AAC_SD_SCRReport.pdf)
- **Not verified:** Read in the NFPA committee SCR report (pre-publication text for the 2023 edition), not in the published 70B-2023; table number appears as 10.1.2.1 inside the report but the revised 9.2.2 text calls it Table 9.2.2. Condition 1/2/3 definitions (70B 9.2) not read. NFPA 70B-2026 not checked.

### SPT-TG-02 — Minimum circuit loading during infrared thermography

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 70B-2023 7.4.4, 7.4.5, 7.4.6 (as summarised in secondary source); 7.2.1.1 (thermographic inspection of connections with nominal current flow per Section 7.4) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Any infrared thermographic inspection performed to satisfy NFPA 70B.
- **Requirement:** Perform IR inspection at normal circuit loading; where normal loading is not feasible, loading of not less than 40 percent of normal (nominal) circuit loading is permitted. Circuit loading characteristics shall be documented.
- **Exceptions:** None stated in source; 40% is a permitted fallback, not the target.
- **Source read (secondary):** [Craig F. Nelson (JM Test Systems), "Planned Maintenance as a Safety Requirement" (irinfo.org article PDF, Jan 2024); NFPA SCR-3 for 7.2.1.1](https://irinfo.org/images/articles/pdf/aom_jan-2024.pdf)
- **Not verified:** Clause 7.4.5 wording was read only as a bullet paraphrase in a trade article ("minimum 40 percent of normal"); exact NFPA wording (nominal vs rated load) not verified. 7.2.1.1 text verified in the NFPA SCR report. NFPA 70B-2026 reportedly changes 7.4.5 (continuous monitoring devices) - not checked.

### SPT-TG-03 — Thermography delta-T severity: comparison between similar components under similar load

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ANSI/NETA MTS-2007 Table 100.18 "Thermographic Survey Suggested Actions Based on Temperature Rise" (as reproduced by Fluke with NETA courtesy) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Hot spot evaluated against a similar component (e.g. same terminal on another phase) under similar loading.
- **Requirement:** dT 1-3 C: possible deficiency, warrants investigation. dT 4-15 C: indicates probable deficiency, repair as time permits. dT >15 C: major discrepancy, repair immediately.
- **Calculation:** dT = T(hot component) - T(similar reference component), same load.
- **Exceptions:** NETA notes the values are guidelines "in the absence of consensus standards for dT"; alternative is the standards-based temperature rating method.
- **Source read (secondary):** [Fluke application note "Electrical inspections using thermal imaging" (J. White, Shermco, for Fluke; 2008/2010), reproducing NETA Table 100.18](https://media.fluke.com/e5fe5900-3285-4e45-8896-b10600678538_original%20file.pdf)
- **Not verified:** Edition read is MTS-2007; current NETA MTS/ATS editions (2023/2025) not opened - bands believed unchanged but not verified.

### SPT-TG-04 — Thermography delta-T severity: comparison with ambient air

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ANSI/NETA MTS-2007 Table 100.18 (over-ambient column) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Hot spot evaluated against ambient air temperature (no similar component available).
- **Requirement:** dT 1-10 C: possible deficiency, warrants investigation. 11-20 C: probable deficiency, repair as time permits. 21-40 C: monitor until corrective measures can be accomplished. >40 C: major discrepancy, repair immediately.
- **Calculation:** dT = T(component) - T(ambient air).
- **Exceptions:** Heating is roughly proportional to I^2; load at time of scan strongly affects dT (see SPT-TG-02).
- **Source read (secondary):** [Fluke application note reproducing NETA Table 100.18 (ANSI/MTS-07)](https://media.fluke.com/e5fe5900-3285-4e45-8896-b10600678538_original%20file.pdf)
- **Not verified:** Same caveats as SPT-TG-03. Saudi ambient (often >40 C in outdoor/unconditioned rooms) does not change dT bands but affects absolute temperature limits - not addressed by source.

### SPT-TG-05 — Thermography method: covers removed, dT to reference recorded

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 70B-2023 7.4.1, 7.4.2, 7.4.3 · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Infrared thermographic inspection of electrical equipment.
- **Requirement:** 7.4.1: thermography used to verify dT of similar components under similar loading and between components and ambient air. 7.4.2: remove covers to provide clear line of sight to the equipment scanned. 7.4.3: document temperature differences between area of concern and reference area.
- **Exceptions:** IR windows / viewing panes are commonly used instead of removing covers - acceptability under 7.4.2 not verified.
- **Source read (secondary):** [FLIR "Reviewing the Specific Thermography Regulations within NFPA 70B 2023" and C.F. Nelson irinfo article (both quote 7.4.x)](https://irinfo.org/images/articles/pdf/aom_jan-2024.pdf)
- **Not verified:** Clause text read only as quoted/paraphrased by FLIR and irinfo; not read in NFPA text. Removing covers on energized gear triggers NFPA 70E/arc-flash PPE requirements (not researched here).

### SPT-IR-01 — Minimum insulation resistance of LV installation circuits (IEC 60364-6 Table 6A)

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 60364-6:2006 (Ed.1) 61.3.3 and Table 6A · **Saudi overlay:** not verified (SBC 401 is understood to be IEC 60364-based but its verification clause was not opened)
- **Applies when:** Initial verification of each circuit of a low-voltage installation, appliances disconnected, measured between live conductors and the protective conductor connected to earth (live conductors may be connected together).
- **Requirement:** SELV and PELV: test 250 V d.c., IR >= 0.5 MOhm. Up to and including 500 V (incl. FELV): test 500 V d.c., IR >= 1.0 MOhm. Above 500 V: test 1000 V d.c., IR >= 1.0 MOhm.
- **Exceptions:** Where SPDs or other equipment cannot reasonably be disconnected (e.g. socket-outlets with SPD), test voltage for that circuit may be reduced to 250 V d.c. but IR must be at least 1 MOhm.; National deviation: China and Spain use 0.5 MOhm for circuits up to 500 V (Note 5).; Table 6A also applies to non-earthed protective conductors to earth.
- **Source read (primary):** [IEC 60364-6:2006 Low-voltage electrical installations - Part 6: Verification (iTeh preview copy)](https://cdn.standards.iteh.ai/samples/10983/c821d9a245fe414884acbb16a57182bf/IEC-60364-6-2006.pdf)
- **Not verified:** Edition read is 2006; IEC 60364-6:2016 exists and may differ (not opened). Note 4: values are usually much higher; evident differences need investigation.

### SPT-IR-02 — NETA acceptance IR values for electrical apparatus (Table 100.1)

- **System:** `lv_distribution` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ANSI/NETA ATS-2017 / MTS-2015 Table 100.1 "Insulation Resistance Test Values - Electrical Apparatus and Systems" (other than transformer and motor windings), at 20 C · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Acceptance/maintenance IR test of switchgear, busway, cables and other apparatus where no manufacturer data or consensus standard applies.
- **Requirement:** Nominal rating -> min DC test voltage / recommended min IR: 250 V -> 500 V / 25 MOhm; 600 V -> 1000 V / 100 MOhm; 1000 V -> 1000 V / 100 MOhm; 2500 V -> 1000 V / 500 MOhm; 5000 V -> 2500 V / 1500 MOhm; 8000 V -> 2500 V / 2500 MOhm; 15000 V -> 2500 V / 5000 MOhm; 25000 V -> 5000 V / 10000 MOhm; 34500 V and above -> 5000 V / 100000 MOhm.
- **Calculation:** Correct readings to 20 C before comparing (temperature correction table not read).
- **Exceptions:** Values are "representative"; use in the absence of consensus standards / manufacturer data.
- **Source read (secondary):** [TestGuy forum article reproducing ANSI/NETA ATS-2017 & MTS-2015 Tables 100.1 and 100.5](https://forum.testguy.net/content/240)
- **Not verified:** Secondary reproduction only. A search snippet gave 1000 MOhm for the 5000 V row whereas the TestGuy page reads 1500 MOhm - check against ANSI/NETA ATS-2025. Edition ATS-2025 not opened.

### SPT-IR-03 — NETA transformer winding IR values (Table 100.5)

- **System:** `mv_substations` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ANSI/NETA ATS-2017 / MTS-2015 Table 100.5 "Transformer Insulation Resistance" · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Acceptance/maintenance IR test of transformer windings (winding-winding and winding-ground).
- **Requirement:** Coil rating 0-600 V: test 1000 V d.c., min 100 MOhm (liquid-filled) / 500 MOhm (dry-type). 601-5000 V: 2500 V d.c., 1000 MOhm / 5000 MOhm. Above 5000 V: 5000 V d.c., 5000 MOhm / 25000 MOhm.
- **Exceptions:** Manufacturer factory test values take precedence where available (not stated in source; practice).
- **Source read (secondary):** [TestGuy forum article reproducing NETA Tables 100.1 and 100.5](https://forum.testguy.net/content/240)
- **Not verified:** Page layout garbled; column mapping (liquid vs dry) read as presented. Verify against ANSI/NETA ATS-2025.

### SPT-IR-04 — Polarization index and dielectric absorption ratio acceptance

- **System:** `lv_distribution` · **Confidence:** spec · **Severity:** warning
- **Standard:** Manufacturer guidance citing IEEE Std 43-2013 (PI = R10min/R1min; DAR = R60s/R30s) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Time-resistance IR tests on motors, cables and dry insulation systems where trending or acceptance by ratio is required.
- **Requirement:** PI < 2.0: problem; 2.0-4.0: good; > 4.0: excellent. DAR < 1.25 indicates poor insulation. Per IEEE 43-2013, when 1-minute IR at 40 C exceeds 5000 MOhm, PI is not recommended as an assessment tool.
- **Calculation:** PI = IR(10 min) / IR(1 min); DAR = IR(60 s) / IR(30 s).
- **Exceptions:** IEEE 43 class-specific minimum PI (e.g. 1.5 for Class A) not verified from a source.
- **Source read (secondary):** [AEMC Instruments (Chauvin Arnoux) "Insulation Testing Quick Reference Guide"](https://www.aemc.com/userfiles/files/resources/webinars/Insulation_Testing_Quick_Reference_Guide.pdf)
- **Not verified:** IEEE 43-2013 itself not opened (IEEE lists it Inactive-Reserved since 2024). Megger guide versions label the 2-4 band "Good" or "Okay" - not opened directly (403).

### SPT-IR-05 — Owner-spec IR acceptance for 600 V power cables (example of stricter project criterion)

- **System:** `cabling_containment` · **Confidence:** spec · **Severity:** warning
- **Standard:** University of Michigan Design Guideline 26 08 00 "Electrical Acceptance Tests" (March 2014) · **Saudi overlay:** not applicable (US owner specification, used only as a sourced example of a project criterion)
- **Applies when:** Where the project specification adopts owner-style cable acceptance tests (600 V power cables No. 4 AWG and larger).
- **Requirement:** 1000 V d.c. megger test between each pair of conductors and each conductor to ground, 15 s or until stable; IR >= 100 MOhm in one minute or less; lowest reading within 20 percent of highest (balance requirement waived if all readings > 1000 MOhm). MV 15 kV cables: 2500 V d.c. megger before and after DC hipot.
- **Exceptions:** Only where the project specification adopts it; not a code requirement.
- **Source read (primary):** [University of Michigan AEC Design Guidelines, DG 26 08 00 Electrical Acceptance Tests](https://umaec.umich.edu/desguide/tech/26/DG260800.pdf)
- **Not verified:** US university owner spec; included because it gives a numeric balance criterion not found in IEC/NETA sources read. DC hipot on MV XLPE cable is discouraged by many current standards (not researched).

### SPT-LB-01 — NFPA 110 monthly generator exercise loading

- **System:** `generators` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 110-2019 8.4.2, 8.4.2.1, 8.4.2.2; Annex A.8.4.2 (wet stacking) · **Saudi overlay:** not verified (SBC 801 is said to reference NFPA standards; adoption of NFPA 110 not checked)
- **Applies when:** Generator sets in service in an EPSS.
- **Requirement:** Exercise at least once monthly for a minimum of 30 minutes using either (1) loading that maintains the minimum exhaust gas temperatures recommended by the manufacturer, or (2) operating temperature conditions and not less than 30 percent of the EPS standby nameplate kW rating. Equivalent test loads shall be automatically replaced by emergency loads on failure of the primary source.
- **Calculation:** Minimum test kW = 0.30 x standby nameplate kW.
- **Exceptions:** Date/time decided by owner (8.4.2.1).
- **Source read (secondary):** [NFPA 110-2019 Standard for Emergency and Standby Power Systems (copy posted on archive.org; licensed copy, not an official public-law posting)](https://archive.org/download/nfpa-110-2019-standard-for-emergency-and-standby-power-systems/nfpa-110-2019-standard-for-emergency-and-standby-power-systems_djvu.txt)
- **Not verified:** Text read from an archive.org OCR of a licensed NFPA 110-2019 copy; legitimacy of posting doubtful - verify against an official copy. NFPA 110-2022/2025 not checked.

### SPT-LB-02 — Annual supplemental load bank test where monthly loading is not achieved (diesel)

- **System:** `generators` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 110-2019 8.4.2.3 · **Saudi overlay:** not verified
- **Applies when:** Diesel EPS installations that do not meet 8.4.2 (monthly 30% or exhaust-temperature loading).
- **Requirement:** Exercise monthly with the available EPSS load AND annually with supplemental loads at not less than 50 percent of nameplate kW for 30 continuous minutes and not less than 75 percent of nameplate kW for 1 continuous hour, total not less than 1.5 continuous hours.
- **Calculation:** Load bank size >= 0.75 x nameplate kW minus building load available during test.
- **Exceptions:** Applies to diesel only; spark-ignited sets are not covered by 8.4.2.3.
- **Source read (secondary):** [NFPA 110-2019 (archive.org copy)](https://archive.org/download/nfpa-110-2019-standard-for-emergency-and-standby-power-systems/nfpa-110-2019-standard-for-emergency-and-standby-power-systems_djvu.txt)
- **Not verified:** The brief cited a 25/50/75% 2-hour sequence (older editions); the 2019 text read is 50% x 30 min + 75% x 60 min = 1.5 h. Check the edition adopted for the project.

### SPT-LB-03 — Level 1 EPSS 36-month duration test

- **System:** `generators` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 110-2019 8.4.9 to 8.4.9.7 · **Saudi overlay:** not verified
- **Applies when:** Level 1 EPSS (see SPT-GN-02).
- **Requirement:** Test at least once every 36 months, continuously for the duration of its assigned Class, but may terminate after 4 continuous hours where Class > 4 h. Initiated via ATS test functions or opening normal supply to all ATSs. Minimum load (diesel): not less than 30 percent of nameplate kW (supplemental load bank permitted) or loading that maintains manufacturer minimum exhaust gas temperature; spark-ignited: available EPSS load. Where combined with the annual load bank test, last hour at not less than 75 percent of nameplate kW.
- **Exceptions:** May be combined with one monthly (8.4.2) and one annual (8.4.2.3) test as a single test (8.4.9.6).; Power interruption to non-EPSS loads not required (8.4.9.4).
- **Source read (secondary):** [NFPA 110-2019 (archive.org copy)](https://archive.org/download/nfpa-110-2019-standard-for-emergency-and-standby-power-systems/nfpa-110-2019-standard-for-emergency-and-standby-power-systems_djvu.txt)
- **Not verified:** Same copy caveat as SPT-LB-01. "3-year 4-hour test" in brief confirmed as 36 months / Class duration capped at 4 h.

### SPT-LB-04 — On-site acceptance: 2-hour full-load test with stepped loading

- **System:** `generators` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 110-2019 7.13.4.2, 7.13.4.3, 7.13.4.3.1 to 7.13.4.3.3 · **Saudi overlay:** not verified
- **Applies when:** Initial acceptance (commissioning) test of a new EPSS installation.
- **Requirement:** After the initial start/transfer test and >= 5 min cool-down, apply a 2-hour full-load test: building load supplemented by load bank to 100 percent of nameplate kW less site derating. Loading sequence: >= 30 percent for first 30 min, >= 50 percent for next 30 min, 100 percent for next 60 min. Coolant temperature shall stabilise at least 30 min before end of test. Unity PF permitted on site if manufacturer did rated-PF tests before shipment; paralleled units may be tested individually.
- **Calculation:** Load bank kW = nameplate kW x site derating - building load available.
- **Source read (secondary):** [NFPA 110-2019 (archive.org copy)](https://archive.org/download/nfpa-110-2019-standard-for-emergency-and-standby-power-systems/nfpa-110-2019-standard-for-emergency-and-standby-power-systems_djvu.txt)
- **Not verified:** ISO 8528-6 acceptance test methods (brief) were NOT sourced - see gaps.

### SPT-LB-05 — Owner-spec commissioning load bank test (example: 100% for 120 min)

- **System:** `generators` · **Confidence:** spec · **Severity:** warning
- **Standard:** University of Michigan DG 26 08 00 Electrical Acceptance Tests (March 2014), Engine-Generators and ATS · **Saudi overlay:** not applicable (US owner specification example)
- **Applies when:** Where the project specification requires owner-style generator acceptance testing.
- **Requirement:** Load bank test with a load bank rated at 100 percent of full generator output for at least 120 minutes; 1000 V d.c. megger on generator windings, generator breaker, ATS power portions and interconnecting wiring; ATS functional test by opening normal power to each ATS in turn.
- **Exceptions:** Owner specification only.
- **Source read (primary):** [University of Michigan DG 26 08 00](https://umaec.umich.edu/desguide/tech/26/DG260800.pdf)
- **Not verified:** Owner practice; agrees in duration with NFPA 110 7.13.4.3 but without the stepped sequence.

### SPT-SY-01 — Synchronising limits by aggregate rating (IEEE 1547 table)

- **System:** `generators` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEEE Std 1547-2018 synchronization parameter limits (same three-band table as IEEE 1547-2003 5.1.2) - as reproduced in secondary source · **Saudi overlay:** not verified (SEC Distribution Code / SERA DG connection rules not opened)
- **Applies when:** Synchronous closing of a generator / DER onto the utility (area EPS) at the point of common coupling.
- **Requirement:** Aggregate rating < 500 kVA: dF 0.3 Hz, dV 10 %, d-phase 20 deg. 500-1500 kVA: 0.2 Hz, 5 %, 15 deg. > 1500 kVA: 0.1 Hz, 3 %, 10 deg.
- **Exceptions:** IEEE 1547 governs DER-to-utility interconnection, not generator-to-generator paralleling on an islanded bus (use SPT-SY-02/03).; Large synchronous units may use IEEE 67 / C50.12-13 criteria (per NREL slides seen in search, not opened).
- **Source read (secondary):** [Al-Karsani & Khanbaghi, "Autonomous and Distributed Synchronization and Restoration of an Islanded Network of Microgrids", arXiv:2511.05779v3, Table I](https://arxiv.org/pdf/2511.05779)
- **Not verified:** IEEE 1547-2018 not opened; table number (Table 5) and band boundaries (<= or <) not verified. Saudi utility interconnection requirements not checked.

### SPT-SY-02 — Generator paralleling synchronising window (manufacturer)

- **System:** `generators` · **Confidence:** spec · **Severity:** warning
- **Standard:** Cummins white paper "Considerations when Paralleling Generating Sets" (Power Topic #5410679), section 2.3 · **Saudi overlay:** not applicable
- **Applies when:** Paralleling generator sets to a common bus or to utility (slip-frequency or phase-lock synchronising).
- **Requirement:** Closing transient current should not exceed 50 percent of the in-going generator rated current. Suggested settings: frequency match within 0.1 Hz; rate of change of frequency 0.1 Hz/s; voltage match < 1 %; maximum phase angle "< 10%" (as printed - degrees intended). Incoming set slightly faster than bus and voltage equal or higher than bus (export kW and lagging kVAr on closing).
- **Exceptions:** Utility-specific interconnection limits override (see SPT-SY-01).
- **Source read (primary):** [Cummins Power Generation white paper, R. Patrick](https://mart.cummins.com/imagelibrary/data/assetfiles/0056622.pdf)
- **Not verified:** Phase-angle limit printed as "< 10%"; interpreted as 10 electrical degrees - confirm with manufacturer.

### SPT-SY-03 — Sync-check relay (ANSI 25) across every paralleling breaker

- **System:** `generators` · **Confidence:** spec · **Severity:** warning
- **Standard:** Generator paralleling switchgear presentation, IEEE San Francisco IAS chapter (Oct 2009) · **Saudi overlay:** not applicable
- **Applies when:** Any breaker used to parallel a generator with another generator or with the utility.
- **Requirement:** A sync check relay (25) must be connected across each circuit breaker to be synchronised; breaker close permitted only when voltage, frequency and phase angle are within limits. Generator-generator: typical settings 5 % voltage (range 1-30 %), 10 electrical degrees (range 0-20). Utility paralleling: typical max 0.1 Hz slip, +/-5 electrical degrees, +/-3 % voltage.
- **Exceptions:** Settings are typical, not mandatory; final settings from protection study.
- **Source read (secondary):** [IEEE SF Bay Area IAS chapter archived presentation 2009_10 (generator paralleling switchgear)](https://ewh.ieee.org/r6/san_francisco/ias/archive/pdf/archived_presentations/2009_10_IAS_Presentation.pdf)
- **Not verified:** Presenter/company not legible in extracted text. Not a standard.

### SPT-SY-04 — Reverse power (ANSI 32) protection for paralleled generators

- **System:** `generators` · **Confidence:** spec · **Severity:** warning
- **Standard:** Generator paralleling switchgear presentation, IEEE SF IAS chapter (Oct 2009) · **Saudi overlay:** not applicable
- **Applies when:** Every generator operating in parallel; utility feeder where export is not permitted.
- **Requirement:** One reverse power relay per generator (and per utility feeder if no export). Typical generator setting 5 percent of generator kW rating with 2 s delay; utility feeder typically 5 % of feeder size but usually not less than 100 kW.
- **Exceptions:** Settings per protection study.
- **Source read (secondary):** [IEEE SF IAS chapter presentation 2009_10](https://ewh.ieee.org/r6/san_francisco/ias/archive/pdf/archived_presentations/2009_10_IAS_Presentation.pdf)
- **Not verified:** Typical values only.

### SPT-SY-05 — Load sharing method must be declared for paralleled sets

- **System:** `generators` · **Confidence:** spec · **Severity:** warning
- **Standard:** Cummins white paper Power Topic #5410679 sections 5-8; IEEE SF IAS presentation 2009 (kW/kVAr load sharing) · **Saudi overlay:** not applicable
- **Applies when:** Two or more generator sets paralleled on a common bus.
- **Requirement:** kW sharing by governor (fuel) and kVAr sharing by AVR (excitation); method shall be isochronous kW + kVAr sharing or droop, and governors/AVRs and load-share controls must be compatible. With isochronous sharing, load balance is set as percentage of each set rating; AVR must accept cross-current/load-share input.
- **Exceptions:** No numeric sharing tolerance was found in sources read.
- **Source read (primary):** [Cummins white paper "Considerations when Paralleling Generating Sets"](https://mart.cummins.com/imagelibrary/data/assetfiles/0056622.pdf)
- **Not verified:** No percentage tolerance for kW/kVAr imbalance sourced (gap).

### SPT-KX-01 — KNX TP devices per line segment (TP1-64 vs TP1-256)

- **System:** `knx_eib` · **Confidence:** code · **Severity:** critical_review
- **Standard:** KNX Standard (ISO/IEC 14543-3 / EN 50090) TP1 topology, as stated by KNX Association news 10 Jul 2019 · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Every KNX TP1 line segment.
- **Requirement:** Legacy TP1-64: max 64 devices per line segment (including line coupler). TP1-256: up to 256 devices on a single line without line repeaters. Mixed: (4 x M) + N < 257 where M = number of TP1-64 devices and N = number of TP1-256 devices. Power-supply load calculation still governs (a 640 mA PSU typically still limits a line to about 64 devices).
- **Calculation:** (4 x M_TP1-64) + N_TP1-256 < 257; also sum of device bus currents <= PSU rated current.
- **Exceptions:** Installations erected before 2019: leave topology untouched, do not exceed 64 per segment (per KNX guidance quoted in secondary sources, not verified).
- **Source read (primary):** [KNX Association, "The New KNX TP1-256 Topology: more devices and fewer line repeaters" (news, 10 Jul 2019)](https://knx.org/news/new-knx-tp1-256-topology-more-devices-and-fewer-line-repeaters)
- **Not verified:** KNX specification text (Volume 3 / Installation) not opened; news article is from KNX Association. EN 50090 / ISO/IEC 14543-3 clause not read.

### SPT-KX-02 — KNX TP line repeaters and maximum line size

- **System:** `knx_eib` · **Confidence:** spec · **Severity:** warning
- **Standard:** Gira Area/line coupler 1023 00 product documentation (11.02.2013), Topology section · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Extending a TP1-64 line beyond 64 devices.
- **Requirement:** Line repeaters create max 4 line segments of up to 64 devices each; max 3 line repeaters in parallel per line, giving max 256 devices in a line (including LRs). Each line/segment has its own power supply and is electrically isolated. Line repeaters must be connected in parallel because telegrams pass max 6 couplers (LR-LC-BC-BC-LC-LR).
- **Exceptions:** TP1-256 devices remove the need for repeaters (SPT-KX-01).
- **Source read (primary):** [Gira KNX/EIB Product documentation, Area/line coupler Order No. 1023 00](https://partner.gira.com/data3/10233390.pdf)
- **Not verified:** Manufacturer document; KNX Association calls repeaters a legacy solution (2019).

### SPT-KX-03 — KNX topology: lines per area and areas per installation

- **System:** `knx_eib` · **Confidence:** spec · **Severity:** warning
- **Standard:** Gira Area/line coupler 1023 00 documentation; Siemens Desigo 6.3 Basic Documentation (KNX architecture) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** KNX TP installations with more than one line.
- **Requirement:** Up to 15 lines grouped into an area via line couplers; up to 15 areas interconnected via backbone couplers on the backbone line. Physical address A.L.D with 0<=A<=15, 0<=L<=15, 1<=D<=255. Each line and each area (main line) must have its own bus power supply.
- **Calculation:** Max lines = 15 areas x (15 lines + main line).
- **Source read (primary):** [Gira 1023 00 product documentation; Siemens Desigo CM110664en_11](https://partner.gira.com/data3/10233390.pdf)
- **Not verified:** KNX IP routers can replace couplers (not researched).

### SPT-KX-04 — KNX TP cable distance limits

- **System:** `knx_eib` · **Confidence:** spec · **Severity:** warning
- **Standard:** MEAN WELL KNX-20E-640 Installation Manual; Siemens PXC4/5/7 planning (KNX PL-Link, external PSU) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Each KNX TP line / line segment with external bus power supply.
- **Requirement:** Max 64 bus devices per segment; power supply to furthest bus device <= 350 m (cable length); between any two bus devices <= 700 m; total bus line length <= 1000 m including all segments. Two external PSUs on the same line: min 200 m apart (Siemens; 0 m allowed only for specific Siemens modules); max 2 external supplies per line (Siemens PL-Link).
- **Calculation:** Sum of cable lengths of the segment <= 1000 m; check PSU-to-device <= 350 m and device-to-device <= 700 m.
- **Exceptions:** Siemens PL-Link with internal supply only: 80 m limits apply.
- **Source read (primary):** [MEAN WELL KNX-20E-640 Installation Manual; Siemens A6V13054435 PXC planning](https://lib.pulsar.pl/doc/meanwell/instruction/knx-20_EN.pdf)
- **Not verified:** Values are manufacturer statements of KNX TP limits; KNX Association installation spec not opened. Sources differ on whether 1000 m is per segment or per line.

### SPT-KX-05 — KNX bus is SELV ~30 V DC: no mains on bus/extension terminals

- **System:** `knx_eib` · **Confidence:** spec · **Severity:** error
- **Standard:** Gira 1023 00 technical data (rated voltage KNX DC 21...32 V SELV); MEAN WELL KNX-20E-640 (SELV); Siemens UP 511S32 data sheet · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** All KNX TP bus wiring and device low-voltage inputs.
- **Requirement:** KNX bus rated voltage DC 21-32 V SELV. Never connect mains (230 V) or other external voltages to bus or extension inputs - this jeopardises SELV of the entire KNX system.
- **Source read (primary):** [Gira 1023 00 product documentation; Siemens UP 511S32 data sheet](https://partner.gira.com/data3/10233390.pdf)
- **Not verified:** SELV requirement of EN 50090-2-2 not opened directly.

### SPT-KX-06 — Separation of KNX bus from 230 V mains conductors

- **System:** `knx_eib` · **Confidence:** spec · **Severity:** warning
- **Standard:** Siemens UP 511S32 data sheet (binary input, KNX connection) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Where KNX bus / SELV inputs and 230 V load conductors share boxes, panels or routes.
- **Requirement:** Keep low-voltage lines (bus and extension inputs) and 230 V load lines at least 4 mm apart. Do not place bus terminals and mains terminals together in the same connection box; use a device socket with a rigid partition or separate sockets.
- **Exceptions:** Higher separation may be required by EN 50174-2 / project spec for data segregation (see SPT-CT-03).
- **Source read (primary):** [Siemens UP 511S32 data sheet](https://sid.siemens.com/r/A6V12632887/17849640971___en-US_20038365451)
- **Not verified:** Device-specific instruction; KNX installation guideline (sheathing bus cable up to the terminals in shared DBs) seen only in a Scribd snippet, not opened.

### SPT-GP-01 — 400 Hz power quality at aircraft (MIL-STD-704F Table I)

- **System:** `aircraft_ground_power` · **Confidence:** code · **Severity:** critical_review
- **Standard:** MIL-STD-704F Table I "AC normal operation characteristics - 400 Hertz" (see 5.2.3) · **Saudi overlay:** not verified (GACA requirements not opened)
- **Applies when:** AC power delivered to aircraft utilization equipment (115/200 V, 400 Hz) - GPU output measured at the aircraft end of the cable.
- **Requirement:** Steady-state voltage 108.0-118.0 V rms; voltage unbalance 3.0 V rms max; phase difference 116-124 deg; distortion factor 0.05 max; crest factor 1.31-1.51; DC component +/-0.10 V; steady-state frequency 393-407 Hz.
- **Exceptions:** MIL-STD-704 section 4.3 "External power source requirement" adds GPU-specific requirements (not read).
- **Source read (secondary):** [MIL-STD-704F (emilspec.com mirror, page 18)](https://SystemsEngineeringStandardsAndSpecif.emilspec.com/MIL-STD-704/page18.html)
- **Not verified:** Read on a third-party mirror with flattened layout; values matched to labels by order. MIL-STD-704F Change 1 (2016) not checked. ISO 6858, SAE ARP5015, AS5132 and BS 2G 219 were NOT opened (paywalled).

### SPT-GP-02 — Solid-state 400 Hz converter output THD and modulation

- **System:** `aircraft_ground_power` · **Confidence:** code · **Severity:** error
- **Standard:** UFGS 26 35 43 (Aug 2021, Chg 1 05/24) 2.1.1.13, 2.1.1.14, 2.1.1.15 · **Saudi overlay:** not applicable (US DoD guide specification; adopt by project spec)
- **Applies when:** Specifying a 400 Hz solid-state frequency converter for aircraft ground power.
- **Requirement:** Crest factor 1.31-1.51 over the load range. Output voltage THD (balanced load): <= 3 % linear loads, <= 5 % non-linear loads (L-L and L-N); max single harmonic <= 2 % (linear) / 3 % (non-linear). Unbalanced (15 %) linear load: THD <= 4 % L-N. Output voltage amplitude modulation <= 0.5 % of nominal, no load to full load.
- **Exceptions:** Bracketed defaults in UFGS may be edited by the designer; note says lower THD should only be specified for documented needs.
- **Source read (primary):** [UFGS 26 35 43 400-Hertz (Hz) Solid State Frequency Converter (WBDG)](https://www.wbdg.org/FFC/DOD/UFGS/UFGS%2026%2035%2043.pdf)
- **Not verified:** Guide spec (confidence code = published government spec). Saudi/GACA equivalents not checked.

### SPT-GP-03 — 400 Hz converter voltage, frequency and phase-angle regulation

- **System:** `aircraft_ground_power` · **Confidence:** code · **Severity:** error
- **Standard:** UFGS 26 35 43 2.1.1.6, 2.1.1.17, 2.1.1.18, 2.1.1.19 · **Saudi overlay:** not applicable (US DoD guide specification)
- **Applies when:** Specifying a 400 Hz frequency converter for aircraft.
- **Requirement:** Output 200Y/115 V, 3-phase, 400 Hz, grounded, adjustable +/-10 % of rated voltage; voltage and frequency within the MIL-STD-704 normal operating envelope (Figures 3 and 5), steady-state voltage also per MIL-STD-704 4.3. Frequency within +/-0.5 % for all operating conditions, independent of supply frequency and load. Phase displacement 120 deg +/-2 deg balanced, +/-4 deg with 15 % unbalanced load. Transient recovery per MIL-STD-704, measured at the load end of the cable.
- **Exceptions:** Shipboard-simulation benches use MIL-STD-1399-300 Type III (440 V ungrounded) instead.
- **Source read (primary):** [UFGS 26 35 43 (WBDG)](https://www.wbdg.org/FFC/DOD/UFGS/UFGS%2026%2035%2043.pdf)
- **Not verified:** Commercial GPUs often state tighter values (e.g. Dynapower: voltage balance +/-1 %, harmonic content 1.5 % max) - manufacturer data, not requirement.

### SPT-GP-04 — 400 Hz cable voltage drop: line drop compensation and calculation

- **System:** `aircraft_ground_power` · **Confidence:** code · **Severity:** error
- **Standard:** UFGS 26 35 43 Part 1 note (voltage drop calculations per UFC 3-501-01), 2.1.6 Automatic Line Drop Compensation, 2.2 Aircraft Power Cable Assembly · **Saudi overlay:** not applicable (US DoD guide specification)
- **Applies when:** Design of 400 Hz distribution and aircraft servicing cables.
- **Requirement:** Provide Basis-of-Design calculations including voltage drops ("very critical in 400 Hz systems"). Converter shall provide automatic line drop compensation adjustable 0-10 %. Aircraft cable: SAE AS7974 / AS5756/6 7-conductor (2xA, 2xB, 2xC around centre neutral, twisted, single jacket); banded cables NOT permitted for 400 Hz (excessive phase unbalance and voltage drop). Navy default: 260 A cable 32 m for 90 kW, 180 A 32 m for 45 kW converters.
- **Calculation:** Voltage at aircraft = converter output - I x (R + jX at 400 Hz) x length; result must stay within SPT-GP-01 limits after compensation (method per UFC 3-501-01, not read).
- **Exceptions:** Cable lengths/amperages per project and aircraft type.
- **Source read (primary):** [UFGS 26 35 43 (WBDG)](https://www.wbdg.org/FFC/DOD/UFGS/UFGS%2026%2035%2043.pdf)
- **Not verified:** No numeric max voltage-drop percentage was found; UFC 3-501-01 not opened. Reactance at 400 Hz is ~6.7x the 60 Hz value (physics, not from source) - verify with cable data.

### SPT-GP-05 — 400 Hz output protection and aircraft interlock

- **System:** `aircraft_ground_power` · **Confidence:** code · **Severity:** error
- **Standard:** UFGS 26 35 43 2.1.4.4, 2.1.5.1, 2.1.5.2 · **Saudi overlay:** not applicable (US DoD guide specification)
- **Applies when:** Every 400 Hz aircraft servicing outlet.
- **Requirement:** Remove 400 Hz from output cable within 100 ms on stop command, loss of 28 VDC interlock signal, or fault. Output overvoltage: trip at >= 30 % instantaneous, or 10-30 % lasting > 0.25 s. Undervoltage: do not close until output >= 95 % rated; trip if < 90 % for > 5 s (adjustable delay 4-10 s). Frequency: trip on change > +/-5 % of 400 Hz. Internal bus discharge to < 30 VAC within 5 s after off / panel opened. Interlock (Split F per MIL-DTL-32180 for new installations) must prevent closing without the 28 VDC signal; interlock draw <= 20 mA.
- **Exceptions:** Bypass switch for testing allowed, inside converter / HMI only.
- **Source read (primary):** [UFGS 26 35 43 (WBDG)](https://www.wbdg.org/FFC/DOD/UFGS/UFGS%2026%2035%2043.pdf)
- **Not verified:** GACA / airport operator requirements not checked.

### SPT-GP-06 — Declared compliance standards for GPU / 400 Hz converters

- **System:** `aircraft_ground_power` · **Confidence:** spec · **Severity:** warning
- **Standard:** Dynapower 400 Hz Static Frequency Converter datasheet (08-2025): compliance list · **Saudi overlay:** not verified
- **Applies when:** Procurement/submittal review of 400 Hz converters.
- **Requirement:** Submittal shall state compliance with at least: MIL-STD-704F, SAE ARP5015, BS 2G 219 (plus UFGS 26 35 43, NFPA 70, DFS-400 as listed by the manufacturer). Example manufacturer data: voltage distortion < 3 % linear load, harmonic content 1.5 % max, voltage balance +/-1 % balanced / +/-2 % 25 % unbalanced, overload 110 % 60 min.
- **Exceptions:** ISO 6858 and AS5132 also commonly cited (not confirmed in sources read).
- **Source read (primary):** [Dynapower (Sensata) 400Hz Static Frequency Converter datasheet](https://dynapower.com/wp-content/uploads/2022/01/FrequencyConverter_Datasheet_Aug25_RGB.pdf)
- **Not verified:** ISO 6858, SAE ARP5015 and BS 2G 219 text not opened - their numeric limits are a gap.

### SPT-MC-01 — Design verification of MCC/LV assembly to IEC 61439 clause 10

- **System:** `mcc_panels` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 61439-1 clause 10 (10.2 strength of materials, 10.3 degree of protection, 10.4 clearances/creepage, 10.5 protection against electric shock, 10.9 dielectric, 10.10 temperature rise, 10.11 short-circuit withstand, 10.13 mechanical operation) and IEC 61439-2 · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Every MCC / LV switchboard with motor starters offered as an IEC 61439 assembly.
- **Requirement:** Original manufacturer must hold design verification (by test on a representative sample, or by comparison/assessment where the standard allows) for all applicable characteristics; an assembly built by another manufacturer needs no repeat only if all original-manufacturer instructions are met in full - own arrangements outside the verified design make the assembler the original manufacturer for those arrangements.
- **Exceptions:** IEC 60439 type tests are accepted where results fulfil IEC 61439 requirements.; IEC 61641 internal-arc test is by agreement and not part of standard design verification.
- **Source read (primary):** [ABB "MNS & MNS iS Low Voltage Switchgear - Safety Aspects" (2012-09-24)](https://library.e.abb.com/public/cf03e09d575831fcc1257c9b00298904/1TGC900009B0202_MNS_MNSiS%20Safety%20Aspects%202012-09-24.pdf)
- **Not verified:** Clause list read in ABB document referencing IEC 61439-1:2011; edition 2020 (Ed.3) clause numbering may differ. 10.6-10.8 and 10.12 not listed in source.

### SPT-MC-02 — Routine verification of every MCC section (IEC 61439 clause 11)

- **System:** `mcc_panels` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-1 11.1 to 11.10 · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Every manufactured assembly / shipping section before delivery.
- **Requirement:** Routine verification on every assembly: construction 11.2 degree of protection of enclosures, 11.3 clearances and creepage, 11.4 protection against electric shock and integrity of protective circuit, 11.5 built-in components, 11.6 internal circuits and connections, 11.7 terminals for external conductors, 11.8 mechanical operation; performance 11.9 dielectric properties, 11.10 wiring, operational performance and function.
- **Exceptions:** Additional routine verification after erection may be agreed.
- **Source read (primary):** [ABB MNS Safety Aspects (2012)](https://library.e.abb.com/public/cf03e09d575831fcc1257c9b00298904/1TGC900009B0202_MNS_MNSiS%20Safety%20Aspects%202012-09-24.pdf)
- **Not verified:** Edition caveat as SPT-MC-01. Test voltages for 11.9 not read.

### SPT-MC-03 — MCC short-circuit rating must be >= prospective fault current

- **System:** `mcc_panels` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-1/-2 rated short-time withstand current (Icw), rated peak withstand current (Ipk), rated conditional short-circuit current (Icc); compatibility check (ABB TAP 11 Fig. 8.1) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Selecting an MCC/switchboard for a point of the installation with prospective short-circuit current Icp.
- **Requirement:** Assembly suitable if Icp < Icw of the assembly (with Ipk not exceeded) OR Icp < Icc with the specified upstream protective device; or if the supply-side breaker limits I2t and peak below the assembly I2t and Ipk. Icc shall be equal to or higher than the prospective r.m.s. short-circuit current for the duration limited by the protective device.
- **Calculation:** Icp at MCC incomer from fault study (SPT-MV-08 transformer data); compare with declared Icw (for stated duration, e.g. 1 s) / Icc / Ipk.
- **Source read (primary):** [ABB Technical Application Papers No.11 "Guidelines to the construction of a low-voltage assembly complying with IEC 61439-1 and -2"](https://library.e.abb.com/public/851c5f31e1c142e89adc271788b45bbb/1SDC007110G0203.pdf)
- **Not verified:** TAP 11 edition not dated in extracted text; IEC 61439-1:2020 not opened.

### SPT-MC-04 — Cases where short-circuit withstand verification is not required

- **System:** `mcc_panels` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 61439-1 short-circuit verification exemptions (as given in ABB TAP 11) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Determining whether an assembly needs short-circuit withstand design verification.
- **Requirement:** Not required for: assemblies with Icw or Icc not exceeding 10 kA r.m.s.; assemblies/circuits protected by current-limiting devices with cut-off current not exceeding 17 kA at the maximum allowable prospective current at the incomer terminals; auxiliary circuits fed by transformers <= 10 kVA (secondary >= 110 V) or <= 1.6 kVA (secondary < 110 V) with short-circuit impedance >= 4 %. All other circuits shall be verified.
- **Source read (primary):** [ABB TAP 11](https://library.e.abb.com/public/851c5f31e1c142e89adc271788b45bbb/1SDC007110G0203.pdf)
- **Not verified:** Extracted text shows "1.6 kVA for a rated secondary voltage of not less than 110 V" - believed to be "less than 110 V"; verify in IEC 61439-1.

### SPT-MC-05 — Minimum degree of protection for enclosed MCCs

- **System:** `mcc_panels` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 61439-1 enclosed assembly definition and degree of protection (as given in ABB TAP 11 sections 3.1 and 4) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** MCCs installed in areas other than locations restricted to skilled persons.
- **Requirement:** Enclosed assembly: protection against direct contact not lower than IPXXB on all sides; assemblies in common environments shall be enclosed. When withdrawable parts are removed for maintenance the same degree of protection as before removal shall be maintained, generally IP2X (e.g. safety shutters on fixed parts). Required external IP (e.g. IP31/IP42/IP54) per environment - project specification.
- **Exceptions:** Open-type assemblies only in places accessible to skilled persons.
- **Source read (primary):** [ABB TAP 11](https://library.e.abb.com/public/851c5f31e1c142e89adc271788b45bbb/1SDC007110G0203.pdf)
- **Not verified:** Project IP for Saudi dust/humidity conditions not sourced.

### SPT-MC-06 — Starter short-circuit coordination Type 1 vs Type 2 must be specified and proven

- **System:** `mcc_panels` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 60947-4-1 / UL 60947-4-1 coordination types (definitions as quoted by Siemens) · **Saudi overlay:** not verified (no Saudi instrument opened; SBC 401/SEC adoption of this document not checked)
- **Applies when:** Every motor starter (contactor + overload + SCPD) in an MCC.
- **Requirement:** Type 1: under short circuit, contactor/starter shall pose no danger to persons or installations; need not be suitable for further service without repair and replacement of parts (damage to contactor and overload relay permissible). Type 2: no danger and shall be suitable for further use; only slight welding of contactor contacts that can be easily separated without noticeable deformation is allowed. Type 2 fulfils Type 1. Coordination is proven only by manufacturer short-circuit tests of the specific SCPD + contactor + overload combination at the declared prospective current.
- **Exceptions:** Choice of Type 2 for an MCC is a project/specification decision (not mandated by IEC).
- **Source read (primary):** [Siemens white paper "Type 1 and Type 2 coordination" (UL 60947-4-1, 2018)](https://assets.new.siemens.com/siemens/assets/api/uuid:31efea3f-74a9-4250-984c-8426c8a35642/Whitepaper-Type-1-2-coordination-UL60947-4-1.pdf)
- **Not verified:** Definitions quoted from UL 60947-4-1 (harmonised with IEC 60947-4-1); IEC text itself not opened.

#### Research notes

##### Power testing gaps + KNX, aircraft ground power, MCC: draft rule research (SPT-TG, SPT-IR, SPT-LB, SPT-SY, SPT-KX, SPT-GP, SPT-MC)

Rules are in `pwr.json` (38 draft rules) and interfaces in `pwr_interfaces.json` (8). Everything is a draft for engineer review. "Primary" means the authority's own text, a government guide spec, or a manufacturer's own document. No licensed standard was available.

##### Thermography (lv_distribution, SPT-TG, 5 rules)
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

##### Insulation resistance (SPT-IR, 5 rules)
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

##### Generator load bank (generators, SPT-LB, 5 rules)
- **Existing rules checked:** SPT-GN-01..07 have no test or maintenance rules, so these rules link to GN-01/02/03.
- **NFPA 110-2019 values (archive.org copy):**
  - 8.4.2 monthly exercise: 30 min at ≥30 % of nameplate kW, or the manufacturer's minimum exhaust temperature.
  - 8.4.2.3 annual test for diesel that does not meet 8.4.2: 50 % for 30 min plus 75 % for 60 min, 1.5 h total. The brief's 25/50/75 % over 2 h is the older wording.
  - 8.4.9 Level 1: at least every 36 months, for the Class duration capped at 4 h, at ≥30 %.
  - 7.13.4.3 acceptance: 2 h full load stepped 30 % → 50 % → 100 %.
- **Doubt:** the archive.org file is a licensed NFPA copy that someone re-posted, not a Public.Resource.Org legal posting. The values should be checked against an official copy.
- **Gaps:** ISO 8528-6 acceptance test values were not sourced, and no Saudi Civil Defence testing regime was found.

##### Synchronising (generators, SPT-SY, 5 rules)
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

##### knx_eib (SPT-KX, 6 rules)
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

##### aircraft_ground_power (SPT-GP, 6 rules)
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

##### mcc_panels (SPT-MC, 6 rules)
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

##### Interfaces (pwr_interfaces.json, 8)
- knx_eib → bms, lighting_control, hvac_control.
- mcc_panels → fire_alarm (NFPA 72 21.2.4: relay within 1 m; code, life safety), bms, scada_plc.
- aircraft_ground_power → bms, scada_plc (UFGS 2.3 dry contacts).
- **Doubt:** the "2010" NFPA 72 archive text uses Class D/X wording, so it may be a later edition.
- **Gap:** protocol-level integration (BACnet/Modbus) for MCC and GPU was not sourced.


## Relationships to existing rules

| From | To | Kind | Note |
|---|---|---|---|
| SPT-HY-02 | SPT-WF-08 | refines | SPT-WF-08 sets standpipe demand (500 gpm first standpipe, 250 gpm each additional); this rule places the hydrant (max 30 m from the FDC) that the fire service uses to pump that demand into the FDC. |
| SPT-HY-04 | SPT-WF-05 | refines | SPT-WF-05 gives the NFPA 13 sprinkler-system hose allowance (e.g. light 100 gpm/30 min, ordinary 250 gpm/60-90 min); that is a sprinkler-system demand, not the site fire flow. The site hydrant main must meet the larger IFC fire flow (>=1,500 gpm for sprinklered non-dwelling buildings) at 20 psi residual. |
| SPT-DL-01 | SPT-WF-05 | refines | SPT-WF-05 hose allowance is for NFPA 13 sprinkler hazards (ordinary 250 gpm, 60-90 min). NFPA 15 transformer protection fixes 250 gpm (946 L/min) for 1 hour on top of the spray demand. |
| SPT-DL-05 | ELV-B-02 | refines | ELV-B-02 uses the heat detector listed spacing with height derating; for deluge release outdoors or in the open NFPA 15 requires at least a further 50 % reduction of listed spacing. |
| SPT-LH-01 | ELV-B-02 | refines | ELV-B-02 covers heat detector listed spacing; this adds the NFPA 72 temperature-selection margin (>=11°C above max ambient) that applies to line-type as well as spot-type. |
| SPT-LH-02 | ELV-B-02 | agrees | Same principle as ELV-B-02 (use listed spacing, reduce for height/geometry); this rule adds the line-type mounting limit of 510 mm below ceiling. |
| SPT-AS-01 | ELV-B-05 | refines | ELV-B-05 leaves sizing to manufacturer software; NFPA 72 fixes that hole positions follow spot-detector spacing. |
| SPT-AS-01 | ELV-B-01 | agrees | Hole grid uses the same smoke spacing as ELV-B-01. |
| SPT-AS-02 | ELV-B-05 | resolves | ELV-B-05 requires asd.max_transport_time_s but gives no number; NFPA 72-2010 sets 120 s from the farthest port. |
| SPT-AS-03 | SPT-AS-02 | refines | Class C 120 s agrees with NFPA 72's 120 s; Class A (60 s) and Class B (90 s) are stricter. |
| SPT-AS-03 | ELV-B-05 | refines | Gives the class-dependent value for asd.max_transport_time_s. |
| SPT-AS-04 | ELV-B-05 | refines | Confirms ELV-B-05's required asd.pipe_calculation_file with the NFPA 72 clause that requires it. |
| SPT-AS-07 | ELV-B-05 | refines | ELV-B-05 lists use cases (high airflow, tall ceiling, hidden space, very early warning); this maps them to EN 54-20 classes A/B/C. |
| SPT-TS-01 | SPT-AC-01 | refines | AC-01 states free egress generally (NFPA 101 7.2.1.5). TS-01 adds the turnstile-specific limit: no obstruction of required egress except free-turning units at or below 39 in./990 mm where revolving doors are allowed, and never in assembly occupancies. |
| SPT-TS-02 | SPT-AC-03 | refines | AC-03 requires release on fire alarm and power loss for locked doors. For a credited turnstile NFPA 101 requires freewheeling on loss of primary power and on staff manual release; it does not itself mention fire alarm release (see SPT-TS-04 for the IBC fire alarm trigger). |
| SPT-TS-04 | SPT-AC-03 | refines | AC-03: release on fire alarm and power loss. TS-04 adds turnstile-specific conditions: sprinklered building, 22 in. lane, stay-open until manual reset after fire alarm, and a manual release holding barriers open >= 30 s. |
| SPT-TS-04 | SPT-TS-02 | conflicts | NFPA 101-2012 credits only turnstiles <= 39 in. high with >= 16-1/2 in. clear width (50 persons each, <= 50 % of egress). The IBC summary credits taller security access turnstiles with >= 22 in. lanes (50 persons below 32 in.). Use the code the AHJ adopts. |
| SPT-TS-05 | SPT-AC-06 | agrees | AC-06 covers reader reach range (ADA/ICC A117.1). TS-05 adds that the turnstile itself cannot be the accessible route; the accessible lane needs >= 32 in./815 mm (36 in./915 mm if > 24 in. deep). |
| SPT-TS-06 | SPT-SI-02 | refines | SI-01/SI-02 require the FACP control relay within 1 m of the controlled device and monitored wiring. TS-06 gives the speed gate side: a normally-closed dry contact that must be held open >= 2 s to trigger Fire Alarm mode. |
| SPT-TS-06 | SPT-AC-03 | agrees | Same intent (release on fire alarm and on power loss); here release is by fail-safe NC input and unlocked panels on power loss. |
| SPT-VM-05 | SPT-NS-04 | agrees | NS-04 (ECC 2-12-3-5) keeps security event logs >= 12 months; the same ECC controls are what IR Art. 23 points to for securing the visitor system. |
| SPT-VZ-01 | SPT-NW-09 | agrees | NW-09 (practice) asks for redundancy; VZ-01 gives the compute equivalent: one host's worth of spare capacity. |
| SPT-VZ-02 | SPT-NS-01 | refines | NS-01 requires firewall segmentation (ECC 2-5-3-1). VZ-02 applies it to hypervisor management: own NIC or VLAN, firewall allow-list of admin subnets. |
| SPT-VZ-05 | SPT-NS-05 | refines | NS-05 requires OT segmentation and DMZ (OTCC 2-4-1). VZ-05 extends it to the virtual layer: separate pools/hosts/uplinks per security level. |
| SPT-VZ-05 | SPT-NS-08 | agrees | Co-hosting decisions belong in the IEC 62443-3-2 zone and conduit assessment required by NS-08. |
| SPT-VZ-07 | SPT-VZ-06 | refines | VZ-06 (ECC/OTCC) requires offline backups and recovery testing without numbers; VZ-07 adds the 3-2-1 copy count and >= 7 days rollback. |
| SPT-RM-01 | SPT-NS-05 | agrees | Same OTCC 2-4-1-9 DMZ/jump host requirement; RM-01 adds 2-4-1-7 (no externally exposed remote-auth services) and CISA's no-internet rule. |
| SPT-RM-01 | SPT-SP-01 | agrees | Same OTCC segmentation/DMZ basis for SCADA/PLC. |
| SPT-RM-02 | SPT-SP-02 | agrees | Same OTCC 2-2-1-7/2-4-1-10/2-11-1-6 values; RM-02 adds ECC 2.2.3.2 for non-OT systems and CISA's phishing-resistant MFA. |
| SPT-RM-05 | SPT-NS-05 | refines | NS-05 cites 2-4-1-11/12/13 generally; RM-05 applies them to dashboard and historian data flows. |
| SPT-MQ-06 | SPT-MQ-03 | refines | MQ-03 leaves QoS to design; Sparkplug fixes data/command at QoS 0 and death/state certificates at QoS 1. |
| SPT-TG-04 | SPT-TG-03 | refines | Second column of the same NETA table; use when no similar-component reference exists. |
| SPT-IR-02 | SPT-IR-01 | conflicts | For <=500 V circuits IEC 60364-6 Table 6A minimum is 1.0 MOhm at 500 V d.c.; NETA Table 100.1 recommends 100 MOhm at 1000 V d.c. for 600 V-class apparatus. IEC is the code pass/fail floor for installations; NETA is an acceptance-quality target for apparatus. State which governs in the ITP. |
| SPT-IR-03 | SPT-MV-02 | agrees | Different parameter (IR) for the same transformer equipment; no value overlap. |
| SPT-IR-05 | SPT-IR-02 | agrees | 100 MOhm at 1000 V d.c. matches NETA Table 100.1 600 V row. |
| SPT-LB-01 | SPT-GN-02 | refines | Maintenance testing applies to the EPSS levels defined in SPT-GN-02. |
| SPT-LB-03 | SPT-GN-03 | refines | Test duration depends on the Class assigned in SPT-GN-03 (capped at 4 h). |
| SPT-LB-04 | SPT-GN-01 | agrees | Full-load test at nameplate (standby) kW less site derating; rating basis per SPT-GN-01. |
| SPT-LB-05 | SPT-LB-04 | agrees | Both require 2 h (120 min) at full load; NFPA adds 30/50/100% stepping and derating. |
| SPT-SY-02 | SPT-SY-01 | refines | Cummins window (0.1 Hz, <1 %, <10 deg) is tighter than or equal to the IEEE 1547 >1500 kVA band (0.1 Hz, 3 %, 10 deg) and much tighter than the <500 kVA band. |
| SPT-SY-03 | SPT-SY-02 | agrees | Utility-paralleling 0.1 Hz slip matches Cummins 0.1 Hz; phase window 5 deg (utility) / 10 deg (gen-gen) vs Cummins 10. |
| SPT-KX-02 | SPT-KX-01 | agrees | 4 x 64 = 256 matches the TP1-256 maximum. |
| SPT-KX-06 | SPT-CT-03 | refines | SPT-CT-03 gives data/power segregation distances for IT cabling; KNX device rule is a 4 mm conductor clearance at terminations, not a route separation. |
| SPT-GP-02 | SPT-GP-01 | refines | UFGS note states these THD values meet MIL-STD-704 (distortion factor 0.05). |
| SPT-GP-03 | SPT-GP-01 | agrees | +/-0.5 % of 400 Hz = 398-402 Hz, inside MIL-STD-704 393-407 Hz. |
| SPT-MC-01 | SPT-LV-04 | refines | SPT-LV-04 limits the calculation route for 10.10 temperature-rise verification (<=630 A single compartment / <=1600 A). |
| SPT-MC-01 | SPT-LV-02 | agrees | Temperature-rise limits checked under 10.10. |
| SPT-MC-03 | SPT-LV-11 | agrees | Both require manufacturer-tested data (selectivity tables / declared Icw-Icc) rather than generic ratios. |
| SPT-MC-05 | SPT-LV-01 | agrees | Form-of-separation barriers in SPT-LV-01 also give at least IP2X between parts. |
| SPT-MC-06 | SPT-MC-03 | refines | Starter coordination current must be >= the Icp used in SPT-MC-03. |

## Interfaces for the new systems

| From | To | Function | Signal | Life safety | Basis |
|---|---|---|---|---|---|
| knx_eib | bms | Building management supervision of KNX rooms/lines (status, setpoints, alarms) via KNX integration in the BMS automation level | other |  | KNX ISO/IEC 14543-3 / EN 50090 (not opened); Siemens Desigo 6.3 KNX architecture |
| knx_eib | lighting_control | Switching/dimming and scene control of lighting by KNX actuators and sensors | other |  | KNX TP1 topology (SPT-KX-01..06) |
| knx_eib | hvac_control | Room HVAC (fan coil valves/fan speed, blinds) via KNX room controllers | other |  | Siemens PXC KNX PL-Link planning limits |
| mcc_panels | fire_alarm | Fire alarm control of motor-driven fans/dampers fed from MCC (e.g. AHU shutdown, smoke control fans) | hardwired_relay | yes | NFPA 72 (archive.org gov.law 2010 copy) 21.2.4, 21.2.5, 21.2.6, 21.7.2, 21.7.3 |
| mcc_panels | bms | Monitoring of starter status/trip and remote start/stop of non-life-safety motors | dry_contact |  | IEC 61439-1 11.10 (routine verification of wiring/function) |
| mcc_panels | scada_plc | Process motor control (pumps, fans) from PLC via MCC starters | hardwired_relay |  | IEC 61439-1 11.10; IEC 60947-4-1 coordination of starters (SPT-MC-06) |
| aircraft_ground_power | bms | Remote indication of 400 Hz converter status/alarm and remote de-energise of output | dry_contact |  | UFGS 26 35 43 2.3 Remote Monitoring and Control Panel |
| aircraft_ground_power | scada_plc | Airport apron/PBB SCADA monitoring of GPU status | dry_contact |  | UFGS 26 35 43 2.3 |
