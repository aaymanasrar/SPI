# ICT systems: draft rule research notes

These are drafts for engineer review. The rules are in `ict.json`. "Primary" means the source's own text was read.

## iptv (SPT-TV, 5 rules)
- **Governing documents:** EN 60728-1 / -1-2 for RF outlet levels (paywalled, not read). Multicast practice comes from vendor guides only; IETF RFC 4541 was not opened.
- **Saudi:** The Ministry of Tourism Hotels Classification Criteria (read as primary, EN v03) set two requirements:
  - A centrally controlled TV/radio channel list is mandatory at every star level (items 197-198).
  - A Smart TV of at least 40 in appears mandatory for 4*/5*/5*L (item 195). That reading comes from table columns in extracted text, so verify it against the table.
- **Gaps:**
  - EN 60728-1 dBµV outlet limits are missing.
  - I found no source for TV outlets per hospital bed. FGI is silent, and MIL-HDBK-1191 leaves it to the user. I did not find an MOH design guide.
  - I found no office TV outlet practice and no headend sizing.

## av_systems (SPT-AV, 4 rules)
- **Governing documents:**
  - ANSI/AVIXA V202.01 DISCAS. I read AVIXA's public page: the BDM table, acuity 200 and acuity 3438. The edition is labelled 2016 on some pages and 2026 on others.
  - ANSI/AVIXA A102.01:2023 (paywalled).
  - The EAW ceiling-speaker spacing method (manufacturer).
- **Gaps:**
  - A102.01 class thresholds are missing. The often-quoted ±3 dB was not confirmed.
  - The ADM formula was seen only in a search excerpt.
  - I found no sourced meeting-room camera or microphone coverage rules.

## digital_signage (SPT-DS, 4 rules)
- **Governing documents:**
  - Planar's viewing distance method (read): Visual Acuity Distance = pitch × 3438, and the 10x rule.
  - DISCAS for LCD text content.
  - ADA 307.2/307.4 protrusion limits (read as primary, US).
- **Saudi:** The SBC 201 accessibility clause equivalent to ADA 307 was not opened.
- **Gaps:**
  - No standard sets nits by environment, and vendors disagree. Only Samsung's 350-500 nits indoor figure was read.
  - I found no sourced signage mounting height beyond the ADA protrusion limits.

## fibre_backbone (SPT-FB, 8 rules)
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

## wlan (SPT-WL, 7 rules)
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

## network_security (SPT-NS, 8 rules)
- **Governing documents:**
  - NCA ECC-2:2024 (read as primary): 2-5-3-1 segmentation using firewalls and defence-in-depth, 2-5-3-4 wireless isolation, 2-5-3-5 to 2-5-3-9 (ports, IPS, DNS, APT, DDoS), and 2-12-3-5 log retention of at least 12 months.
  - NCA OTCC-1:2022 (read as primary): 2-4-1 OT segmentation, no direct corporate-OT traffic, jump host in the DMZ, SIS segmentation, and 2-11-1 OT logging.
  - IEC 62443-3-2 zones, conduits and SL-T (secondary).
- **Saudi:** ECC-2:2024 deleted its ICS domain 5, so OT controls now live in OTCC. OTCC applies to ICS in critical facilities.
- **Gaps:**
  - The OTCC L1/L2/L3 applicability per sub-control was not extracted.
  - "Firewall between IT and ELV" is our application of 2-5-3-1, not the ECC's wording.
  - The IEC 62443-3-3 SL requirement detail is missing.

## data_centre (SPT-DC, 6 rules)
- **Governing documents:**
  - ASHRAE TC9.9: recommended inlet 18-27 °C; A1 allowable 15-32 °C with dew point -12 to 17 °C. Both are secondary.
  - TIA-942, via the ADC KRONE white paper on the 2005 edition: row clearance at least 0.9 m with 1.2 m recommended, power/telecom separation, tiers N / N+1 / N+1 / 2(N+1).
  - Uptime tiers (secondary).
- **Gaps:**
  - The TIA-942-B/C and EN 50600 texts were not opened.
  - Recommended RH limits conflict between sources (60% vs 70%).
  - I found no sourced figures for raised floor height, rack power density, fire suppression interface (NFPA 75/2001), or Uptime fuel hours.
  - I found no Saudi or NCA data-centre-specific rule.

## servers_storage (SPT-SS, 3 rules)
- **Governing documents:** RAID capacity and minimum-drive rules from IBM and Dell documentation; EIA-310-D 1U = 44.45 mm (secondary).
- **Gaps:** I found no source for N+1 host sizing, virtualisation consolidation ratios, or storage overhead (TB vs TiB, filesystem).
