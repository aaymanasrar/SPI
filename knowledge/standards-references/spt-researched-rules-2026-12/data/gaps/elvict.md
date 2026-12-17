# ELV/ICT: draft rule research notes (elvict.json)

These are draft rules for engineer review, researched 2026-12-15. Every value comes from a document opened in this session. Licensed standards (IEC 62443-3-3, the current NFPA 101, IBC/SBC 201) were not available. Where a public copy was used, its edition is named, and that edition may have been superseded.

## Turnstiles and speed gates: acs (SPT-TS-01..07)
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

## Visitor management: acs (SPT-VM-01..06), confidence local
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

## Server virtualisation: servers_storage (SPT-VZ-01..07)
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

## Dashboards and remote monitoring: system_integration (SPT-RM-01..06)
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

## MQTT: system_integration (SPT-MQ-01..06)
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
