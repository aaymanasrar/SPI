# Fire & Life Safety gap topics: draft rule research notes (fls.json, research32)

These are draft rules for engineer review. Primary text comes from Public.Resource.Org copies on archive.org of standards incorporated by reference: IFC 2009 and 2012 (gov.law.icc.ifc.*), NFPA 1-2006, NFPA 15-2001 and NFPA 72-2010. All of these are superseded. Clause numbers and some values may have changed. Manufacturer guides were also used: Protectowire DS 7877R-0211, Xtralis's guide to FIA COP issue 3, the Xtralis EN 54-20 note and the Honeywell FAAST design instructions.

**Saudi overlay:** SBC 801 (2018) is IFC-based. An ICC Study Companion sample confirms that its Chapter 5 covers hydrants, including hydrant clear space. The SBC 801 section text, the adopted NFPA editions and any Civil Defense (HCDC) amendments were **not opened**, so they are **not verified**.

## water_firefighting: hydrants (SPT-HY-01..07)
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

## water_firefighting: deluge / water spray (SPT-DL-01..07)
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

## fire_alarm: linear heat detection (SPT-LH-01..06)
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

## fire_alarm: aspirating smoke detection (SPT-AS-01..07)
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
