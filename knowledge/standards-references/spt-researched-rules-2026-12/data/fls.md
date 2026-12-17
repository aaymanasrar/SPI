# Fire & Life Safety: draft rule research notes (fls.json)

These are draft rules for engineer review. Most primary text comes from older NFPA editions that Public.Resource.Org has posted because they are incorporated by reference into law (archive.org): NFPA 13-2010, 14-2003, 20-2016, 72-2010, 2001-2004 and 10-2010. Clause numbers and some values have changed in the current editions. Check them against the editions adopted under SBC 801.

Saudi overlay: SBC 801 (Saudi Fire Code) is IFC-based and references the NFPA standards. I did not open the SBC 801 text, so the adopted editions, Saudi amendments and the Chapter 9 triggers for when sprinklers or voice systems are required are **not verified**.

## voice_evacuation (SPT-VE-01..11)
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

## gas_flame_detection (SPT-GD-01..08)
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

## water_firefighting (SPT-WF-01..10)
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

## clean_agent_suppression (SPT-CA-01..09)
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

## kitchen_suppression (SPT-KS-01..06)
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
