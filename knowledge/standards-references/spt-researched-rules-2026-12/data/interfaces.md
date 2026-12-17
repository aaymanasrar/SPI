# SmartPage system interfaces: overview (DRAFT, needs engineer review)

`interfaces.json` holds 82 interface objects. 28 are flagged life_safety. 35 cite a source that was read. That reading was mostly secondary, and often only a search-result excerpt, which the note field says. The other 47 are industry practice with `source_url: null` and must be confirmed before use.

## Key principles

1. **Life-safety interfaces are hardwired, listed and supervised.**
   - The fire alarm control panel (FACP) drives each emergency control function through a listed relay or control module.
   - That relay sits within 3 ft of the controlled equipment. This is NFPA 72 §21.2.4 in older editions. A 2025 change to this distance was reported but its value was not found.
   - The circuit is monitored for integrity (NFPA 72 §21.8.3 → §21.2).
   - Covered: door release, fail-safe lock release, lift recall and shunt trip, AHU shutdown, dampers, clean-agent interlocks, kitchen fuel/power shutoff, and the generator start signal.
   - Specific requirements:
     - Lift recall needs separate outputs for the designated and alternate floors (§21.3.12).
     - Shunt-trip control voltage is monitored (§21.4.4).
     - Locked egress doors unlock on fire alarm and on loss of power, and stay unlocked until the fire alarm is manually reset (§21.9.6; NFPA 101 §7.2.1.6.2; IBC 1010).
2. **The BMS monitors but does not command life safety.**
   - BMS reads fire alarm, fire pump, generator and UPS status through read-only gateways (BACnet, Modbus, SNMP).
   - Emergency control functions must not interfere with the fire alarm (NFPA 72 §21.2.7).
   - A BMS/EPMS may supplement the generator annunciator but may not replace it, and the annunciator is hard-wired (NFPA 99 §6.7.1.2.15 / .15.9).
   - A BMS may do smoke control only if the equipment is UL 864 UUKL-listed (NFPA 92). The firefighter's smoke control station (FSCS) and smoke-control mode then take priority over normal HVAC.
3. **Voice evacuation (EVACS) priority.** Emergency voice messages override PA and background music (NFPA 72 §24.3.5.1). Ancillary paging/BGM must not interfere (§24.3.1).
4. **Suppression and detection subsystems report to the FACP as separate supervised points (alarm, supervisory, trouble).**
   - Sprinkler waterflow: alarm within 90 s.
   - Valve tamper: supervisory, triggered within 2 revolutions or 1/5 of valve travel.
   - Fire pump: running, loss of phase, phase reversal, and on alternate source (NFPA 20-2013 §10.4.7).
   - Clean agent panel and kitchen suppression (NFPA 17A §5.2.1.9 per an AHJ checklist).
   - Gas detection: whether it is an alarm or supervisory signal is the AHJ's decision (NFPA 72 §17.10.2.2).
5. **Network segmentation.**
   - Every IP system rides the network and structured cabling, grouped into zones and conduits (IEC 62443-3-2/3-3).
   - Saudi overlay: NCA ECC and OTCC-1:2022. OTCC control numbers were not verified.
   - Fire alarm panel-to-panel networks stay on the manufacturer's listed network. Any IP link from the fire alarm to the BMS or PSIM is one-way and read-only.
6. **Healthcare.** UL 1069 nurse call requires a wired primary station. Phones and pagers are supplementary only. RTLS may cancel routine calls.

## Dominant protocols
- **Life safety:** hardwired relay and monitored input (25 of 82).
- **Security:** API/SDK, ONVIF (Profiles S/T video; A/C/D access control) and OSDP v2.2 Secure Channel (IEC 60839-11-5) for reader-to-controller links.
- **Building and energy:** BACnet/IP and MS/TP for HVAC; Modbus RTU/TCP for meters, LV, generators and PLCs; SNMP (RFC 1628 UPS-MIB) for UPS; OCPP 1.6J/2.0.1 for EV smart charging.
- **Voice and intercom:** SIP.

## Gaps
- Full NFPA 72, 90A, 92, 105, 2001, 17A and 96 texts were not opened. Clause numbers come from secondary excerpts and change between editions.
- The interface clauses of EN 81-73:2020 and the ASME A17.1 §2.27.3.2 current text were not read.
- The NCA OTCC/ECC control wording was not read (the PDF was not text-readable).
- SBC 801 adoption specifics were not checked.
- There is no system code for lifts, telephony or RTLS. These were mapped to `system_integration` or `intercom` and explained in the note field.
