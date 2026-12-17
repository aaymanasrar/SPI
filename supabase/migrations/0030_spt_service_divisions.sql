-- 0030_spt_service_divisions
--
-- Every service SmartPage sells, as selectable project systems, grouped by the
-- division that delivers it.
--
-- Source: SmartPage Technology Arabia, Company Profile 2026 (CP folder,
-- SmartPage_Company_Profile_2026.pdf), p.4 "Business divisions" and the
-- division pages 5-8. Each system row carries the page it came from.
--
-- What this adds is SCOPE VOCABULARY, nothing else. A system row lets a project
-- record that, say, nurse call is in scope. It carries no rule, product, price,
-- spacing or standard: those are SmartPage engineering data (Appendix A) and
-- the new systems have none yet. docs/data-requests/service-coverage.md lists
-- what each one needs before the platform can do engineering work on it.
--
-- Granularity. A system here is something with its own design rules and its
-- own BOQ section. Profile items that are features of an existing system are
-- not split out:
--   aspirating smoke, linear heat cable          -> fire_alarm
--   AI video analytics                           -> cctv
--   turnstiles, visitor management               -> acs
--   active networking / LAN                      -> network
-- The EPC & Turnkey division (design & build, procurement, T&C, lifecycle AMC)
-- is a delivery model that applies to every system, not a system itself, so it
-- is recorded as a division with no systems.
--
-- Idempotent.

-- ---------------------------------------------------------------------------
-- 1. Divisions
-- ---------------------------------------------------------------------------
create table if not exists service_divisions (
  id               uuid primary key default gen_random_uuid(),
  code             text not null unique,
  name             text not null,
  sort_order       integer not null,
  source_reference text not null,
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now()
);
do $$ begin  -- guarded so the migration can be re-run
  if not exists (select 1 from pg_trigger where tgname = 'trg_service_divisions_updated_at') then
    perform attach_updated_at('service_divisions');
  end if;
end $$;
alter table public.service_divisions enable row level security;

comment on table service_divisions is
  'SmartPage business divisions (Company Profile 2026 p.4). Groups systems for '
  'display and scope; carries no engineering data.';

insert into service_divisions (code, name, sort_order, source_reference) values
  ('fire_life_safety', 'Fire & Life Safety',                  1, 'Company Profile 2026 p.4-5'),
  ('elv_security',     'ELV & Smart Security',                2, 'Company Profile 2026 p.4, p.6'),
  ('ict_network',      'ICT & Network Infrastructure',        3, 'Company Profile 2026 p.4, p.6'),
  ('building_tech',    'Building Technologies & Automation',  4, 'Company Profile 2026 p.4, p.6'),
  ('power',            'Electro-Mechanical & Power',          5, 'Company Profile 2026 p.4, p.7'),
  ('epc',              'EPC & Turnkey Contracting',           6, 'Company Profile 2026 p.4, p.8')
on conflict (code) do update
  set name = excluded.name, sort_order = excluded.sort_order,
      source_reference = excluded.source_reference;

-- ---------------------------------------------------------------------------
-- 2. Systems belong to a division and say where they came from
-- ---------------------------------------------------------------------------
alter table systems add column if not exists division_id uuid references service_divisions(id);
alter table systems add column if not exists source_reference text;

comment on column systems.division_id is
  'The SmartPage division that delivers this system. Display and scope only.';
comment on column systems.source_reference is
  'Where this system was named as a SmartPage service. Null for systems seeded '
  'before 0030 from the build specification and rule guides.';

