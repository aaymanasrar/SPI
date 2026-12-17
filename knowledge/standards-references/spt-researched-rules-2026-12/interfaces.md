# System interfaces: how SPT systems integrate (2026-12-15)

AI-researched from public sources. Not approved. Loaded into `interface_library` unapproved.

| From | To | Function | Signal | Life safety | Basis |
|---|---|---|---|---|---|
| fire_alarm | voice_evacuation | Initiate evacuation/alert voice messages by zone on fire alarm | monitored_input | yes | NFPA 72 Ch.24 (EVACS); interconnected control units monitored for integrity (NFPA 72 Ch.12/23); Saudi overlay SBC 801 (adopts NFPA 72) |
| voice_evacuation | public_address | Emergency messages take priority; mute/override PA paging and background music in affected zones | hardwired_relay | yes | NFPA 72 §24.3.5.1 (EV/ACS notifications take priority over non-emergency); §24.3.1 ancillary functions (paging/BGM) shall not interfere |
| fire_alarm | av_systems | Shut down/mute distracting audio-visual systems (auditoria, AV rooms) on alarm so voice/tone messages are intelligible | hardwired_relay | yes | NFPA 72 Ch.24 (distracting sounds shut down when voice system activated) - clause not identified |
| fire_alarm | iptv | Mute IPTV/entertainment audio in patient rooms/hotel rooms on alarm | api |  | No code source found; practice |
| fire_alarm | digital_signage | Display evacuation/alarm content on digital signage | api |  | NFPA 72 Ch.24 mass notification (visual textual displays) where signage forms part of MNS; otherwise practice |
| fire_alarm | acs | Release fail-safe electrically locked egress doors on fire alarm (sprinkler flow / automatic detection); remain unlocked until FA manually reset | hardwired_relay | yes | NFPA 72 §21.9.1, §21.9.4, §21.9.6 (edition per slideshare excerpt, likely 2010/2013); NFPA 101 §7.2.1.6.2; IBC/IFC 1010 (sensor release, delayed egress, elevator lobby doors); Saudi overlay SBC 801/SBC 201 |
| fire_alarm | acs | Release magnetic door holders (fire/smoke doors) on alarm | hardwired_relay | yes | NFPA 72 §21.8.3 (door release circuits monitored for integrity per 21.2), §21.8.4 (holders releasing on power loss need no secondary supply) |
| fire_alarm | system_integration | Elevator Phase I recall to designated level (lobby/hoistway/machine room detector) and alternate level when designated-level detector operates | hardwired_relay | yes | NFPA 72 §21.3.3, §21.3.5 (lobby detector within 21 ft of door centreline), §21.3.12.1/21.3.12.2 (separate outputs designated/alternate); ASME A17.1 §2.27.3.2; EN 81-73:2020 (recall means interface) for EN lifts |
| fire_alarm | lv_distribution | Elevator power shutdown (shunt trip) before sprinkler discharge in hoistway/machine room | hardwired_relay | yes | NFPA 72 §21.4.1, §21.4.2, §21.4.4 (control circuits monitored for presence of operating voltage); ASME A17.1 §2.8.3.3 |
| fire_alarm | hvac_control | Shut down AHUs / supply fans on duct smoke detection or area alarm | hardwired_relay | yes | NFPA 90A §6.4.2.1 (duct detectors >2000 cfm), §6.4.2.2 (stop fans); NFPA 72 §21.7.4 (duct detectors initiate alarm or supervisory signal) |
| fire_alarm | hvac_control | Engineered smoke control (pressurisation, exhaust) via FSCS with priority over HVAC/BMS | monitored_input | yes | NFPA 92 (UL 864 UUKL listing required, 2023 cycle); NFPA 72 §21.7.6 (FSCS) |
| fire_alarm | hvac_control | Close smoke/combination fire-smoke dampers on alarm | hardwired_relay | yes | NFPA 72 §21.7 / NFPA 90A; NFPA 105 (damper control) - not read |
| water_firefighting | fire_alarm | Sprinkler waterflow alarm | monitored_input | yes | NFPA 72 §17.12.2/17.13.2 (activate within 90 s of flow equal to smallest single sprinkler; edition-dependent numbering) |
| water_firefighting | fire_alarm | Control valve tamper supervision | monitored_input | yes | NFPA 72 (valve supervisory initiating device; 2 revolutions or one-fifth travel) |
| water_firefighting | fire_alarm | Fire pump monitoring: pump running, loss of phase, phase reversal, controller on alternate source | monitored_input | yes | NFPA 20-2013 §10.4.7.2.1, 10.4.7.2.2, 10.4.7.2.3, 10.4.7.4 |
| water_firefighting | bms | Monitor pump/tank levels and non-life-safety status (jockey pump, tank level) for maintenance | modbus_rtu |  | Practice; no code source read |
| clean_agent_suppression | fire_alarm | Report clean agent panel alarm, pre-discharge, discharge, supervisory and trouble to building FACP | monitored_input | yes | NFPA 2001 (connection to building fire alarm/supervising station - clause not read); NFPA 72 releasing service |
| clean_agent_suppression | hvac_control | Shut down HVAC and close dampers serving protected enclosure before discharge (agent retention) | hardwired_relay | yes | NFPA 2001 (enclosure integrity, interlocks - clause not read); project specs |
| clean_agent_suppression | lv_distribution | Power shutdown of protected equipment on discharge (where specified) | hardwired_relay | yes | Project specifications ('relays or shunt trip breakers'); NFPA 2001/NFPA 75 not read |
| kitchen_suppression | fire_alarm | Kitchen hood system actuation signals building fire alarm | monitored_input | yes | NFPA 17A §5.2.1.9 (tie to building fire alarm, if provided) - per AHJ checklist |
| kitchen_suppression | lv_distribution | Shut off fuel gas valve and electrical power to cooking appliances on actuation; shut make-up air, keep exhaust running | hardwired_relay | yes | NFPA 96 / NFPA 17A (automatic fuel/power shutoff) - clause not read |
| gas_flame_detection | fire_alarm | Gas/flame detector alarms to fire alarm (alarm or supervisory as AHJ decides) | monitored_input | yes | NFPA 72 §17.10.2.2 (gas detection on FA system complies with Ch.1,10,14,17,23); signal classification per AHJ |
| gas_flame_detection | hvac_control | Start purge/emergency ventilation and close gas shut-off valves on gas alarm | hardwired_relay | yes | Project specification (e.g. purge ventilation stays on 30 min after alarm clears - one university spec); refrigerant detection per ASHRAE 15 not read |
| fire_alarm | cctv | Call up cameras covering alarmed zone on VMS (operator verification) | api |  | Practice; no code |
| fire_alarm | bms | BMS monitors fire alarm status (alarm/trouble per zone) for display and HVAC sequencing awareness | bacnet_ip |  | NFPA 72 §21.2.7 (emergency control functions shall not interfere with FA operations); practice |
| fire_alarm | nurse_call | Annunciate fire alarm on nurse call/staff terminals in healthcare | dry_contact |  | Practice; no code source read |
| fire_alarm | psim | FA events to PSIM/command centre display | api |  | Practice |
| fire_alarm | vehicle_access_anpr | Raise barriers / open gates for fire brigade access and egress on alarm | hardwired_relay | yes | AHJ/Civil Defence practice; no code text read |
| fire_alarm | lighting_control | Force egress/emergency lighting to full on during alarm where lighting control dims/switches it off | hardwired_relay | yes | UL 924 relays / NFPA 101 Ch.7 emergency lighting - not read |
| intrusion_detection | cctv | Intrusion zone alarm triggers camera call-up/preset and recording | onvif |  | ONVIF Profile S/T (events), practice |
| intrusion_detection | acs | Arm/disarm areas from ACS (card + PIN), lock doors when armed | api |  | Practice |
| intrusion_detection | psim | Intrusion alarms to PSIM for correlation/SOP | api |  | Practice |
| acs | cctv | Door events (forced, held, access denied) linked to video | onvif |  | ONVIF Profiles A, C, D, S, T |
| vehicle_access_anpr | acs | ANPR plate read validated against ACS credential database; grants vehicle access | api |  | Practice |
| acs | vehicle_access_anpr | ACS grant opens barrier/bollard/gate | dry_contact |  | Practice |
| perimeter_protection | cctv | Perimeter (fence/radar) alarm triggers PTZ slew and recording | onvif |  | Practice |
| perimeter_protection | psim | Perimeter alarms to PSIM | api |  | Practice |
| psim | cctv | PSIM aggregates video, controls PTZ/views | api |  | Practice |
| psim | acs | PSIM receives door events, can issue lock/unlock commands for security operations | api |  | Practice |
| psim | intercom | Intercom calls routed to PSIM/operator with camera pop-up | sip |  | Practice |
| intercom | acs | Intercom operator remote door release | dry_contact |  | Practice |
| intercom | network | SIP intercom endpoints on PoE network | sip |  | Practice |
| nurse_call | network | Nurse call primary signalling and wired primary nurse station | other | yes | UL 1069 (Ed.8, 2024): wireless permitted for supplementary notification; wired primary nurse control station annunciation |
| nurse_call | intercom | Route nurse calls to staff wireless phones/pagers (secondary notification) | sip |  | UL 1069 (supplementary operation) |
| nurse_call | iptv | Pillow speaker/IPTV control and TV mute on call/voice | api |  | Practice |
| nurse_call | system_integration | RTLS staff presence auto-cancels routine calls; locates staff | api |  | UL 1069 (routine call cancel by RTLS presence) |
| bms | hvac_control | Supervisory control of chillers, AHUs, FCUs, VAVs | bacnet_ip |  | ASHRAE 135 (BACnet) - not read |
| bms | lighting_control | Scheduling, occupancy and status of lighting | bacnet_ip |  | Practice |
| bms | energy_metering | Read energy meters (kWh, kW, PF) | modbus_rtu |  | Practice |
| ups | bms | UPS status (on battery, low battery, alarms) to BMS/DCIM | snmp |  | IETF RFC 1628 UPS-MIB |
| generators | bms | Generator status and alarms to BMS (supplementary) | modbus_rtu |  | NFPA 99 §6.7.1.2.15.9 (BMS/EPMS may supplement but not substitute alarm annunciator) |
| generators | fire_alarm | Generator running / fault / ATS not-in-auto supervision (where required, e.g. fire command centre) | monitored_input | yes | IBC §911 (generator and transfer switch annunciation in fire command centre); NFPA 101 claim per forum (unverified) |
| generators | lv_distribution | Engine start signal from ATS; transfer to emergency source | hardwired_relay | yes | NEC 2017 §700.10(D)(3) and §695.14(F) (remote start circuit integrity) - per Caterpillar white paper title, not opened |
| lv_distribution | bms | Breaker status, trip alarms, power quality from LV switchboards | modbus_tcp |  | Practice |
| mv_substations | scada_plc | MV switchgear protection/control to SCADA | other |  | Not researched |
| bms | system_integration | Lift status monitoring (non-life-safety) | bacnet_ip |  | Practice |
| ev_charging | energy_metering | Smart charging / load management limiting site demand | ocpp |  | OCPP 1.6 / 2.0.1 (Open Charge Alliance) |
| ev_charging | bms | EV charger status/energy to BMS | modbus_tcp |  | Practice |
| ups | data_centre | UPS supplies critical IT load; status to DCIM; EPO interface | snmp | yes | Practice; EPO per NFPA 75/NEC 645 not read |
| bms | scada_plc | Package plant PLCs (pumps, chillers) integrated to BMS | modbus_tcp |  | Practice |
| cctv | network | IP transport for cctv | other |  | Practice |
| acs | network | IP transport for acs | other |  | Practice |
| psim | network | IP transport for psim | other |  | Practice |
| intercom | network | IP transport for intercom | other |  | Practice |
| public_address | network | IP transport for public_address | other |  | Practice |
| iptv | network | IP transport for iptv | other |  | Practice |
| digital_signage | network | IP transport for digital_signage | other |  | Practice |
| nurse_call | network | IP transport for nurse_call | other |  | Practice |
| bms | network | IP transport for bms | other |  | Practice |
| energy_metering | network | IP transport for energy_metering | other |  | Practice |
| ev_charging | network | IP transport for ev_charging | other |  | Practice |
| av_systems | network | IP transport for av_systems | other |  | Practice |
| wlan | network | IP transport for wlan | other |  | Practice |
| servers_storage | network | IP transport for servers_storage | other |  | Practice |
| network | structured_cabling | Physical transport for all IP systems | other |  | TIA-568 / ISO 11801 - not read here |
| network | fibre_backbone | Inter-building/riser backbone | other |  | Practice |
| network_security | bms | Segment BMS/OT into zones; control conduits with firewalls | other |  | IEC 62443-3-2 (zones/conduits), IEC 62443-3-3 |
| network_security | scada_plc | OT segmentation per Saudi NCA OTCC | other |  | NCA OTCC-1:2022 (controls numbering not verified) |
| network_security | cctv | Isolate security systems (CCTV/ACS/intrusion) in own zone/VLAN | other |  | IEC 62443 principles applied by practice |
| network_security | fire_alarm | Fire alarm networks kept on listed FA network; any IP gateway to BMS/PSIM one-way, read-only | other | yes | Practice; NFPA 72 §21.2.7 non-interference |

