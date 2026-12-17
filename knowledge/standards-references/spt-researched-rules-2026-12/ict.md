# ICT, AV & Data Centre: researched draft rules (2026-12-15)

AI-researched from public sources. **Not approved, not verified against licensed standards.** Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.

## Rules

### SPT-TV-01 — Hotel: centrally controlled TV/radio channel list in all accommodation units

- **System:** `iptv` · **Confidence:** local · **Severity:** error
- **Standard:** Saudi Ministry of Tourism Hotels Classification Criteria, items 197-198 (Consumer Electronics) · **Saudi overlay:** Saudi Ministry of Tourism hotel classification (all star levels)
- **Applies when:** Any hotel in KSA seeking MOT classification (1* to 5* Luxury)
- **Requirement:** Item 197: list of available TV and radio channels in accordance with relevant laws (Saudi, regional and international channels) - mandatory all star levels. Item 198: hotel management must control the list of TV and radio channels, centrally available in all hotel facilities; applies to all TV sets in the accommodation unit - mandatory all star levels.
- **Exceptions:** Non-hotel accommodation types have separate MOT criteria (e.g. apartment hotels) - check that document
- **Source read (primary):** [Ministry of Tourism - Hotels Classification Criteria (EN translation v03)](https://cdn.mt.gov.sa/mtportal/mt-fe-production/content/policies-regulations/documents/classification-criteria/hotels-classification-criteria-en-v03.pdf)
- **Not verified:** Read the English translation; MOT states the Arabic text governs. Mandatory ('M') status read from table columns in extracted PDF text. Implies a central headend / IPTV middleware or MATV headend with channel control rather than per-room independent sources (design inference, not stated).

### SPT-TV-02 — Hotel: Smart TV >= 40 in per guest room for 4*/5*

- **System:** `iptv` · **Confidence:** local · **Severity:** critical_review
- **Standard:** Saudi Ministry of Tourism Hotels Classification Criteria, items 193-196 · **Saudi overlay:** Saudi Ministry of Tourism hotel classification
- **Applies when:** Hotel guest rooms/suites; TV outlet and TV count per room
- **Requirement:** Item 195: SMART TV with remote control and program guide; screen large enough to watch from bed and seating area, not smaller than 40 inches diagonal. Item 193: TV with remote control (lower categories). Item 196: additional TV in suites (points only, not mandatory), also >= 40 in. Item 273: TV in bathroom (points only).
- **Calculation:** BOQ: TV/IPTV outlets per room >= 1; suites +1 where item 196 points are targeted
- **Exceptions:** 1*-3* hotels: item 193/194 TV (no 40 in minimum stated for those items)
- **Source read (primary):** [Ministry of Tourism - Hotels Classification Criteria (EN translation v03)](https://cdn.mt.gov.sa/mtportal/mt-fe-production/content/policies-regulations/documents/classification-criteria/hotels-classification-criteria-en-v03.pdf)
- **Not verified:** Star-level columns were read from text extraction of a table: item 195 appears mandatory for 4*, 5*, 5*L; item 193 for 1*-2*; item 194 for 3*. Column alignment not visually verified - check against the PDF table.

### SPT-TV-03 — IPTV multicast: IGMP snooping with exactly one querier, dedicated VLAN

- **System:** `iptv` · **Confidence:** spec · **Severity:** warning
- **Standard:** Vendor practice (IGMP snooping per IETF RFC 4541 not opened)
- **Applies when:** IPTV delivered as multicast over the LAN (hotel, hospital, office)
- **Requirement:** Multicast traffic should be placed on a dedicated VLAN; IGMP snooping enabled on that VLAN; there must be exactly one IGMP Querier in the multicast network, placed on the aggregation switch closest to the multicast source; enable Drop Unknown Multicast; Report Suppression recommended on all switches in large deployments.
- **Exceptions:** Unicast-only (OTT/VoD) IPTV systems
- **Source read (secondary):** [Omada: How to configure IGMP Snooping on Omada switches for hotel IPTV scenario (2026)](https://support.omadanetworks.com/us/document/13168/)
- **Not verified:** Single-vendor guide. Validation use: every switch in the IPTV path must support IGMP snooping; one querier per multicast VLAN.

### SPT-TV-04 — IGMP Fast Leave only on single-STB access ports

- **System:** `iptv` · **Confidence:** spec · **Severity:** warning
- **Standard:** Vendor practice
- **Applies when:** Switch port configuration for IPTV set-top boxes / smart TVs
- **Requirement:** Fast Leave should only be enabled on ports with a single TV/STB connected; not on ports cascaded to other switches or APs.
- **Source read (secondary):** [Omada: How to configure IGMP Snooping on Omada switches for hotel IPTV scenario (2026)](https://support.omadanetworks.com/us/document/13168/)
- **Not verified:** Single-vendor guide; principle is generic to IGMPv2/v3 leave handling.

### SPT-TV-05 — MATV/RF distribution: system outlet levels per EN 60728-1

- **System:** `iptv` · **Confidence:** code · **Severity:** critical_review
- **Standard:** EN 60728-1:2014 (IEC 60728-1) clause 5.3.2 signal level at system outlet; EN 60728-1-2:2014 clause 7
- **Applies when:** Coax MATV/SMATV/CATV distribution to TV outlets
- **Requirement:** Signal level at each system outlet shall be within the min/max limits of EN 60728-1 for each modulation type (DVB-T/T2, DVB-C, analogue). NUMERIC LIMITS NOT SOURCED.
- **Calculation:** Outlet level = headend output - (cable loss per m x length) - splitter/tap losses; must fall between EN 60728-1 min and max
- **Source read (secondary):** [IEC 60728-1 preview / table of contents (en-standard.eu)](https://www.en-standard.eu/publicdoc/iec_previews/68413.pdf)
- **Not verified:** Only table of contents seen in search results; dBuV limits not read. Do not use numeric levels until EN 60728-1 is obtained.

### SPT-AV-01 — DISCAS Basic Decision Making: max viewing ratio vs element height

- **System:** `av_systems` · **Confidence:** code · **Severity:** error
- **Standard:** ANSI/AVIXA V202.01 (DISCAS), BDM, acuity factor 200 (calculator page labels edition 2026; older pages 2016)
- **Applies when:** Displays for presentation content where viewer must read/recognise content (BDM)
- **Requirement:** Viewing Ratio = Farthest Viewer / Image Height. For BDM acuity 200, minimum %Element Height: ratio 0.80-1.00 -> 0.50%; 1.00-1.50 -> 0.75%; 1.50-2.00 -> 1.00%; 2.00-3.00 -> 1.50%; 3.00-4.00 -> 2.00%; 4.00-5.00 -> 2.50%; 5.00-6.00 -> 3.00%; 6.00-7.00 -> 3.50%; 7.00-8.00 -> 4.00%; 8.00-9.00 -> 4.50%; 9.00-10.00 -> 5.00%. Standard says vary %EH according to content.
- **Calculation:** Table is equivalent to max Viewing Ratio = 200 x %EH/100 (e.g. %EH 3% -> FV <= 6 x image height). Required image height >= Farthest viewer / (2 x %EH[%]). Derived from table, not quoted from standard.
- **Exceptions:** Closest viewer is undefined if vertical viewing factor < 50% of image height
- **Source read (primary):** [AVIXA - Display Image Size (DISCAS) learn-more page, ANSI/AVIXA V202.01](https://www.avixa.org/standards/discas-calculators/discas/learn-more-about-display-size)
- **Not verified:** AVIXA's public page read; full standard text not opened. Edition ambiguity 2016 vs 2026 - confirm with AVIXA.

### SPT-AV-02 — DISCAS Analytical Decision Making: image height from resolution

- **System:** `av_systems` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ANSI/AVIXA V202.01 (DISCAS), ADM, acuity factor 3438
- **Applies when:** Displays where viewer must resolve individual pixels/fine detail (ADM: drawings, medical images, spreadsheets)
- **Requirement:** ADM acuity factor = 3438 (1 arc-minute).
- **Calculation:** Image Height = (vertical image resolution in pixels x Farthest Viewer distance) / 3438
- **Source read (secondary):** [AVIXA DISCAS pages (acuity factor) + search-result excerpt of trade article for formula](https://www.avixa.org/standards/discas-calculators/discas/learn-more-about-display-size)
- **Not verified:** Acuity factor 3438 read on AVIXA page; the formula itself was seen only in a search excerpt (Commercial Integrator, May 2021) - page returned 403.

### SPT-AV-03 — Ceiling loudspeaker spacing by target direct-field variation

- **System:** `av_systems` · **Confidence:** spec · **Severity:** warning
- **Standard:** Manufacturer design method (EAW / LOUD Technologies)
- **Applies when:** Ceiling speakers with >= 90 deg conical coverage, flat ceiling grid layout
- **Requirement:** Spacing (speaker to speaker) = (mounting height - ear height) x 1.5 for 1.5 dB (voice-only, e.g. classrooms); x 2.0 for 3 dB (multipurpose rooms); x 2.5 for 6 dB (BGM with light paging). Ear height 3.5 ft (1.07 m) seated, 5 ft (1.52 m) standing; use standing for multipurpose rooms. First speaker at half spacing from each wall; grid centred in room; a speaker may move up to 2 ft (0.6 m) to avoid fixtures.
- **Calculation:** Qty ~= ceil(room length / S) x ceil(room width / S), S = (H_mount - H_ear) x k
- **Exceptions:** Asymmetric coverage patterns (e.g. 120x90) need a staggered layout - method not valid
- **Source read (secondary):** [EAW - How to approximate ceiling loudspeakers for an installation (Scott Jordan)](https://eaw.com/wp-content/uploads/2020/12/HOW_TO_APPROXIMATE_CEILING_LOUDSPEAKERS_FOR_AN_INSTALLATION.pdf)
- **Not verified:** Manufacturer rule of thumb; not AVIXA A102.01. Count formula is our derivation.

### SPT-AV-04 — Audio coverage uniformity measured and classified per A102.01

- **System:** `av_systems` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ANSI/AVIXA A102.01:2023 (supersedes 2017) Audio Coverage Uniformity in Listener Areas
- **Applies when:** Sound reinforcement / conferencing audio where a uniformity class is specified
- **Requirement:** System shall be measured and classified per A102.01 (2017 edition introduced five classifications replacing pass/fail). CLASS THRESHOLDS (dB) NOT SOURCED.
- **Exceptions:** A102.01 does not cover spectral balance, gain before feedback or max SPL
- **Source read (secondary):** [ANSI Blog - ANSI/AVIXA A102.01:2023 Audio Coverage Uniformity; AVIXA 2017 press release](https://blog.ansi.org/ansi/ansi-avixa-a102-01-2023-audio-coverage-uniformity/)
- **Not verified:** Paywalled standard; the +/-3 dB figure often quoted was NOT confirmed. Use only as a specification reference, no numeric validation.

### SPT-DS-01 — dvLED pixel pitch vs viewing distance (visual acuity distance)

- **System:** `digital_signage` · **Confidence:** spec · **Severity:** warning
- **Standard:** Manufacturer method (Planar), based on 1 arc-minute acuity (3438)
- **Applies when:** Direct-view LED walls/signage: choosing pixel pitch for a given viewing distance
- **Requirement:** Visual Acuity Distance (ft) = pixel pitch (mm) x 3438 converted from mm to ft (e.g. 2.5 mm -> 28.1 ft / 8.60 m). 10x rule: approx viewing distance (ft) = pitch (mm) x 10. Average Comfortable Viewing Distance = about half the Visual Acuity Distance (table: 2.5 mm -> 14 ft 1 in / 4.30 m; 1.5 mm -> 2.58 m; 4 mm -> 6.88 m).
- **Calculation:** VAD[m] = pitch[mm] x 3.438; comfortable distance[m] ~= pitch[mm] x 1.72 (from Planar table). Max pitch for a minimum viewer distance D[m]: pitch <= D / 1.72 (comfortable) or D / 3.438 (no visible pixels)
- **Exceptions:** Other manufacturers use different multipliers (Samsung 8 ft/mm, Daktronics/Sharp NEC ~3 ft/mm, Christie ~1 m/mm minimum)
- **Source read (primary):** [Planar - Recommended Viewing Distance & Direct View LED (2020/2021)](https://www.planar.com/media/439462/understanding-viewing-distance.pdf)
- **Not verified:** Read the Planar PDF. The 1.72 multiplier is our ratio from Planar's table, not a stated formula. No standard governs this; vendor multipliers disagree widely.

### SPT-DS-02 — Display brightness by ambient condition

- **System:** `digital_signage` · **Confidence:** spec · **Severity:** warning
- **Standard:** Manufacturer guidance (Samsung)
- **Applies when:** Selecting display brightness for signage
- **Requirement:** Standalone indoor display: 350-500 nits normally sufficient. Street-facing window/sidewalk: 'eight to 12 times' indoor level. Outdoor drive-thru displays: ~4,000 nits (Samsung example).
- **Exceptions:** Sources disagree on window-facing (700-2,500 nits) and outdoor (1,500-7,000 nits); site ambient survey should decide
- **Source read (secondary):** [Samsung Insights - Fighting the bright: outdoor displays (2019)](https://insights.samsung.com/2019/09/12/fighting-the-bright-outdoor-displays-propel-businesses-forward)
- **Not verified:** Only Samsung read; other figures came from search summaries only. No standard. Treat window/outdoor numbers as indicative.

### SPT-DS-03 — Wall-mounted screens: protrusion limit into circulation path

- **System:** `digital_signage` · **Confidence:** code · **Severity:** error
- **Standard:** 2010 ADA Standards for Accessible Design, 307.2 and 307.4 · **Saudi overlay:** SBC 201 accessibility provisions (IBC/ICC A117.1-based) - Saudi equivalence not verified
- **Applies when:** Wall-mounted displays, kiosks, signage whose leading edge is between 27 in (685 mm) and 80 in (2030 mm) AFF on a circulation path
- **Requirement:** Objects with leading edges more than 27 in (685 mm) and not more than 80 in (2030 mm) above finish floor shall protrude 4 in (100 mm) maximum horizontally into the circulation path. Vertical clearance 80 in (2030 mm) minimum; otherwise guardrail/barrier with leading edge <= 27 in (685 mm).
- **Calculation:** Check: if bottom edge of screen in 685-2030 mm band, (screen + mount depth) <= 100 mm, else recess, raise bottom edge >= 2030 mm, or provide cane-detectable element <= 685 mm
- **Exceptions:** Screens with bottom edge <= 685 mm AFF (cane-detectable); Not on a circulation path
- **Source read (primary):** [U.S. Access Board - 2010 ADA Standards, section 307](https://www.access-board.gov/ada/)
- **Not verified:** US law; read primary. Saudi SBC 201 accessibility clause equivalent not opened - verify before applying as a Saudi code requirement.

### SPT-DS-04 — Signage viewing ratio sized by DISCAS BDM

- **System:** `digital_signage` · **Confidence:** code · **Severity:** error
- **Standard:** ANSI/AVIXA V202.01 (DISCAS) BDM - see SPT-AV-01
- **Applies when:** LCD signage with text/menu content
- **Requirement:** Farthest viewer / image height <= value from DISCAS BDM table for the content's %Element Height (e.g. 3% -> <= 6.0).
- **Calculation:** Image height >= farthest viewer / (2 x %EH[%])
- **Source read (primary):** [AVIXA - Display Image Size (DISCAS) learn-more page, ANSI/AVIXA V202.01](https://www.avixa.org/standards/discas-calculators/discas/learn-more-about-display-size)
- **Not verified:** Same caveats as SPT-AV-01. Mounting height for signage not sourced.

### SPT-FB-01 — Max mated connector pair loss for loss budget

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** error
- **Standard:** TIA-568-B.3 (carried in TIA-568-C.3 / 568.3-D) connecting hardware
- **Applies when:** Fibre link loss budget design/acceptance
- **Requirement:** Connector mating loss 0.75 dB maximum per mated pair, multimode and singlemode, at 850/1300/1310/1550 nm.
- **Exceptions:** Reference-grade test connectors have tighter limits in 568.3-D; Low-loss connector datasheet values may be used for design if specified
- **Source read (secondary):** [FOA - EIA/TIA 568 B.3 summary (fiber)](https://www.thefoa.org/tech/tia568b3.htm)
- **Not verified:** FOA summary of B.3; 568.3-D text not opened. Fluke notes 568.3-D changed limits when mating reference-grade to standard-grade connectors.

### SPT-FB-02 — Max splice loss

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** error
- **Standard:** TIA-568-B.3 (carried forward)
- **Applies when:** Fusion or mechanical splices in loss budget
- **Requirement:** Fusion or mechanical splices shall not have a loss of more than 0.3 dB (multimode or singlemode).
- **Source read (secondary):** [FOA - EIA/TIA 568 B.3 summary (fiber)](https://www.thefoa.org/tech/tia568b3.htm)
- **Not verified:** FOA summary; 568.3-D text not opened.

### SPT-FB-03 — Max cabled fibre attenuation by type

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** error
- **Standard:** TIA-568-B.3 cabled fibre attenuation (carried forward) · **Saudi overlay:** Outside plant value aligns with TIA-758 OSP use (not opened)
- **Applies when:** Loss budget for OM3/OM4 (50/125), OM1 (62.5/125) and OS1/OS2 singlemode
- **Requirement:** Multimode (50/125 and 62.5/125): 3.5 dB/km at 850 nm, 1.5 dB/km at 1300 nm. Singlemode premises (inside plant): 1.0 dB/km at 1310 and 1550 nm. Singlemode outside plant: 0.5 dB/km at 1310 and 1550 nm.
- **Source read (secondary):** [FOA - EIA/TIA 568 B.3 summary (fiber)](https://www.thefoa.org/tech/tia568b3.htm)
- **Not verified:** Standard does not give separate OM3 vs OM4 attenuation in this summary; same 3.5 dB/km max applies. 568.3-D text not opened.

### SPT-FB-04 — Fibre link loss budget calculation

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** critical_review
- **Standard:** TIA-568 method using SPT-FB-01..03 values
- **Applies when:** Every backbone fibre link in BOQ/design
- **Requirement:** Calculated link loss must not exceed the application's channel insertion loss limit (application limit values NOT sourced here - take from IEEE 802.3 / transceiver datasheet).
- **Calculation:** Link loss (dB) = length(km) x attenuation(dB/km) + n_connector_pairs x 0.75 + n_splices x 0.3
- **Source read (secondary):** [FOA - Loss estimates; Belden/Fluke loss budget articles](https://www.thefoa.org/tech/loss-est.htm)
- **Not verified:** Formula widely used; IEEE channel insertion-loss limits per application not verified.

### SPT-FB-05 — 10GBASE-SR maximum reach on OM3/OM4

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** error
- **Standard:** IEEE 802.3-2012 (10GBASE-SR, clause 52)
- **Applies when:** 10G multimode backbone links
- **Requirement:** 10GBASE-SR: at least 300 m over OM3; 400 m over OM4.
- **Exceptions:** Engineered links beyond IEEE reach
- **Source read (secondary):** [Ethernet Alliance - 10GbE standardized to 400 meters on OM4 fiber (2012)](https://ethernetalliance.org/blog/2012/06/13/10gbe-standardized-to-400-meters-on-om4-fiber/)
- **Not verified:** IEEE text not opened. UW-Madison KB also lists 300 m OM3.

### SPT-FB-06 — 40G/100G SR4 maximum reach on OM3/OM4

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEEE 802.3ba (40GBASE-SR4), IEEE 802.3bm (100GBASE-SR4)
- **Applies when:** 40G/100G multimode parallel-optic links
- **Requirement:** 100GBASE-SR4: 70 m OM3, 100 m OM4. 40GBASE-SR4: 100 m OM3; OM4 reach given as 125 m (UW-Madison KB) or 150 m (Cisco/other summaries) - conflicting.
- **Exceptions:** Vendor extended-reach optics (eSR4/CSR4: 300 m OM3 / 400 m OM4) are non-IEEE
- **Source read (secondary):** [UW-Madison KB 7829 - Ethernet Media Standards and Distances](https://kb.wisc.edu/7829)
- **Not verified:** 40GBASE-SR4 OM4 value conflicts between sources (125 vs 150 m); use 100 m on OM3 as safe until IEEE 802.3ba is checked.

### SPT-FB-07 — Fibre cable minimum bend radius

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** error
- **Standard:** TIA-568-B.3 (carried forward); Saudi Aramco SAES-T-624 for Aramco projects · **Saudi overlay:** Saudi Aramco SAES-T-625 requires pulling tension and bend radius within SAES-T-624 limits (T-624 text not found)
- **Applies when:** Fibre cable installation, pathway/bend design, tray and conduit sizing
- **Requirement:** Inside plant 2-4 fibre horizontal cable: 25 mm after installation, 50 mm while pulled (<= 50 lbf). Other inside plant: 10 x cable OD unloaded, 15 x OD under max rated pulling tension. Outside plant: 10 x OD unloaded, 20 x OD under max rated pulling tension.
- **Exceptions:** Manufacturer may specify larger radius; use larger
- **Source read (secondary):** [FOA - EIA/TIA 568 B.3 summary (fiber)](https://www.thefoa.org/tech/tia568b3.htm)
- **Not verified:** FOA summary of B.3; 568.3-D text not opened. SAES-T-624 not publicly available - Aramco values unknown.

### SPT-FB-08 — Data centre backbone fibre length

- **System:** `fibre_backbone` · **Confidence:** code · **Severity:** critical_review
- **Standard:** TIA-942 (2005) backbone/horizontal distances
- **Applies when:** Fibre backbone inside a data centre (MDA-HDA)
- **Requirement:** Backbone fibre optic cabling typically limited to 300 m; where HDA is combined with MDA in small data centres, horizontal fibre may extend to 300 m.
- **Source read (secondary):** [ADC KRONE white paper - TIA-942 Data Centre Standards Overview](https://vec.nkums.ac.ir/uploads/64/2024/Aug/07/tia.pdf)
- **Not verified:** Based on original TIA-942 (2005) via vendor white paper; current TIA-942-C not checked; actual limit is application-dependent (see SPT-FB-05/06).

### SPT-WL-01 — Voice/video-grade coverage: -67 dBm cell edge

- **System:** `wlan` · **Confidence:** spec · **Severity:** warning
- **Standard:** Cisco VoWLAN design guidance
- **Applies when:** WLAN areas designed for voice/real-time video (and as default enterprise design target)
- **Requirement:** Optimal VoWLAN cell edge -67 dBm; handset should roam before RSSI reaches -67 dBm. Noise floor should not exceed -92 dBm, giving SNR 25 dB.
- **Calculation:** AP count from predictive survey: every point in coverage area >= -67 dBm from at least one AP
- **Exceptions:** Data-only coverage areas may use a lower target (not sourced)
- **Source read (secondary):** [Cisco - VoWLAN Site Survey and RF Design Validation](https://www.cisco.com/en/US/docs/wireless/technology/vowlan/troubleshooting/8_Site_Survey_RF_Design_Valid.html)
- **Not verified:** Cisco vendor document (older VoWLAN guide). Zebra/Extreme use -65 dBm.

### SPT-WL-02 — Cell overlap and channel utilisation

- **System:** `wlan` · **Confidence:** spec · **Severity:** warning
- **Standard:** Cisco VoWLAN design guidance
- **Applies when:** Voice-grade WLAN
- **Requirement:** At least 20% cell overlap for 2.4 GHz and 15-20% for 5 GHz (APs on different channels); overall channel utilisation < 50%; minimum of three non-overlapping channels in design; Cisco does not support same-channel designs.
- **Source read (secondary):** [Cisco - VoWLAN Site Survey and RF Design Validation](https://www.cisco.com/en/US/docs/wireless/technology/vowlan/troubleshooting/8_Site_Survey_RF_Design_Valid.html)
- **Not verified:** Vendor guidance.

### SPT-WL-03 — AP count by throughput (capacity check)

- **System:** `wlan` · **Confidence:** spec · **Severity:** warning
- **Standard:** Cisco Meraki High Density Wi-Fi Deployment Guide
- **Applies when:** High-density areas (meeting halls, lecture rooms, lobbies)
- **Requirement:** Number of APs based on throughput = aggregate application throughput / device (per-AP) throughput; compare with client-count estimate and use the higher. Use 20 MHz channel width in high density; steer dual-band clients to 5 GHz (design split ~30% 2.4 / 70% 5 GHz).
- **Calculation:** N_AP = max( sum(clients x per-client Mbps) / per-AP usable Mbps , clients / clients-per-AP ). Meraki example: 1800 Mbps / ~101 Mbps = ~18 APs
- **Exceptions:** Clients-per-AP design value not sourced (Meraki theoretical max 512/radio is NOT a design target)
- **Source read (secondary):** [Cisco Meraki - High Density Wi-Fi Deployment Guide](https://documentation.meraki.com/MR/WiFi_Basics_and_Best_Practices/High_Density_Wi-Fi_Deployment_Guide)
- **Not verified:** Vendor guide. A '25 clients per radio' figure appears in Meraki docs per search summary but was not confirmed on the page read.

### SPT-WL-04 — Wall-mounted AP height

- **System:** `wlan` · **Confidence:** spec · **Severity:** warning
- **Standard:** Cisco Meraki High Density Wi-Fi Deployment Guide
- **Applies when:** APs mounted on walls
- **Requirement:** Wall-mounted APs at 10 to 15 ft (3 to 5 m), LED facing down; below ~8 ft (3 m) use indoor APs with omni antennas; ceiling-mounted directional antennas point straight down.
- **Exceptions:** Ceiling-mount maximum height not sourced - use AP datasheet
- **Source read (secondary):** [Cisco Meraki - High Density Wi-Fi Deployment Guide](https://documentation.meraki.com/MR/WiFi_Basics_and_Best_Practices/High_Density_Wi-Fi_Deployment_Guide)
- **Not verified:** Vendor guide.

### SPT-WL-05 — PoE class for Wi-Fi 6E/7 APs

- **System:** `wlan` · **Confidence:** spec · **Severity:** warning
- **Standard:** IEEE 802.3at/802.3bt class power levels; vendor AP requirements
- **Applies when:** Switch port PoE budget for Wi-Fi 6E/7 (tri-radio) APs
- **Requirement:** Per class (PSE/PD): Class 4 (802.3at) 30 W / 25.5 W; Class 5 45 W / 40 W; Class 6 60 W / 51 W; Class 8 90 W / 71.3 W. Tri-radio Wi-Fi 7 APs: 802.3at is the minimum and may reduce radio/uplink capability; full functionality typically needs 802.3bt (Class 5 or 6 depending on model, e.g. Cisco CW9176I needs >30 W).
- **Calculation:** Switch PoE budget >= sum of AP PSE class power (Class 6 = 60 W per port for new Wi-Fi 7 designs where model requires it)
- **Exceptions:** Model-specific: check AP hardware guide (some Wi-Fi 7 APs run fully on 802.3at, e.g. Netgear WBE710 25 W)
- **Source read (secondary):** [TI SSZT311 / Wikipedia PoE comparison / Cisco Tech Day deck (via search summaries); HPE Aruba Wi-Fi 7 planning guide (via search summary)](https://arubanetworking.hpe.com/techdocs/aos/wifi-design-deploy/generations/wifi7/plan-deploy/)
- **Not verified:** Class power values seen in multiple secondary sources; Aruba page returned 403 and its 'Class 6 recommended' statement came from a search summary only. Do not overlap with existing network PoE rule - this only sets the AP class.

### SPT-WL-06 — Saudi Arabia: full 6 GHz band licence-exempt

- **System:** `wlan` · **Confidence:** local · **Severity:** critical_review
- **Standard:** CST (formerly CITC) decision, 2021 · **Saudi overlay:** CST spectrum regulation; 2024 light-licensing consultation for AFC/standard power
- **Applies when:** Specifying Wi-Fi 6E/7 APs using 6 GHz in KSA
- **Requirement:** KSA designated the entire 6 GHz band (1,200 MHz, 5925-7125 MHz) for licence-exempt use (2021). Higher-power (AFC) use subject to CST light-licensing regulations (2024). Power limits NOT sourced.
- **Exceptions:** Outdoor/standard-power 6 GHz use: check CST light-licensing regulation
- **Source read (secondary):** [U.S. ITA Market Intelligence - Saudi Arabia enables 6 GHz band (2021); search summaries of CST pages](https://www.trade.gov/market-intelligence/saudi-arabia-enables-6-ghz-band)
- **Not verified:** CST primary documents (WiFi regulations PDF, press release) did not render; indoor LPI/VLP EIRP limits unknown.

### SPT-WL-07 — Hotels: Wi-Fi throughout incl. outdoor guest areas + minimum speeds

- **System:** `wlan` · **Confidence:** local · **Severity:** critical_review
- **Standard:** Saudi Ministry of Tourism Hotels Classification Criteria items 202-203 · **Saudi overlay:** Saudi Ministry of Tourism
- **Applies when:** Hotels in KSA (WLAN coverage scope and internet sizing)
- **Requirement:** Item 202 (all stars, mandatory): Wi-Fi available throughout the hotel and in all outdoor areas used by guests. Item 203 (3*-5*L mandatory): free connection speed not less than 5 Mbps 3*, 10 Mbps 4*, 15 Mbps 5*; paid not less than 10 Mbps 3*, 20 Mbps 4*, 50 Mbps 5*.
- **Calculation:** Internet/WAN sizing input: concurrent users x per-user Mbps (per star level)
- **Source read (primary):** [Ministry of Tourism - Hotels Classification Criteria (EN translation v03)](https://cdn.mt.gov.sa/mtportal/mt-fe-production/content/policies-regulations/documents/classification-criteria/hotels-classification-criteria-en-v03.pdf)
- **Not verified:** Primary read (EN translation; Arabic governs). Star-column mapping from text extraction - verify. Speeds are per-user service levels, not AP data rates.

### SPT-NS-01 — Segmentation of network segments using firewalls

- **System:** `network_security` · **Confidence:** local · **Severity:** error
- **Standard:** NCA ECC-2:2024 control 2-5-3-1 · **Saudi overlay:** NCA ECC (mandatory for government entities and CNI operators)
- **Applies when:** Entities under NCA ECC; design of IT vs ELV/security/BMS networks
- **Requirement:** Logical or physical isolation and segmentation of network segments in a secure manner which is required to control relevant cybersecurity risks, using firewall and defense-in-depth principle.
- **Calculation:** BOQ: firewall at each boundary between IT and ELV/BMS/CCTV/OT segments (design interpretation)
- **Exceptions:** Private-sector projects not under ECC (still good practice)
- **Source read (primary):** [NCA - Essential Cybersecurity Controls ECC-2:2024 (EN)](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- **Not verified:** Primary text read. 'Firewall between IT and ELV' is our application of 2-5-3-1, not wording in ECC.

### SPT-NS-02 — Wireless isolated from internal network

- **System:** `network_security` · **Confidence:** local · **Severity:** error
- **Standard:** NCA ECC-2:2024 control 2-5-3-4 · **Saudi overlay:** NCA ECC
- **Applies when:** Any WLAN (staff, guest, IoT) under ECC
- **Requirement:** Wireless network security using secure authentication and encryption, avoiding connection of wireless networks to the entity's internal network except after a comprehensive risk assessment with risks handled.
- **Source read (primary):** [NCA - Essential Cybersecurity Controls ECC-2:2024 (EN)](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- **Not verified:** Primary.

### SPT-NS-03 — Mandatory IPS, DNS security, DDoS protection, port restriction

- **System:** `network_security` · **Confidence:** local · **Severity:** error
- **Standard:** NCA ECC-2:2024 controls 2-5-3-5 to 2-5-3-9 · **Saudi overlay:** NCA ECC
- **Applies when:** Network security BOQ for ECC entities
- **Requirement:** Network security requirements shall include as a minimum: restricting and managing network services, protocols and ports (2-5-3-5); Intrusion Prevention Systems (2-5-3-6); DNS security (2-5-3-7); protection of internet browsing channel against APT (2-5-3-8); DDoS protection (2-5-3-9). Production network isolated from test/development (2-5-3-2).
- **Source read (primary):** [NCA - Essential Cybersecurity Controls ECC-2:2024 (EN)](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- **Not verified:** Primary.

### SPT-NS-04 — Security event log retention >= 12 months (SIEM sizing)

- **System:** `network_security` · **Confidence:** local · **Severity:** error
- **Standard:** NCA ECC-2:2024 control 2-12-3 (2.12.3.1-2.12.3.5) · **Saudi overlay:** NCA ECC
- **Applies when:** Logging/SIEM design and log storage sizing
- **Requirement:** Activate event logs for critical information assets and for critical/privileged accounts and remote access; identify SIEM techniques; continuous monitoring; retention period of cybersecurity event logs shall be at least 12 months.
- **Calculation:** Log storage >= daily log volume (GB) x 365 days (x compression factor per product)
- **Source read (primary):** [NCA - Essential Cybersecurity Controls ECC-2:2024 (EN)](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- **Not verified:** Primary. Storage formula is our derivation.

### SPT-NS-05 — OT/ICS segmentation, no direct corporate-OT traffic, DMZ

- **System:** `network_security` · **Confidence:** local · **Severity:** error
- **Standard:** NCA OTCC-1:2022 control 2-4-1 (2-4-1-1, -2, -6, -9, -11, -12, -13) · **Saudi overlay:** NCA OTCC (ICS in critical facilities; ECC applies first)
- **Applies when:** OT/ICS (incl. BMS/SCADA where in scope of OTCC) connecting to corporate network
- **Requirement:** OT/ICS environment must be segmented logically or physically from other networks (2-4-1-1); zones within OT segmented per zone level, directing traffic to choke points (2-4-1-2); connections between zones limited to the minimum (2-4-1-6); direct communications between corporate and OT/ICS zones prevented - all required connections via dedicated, secured, hardened jump host in the DMZ (2-4-1-9); proxies for machine-to-machine traffic (2-4-1-11); dedicated gateways to segment OT/ICS from corporate (2-4-1-12); dedicated DMZ for systems needing corporate services (2-4-1-13).
- **Calculation:** BOQ: IT/OT firewall(s) + DMZ + jump host per OT site boundary
- **Exceptions:** Facilities outside OTCC scope (non-critical) - apply IEC 62443 as practice
- **Source read (primary):** [NCA - Operational Technology Cybersecurity Controls OTCC-1:2022 (EN)](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** Primary. Control levels (L1/L2/L3) applicability per sub-control not extracted - check table. ECC-2:2024 deleted its ICS domain 5; OT controls now in OTCC.

### SPT-NS-06 — SIS and OT wireless segmented

- **System:** `network_security` · **Confidence:** local · **Severity:** error
- **Standard:** NCA OTCC-1:2022 2-4-1-3, 2-4-1-4, 2-4-1-5 · **Saudi overlay:** NCA OTCC
- **Applies when:** Safety Instrumented Systems and any wireless in OT
- **Requirement:** SIS must be segmented logically or physically from other OT/ICS networks (2-4-1-3). Wireless technologies restricted to specific business need and properly secured (2-4-1-4) and segmented from other OT/ICS networks (2-4-1-5).
- **Source read (primary):** [NCA - Operational Technology Cybersecurity Controls OTCC-1:2022 (EN)](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** Primary.

### SPT-NS-07 — OT event logs on all OT/ICS assets

- **System:** `network_security` · **Confidence:** local · **Severity:** error
- **Standard:** NCA OTCC-1:2022 2-11-1 · **Saudi overlay:** NCA OTCC
- **Applies when:** OT/ICS monitoring design
- **Requirement:** Cybersecurity event logs and audit trails activated for all OT/ICS assets (2-11-1-1); all remote access sessions monitored (2-11-1-6); alerts for new/unauthorized devices on OT networks (2-11-1-8); all access control points between network security boundaries monitored (2-11-1-10). Applies in addition to ECC 2-12-3 (12-month retention).
- **Source read (primary):** [NCA - Operational Technology Cybersecurity Controls OTCC-1:2022 (EN)](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** Primary.

### SPT-NS-08 — Partition OT/BMS into zones and conduits with SL-T

- **System:** `network_security` · **Confidence:** code · **Severity:** critical_review
- **Standard:** IEC 62443-3-2:2020 (ANSI/ISA-62443-3-2-2020)
- **Applies when:** Design of OT/BMS/ELV control networks (IACS)
- **Requirement:** Partition the system under consideration into zones and conduits, assess risk for each, establish a target security level (SL-T) for each zone and conduit, and document security requirements; SL-T aligns to capability levels in IEC 62443-3-3.
- **Source read (secondary):** [ISA-62443-3-2 preview / IEC webstore summaries](https://www.isa.org/getmedia/661c718f-8e64-446d-acf9-2c6286db1b33/isa-62443-3-2-preview.pdf)
- **Not verified:** Process requirement only; no quantities. Preview seen via search summary, not read in full.

### SPT-DC-01 — IT inlet air temperature (ASHRAE recommended)

- **System:** `data_centre` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ASHRAE TC9.9 Thermal Guidelines for Data Processing Environments (2011 onward; 5th ed. 2021)
- **Applies when:** Cooling design for data centre / server room white space; measured at IT equipment air inlet
- **Requirement:** Recommended range 18-27 deg C (64.4-80.6 deg F) dry bulb at air entering IT equipment, for classes A1-A4.
- **Exceptions:** High-density class H1 (2021) has a narrower recommended range (sources disagree; not used)
- **Source read (secondary):** [Data Center Frontier - Understanding Data Center Temperature Guidelines; TechTarget - Data center temperature and humidity guidelines](https://www.techtarget.com/searchdatacenter/tip/Data-center-temperature-and-humidity-guidelines)
- **Not verified:** ASHRAE describes these as recommendations, not a legal limit. ASHRAE text not opened.

### SPT-DC-02 — Class A1 allowable envelope and humidity

- **System:** `data_centre` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ASHRAE TC9.9 Thermal Guidelines, 5th ed. 2021
- **Applies when:** Equipment selection / excursion limits
- **Requirement:** A1 allowable: 15-32 deg C, dew point -12 to 17 deg C, 8-80% RH. Recommended dew point -9 to 15 deg C; recommended RH upper limit given as 60% or 70% by different sources. Rate of change <= 5 deg C per 20 h (as reported).
- **Source read (secondary):** [TechTarget - Data center temperature and humidity guidelines](https://www.techtarget.com/searchdatacenter/tip/Data-center-temperature-and-humidity-guidelines)
- **Not verified:** Secondary; RH values conflict between sources; values adjust with elevation. Verify against ASHRAE table.

### SPT-DC-03 — Aisle clearance between cabinet rows

- **System:** `data_centre` · **Confidence:** code · **Severity:** critical_review
- **Standard:** TIA-942 (2005) via vendor summary
- **Applies when:** Computer room layout (hot/cold aisle); BOQ room sizing
- **Requirement:** Minimum 3 ft (0.9 m) clearance in rows, 4 ft (1.2 m) recommended; cabinets arranged hot aisle/cold aisle (fronts facing in cold aisle, backs in hot aisle).
- **Calculation:** Room depth >= n_rows x cabinet depth + aisles (>= 0.9 m each, 1.2 m recommended)
- **Source read (secondary):** [ADC KRONE white paper - TIA-942 Data Centre Standards Overview](https://vec.nkums.ac.ir/uploads/64/2024/Aug/07/tia.pdf)
- **Not verified:** Original TIA-942 via vendor paper; other secondaries give cold aisle 1.2 m min on raised floor and front clearance 1 m min/1.2 m preferred. TIA-942-B/C text not opened.

### SPT-DC-04 — Power and telecom cable separation in data centre

- **System:** `data_centre` · **Confidence:** code · **Severity:** critical_review
- **Standard:** TIA-942 (2005) via vendor summary
- **Applies when:** Cable pathway design in computer room
- **Requirement:** Separate racks and pathways for each media type; power and communications cables placed in separate pathways or separated by a physical barrier.
- **Source read (secondary):** [ADC KRONE white paper - TIA-942 Data Centre Standards Overview](https://vec.nkums.ac.ir/uploads/64/2024/Aug/07/tia.pdf)
- **Not verified:** Separation distances not sourced.

### SPT-DC-05 — Redundancy level by tier/rating

- **System:** `data_centre` · **Confidence:** code · **Severity:** critical_review
- **Standard:** TIA-942 (2005) Annex G tiers; Uptime Institute Tier Standard: Topology; TIA-942-B uses 'Rated-1..4'
- **Applies when:** Sizing UPS, generators, cooling units and distribution paths for a target tier/rating
- **Requirement:** Tier I: single path, no redundant components (N). Tier II: single path, redundant components (N+1). Tier III (concurrently maintainable): multiple power and cooling paths, one active, redundant components (N+1). Tier IV (fault tolerant): multiple active paths, redundant components 2(N+1) e.g. 2 UPS each N+1 (TIA-942 2005 wording); Uptime summaries describe Tier IV as 2N or 2N+1.
- **Calculation:** Unit count: N = ceil(design load / unit capacity); Tier II/III = N+1; Tier IV = 2N (Uptime) or 2(N+1) (TIA-942:2005)
- **Exceptions:** Uptime certification requires permanently installed components
- **Source read (secondary):** [ADC KRONE white paper - TIA-942 Data Centre Standards Overview; TechTarget/Wikipedia Uptime summaries](https://vec.nkums.ac.ir/uploads/64/2024/Aug/07/tia.pdf)
- **Not verified:** TIA and Uptime definitions differ; neither primary text opened. Confirm which scheme the client specifies.

### SPT-DC-06 — Data centre cabling distances

- **System:** `data_centre` · **Confidence:** code · **Severity:** critical_review
- **Standard:** TIA-942 (2005)
- **Applies when:** Horizontal and backbone cabling within the data centre
- **Requirement:** Horizontal copper cabling limited to 100 m; backbone fibre typically 300 m (see SPT-FB-08).
- **Source read (secondary):** [ADC KRONE white paper - TIA-942 Data Centre Standards Overview](https://vec.nkums.ac.ir/uploads/64/2024/Aug/07/tia.pdf)
- **Not verified:** Overlaps existing structured cabling rules - reviewer may drop.

### SPT-SS-01 — RAID usable capacity

- **System:** `servers_storage` · **Confidence:** spec · **Severity:** warning
- **Standard:** Vendor documentation (IBM Power disk array capacities; Dell)
- **Applies when:** Storage sizing for NVR/VMS, servers, SAN/NAS
- **Requirement:** Usable capacity: RAID 5 = (N-1) x S; RAID 6 = (N-2) x S; RAID 10 = (N/2) x S; S = capacity of smallest drive (mixed sizes treated as smallest).
- **Calculation:** Drives required for usable U: RAID5 N = ceil(U/S)+1; RAID6 N = ceil(U/S)+2; RAID10 N = 2 x ceil(U/S) (+ hot spares as specified)
- **Exceptions:** Erasure-coded / vendor-specific schemes (e.g. RAID-DP, ADAPT) differ
- **Source read (secondary):** [IBM Docs - Disk array capacities / RAID level summary](https://www.ibm.com/docs/en/POWER6/arebj/raidlevelsummary.htm)
- **Not verified:** IBM summary page read (shows percentage ranges); exact N-1/N-2/N/2 wording seen in IBM capacity page and Dell via search excerpts. Formatted (TB vs TiB) and filesystem overhead not included.

### SPT-SS-02 — RAID minimum drive count

- **System:** `servers_storage` · **Confidence:** spec · **Severity:** warning
- **Standard:** Vendor documentation (IBM)
- **Applies when:** RAID group configuration validation
- **Requirement:** Minimum drives: RAID 5 = 3; RAID 6 = 4; RAID 10 = 2, even numbers only. RAID 5 tolerates one drive failure; RAID 6 up to two.
- **Exceptions:** Some controllers impose higher practical minimums (e.g. Seagate RAID manager)
- **Source read (secondary):** [IBM Docs - RAID level summary](https://www.ibm.com/docs/en/POWER6/arebj/raidlevelsummary.htm)
- **Not verified:** IBM Power-specific page.

### SPT-SS-03 — Rack unit height for rack elevation

- **System:** `servers_storage` · **Confidence:** code · **Severity:** warning
- **Standard:** EIA-310-D
- **Applies when:** Rack elevation / U-count validation
- **Requirement:** 1U = 1.75 in (44.45 mm); 19 in rack; total equipment U must not exceed rack U (42U typical full-height).
- **Calculation:** Sum(device U) + blanking/cable managers <= rack usable U
- **Source read (secondary):** [RackSolutions - What is EIA-310; Wikipedia Rack unit](https://help.racksolutions.com/hc/en-us/articles/10431608060692-What-is-EIA-310)
- **Not verified:** EIA-310-D text not opened; 42U is typical, not a standard requirement.

## Research notes

### ICT systems: draft rule research notes

These are drafts for engineer review. The rules are in `ict.json`. "Primary" means the source's own text was read.

#### iptv (SPT-TV, 5 rules)
- **Governing documents:** EN 60728-1 / -1-2 for RF outlet levels (paywalled, not read). Multicast practice comes from vendor guides only; IETF RFC 4541 was not opened.
- **Saudi:** The Ministry of Tourism Hotels Classification Criteria (read as primary, EN v03) set two requirements:
  - A centrally controlled TV/radio channel list is mandatory at every star level (items 197-198).
  - A Smart TV of at least 40 in appears mandatory for 4*/5*/5*L (item 195). That reading comes from table columns in extracted text, so verify it against the table.
- **Gaps:**
  - EN 60728-1 dBµV outlet limits are missing.
  - I found no source for TV outlets per hospital bed. FGI is silent, and MIL-HDBK-1191 leaves it to the user. I did not find an MOH design guide.
  - I found no office TV outlet practice and no headend sizing.

#### av_systems (SPT-AV, 4 rules)
- **Governing documents:**
  - ANSI/AVIXA V202.01 DISCAS. I read AVIXA's public page: the BDM table, acuity 200 and acuity 3438. The edition is labelled 2016 on some pages and 2026 on others.
  - ANSI/AVIXA A102.01:2023 (paywalled).
  - The EAW ceiling-speaker spacing method (manufacturer).
- **Gaps:**
  - A102.01 class thresholds are missing. The often-quoted ±3 dB was not confirmed.
  - The ADM formula was seen only in a search excerpt.
  - I found no sourced meeting-room camera or microphone coverage rules.

#### digital_signage (SPT-DS, 4 rules)
- **Governing documents:**
  - Planar's viewing distance method (read): Visual Acuity Distance = pitch × 3438, and the 10x rule.
  - DISCAS for LCD text content.
  - ADA 307.2/307.4 protrusion limits (read as primary, US).
- **Saudi:** The SBC 201 accessibility clause equivalent to ADA 307 was not opened.
- **Gaps:**
  - No standard sets nits by environment, and vendors disagree. Only Samsung's 350-500 nits indoor figure was read.
  - I found no sourced signage mounting height beyond the ADA protrusion limits.

#### fibre_backbone (SPT-FB, 8 rules)
- **Governing documents:**
  - TIA-568-B.3 values via the FOA summary: 0.75 dB per connector pair, 0.3 dB per splice, multimode 3.5/1.5 dB/km, singlemode 1.0 dB/km premises and 0.5 dB/km OSP, and bend radii. The 568.3-D text was not opened.
  - IEEE 802.3 reaches: 10GBASE-SR 300 m on OM3 and 400 m on OM4; 100GBASE-SR4 70 m on OM3 and 100 m on OM4.
  - TIA-942 backbone distance of 300 m.
- **Saudi:** SAES-T-625 says pulling tension and bend radius must stay within SAES-T-624 limits. SAES-T-624 itself is not public, and I could not find it.
- **Gaps:**
  - SAES-T-624 values.
  - The 40GBASE-SR4 OM4 reach conflicts between sources (125 m vs 150 m).
  - IEEE channel insertion-loss limits per application.
  - TIA-758 was not opened.

#### wlan (SPT-WL, 7 rules)
- **Governing documents:** All design values are vendor practice, marked spec:
  - Cisco VoWLAN: -67 dBm cell edge, -92 dBm noise floor / 25 dB SNR, 15-20% overlap, channel utilisation under 50%.
  - Meraki: AP count from aggregate throughput, 20 MHz channels, wall mount at 3-5 m.
  - IEEE 802.3at/bt class powers, from secondary sources.
- **Saudi:**
  - CST opened the full 5925-7125 MHz band licence-exempt in 2021 (secondary source; the CST pages did not render). A 2024 light-licensing regime covers AFC.
  - Ministry of Tourism hotels: Wi-Fi is mandatory throughout the hotel including outdoor guest areas, with minimum per-user speeds by star rating (primary).
- **Gaps:**
  - CST 6 GHz EIRP/PSD limits.
  - A sourced clients-per-AP design value.
  - A ceiling-mount height maximum.
  - The Aruba "Class 6 for Wi-Fi 7" statement came from a search summary only.

#### network_security (SPT-NS, 8 rules)
- **Governing documents:**
  - NCA ECC-2:2024 (read as primary): 2-5-3-1 segmentation using firewalls and defence-in-depth, 2-5-3-4 wireless isolation, 2-5-3-5 to 2-5-3-9 (ports, IPS, DNS, APT, DDoS), and 2-12-3-5 log retention of at least 12 months.
  - NCA OTCC-1:2022 (read as primary): 2-4-1 OT segmentation, no direct corporate-OT traffic, jump host in the DMZ, SIS segmentation, and 2-11-1 OT logging.
  - IEC 62443-3-2 zones, conduits and SL-T (secondary).
- **Saudi:** ECC-2:2024 deleted its ICS domain 5, so OT controls now live in OTCC. OTCC applies to ICS in critical facilities.
- **Gaps:**
  - The OTCC L1/L2/L3 applicability per sub-control was not extracted.
  - "Firewall between IT and ELV" is our application of 2-5-3-1, not the ECC's wording.
  - The IEC 62443-3-3 SL requirement detail is missing.

#### data_centre (SPT-DC, 6 rules)
- **Governing documents:**
  - ASHRAE TC9.9: recommended inlet 18-27 °C; A1 allowable 15-32 °C with dew point -12 to 17 °C. Both are secondary.
  - TIA-942, via the ADC KRONE white paper on the 2005 edition: row clearance at least 0.9 m with 1.2 m recommended, power/telecom separation, tiers N / N+1 / N+1 / 2(N+1).
  - Uptime tiers (secondary).
- **Gaps:**
  - The TIA-942-B/C and EN 50600 texts were not opened.
  - Recommended RH limits conflict between sources (60% vs 70%).
  - I found no sourced figures for raised floor height, rack power density, fire suppression interface (NFPA 75/2001), or Uptime fuel hours.
  - I found no Saudi or NCA data-centre-specific rule.

#### servers_storage (SPT-SS, 3 rules)
- **Governing documents:** RAID capacity and minimum-drive rules from IBM and Dell documentation; EIA-310-D 1U = 44.45 mm (secondary).
- **Gaps:** I found no source for N+1 host sizing, virtualisation consolidation ratios, or storage overhead (TB vs TiB, filesystem).

