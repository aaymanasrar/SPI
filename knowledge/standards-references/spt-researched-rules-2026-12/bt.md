# Building Technologies & Automation: researched draft rules (2026-12-15)

AI-researched from public sources. **Not approved, not verified against licensed standards.** Every rule is loaded as a draft with `source_verified = false`; see README.md in this folder.

## Rules

### SPT-BM-01 — BACnet MS/TP maximum segment length vs baud rate

- **System:** `bms` · **Confidence:** code · **Severity:** error
- **Standard:** ANSI/ASHRAE 135 (BACnet) Clause 9 MS/TP, EIA-485 physical layer (as described for 135-2016)
- **Applies when:** Any BACnet MS/TP trunk/segment (between two terminated ends, no repeater)
- **Requirement:** Total twisted-pair bus length up to 4000 ft (1200 m) at 9600, 19200, 38400, 57600 or 76800 bps; at 115200 bps length must be reduced to 3280 ft (1000 m)
- **Calculation:** If routed trunk length > 1200 m (or > 1000 m at 115.2 kbps): add EIA-485 repeater or split into additional MS/TP networks via router
- **Exceptions:** Length can be extended only with repeaters (each repeated span is its own segment)
- **Source read (secondary):** [Best Practices for MS/TP Wiring, David Fisher (PolarSoft), 9-Jul-2016](https://polarsoft.com/bex/papers/Best%20Practices%20for%20MSTP%20Wiring.pdf)
- **Not verified:** Values from an article by a long-standing SSPC-135 contributor citing 135-2016; ASHRAE 135 Clause 9 text not opened; clause sub-number not verified. Manufacturer cable spec (AWG, capacitance) may further limit length.

### SPT-BM-02 — MS/TP devices per segment (unit loads) and address range

- **System:** `bms` · **Confidence:** code · **Severity:** error
- **Standard:** EIA-485 (32 unit loads); ANSI/ASHRAE 135 Clause 9 MS/TP (master MAC addresses 0-127)
- **Applies when:** Counting devices on one MS/TP segment without repeaters
- **Requirement:** EIA-485 driver supports 32 unit loads (each full-load transceiver = 1 unit load, 12 kOhm). If ANY node on the segment uses local (47 kOhm) biasing, the segment is limited to 32 or fewer nodes unless repeaters are used. More than 32 nodes only if ALL nodes use fractional-load transceivers AND network (end-point) biasing is used (e.g. all 1/4-load: up to 128 nodes). MS/TP master addresses: 0-127 (max 128 masters per network).
- **Calculation:** Segment load = sum(unit-load rating of each transceiver) <= 32; nodes per segment <= 32 when any node is locally biased
- **Exceptions:** Manufacturer may publish a lower practical device limit per trunk (bandwidth/token-rotation) - use the lower value
- **Source read (secondary):** [Best Practices for MS/TP Wiring, David Fisher (PolarSoft), 9-Jul-2016](https://polarsoft.com/bex/papers/Best%20Practices%20for%20MSTP%20Wiring.pdf)
- **Not verified:** 128-node example and biasing rules from PolarSoft paper; 0-127 master range from vendor/search summaries, not from 135 text. Practical per-trunk limits (often lower) are manufacturer-specific and not sourced here.

### SPT-BM-03 — MS/TP termination, biasing and shield grounding

- **System:** `bms` · **Confidence:** code · **Severity:** error
- **Standard:** ANSI/ASHRAE 135 Clause 9 (MS/TP physical layer), 135-2010 onwards guidance on isolated devices
- **Applies when:** Every MS/TP segment
- **Requirement:** 120 Ohm termination resistor across the pair at BOTH extreme ends of the bus (none elsewhere). Network biasing at end points uses 510 Ohm pull-up/pull-down (must give >200 mV across each receiver); alternative local biasing uses 47 kOhm per node. Shielded twisted pair; shield grounded at ONE point only. For isolated-transceiver devices, tie isolated grounds with a third common conductor (shielded twisted triple / 1.5 pair); in mixed networks the common is tied to earth through 100 Ohm at one point.
- **Source read (secondary):** [Best Practices for MS/TP Wiring, David Fisher (PolarSoft), 9-Jul-2016](https://polarsoft.com/bex/papers/Best%20Practices%20for%20MSTP%20Wiring.pdf)
- **Not verified:** Resistor values as stated in the PolarSoft paper; ASHRAE 135 clause text not opened.

### SPT-BM-04 — Modbus RTU (RS-485) devices per segment and addressing

- **System:** `bms` · **Confidence:** code · **Severity:** error
- **Standard:** MODBUS over Serial Line Spec & Implementation Guide V1.02, sections 2.2 / 2.3 (addressing) and 3.4.1 (devices without repeater)
- **Applies when:** Any Modbus RTU RS-485 trunk without repeater
- **Requirement:** 32 devices are always authorized on an RS485-MODBUS system without repeater. Slave addresses 1-247 (max 247 slaves per serial line). If line polarization is implemented, the maximum number of devices is reduced by 4.
- **Calculation:** Devices per segment <= 32 (<= 28 when polarization fitted, per 3.4.6), unless each device is documented by its manufacturer as allowing more; otherwise add repeater
- **Exceptions:** Devices documented by their manufacturer to allow more than 32 per segment (reduced-load transceivers)
- **Source read (primary):** [MODBUS over Serial Line Specification and Implementation Guide V1.02 (Modbus-IDA, 20 Dec 2006)](https://millenia.cars.aps.anl.gov/software/epics/Modbus_over_serial_line_V1_02.pdf)
- **Not verified:** Primary spec text read (copy hosted by APS/ANL, not modbus.org). 'Reduced by 4' interpretation = 32-4; confirm with spec wording.

### SPT-BM-05 — Modbus RTU trunk and drop (derivation) length

- **System:** `bms` · **Confidence:** code · **Severity:** error
- **Standard:** MODBUS over Serial Line V1.02 section 3.4.3 Length, 3.6 Cables
- **Applies when:** RS485-MODBUS 2-wire trunk
- **Requirement:** Max trunk length 1000 m for max 9600 baud and AWG26 (or wider); divide by two for 4-wire cabling used as 2-wire. Derivations (drops) never more than 20 m; with a multi-port tap of n derivations, each <= 40 m / n. AWG 24 is always sufficient for 1000 m; Category 5 cable max 600 m.
- **Calculation:** Drop length per port on n-port tap = 40 m / n
- **Exceptions:** Higher baud rates (19200+) reduce achievable length - value not stated in spec
- **Source read (primary):** [MODBUS over Serial Line Specification and Implementation Guide V1.02 (Modbus-IDA, 20 Dec 2006)](https://millenia.cars.aps.anl.gov/software/epics/Modbus_over_serial_line_V1_02.pdf)
- **Not verified:** Primary text read. Length at 19200 baud not given by spec.

### SPT-BM-06 — Modbus RTU line termination and polarization

- **System:** `bms` · **Confidence:** code · **Severity:** error
- **Standard:** MODBUS over Serial Line V1.02 sections 3.4.5 Line Termination, 3.4.6 Line Polarization, 3.4.4 Grounding; baud rates in physical layer section
- **Applies when:** Every RS485-MODBUS trunk
- **Requirement:** Line termination near each of the 2 ends of the trunk: 150 Ohm (0.5 W), or 120 Ohm (0.25 W) in series with 1 nF (10 V min) where polarization is used; never on a derivation. If polarization needed: ONE pair of pull-up/pull-down resistors of 450-650 Ohm at ONE location for the whole bus (generally the master). Common grounded at one point only. 9600 and 19200 bps required, 19200 is the required default.
- **Exceptions:** RS-232 interconnections: no termination
- **Source read (primary):** [MODBUS over Serial Line Specification and Implementation Guide V1.02 (Modbus-IDA, 20 Dec 2006)](https://millenia.cars.aps.anl.gov/software/epics/Modbus_over_serial_line_V1_02.pdf)
- **Not verified:** Primary text read.

### SPT-BM-07 — Controller spare I/O and subnetwork spare capacity

- **System:** `bms` · **Confidence:** spec · **Severity:** warning
- **Standard:** Owner guideline specification (County of Wake, NC) Section 23 09 00 paras 2.2.J and DDC controller requirements I
- **Applies when:** Sizing DDC controllers / I/O modules and MS/TP subnetworks in the BOQ
- **Requirement:** Each DDC controller / network router: minimum 10% spare capacity for future points, spares in same proportion as implemented I/O types, and not less than two spares of each implemented I/O type. Each subnetwork: 10% spare capacity for future controllers.
- **Calculation:** Spare points per controller = max(ceil(0.10 x installed points of each type), 2) per implemented type
- **Exceptions:** Project/owner specification overrides; some owners require more (10-20% is quoted as common practice in secondary sources)
- **Source read (secondary):** [County of Wake Guideline Specifications (08.2023), Direct Digital Control and Building Automation Systems 23 09 00](https://s3.us-west-1.amazonaws.com/wakegov.com.if-us-west-1/s3fs-public/documents/2023-08/Division%2025%20Building%20Automation%20System_08.16.23.pdf)
- **Not verified:** One public-owner specification read; not a code. Other owner standards (Univ. of Maryland, Cornell, U of Toronto) reportedly also use 10% but were not opened.

### SPT-BM-08 — BACnet controllers to be BTL listed with stated device profile

- **System:** `bms` · **Confidence:** spec · **Severity:** warning
- **Standard:** BACnet Testing Laboratories (BTL) listing; device profiles per ANSI/ASHRAE 135 Annex L (B-BC, B-AAC, B-ASC)
- **Applies when:** Selecting BACnet building and application controllers
- **Requirement:** Building/network controllers BTL-listed as B-BC; application controllers BTL-listed as B-AAC (specification requirement)
- **Exceptions:** Non-BACnet integration gateways - verify separately
- **Source read (secondary):** [County of Wake Guideline Specifications (08.2023), Direct Digital Control and Building Automation Systems 23 09 00](https://s3.us-west-1.amazonaws.com/wakegov.com.if-us-west-1/s3fs-public/documents/2023-08/Division%2025%20Building%20Automation%20System_08.16.23.pdf)
- **Not verified:** Requirement seen in an owner specification; BACnet International FAQ recommending BTL listing seen only in search summary. Annex L reference not verified.

### SPT-HV-01 — Automatic shutdown control for every HVAC system

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 6.4.3.3.1 (Off-hour controls - automatic shutdown) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Each HVAC system
- **Requirement:** One of: (a) automatic time clock or programmable controller with 7-day schedule, 10-hour backup and 2-hour manual override; (b) occupant sensor; (c) manually operated timer, max 2-hour duration; (d) security-system interlock
- **Exceptions:** HVAC systems with heating and cooling capacity < 15,000 Btu/h; Systems intended to operate continuously; Residential occupancies may use only 2 different time schedules per week
- **Source read (secondary):** [Oregon BCD, ASHRAE 90.1-2019 HVAC training slides](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf)
- **Not verified:** Summary slides by a state code body; 90.1-2019 text not opened.

### SPT-HV-02 — Unoccupied setback / setup setpoints

- **System:** `hvac_control` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ASHRAE 90.1-2019 Section 6.4.3.3.2 Setback controls · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Heating and cooling systems with off-hour control
- **Requirement:** Heating: maintain unoccupied zone temperature at an adjustable setpoint at least 10 F (5.6 K) below occupied heating setpoint. Cooling: maintain unoccupied zone at an adjustable setpoint at least 5 F (2.8 K) above occupied cooling setpoint; may operate to limit high humidity
- **Exceptions:** Radiant heating systems: setback at least 4 F below occupied heating setpoint
- **Source read (secondary):** [Oregon BCD, ASHRAE 90.1-2019 HVAC training slides](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf)
- **Not verified:** Values changed between editions (older 90.1 used fixed 55 F / 90 F). Edition adopted by SBC 601 unknown. 90.1 text not opened.

### SPT-HV-03 — Optimum start for DDC systems

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 6.4.3.3.3 Optimum start · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Individual heating and cooling air distribution systems with setback controls and DDC
- **Requirement:** Optimum start algorithm shall be a function of at least: space temperature minus occupied setpoint, outdoor air temperature, and time to scheduled occupancy; mass radiant floor systems include floor temperature
- **Source read (secondary):** [Oregon BCD, ASHRAE 90.1-2019 HVAC training slides](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf)
- **Not verified:** Clause number from training slides; 90.1 text not opened. Drives a BMS software point, not hardware.

### SPT-HV-04 — Zone isolation areas

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 6.4.3.3.4 Zone isolation · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** HVAC systems serving zones intended to operate or be occupied non-simultaneously
- **Requirement:** Isolation areas: each floor of a multistory building, each max 25,000 ft2 (2,323 m2) of conditioned floor area. Each isolation area independently scheduled (shutdown/setback) with isolation devices (e.g. motorized dampers / normally-closed VAV boxes); central system stable with only the smallest isolation zone served
- **Calculation:** Min isolation areas per floor = ceil(conditioned floor area / 25,000 ft2); one isolation damper/control set per area
- **Exceptions:** Exhaust and outdoor air connections to isolation zones when the fan system is < 5,000 cfm (2,400 L/s); Exhaust airflow from a single isolation zone < 10% of system exhaust airflow; Zones intended to operate continuously
- **Source read (secondary):** [Oregon BCD, ASHRAE 90.1-2019 HVAC training slides](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf)
- **Not verified:** Slides read; 90.1 text not opened. A 90.1-2022 addendum (search result only) restates 25,000 ft2 / one story.

### SPT-HV-05 — Thermostat deadband

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 6.4.3.1 Zone thermostatic controls (dead band subclause; subclause number not verified) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Zone thermostatic controls that control both heating and cooling
- **Requirement:** Capable of a dead band of at least 5 F (3 K); where separate heating and cooling sensors are used, means (limit switch, stop or DDC software) to prevent heating setpoint exceeding cooling setpoint minus proportional band
- **Exceptions:** Thermostats requiring manual changeover between heating and cooling; Special occupancy/applications where wide temperature ranges are not acceptable and approved by AHJ
- **Source read (secondary):** [Oregon BCD, ASHRAE 90.1-2019 HVAC training slides](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf)
- **Not verified:** Slides show the value under zone thermostatic controls; exact subclause number not verified; 90.1 text not opened.

### SPT-HV-06 — Demand control ventilation (CO2) for high-occupancy spaces

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 6.4.3.8 (base text) and Addendum b to 90.1-2019 (Table 6.4.3.8) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Spaces served by systems with an air economizer, automatic modulating OA damper, or design outdoor airflow > 3000 cfm (1500 L/s)
- **Requirement:** Base 90.1-2019: DCV required for spaces larger than 500 ft2 (50 m2) with design occupancy for ventilation >= 25 people per 1000 ft2 (100 m2). Addendum b replaces this with Table 6.4.3.8: for climate zones 0A, 0B, 1B, 3A, 4A, 5B, 5C, minimum space area where DCV required = 800 / 400 / 250 ft2 for occupant OA component 100-199 / 200-399 / >=400 cfm per 1000 ft2 (2000 / 1000 / 500 ft2 where exhaust air energy recovery is required); climate zone 1A: 2400 / 1100 / 600 ft2 (5800 / 2600 / 1400 with ERV)
- **Calculation:** Occupant OA component (cfm/1000 ft2) = default occupant density x Rp from ASHRAE 62.1 Table 6.2.2.1; then look up area threshold by climate zone
- **Exceptions:** Base text: systems with exhaust air energy recovery per 6.5.6.1; multiple-zone systems without DDC of individual zones; systems with design OA < 750 cfm; spaces where >75% of design OA is makeup for exhaust; correctional cells, daycare sickrooms, science labs, barbers, beauty/nail salons, bowling alley seating; Addendum b removes the ERV and <750 cfm exceptions and adds spaces where Std 170/other codes/accreditation prohibit OA reduction
- **Source read (primary):** [ANSI/ASHRAE/IES Addendum b to Standard 90.1-2019 (DCV thresholds)](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/90_1_2019_b_20210401.pdf)
- **Not verified:** Primary ASHRAE addendum text read (shows base text with strike/underline). Which version SBC 601 uses is not verified. Saudi climate zone per project location must be confirmed (Eastern Province likely 0B/1B - not verified). CO2 sensor placement/count not sourced.

### SPT-HV-07 — Hotel guest room HVAC occupancy controls

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 6.4.3.3.5 Automatic control of HVAC in hotel/motel guest rooms · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Hotels/motels with more than 50 guest rooms
- **Requirement:** Rented and unoccupied: within 20 min of all occupants leaving, cooling setpoint raised >= 4 F and heating setpoint lowered >= 4 F. Unrented and unoccupied: cooling reset to >= 80 F and heating to <= 60 F within 16 h of continuous vacancy, or within 20 min where a networked guest-room control system indicates unrented. Ventilation/exhaust: within 20 min of occupants leaving, fans off or isolation devices shut OA and exhaust. Captive key cards permitted
- **Calculation:** One occupancy-detection means (sensor or captive key card) and one room controller per guest room
- **Exceptions:** See standard for further exceptions
- **Source read (secondary):** [Oregon BCD, ASHRAE 90.1-2019 HVAC training slides](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf)
- **Not verified:** Slides read; 90.1 text not opened.

### SPT-HV-08 — Motorized shutoff dampers on OA/exhaust and stair/shaft vents

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Sections 6.4.3.4.1 (stair and shaft vents) and 6.4.3.4.2 (shutoff damper controls) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** All outdoor air intake and exhaust systems; stair and elevator shaft vents
- **Requirement:** OA intake and exhaust/relief: motorized dampers that automatically shut during preoccupancy warm-up, cool-down and setback (unless OA reduces energy cost or is required by code). Stair/shaft vent dampers: motorized, closed during normal operation, interlocked to open as required by fire and smoke detection
- **Calculation:** Count one motorized damper actuator + BMS DO per OA intake and per exhaust/relief opening
- **Exceptions:** Gravity (non-motorized) backdraft dampers allowed for exhaust and relief in buildings < 3 stories above grade (and other exceptions in the standard)
- **Source read (secondary):** [Oregon BCD, ASHRAE 90.1-2019 HVAC training slides](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf)
- **Not verified:** Slides read; full exception list (including size-based exceptions) not opened.

### SPT-HV-09 — Smoke control: FSCS priority and protection from normal HVAC programming

- **System:** `hvac_control` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 Sections 21.7.5, 21.7.6, 21.7.7; NFPA 92 (FSCS priority) · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** Fire alarm system interconnected with HVAC as a combination system for smoke control
- **Requirement:** Automatic alarm-initiating zones shall be coordinated with the smoke-control zones they actuate (21.7.5). A firefighter's smoke control station (FSCS) shall be provided to perform manual control over the automatic smoke control strategy (21.7.6). Programming shall ensure normal HVAC operation or changes do not prevent the smoke control strategy (21.7.7). FSCS manual commands take precedence over automatic programs and any other operator terminal (NFPA 92 / vendor manuals)
- **Exceptions:** Dedicated smoke control systems not sharing HVAC equipment (21.7.6/21.7.7 apply to combination systems)
- **Source read (primary):** [NFPA 72-2010 National Fire Alarm and Signaling Code (Public.Resource.Org copy)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** 21.7.x read in NFPA 72-2010 (older edition; numbering may differ in 2019-2025 editions). FSCS-priority statement seen only in vendor manual/search summaries, NFPA 92 text not opened.

### SPT-HV-10 — Automatic weekly self-test of dedicated smoke control equipment

- **System:** `hvac_control` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 92 Section 6.4.8.6 (weekly self-test), 6.4.8.7 (alternative arrangements); IMC 513.12.1 / IBC 909.12.1 · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** Dedicated smoke control systems with an automatic self-test feature
- **Requirement:** Weekly automatic self-test of smoke control components; components that cannot be tested this way need power supervision downstream of disconnects plus additional periodic testing
- **Source read (secondary):** [ACHR News search excerpt, 'Smoke control designed for failure, part 3'](https://www.achrnews.com/articles/161571-smoke-control-designed-for-failure-part-3)
- **Not verified:** Seen only in a search-result excerpt of a trade article; article and NFPA 92 text not opened. Clause numbers and scope (dedicated vs non-dedicated) unverified.

### SPT-EM-01 — Electrical energy monitoring end-use categories

- **System:** `energy_metering` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ASHRAE 90.1-2019 Section 8.4.3 (8.4.3.1, 8.4.3.2) Electrical energy monitoring · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** New buildings within the applicability of 90.1 Section 8.4.3
- **Requirement:** Measurement devices to separately monitor: (a) total electrical energy, (b) HVAC systems, (c) interior lighting, (d) exterior lighting, (e) receptacle circuits. With tenants, total building and each tenant separately metered. Data recorded at least every 15 minutes, reported hourly, daily, monthly and annually, available to tenants and kept for at least 36 months. Buildings with DDC per 6.4.3.10 transmit data via the DDC system and display graphically
- **Calculation:** Min sub-meters per building = 1 main + 4 end-use categories (+ 1 per tenant); multiply by number of distribution boards where end uses are not segregated
- **Exceptions:** Building-size and other exceptions exist in the standard but were not verified (the 25,000 ft2 figure seen is from IECC C405.12, not 90.1); A 90.1-2019 addendum adds refrigeration systems as a separate category (not verified in base text)
- **Source read (secondary):** [Leviton, ASHRAE 90.1 2019 Design Guide (Lighting Control and Submetering)](https://leviton.com/content/dam/leviton/lighting-controls/controls/product_documents/design_guides/ASHRAE-90-1-2019-Lighting-Control-and-Submetering-English-Design-Guide.pdf)
- **Not verified:** Manufacturer design guide summary; 90.1 text not opened. A search summary attributed the 15-min recording language to a 90.1-2022 addendum - edition of the 15-min/36-month values must be confirmed. Applicability threshold unknown.

### SPT-EM-02 — 10% allowance for other loads in sub-metered categories

- **System:** `energy_metering` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2013 Section 8.4.3.1 Exception; ASHRAE Interpretation IC 90.1-2013-23 (similar language in 90.1-2016 and -2019) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Assigning panelboards/circuits to HVAC, interior lighting, exterior lighting and receptacle metering categories
- **Requirement:** Up to 10% of the load in each sub-monitored category (b)-(e) may be from other electrical loads. A load not belonging to (b)-(e) that exceeds 10% of that category's load cannot be part of that metered sub-load. Total meter (a) covers all loads including process
- **Calculation:** Check per sub-meter: (non-category load on that meter) / (total load on that meter) <= 0.10; else segregate or meter separately
- **Source read (primary):** [ASHRAE Interpretation IC 90.1-2013-23 (approved 24 Jun 2023)](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20intepretations/ic-90.1-2013-23_rev.pdf)
- **Not verified:** Primary ASHRAE interpretation read; it states similar language exists in 2016 and 2019 editions.

### SPT-EM-03 — Meter accuracy class selection (direct vs CT-operated)

- **System:** `energy_metering` · **Confidence:** spec · **Severity:** warning
- **Standard:** IEC 62053-21:2020 (static active energy meters, classes 0.5, 1, 2); IEC 62053-22:2020 (transformer-operated static meters, classes 0.1 S, 0.2 S, 0.5 S); both for networks up to 1000 V AC, 50/60 Hz
- **Applies when:** Specifying electricity meters/sub-meters in the BOQ
- **Requirement:** Class designations available: IEC 62053-21 classes 0.5, 1, 2; IEC 62053-22 classes 0.1 S, 0.2 S, 0.5 S (transformer-operated only). Specify the class and standard explicitly; S-class meters apply only to CT/VT-operated meters
- **Exceptions:** MV metering > 1000 V AC is outside both standards' scope
- **Source read (primary):** [IEC Webstore abstracts for IEC 62053-21:2020 and IEC 62053-22:2020](https://webstore.iec.ch/en/publication/29987)
- **Not verified:** Only the IEC scope abstracts read. Which class to use for main vs sub-meters is project/utility practice, not sourced. CT class pairing (e.g. 0.5S CT with 0.5S meter) and CT ratio sizing practice NOT sourced.

### SPT-EM-04 — LEED advanced energy metering (where LEED is targeted)

- **System:** `energy_metering` · **Confidence:** spec · **Severity:** warning
- **Standard:** USGBC LEED v4/v4.1 BD+C EA credit Advanced Energy Metering; EA prerequisite Building-Level Energy Metering
- **Applies when:** Projects pursuing LEED certification
- **Requirement:** Advanced metering for all whole-building energy sources and for any individual energy end use representing 10% or more of total annual building consumption; meters permanently installed, recording at intervals of one hour or less and transmitting data to a remote location. Prerequisite: permanent building-level meters, data at least monthly
- **Calculation:** End uses to meter = all end uses with modeled annual consumption >= 10% of building total (from energy model)
- **Source read (secondary):** [LEEDuser (BuildingGreen) credit summaries (search excerpts)](https://leeduser.buildinggreen.com/credit/NC-v4/EAc3)
- **Not verified:** Seen only in search excerpts of LEEDuser pages; USGBC reference guide not opened. Mostadam (Saudi) metering requirements not found.

### SPT-LC-01 — Automatic full-OFF / scheduled shutoff of interior lighting

- **System:** `lighting_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 9.4.1.1 (h), (i) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Interior general lighting in spaces where Table 9.6.1 requires automatic full-OFF
- **Requirement:** Occupancy sensor turns lighting OFF after vacancy of 20 minutes or less; OR scheduled shutoff controlling not more than 25,000 ft2 and not more than one floor, with override limited to 2 hours; OR signal from another building system indicating unoccupied
- **Calculation:** Occupancy sensors per room = ceil(room area / manufacturer sensor coverage) - coverage per sensor not sourced
- **Exceptions:** Spaces/conditions excepted in Table 9.6.1 and the standard (e.g. 24-h operation, egress lighting)
- **Source read (secondary):** [Lutron, ASHRAE 90.1-2019 Application Summary (P/N 367-2891 Rev A, 04/2021); Leviton, ASHRAE 90.1 2019 Design Guide (Lighting Control and Submetering)](https://assets.lutron.com/a/documents/3672891_ASHRAE_2019_Application_Summary.pdf)
- **Not verified:** Two manufacturer summaries agree on 20 min / 25,000 ft2 / 2 h; 90.1-2022 reduces to 15 min (addendum, search only). Space-by-space Table 9.6.1 not opened. SBC 601 values not verified.

### SPT-LC-02 — Manual-ON or partial auto-ON (<=50%)

- **System:** `lighting_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 9.4.1.1 (b), (c) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Spaces requiring automatic control devices
- **Requirement:** Lighting manual-ON, or automatically ON to no more than 50% of maximum lighting power
- **Exceptions:** Public corridors and stairwells; Restrooms; Primary building entrances and lobbies; Healthcare facilities; Areas where manual-ON would endanger safety or security
- **Source read (secondary):** [Leviton, ASHRAE 90.1 2019 Design Guide (Lighting Control and Submetering)](https://leviton.com/content/dam/leviton/lighting-controls/controls/product_documents/design_guides/ASHRAE-90-1-2019-Lighting-Control-and-Submetering-English-Design-Guide.pdf)
- **Not verified:** Manufacturer summary; 90.1 text not opened.

### SPT-LC-03 — Multi-level (bi-level) control and local control per space

- **System:** `lighting_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 9.4.1.1 (a), (d) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Each space enclosed by ceiling-height partitions
- **Requirement:** At least one readily accessible local control for general lighting; controlled lighting to have at least one control step between 30% and 70% of full power plus OFF, or continuous dimming
- **Calculation:** Min one wall control station per enclosed space
- **Exceptions:** Per Table 9.6.1 space types
- **Source read (secondary):** [Lutron, ASHRAE 90.1-2019 Application Summary (P/N 367-2891 Rev A, 04/2021)](https://assets.lutron.com/a/documents/3672891_ASHRAE_2019_Application_Summary.pdf)
- **Not verified:** Manufacturer summary; 90.1 text not opened.

### SPT-LC-04 — Automatic partial-OFF

- **System:** `lighting_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 9.4.1.1 (g); 9.4.1.2 (parking garages) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Spaces where Table 9.6.1 requires partial-OFF (e.g. corridors, stairwells, warehouses, parking garages)
- **Requirement:** When unoccupied, lighting automatically reduced by at least 50% of maximum lighting power (30% for parking garages) after vacancy of 20 minutes or less
- **Source read (secondary):** [Lutron, ASHRAE 90.1-2019 Application Summary (P/N 367-2891 Rev A, 04/2021)](https://assets.lutron.com/a/documents/3672891_ASHRAE_2019_Application_Summary.pdf)
- **Not verified:** Manufacturer summary; 90.1 text and Table 9.6.1 space list not opened.

### SPT-LC-05 — Daylight-responsive control in sidelit/toplit zones

- **System:** `lighting_control` · **Confidence:** code · **Severity:** critical_review
- **Standard:** ASHRAE 90.1-2019 Section 9.4.1.1 (e), (f) · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** General lighting in primary and secondary sidelighted daylight zones and toplighted zones
- **Requirement:** Photocontrol required; primary and secondary sidelit zones independently controlled; sidelit zones controlled separately from toplit zones; continuous dimming to 20% or less and OFF. Zone geometry: primary sidelit depth 1.0 x window head height, secondary 2.0 x head height, width window + 0.5 x head height each side; toplit zone extends 0.7 x ceiling height beyond skylight
- **Calculation:** Daylight control zones per space = (primary sidelit) + (secondary sidelit) + (toplit) where present
- **Exceptions:** Not required when total lighting power in all daylight zones in a space < 150 W or total glazing area < 20 ft2; Not required for sidelight zones in retail (per summary footnote)
- **Source read (secondary):** [Lutron, ASHRAE 90.1-2019 Application Summary (P/N 367-2891 Rev A, 04/2021)](https://assets.lutron.com/a/documents/3672891_ASHRAE_2019_Application_Summary.pdf)
- **Not verified:** Lutron summary read; Leviton guide gives step-control alternative (50-70%, 20-40%, OFF), so dimming-range wording differs by source. 90.1 text not opened.

### SPT-LC-06 — Automatic receptacle control

- **System:** `lighting_control` · **Confidence:** code · **Severity:** error
- **Standard:** ASHRAE 90.1-2019 Section 8.4.2 · **Saudi overlay:** SBC 601-2018 (Saudi Energy Conservation Code, non-residential) follows ASHRAE 90.1 section numbering (e.g. SBC 601-6.4.1.5.1); whether this specific clause/value is carried into SBC 601 is NOT verified
- **Applies when:** Private offices, open offices, computer classrooms, conference rooms, print/copy rooms, break rooms, classrooms and individual workstations
- **Requirement:** At least 50% of 125 V 15/20 A receptacles controlled by occupancy sensor (OFF within 20 minutes of vacancy), time-of-day control, or signal from another system; controlled receptacles marked; includes receptacles in modular partitions. Plug-in devices do not comply
- **Calculation:** Controlled receptacles per space = ceil(0.5 x receptacle count)
- **Exceptions:** See standard
- **Source read (secondary):** [Leviton, ASHRAE 90.1 2019 Design Guide (Lighting Control and Submetering); Lutron, ASHRAE 90.1-2019 Application Summary (P/N 367-2891 Rev A, 04/2021)](https://leviton.com/content/dam/leviton/lighting-controls/controls/product_documents/design_guides/ASHRAE-90-1-2019-Lighting-Control-and-Submetering-English-Design-Guide.pdf)
- **Not verified:** Space list from Leviton 90.1-2019 summary; 125 V 15/20 A qualifier is US-specific and not verified for Saudi 230 V practice.

### SPT-LC-07 — DALI addressing limits per bus

- **System:** `lighting_control` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 62386-102 (control gear) / -103 (control devices, DALI-2)
- **Applies when:** Each DALI line (bus)
- **Requirement:** Max 64 control gear (short addresses 0-63) per bus; max 16 groups; 16 scenes per gear; DALI-2: up to 64 control devices may additionally share the bus
- **Calculation:** DALI buses = ceil(number of addressable control gear / 64); BOQ planning margin below 64 is practice only, not sourced
- **Exceptions:** Broadcast-only (unaddressed) systems
- **Source read (secondary):** [Wikipedia 'Digital Addressable Lighting Interface' and Microchip DALI bus topology documentation](https://en.wikipedia.org/wiki/Digital_Addressable_Lighting_Interface)
- **Not verified:** IEC 62386 not opened; values consistent across Wikipedia (cites DALI AG manual and IEC 62386-103) and Microchip docs. DALI Alliance guide fetch failed.

### SPT-LC-08 — DALI bus power, cable length and voltage drop

- **System:** `lighting_control` · **Confidence:** code · **Severity:** error
- **Standard:** IEC 62386-101 (system / bus power) as summarised by DALI AG manual
- **Applies when:** DALI bus power supply and cabling
- **Requirement:** Bus power supply current-limited to max 250 mA (typically 16 V DC); each device draws up to 2 mA unless bus-powered; max voltage drop 2 V along the cable from supply to any unit; max 300 m between unit connections
- **Calculation:** Bus current = sum(device bus currents) <= 250 mA. Cable: loop drop 2 V at I_bus -> R per conductor <= 1 V / I_bus (4 Ohm at 250 mA); conductor area A >= rho x L / R (Cu rho = 0.0175 Ohm.mm2/m) e.g. L = 300 m, I = 250 mA -> A >= 1.31 mm2; select next standard size
- **Source read (secondary):** [Wikipedia 'Digital Addressable Lighting Interface'; Microchip DALI bus topology page](https://onlinedocs.microchip.com/oxy/GUID-0CDBB4BA-5972-4F58-98B2-3F0408F3E10B-en-US-1/GUID-1BB46A02-D54C-415B-9487-617FD3AA8BC9.html)
- **Not verified:** IEC 62386-101 not opened. Cross-section derivation is arithmetic on the sourced 2 V / 250 mA limits; Wikipedia cites 2.5 mm2 recommended at 300 m. Interpretation of 2 V as loop drop is an assumption to verify.

### SPT-LC-09 — Emergency luminaires on normal lighting controls need listed load-control relay

- **System:** `lighting_control` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 70 (NEC) 700.26 (2017+; 700.24 in 2011) automatic load control relay; UL 924
- **Applies when:** Emergency lighting that is normally dimmed or switched by the lighting control system
- **Requirement:** A listed (UL 924) automatic load control relay shall energize the emergency luminaires to full output on loss of normal power, bypassing the local control; the relay shall not be used as transfer equipment (use UL 1008 device for transfer). Emergency lighting is not a control-system function
- **Exceptions:** Self-contained emergency luminaires not controlled by the lighting control system
- **Source read (secondary):** [IAEI / CSE / Leviton articles (search summary)](https://iaeimagazine.org/2016/november2016/new-rules-and-new-tools-for-emergency-lighting-control/)
- **Not verified:** NEC text not opened; summary from search excerpts only. Saudi practice is IEC-based (SBC 401) - NEC/UL 924 may not be the governing instrument; IEC/EN equivalent (e.g. IEC 62386-202 for self-contained emergency gear monitoring) not researched.

### SPT-SP-01 — OT/ICS network segmentation and DMZ

- **System:** `scada_plc` · **Confidence:** local · **Severity:** error
- **Standard:** NCA OTCC-1:2022 controls 2-4-1-1, 2-4-1-2, 2-4-1-3, 2-4-1-5, 2-4-1-9, 2-4-1-12, 2-4-1-13 (aligned with IEC 62443 zones and conduits) · **Saudi overlay:** NCA OTCC-1:2022 (mandatory for ICS in critical facilities of government entities and CNI operators; encouraged for others); builds on NCA ECC
- **Applies when:** SCADA/PLC/BMS OT networks in facilities within OTCC scope
- **Requirement:** OT/ICS segmented logically or physically from other networks; zones within OT segmented by level with traffic through choke points; Safety Instrumented Systems segmented from other OT networks; wireless segmented; no direct corporate-to-OT communication - all via dedicated, hardened jump host/solution in a DMZ; dedicated gateways between OT and corporate; minimal industrial protocols/ports
- **Calculation:** BOQ: at least one OT firewall/gateway pair + DMZ jump host per OT/corporate boundary
- **Exceptions:** Organizations outside OTCC scope (recommended only)
- **Source read (primary):** [NCA Operational Technology Cybersecurity Controls (OTCC-1:2022), English](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** Primary text read (local extracted copy of the NCA English PDF; Arabic is binding). Control-level (L1/L2/L3) applicability per facility not mapped.

### SPT-SP-02 — Remote access to OT/ICS

- **System:** `scada_plc` · **Confidence:** local · **Severity:** error
- **Standard:** NCA OTCC-1:2022 controls 2-2-1-7, 2-4-1-10, 2-11-1-6 · **Saudi overlay:** NCA OTCC-1:2022
- **Applies when:** Any vendor/integrator remote access to SCADA/PLC/BMS
- **Requirement:** Remote access restricted and enabled only when necessary and justified after risk assessment; via trusted multi-factor authenticated, encrypted channel, for a defined time, least privilege; sessions monitored and recorded; DMZ remote access point not connected to OT unless needed
- **Source read (primary):** [NCA Operational Technology Cybersecurity Controls (OTCC-1:2022), English](https://www.nca.gov.sa/otcc_en.pdf)
- **Not verified:** Primary text read. Drives BOQ items (MFA, session recording) only where OTCC applies.

### SPT-SP-03 — Modbus RTU field networks for PLC/SCADA

- **System:** `scada_plc` · **Confidence:** code · **Severity:** error
- **Standard:** MODBUS over Serial Line V1.02 (see SPT-BM-04 to -06)
- **Applies when:** PLC/SCADA serial Modbus networks
- **Requirement:** Same limits as SPT-BM-04/05/06: 32 devices per segment without repeater, 1000 m at <= 9600 baud AWG26+, drops <= 20 m, termination at both ends, one polarization point 450-650 Ohm
- **Source read (primary):** [MODBUS over Serial Line Specification and Implementation Guide V1.02 (Modbus-IDA, 20 Dec 2006)](https://millenia.cars.aps.anl.gov/software/epics/Modbus_over_serial_line_V1_02.pdf)
- **Not verified:** Cross-reference; no separate SCADA-specific source. IEC 61131-3, Modbus TCP and OPC UA rules not sourced.

### SPT-SI-01 — Fire alarm control relay within 3 ft (1 m) of controlled circuit

- **System:** `system_integration` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 Section 21.2.4 and A.21.2.4 · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** Fire alarm system initiating any emergency control function (AHU/fan shutdown, damper, door release, elevator recall, etc.)
- **Requirement:** A listed relay or other listed appliance connected to the fire alarm system shall be located within 3 ft (1 m) of the controlled circuit or appliance (annex: within 36 in. of the emergency control device, e.g. at the MCC)
- **Calculation:** BOQ: one listed FA control relay/module per controlled circuit, located at the controlled equipment/MCC - not at the BMS panel
- **Exceptions:** Newer editions (2025 cycle) reportedly allow 3 ft (0.9 m), or 20 ft (6 m) in conduit, and change the rule where the circuit is Class D - verify adopted edition
- **Source read (primary):** [NFPA 72-2010 National Fire Alarm and Signaling Code (Public.Resource.Org copy)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Read in NFPA 72-2010 primary text. 2025-edition change seen only in search summaries. Edition adopted by SBC 801 not verified.

### SPT-SI-02 — FACP-to-relay wiring monitored for integrity

- **System:** `system_integration` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 Sections 21.2.5, 21.2.6, 21.2.8, 21.2.9 and A.21.2.4 · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** Wiring between fire alarm control unit and emergency-control relay/appliance
- **Requirement:** Installation wiring from FACP to the relay shall be Class A, B, D or X per Chapter 12 and the interconnection monitored for integrity (Section 10.17); relay functions within FACP voltage/current limits; wiring per NFPA 70. Monitoring applies only to FACP-to-relay wiring, not relay-to-equipment wiring
- **Exceptions:** Relay-to-controlled-equipment wiring (hence the 3 ft limit)
- **Source read (primary):** [NFPA 72-2010 National Fire Alarm and Signaling Code (Public.Resource.Org copy)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Primary 2010 text read; class designations/section numbers may differ in later editions.

### SPT-SI-03 — Permitted interconnection methods FA to other systems

- **System:** `system_integration` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 Section 21.2.10 · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** Any FA interface to electrical/mechanical systems (BMS, access control, lifts, HVAC)
- **Requirement:** Interconnection only by: (1) electrical contacts listed for the connected load; (2) data communications over signaling line circuits dedicated to FA or shared with other premises systems; (3) other listed methods. A non-listed BMS integration (e.g. BACnet/Modbus gateway) is not a recognized means for emergency control functions unless listed
- **Source read (primary):** [NFPA 72-2010 National Fire Alarm and Signaling Code (Public.Resource.Org copy)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Primary 2010 text read; the gateway sentence is an inference from 'other listed methods' - engineer to confirm.

### SPT-SI-04 — High-level (network) FA interfaces: one-way influence and heartbeat

- **System:** `system_integration` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 Section 21.2.11 · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** Fire alarm system exchanging data with non-fire-alarm systems over a network (e.g. BMS/PSIM graphics integration)
- **Requirement:** Communication path monitored for integrity (media and intelligible communication); data received from the network shall not affect FA operation other than displaying life-safety network component status; heartbeat/poll between FA and non-FA system with trouble indicated within 200 seconds of failure
- **Source read (primary):** [NFPA 72-2010 National Fire Alarm and Signaling Code (Public.Resource.Org copy)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Primary 2010 text read; verify numbering in adopted edition.

### SPT-SI-05 — Cause-and-effect (input/output) matrix for fire alarm interfaces

- **System:** `system_integration` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 72-2010 Section 10.18.1.2 and A.14.6.2.4(9); NFPA 72-2019+ Chapter 7 (7.2.1 minimum documentation, 7.4.9) · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** Every fire alarm system with emergency control functions / integrated systems
- **Requirement:** 2010: input/output matrix to be submitted for approval at AHJ request; annex identifies the I/O matrix as a method to define and document the sequence of operations. Later editions: sequence of operation in input/output matrix or narrative form is part of minimum required documentation
- **Source read (primary):** [NFPA 72-2010 National Fire Alarm and Signaling Code (Public.Resource.Org copy)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** 2010 wording read (conditional on AHJ request). Mandatory 7.2.1 wording in 2019+ seen only in secondary EC&M/search summaries.

### SPT-SI-06 — Acceptance test of every emergency control function

- **System:** `system_integration` · **Confidence:** code · **Severity:** error
- **Standard:** NFPA 72-2010 Section 21.2.12 · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified
- **Applies when:** System acceptance
- **Requirement:** The operation of all fire safety emergency control functions shall be verified by an operational test at the time of system acceptance
- **Source read (primary):** [NFPA 72-2010 National Fire Alarm and Signaling Code (Public.Resource.Org copy)](https://archive.org/download/gov.law.nfpa.72.2010/gov.law.nfpa.72.2010.pdf)
- **Not verified:** Primary 2010 text read.

### SPT-SI-07 — Integrated systems testing (NFPA 4)

- **System:** `system_integration` · **Confidence:** code · **Severity:** critical_review
- **Standard:** NFPA 4-2021 Standard for Integrated Fire Protection and Life Safety System Testing, Chapters 4 and 6 · **Saudi overlay:** SBC 801 (Saudi Fire Code) - adopts NFPA 72 by reference; adopted NFPA 72 edition not verified (NFPA 4 adoption in Saudi Arabia not verified)
- **Applies when:** Buildings where fire protection/life safety systems are integrated (where required by code, design documents or commissioning plan)
- **Requirement:** Owner-appointed Integrated Testing Agent prepares and executes a test plan (list of systems, comprehensive input/output matrix, retest frequency); test at initial installation, on modification and periodically; periodic retest every 5 years unless the test plan sets another frequency; after changes retest 10% of devices up to max 50; reports include narrative or matrix of each response
- **Exceptions:** Buildings with limited integrated systems need no written test plan but still require integrated testing
- **Source read (secondary):** [IAEI Magazine, 'NFPA 4: Standard for Integrated Fire Protection and Life Safety System Testing' (S. Rokowski)](https://iaeimagazine.org/standards/nfpa-4-standard-for-integrated-fire-protection-and-life-safety-system-testing/)
- **Not verified:** Secondary summary of NFPA 4-2021; NFPA 4 text not opened; section numbers not available.

## Research notes

### Building Technologies & Automation: draft rules (bt.json)

These are drafts. An engineer reviews every one before use. There are 41 rules: BMS 8, HVAC control 10, energy metering 4, lighting control 9, SCADA/PLC 3, system integration 7.

#### Saudi context (applies to several systems)
- **SBC 601-2018** (Saudi Energy Conservation Code, non-residential) uses ASHRAE 90.1 section numbering. The ICC study companion quotes SBC 601-6.4.1.5.1, which refers to ASHRAE 90.1 labelling. SBC 601 chapter 8 is "Indoor Air Quality and Ventilation" and chapter 12 is "Power", so its chapters are not identical to 90.1. I could not get the English SBC 601 text. No 90.1 value in these rules has been confirmed in SBC 601. They are recorded as `jurisdiction_overlay` with an "unverified" note.
- **SBC 801** adopts NFPA 72. I did not verify which edition. The NFPA 72 rules come from the 2010 edition, the only full text available free.
- **NCA OTCC-1:2022** (primary, read) applies to OT/ICS in critical facilities and CNI. Other organizations are encouraged to apply it.

#### bms (SPT-BM-01..08)
- **Standards:** ASHRAE 135 Clause 9 (MS/TP) and EIA-485; Modbus over Serial Line V1.02 (primary); BTL listing.
- **Key values:** MS/TP max 1200 m at 9.6 to 76.8 kbps and 1000 m at 115.2 kbps. Max 32 unit loads per segment. Over 32 nodes is allowed only when every transceiver is fractional-load and biasing is network-style. 120 Ω termination at both ends and 510 Ω network bias. Modbus: 32 devices, 247 addresses, 1000 m at ≤9600 baud on AWG26, drops ≤20 m, terminator 150 Ω (or 120 Ω + 1 nF), one 450–650 Ω polarization pair. Spare capacity of 10% with ≥2 per I/O type comes from an owner spec, not a code.
- **Gaps:**
  - I did not open the ASHRAE 135 text, so the MS/TP values are secondary (PolarSoft/SSPC author).
  - Manufacturer limits on practical devices per trunk are not sourced.
  - Guideline 36 points schedules for AHU, FCU and chiller are not sourced (preview not retrievable).
  - ISO 16484 is not covered.

#### hvac_control (SPT-HV-01..10)
- **Standards:** ASHRAE 90.1-2019 §6.4.3 (Oregon BCD training slides, secondary) and 90.1-2019 Addendum b for DCV (primary). For smoke control: NFPA 72-2010 §21.7 (primary) and NFPA 92.
- **Gaps:**
  - **Economizer thresholds:** the Table 6.5.1-1 values for climate zones 0 and 1 were not found, so I wrote no rule.
  - **Setback values** vary by edition (10°F/5°F in 2019 against 55°F/90°F in older editions). This rule is marked critical_review.
  - **NFPA 92 weekly self-test:** seen only in a search snippet.
  - **ASHRAE 62.1 CO₂ sensor count and placement:** not sourced.
  - **SBC 601 climate zone for Khobar:** not confirmed.

#### energy_metering (SPT-EM-01..04)
- **Standards:**
  - ASHRAE 90.1 §8.4.3 (Leviton summary). The 10% rule is backed by the primary ASHRAE interpretation IC 90.1-2013-23.
  - IEC 62053-21 and -22:2020 (primary scope abstracts only).
  - LEED v4/v4.1 Advanced Energy Metering (search excerpts only).
- **Gaps:**
  - The 90.1 §8.4.3 building-size applicability threshold is unknown. The 25,000 ft² figure seen belongs to IECC C405.12.
  - The edition of the 15-minute and 36-month values is uncertain.
  - CT ratio and CT class selection practice are not sourced.
  - MID (2014/32/EU) MI-003 classes: the EUR-Lex fetch failed.
  - Mostadam metering requirements and SBC 601 metering clause: not found.

#### lighting_control (SPT-LC-01..09)
- **Standards:**
  - ASHRAE 90.1-2019 §9.4.1.1 and §8.4.2 (Lutron and Leviton summaries).
  - IEC 62386 DALI, from Wikipedia and Microchip; the DALI Alliance guide fetch failed.
  - NEC 700.26 / UL 924 for the emergency lighting interface (search summary).
- **Key values:**
  - Occupancy sensor off within ≤20 min.
  - Scheduled shutoff zones ≤25,000 ft² and one floor, with a 2 h override.
  - Partial-on ≤50%, partial-off ≥50% (30% in garages), bi-level step at 30–70%.
  - Daylight control exempt below 150 W or 20 ft² of glazing.
  - DALI: 64 gear, 16 groups, 250 mA, 2 V drop, 300 m.
- **Gaps:**
  - 90.1 Table 9.6.1 (space-by-space requirements) was not opened.
  - Occupancy sensor coverage per device is not sourced.
  - The IEC/Saudi equivalent of NEC 700.26 for emergency-luminaire bypass was not researched; SBC 401 is IEC-based.

#### scada_plc (SPT-SP-01..03)
- **Standards:** NCA OTCC-1:2022 (primary, Saudi local); Modbus serial spec.
- **Gaps:** No sourced, quantity-driving rules were found for IEC 61131-3, IEC 62443-3-2/3-3 (zones and conduits, security levels), Modbus TCP or OPC UA. SCADA/PLC spare I/O practice is not sourced.

#### system_integration (SPT-SI-01..07)
- **Standards:** NFPA 72-2010 §21.2 and §10.18 (primary, Public.Resource.Org copy); NFPA 4-2021 (IAEI summary).
- **Key values:**
  - Listed relay within 3 ft (1 m) of the controlled circuit.
  - FACP-to-relay wiring monitored (Class A/B/D/X).
  - Interconnection only by listed contacts, SLC, or other listed methods.
  - Network interfaces must not affect FA operation, with a heartbeat trouble signal within 200 s.
  - Input/output matrix.
  - Operational test of every emergency control function at acceptance.
  - NFPA 4: retest every 5 years unless the plan says otherwise; after changes, retest 10% of devices up to 50.
- **Gaps:**
  - NFPA 72-2025 reportedly changed the 3 ft rule (3 ft / 0.9 m, or 20 ft / 6 m in conduit), but I saw this only in a search summary.
  - The 2019+ Chapter 7 documentation text was not opened.
  - SBC 801 / Civil Defence adoption of NFPA 4 was not verified.