## Principles

### SmartPage system interfaces: overview (DRAFT, needs engineer review)

`interfaces.json` holds 82 interface objects. 28 are flagged life_safety. 35 cite a source that was read. That reading was mostly secondary, and often only a search-result excerpt, which the note field says. The other 47 are industry practice with `source_url: null` and must be confirmed before use.

#### Key principles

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

#### Dominant protocols
- **Life safety:** hardwired relay and monitored input (25 of 82).
- **Security:** API/SDK, ONVIF (Profiles S/T video; A/C/D access control) and OSDP v2.2 Secure Channel (IEC 60839-11-5) for reader-to-controller links.
- **Building and energy:** BACnet/IP and MS/TP for HVAC; Modbus RTU/TCP for meters, LV, generators and PLCs; SNMP (RFC 1628 UPS-MIB) for UPS; OCPP 1.6J/2.0.1 for EV smart charging.
- **Voice and intercom:** SIP.

#### Gaps
- Full NFPA 72, 90A, 92, 105, 2001, 17A and 96 texts were not opened. Clause numbers come from secondary excerpts and change between editions.
- The interface clauses of EN 81-73:2020 and the ASME A17.1 §2.27.3.2 current text were not read.
- The NCA OTCC/ECC control wording was not read (the PDF was not text-readable).
- SBC 801 adoption specifics were not checked.
- There is no system code for lifts, telephony or RTLS. These were mapped to `system_integration` or `intercom` and explained in the note field.

