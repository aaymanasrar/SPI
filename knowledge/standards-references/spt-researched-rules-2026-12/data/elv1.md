# ELV & Security part 1: draft rules (elv1.json)

These are draft rules for engineer review. None of them is approved. 38 rules in total.

## intrusion_detection (SPT-ID-01..06)
- **Standards:** EN 50131-1 (system requirements, notification Table 10/11), EN 50131-2-2:2021 (PIR detectors; I read the primary preview), EN 50131-6:2017+A1:2021 (power supplies), EN 50136-1 (ATS categories), PD 6662:2017 / BS 8243 (UK), NFPA 731 (US).
- **Saudi:** No Saudi overlay found. Aramco or HCIS site directives may override.
- **Gaps:**
  - The standby times (12 h for G1/2; 30 h or 60 h for G3, depending on ARC reporting) come only from a PSU datasheet. The Grade 4 value is unknown.
  - The ATS category each grade needs (EN 50131-1 Table 10) was not found.
  - Environmental class temperature ranges were not found.
  - The detector coverage and spacing rule must come from the certified pattern of the chosen detector.
  - Nothing usable was found for NFPA 731 secondary power (a 24 h to 4 h change was proposed; outcome unknown).

## perimeter_protection (SPT-PP-01..07)
- **Standards:** UFC 4-022-03 (2013; primary, clear zones and double fence), VA guide spec 28 31 00 (Pd ≥95%, false/nuisance alarm rates, zone lengths: fence 100 m, buried ≤200 m, microwave ≤457 m, taut-wire 61 m sections), NPSA/CPNI PIDS guidance.
- **Saudi:** Saudi Aramco SAES-O-201/205 and HCIS SEC-02 (fencing) and SEC-05 (integrated security) govern regulated sites. No public text could be read, so SPT-PP-07 is a placeholder.
- **Gaps:**
  - Aramco/HCIS Pd, nuisance alarm rate, zone length and clear-zone values.
  - NPSA PIDS zone and performance values.
  - The UFC 9 m / 6 m clear zones are an *example*, not a minimum.

## vehicle_access_anpr (SPT-VA-01..05)
- **Standards:** Axis LPR white paper 2021 (total angle <30°; plate width 75 px minimum, 100–150 px typical; angle formula), ASTM F2656 (M = 6,800 kg truck; P1 ≤1 m, P2 1.01–7 m, P3 7.01–30 m; from a secondary source), IWA 14-1 / PAS 68 (not directly comparable), bollard spacing 40–60 in centre-to-centre (practice).
- **Saudi:** Saudi plate size differs from the EU plate the pixel figures assume. Confirm pixel targets with the LPR vendor.
- **Gaps:**
  - The ASTM F2656, IWA 14-1 and PAS 68 texts were not opened.
  - No sourced pixels-per-character figure.
  - Safety-loop size and distance from the barrier arm are not sourced (manufacturer manuals only).
  - Per-space parking guidance sensor practice: nothing authoritative found.

## psim (SPT-PS-01..04)
- **Standards:** ISO 11064-3/-4/-5 (control-room layout, workstations, displays), EN IEC 62676-4:2025 (control-room section), NPSA *Human factors in CCTV control rooms*, EN 81-28 Annex B (lift-alarm reception: acknowledge ≤5 min, rescue ≤1 h; informative).
- **Saudi:** SAES-O-205 §6.8–6.9 (SCC UPS and recording) could not be obtained.
- **Gaps:** This is the weakest system. No values were verified for:
  - viewing distance or angle to the video wall
  - character height
  - screens per operator
  - SCC UPS autonomy
  - voice/event recording retention

## nurse_call (SPT-NC-01..07)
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

## intercom (SPT-IC-01..05)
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

## public_address (SPT-PA-01..04)
- **Standards:**
  - EAW spacing rule: spacing = k × (mounting height − ear height), with k = 1.5, 2.0 or 2.5 for 1.5, 3 or 6 dB variation.
  - Amplifier sizing: sum of taps ≤ amplifier rating (Harman), plus about 20% headroom (contractor practice).
  - IEC 60268-16:2020 for STI.
- **Saudi:** A 2021 Ministry of Islamic Affairs circular limits external mosque speakers mainly to the adhan and iqama, at no more than one-third of maximum volume. I have it from a news report only, and its current status is unverified.
- **Gaps:**
  - No sourced STI minimum for non-life-safety PA.
  - No sourced SPL-above-ambient margin.
  - The 20% headroom is a blog figure, not a standard.

## Note on sources
- I read the text of HTM 08-03, EN 50131-2-2 (preview), UFC 4-022-03, the VA 28 31 00 spec, the Axis white paper, the ZVEI guide, the EAW note and the WA L&I clarification myself.
- The EN 81-28:2018 text came from a copy hosted by a third party (nobelcert.com), not from BSI or CEN.
- Where a rule's source_url could not be opened, its verification_note says so.