-- ---------------------------------------------------------------------------
-- 3. The services, from the profile
-- ---------------------------------------------------------------------------
-- (code, name, division, source). Existing systems are listed too so that the
-- whole set is visible in one place and each gets its division.
with s(code, name, division, src) as (values
  -- Fire & Life Safety
  ('fire_alarm',                'Fire Alarm',                                'fire_life_safety', null),
  ('voice_evacuation',          'Voice Evacuation (PAVA)',                   'fire_life_safety', 'Company Profile 2026 p.5'),
  ('gas_flame_detection',       'Gas & Flame Detection',                     'fire_life_safety', 'Company Profile 2026 p.5'),
  ('water_firefighting',        'Sprinklers, Hydrants & Fire Pumps',         'fire_life_safety', 'Company Profile 2026 p.5'),
  ('clean_agent_suppression',   'Clean Agent Suppression',                   'fire_life_safety', 'Company Profile 2026 p.5'),
  ('kitchen_suppression',       'Kitchen Hood Suppression',                  'fire_life_safety', 'Company Profile 2026 p.5'),
  -- ELV & Smart Security
  ('cctv',                      'CCTV',                                      'elv_security',     null),
  ('acs',                       'Access Control',                            'elv_security',     null),
  ('intrusion_detection',       'Intrusion Detection',                       'elv_security',     'Company Profile 2026 p.4, p.6'),
  ('perimeter_protection',      'Perimeter Protection',                      'elv_security',     'Company Profile 2026 p.4, p.6'),
  ('vehicle_access_anpr',       'Vehicle Access, ANPR & Parking',            'elv_security',     'Company Profile 2026 p.6'),
  ('psim',                      'Command-Centre Integration (PSIM)',         'elv_security',     'Company Profile 2026 p.6'),
  ('nurse_call',                'Nurse Call',                                'elv_security',     'Company Profile 2026 p.6'),
  ('intercom',                  'Intercom',                                  'elv_security',     'Company Profile 2026 p.6'),
  ('public_address',            'Public Address',                            'elv_security',     'Company Profile 2026 p.6'),
  ('iptv',                      'IPTV',                                      'elv_security',     'Company Profile 2026 p.6'),
  ('av_systems',                'AV Systems',                                'elv_security',     'Company Profile 2026 p.6'),
  ('digital_signage',           'Digital Signage',                           'elv_security',     'Company Profile 2026 p.6'),
  -- ICT & Network Infrastructure
  ('structured_cabling',        'Structured Cabling',                        'ict_network',      null),
  ('fibre_backbone',            'Fibre-Optic Backbone',                      'ict_network',      'Company Profile 2026 p.4, p.6'),
  ('network',                   'Network',                                   'ict_network',      null),
  ('wlan',                      'Wireless LAN (Wi-Fi)',                      'ict_network',      'Company Profile 2026 p.6'),
  ('network_security',          'Network Security',                          'ict_network',      'Company Profile 2026 p.6'),
  ('data_centre',               'Data Centre & Server Rooms',                'ict_network',      'Company Profile 2026 p.4, p.6'),
  ('servers_storage',           'Servers, Storage & Virtualisation',         'ict_network',      'Company Profile 2026 p.6'),
  ('outdoor_infrastructure',    'Outdoor Infrastructure and Mast',           'ict_network',      null),
  -- Building Technologies & Automation
  ('bms',                       'BMS / BAS',                                 'building_tech',    'Company Profile 2026 p.4, p.6'),
  ('hvac_control',              'HVAC Control',                              'building_tech',    'Company Profile 2026 p.4, p.6'),
  ('energy_metering',           'Energy Metering',                           'building_tech',    'Company Profile 2026 p.6'),
  ('lighting_control',          'Lighting Control',                          'building_tech',    'Company Profile 2026 p.4, p.6'),
  ('scada_plc',                 'SCADA / PLC Interfaces',                    'building_tech',    'Company Profile 2026 p.6'),
  ('system_integration',        'Cross-System Integration & Cause-and-Effect', 'building_tech',  'Company Profile 2026 p.4, p.6'),
  -- Electro-Mechanical & Power
  ('lv_distribution',           'LV Power Distribution',                     'power',            'Company Profile 2026 p.4, p.7'),
  ('mv_substations',            'MV Substations',                            'power',            'Company Profile 2026 p.4, p.7'),
  ('ups',                       'UPS',                                       'power',            null),
  ('generators',                'Backup Generators',                         'power',            'Company Profile 2026 p.4, p.7'),
  ('ev_charging',               'EV Charging',                               'power',            'Company Profile 2026 p.4, p.7'),
  ('cabling_containment',       'Cabling & Containment',                     'power',            'Company Profile 2026 p.7')
)
insert into systems (code, name, division_id, source_reference)
select s.code, s.name, d.id, s.src
  from s join service_divisions d on d.code = s.division
on conflict (code) do update
  set division_id      = excluded.division_id,
      -- an existing system keeps its name and its (null) source
      source_reference = coalesce(systems.source_reference, excluded.source_reference);

-- ---------------------------------------------------------------------------
-- 4. Check
-- ---------------------------------------------------------------------------
do $$
declare n_missing int; n_total int;
begin
  select count(*) into n_missing from systems where division_id is null;
  select count(*) into n_total   from systems;
  if n_missing > 0 then
    raise exception '% system(s) have no division: %', n_missing,
      (select string_agg(code, ', ') from systems where division_id is null);
  end if;
  raise notice '% systems, every one in a division.', n_total;
end $$;
