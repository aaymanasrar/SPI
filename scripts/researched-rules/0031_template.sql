-- 0031_researched_rules_and_interfaces
--
-- Draft engineering rules for the systems 0030 registered, and the map of how
-- SmartPage's systems integrate with each other.
--
-- Source of record: knowledge/standards-references/spt-researched-rules-2026-12/.
-- Generated from that research, not hand-transcribed.
--
-- PROVENANCE, stated plainly. These rules were researched by an AI agent from
-- public sources: standard excerpts, regulator pages and manufacturer design
-- guides. Each cites the authority document it rests on AND the page actually
-- read. No licensed copy of NFPA, BS, EN, IEC or TIA was opened. Therefore:
--   * every rule is source_verified = false, and its verification_note says
--     what was read and what was not;
--   * every rule version is 'draft'. The approval lifecycle (0005/0010) is the
--     only way any of them can drive a quantity;
--   * confidence is carried as researched: code / spec / local. A 'code' rule
--     with an uncertain clause or value has severity 'critical_review', not a
--     downgrade to 'spec' (same convention as 0017).
--
-- --N_RULES-- rules, --N_IFACES-- interfaces. Idempotent.

-- ---------------------------------------------------------------------------
-- 1. The rules, as data
-- ---------------------------------------------------------------------------
create or replace function spt_researched_rules_seed()
returns table (
  system_code text, rule_code text, rule_name text, confidence public.rule_confidence,
  jurisdiction text, standard_reference text, priority integer, verification_note text,
  jurisdiction_overlay text, source_document text, conditions jsonb, inputs jsonb,
  calculation jsonb, outputs jsonb, exceptions jsonb)
language sql immutable
set search_path = ''
as $fn$
select t.system_code, t.rule_code, t.rule_name, t.confidence::public.rule_confidence,
       t.jurisdiction, t.standard_reference, t.priority, t.verification_note,
       t.jurisdiction_overlay, t.source_document, t.conditions, t.inputs,
       t.calculation, t.outputs, t.exceptions
from (values
--RULE_ROWS--
) as t(system_code, rule_code, rule_name, confidence, jurisdiction, standard_reference,
       priority, verification_note, jurisdiction_overlay, source_document,
       conditions, inputs, calculation, outputs, exceptions)
$fn$;

comment on function spt_researched_rules_seed() is
  'AI-researched draft rules for the 0030 systems (2026-12-15). Unverified. '
  'Source of record: knowledge/standards-references/spt-researched-rules-2026-12/.';

create or replace function seed_spt_researched_rules(p_organization_id uuid)
returns integer
language plpgsql
set search_path = ''
as $fn$
declare v_loaded integer;
begin
  if not exists (select 1 from public.organizations o where o.id = p_organization_id) then
    raise exception 'organization % does not exist', p_organization_id
      using errcode = 'foreign_key_violation';
  end if;

  if exists (select 1 from public.spt_researched_rules_seed() r
             left join public.systems s on s.code = r.system_code
             where s.id is null) then
    raise exception 'spt_researched_rules_seed references a system code with no row in systems';
  end if;

  insert into public.engineering_rules (
    organization_id, system_id, rule_code, name, jurisdiction, standard_reference,
    priority, confidence, source_document, source_rule_id, source_verified,
    verification_note, jurisdiction_overlay)
  select p_organization_id, s.id, r.rule_code, r.rule_name, r.jurisdiction,
         r.standard_reference, r.priority, r.confidence, r.source_document,
         r.rule_code, false, r.verification_note, r.jurisdiction_overlay
  from public.spt_researched_rules_seed() r
  join public.systems s on s.code = r.system_code
  on conflict do nothing;

  insert into public.rule_versions (
    rule_id, version, conditions, inputs, calculation, outputs, exceptions,
    approval_status)
  select er.id, 1, r.conditions, r.inputs, r.calculation, r.outputs,
         r.exceptions, 'draft'
  from public.spt_researched_rules_seed() r
  join public.engineering_rules er
    on er.organization_id = p_organization_id and er.rule_code = r.rule_code
  where not exists (select 1 from public.rule_versions rv where rv.rule_id = er.id);

  get diagnostics v_loaded = row_count;
  return v_loaded;
end $fn$;

-- ---------------------------------------------------------------------------
-- 2. System interfaces
-- ---------------------------------------------------------------------------
-- How one system acts on, or reports to, another: what the signal is, which
-- way it flows, and whether it carries a life-safety function. Life-safety
-- interfaces are the ones a code requires to be hardwired, listed and
-- supervised. A design that routes them over a network or through the BMS is
-- the failure this table exists to catch.
--
-- Organization-scoped and unapproved, like rules: an interface map is
-- engineering knowledge, and it is SmartPage's to approve.
--
-- Not to be confused with system_interfaces (0007), which holds ONE PROJECT's
-- integrations and their proposed/approved/implemented status. This is the
-- library those are drawn from; system_interfaces.library_interface_id (below)
-- records which library entry a project interface came from.

do $$ begin
  create type interface_signal as enum (
    'hardwired_relay','monitored_input','bacnet_ip','bacnet_mstp','modbus_tcp',
    'modbus_rtu','snmp','onvif','osdp','ocpp','sip','api','dry_contact','other');
exception when duplicate_object then null; end $$;

create table if not exists interface_library (
  id                 uuid primary key default gen_random_uuid(),
  organization_id    uuid not null references organizations(id) on delete cascade,
  from_system_id     uuid not null references systems(id),
  to_system_id       uuid not null references systems(id),
  function           text not null,
  signal             interface_signal not null,
  signal_detail      text,
  two_way            boolean not null default false,
  life_safety        boolean not null default false,
  confidence         rule_confidence not null,
  standard_reference text,
  source_url         text,
  source_kind        text,
  note               text,
  source_document    text not null,
  approved_by        uuid references users(id),
  approved_at        timestamptz,
  created_at         timestamptz not null default now(),
  updated_at         timestamptz not null default now(),
  unique (organization_id, from_system_id, to_system_id, function),
  constraint interface_library_not_self check (from_system_id <> to_system_id),
  constraint interface_library_approval check ((approved_at is null) = (approved_by is null))
);
do $$ begin  -- guarded so the migration can be re-run
  if not exists (select 1 from pg_trigger where tgname = 'trg_interface_library_updated_at') then
    perform attach_updated_at('interface_library');
  end if;
end $$;
alter table public.interface_library enable row level security;
create index if not exists idx_interface_library_from on interface_library(from_system_id);
create index if not exists idx_interface_library_to   on interface_library(to_system_id);

comment on table interface_library is
  'How SPT systems integrate: signal, direction, life-safety flag and basis. '
  'Unapproved until approved_at is set. Source: '
  'knowledge/standards-references/spt-researched-rules-2026-12/interfaces.md.';

alter table system_interfaces
  add column if not exists library_interface_id uuid references interface_library(id);
comment on column system_interfaces.library_interface_id is
  'The interface_library entry this project interface was drawn from, if any. '
  'Carries its signal type and life-safety flag into the project.';

create or replace function spt_interfaces_seed()
returns table (from_code text, to_code text, function text, signal text,
               signal_detail text, direction text, life_safety boolean,
               confidence text, standard_reference text, source_url text,
               source_kind text, note text)
language sql immutable
set search_path = ''
as $fn$
select * from (values
--IFACE_ROWS--
) as t(from_code, to_code, function, signal, signal_detail, direction, life_safety,
       confidence, standard_reference, source_url, source_kind, note)
$fn$;

create or replace function seed_spt_interfaces(p_organization_id uuid)
returns integer
language plpgsql
set search_path = ''
as $fn$
declare v_loaded integer;
begin
  insert into public.interface_library (
    organization_id, from_system_id, to_system_id, function, signal, signal_detail,
    two_way, life_safety, confidence, standard_reference, source_url, source_kind,
    note, source_document)
  select p_organization_id, a.id, b.id, t.function, t.signal::public.interface_signal,
         t.signal_detail, t.direction = 'two_way', t.life_safety,
         t.confidence::public.rule_confidence, t.standard_reference, t.source_url,
         t.source_kind, t.note,
         'standards-references/spt-researched-rules-2026-12/interfaces.md'
  from public.spt_interfaces_seed() t
  join public.systems a on a.code = t.from_code
  join public.systems b on b.code = t.to_code
  on conflict (organization_id, from_system_id, to_system_id, function) do nothing;
  get diagnostics v_loaded = row_count;
  return v_loaded;
end $fn$;

-- ---------------------------------------------------------------------------
-- 3. How the researched rules relate to the rules already encoded
-- ---------------------------------------------------------------------------
-- Checked value by value against the existing library. An unresolved
-- 'conflicts' row blocks BOTH rules from approval (0017).

create or replace function register_spt_researched_relationships(p_organization_id uuid)
returns integer
language plpgsql
set search_path = ''
as $fn$
declare v_loaded integer;
begin
  insert into public.rule_relationships (
    organization_id, from_rule_id, to_rule_id, kind, note)
  select p_organization_id, a.id, b.id, t.kind::public.rule_relationship_kind, t.note
  from (values
('SPT-CT-01', 'SPT-SC-06', 'agrees', 'Same NEC Ch.9 Table 1 fill: 53% one cable, 31% two, 40% three or more. CT-01 adds 60% for nipples up to 600 mm between boxes.'),
('SPT-FB-07', 'SPT-SC-04', 'conflicts', 'SC-04 gives fibre 20x OD under tension as one figure. FB-07 (TIA-568-B.3 via FOA) gives 15x OD under tension for inside plant, 20x only for outside plant, and 25 mm / 50 mm absolutes for 2-4 fibre horizontal cable. Same disagreement as the existing SC-04 / ELV-A-02 conflict; resolve all three together.'),
('SPT-FB-07', 'ELV-A-02', 'agrees', 'Same 568-B figures ELV-A-02 was corrected to: 15x intrabuilding and 20x interbuilding under tension, 25 mm / 50 mm for 2-4 fibre horizontal.'),
('SPT-FB-04', 'SPT-SC-12', 'agrees', 'Same acceptance method: calculated link loss must not exceed the budget.'),
('SPT-FB-01', 'SPT-SC-12', 'agrees', 'Same 0.75 dB per mated connector pair used in the SC-12 formula.'),
('SPT-FB-02', 'SPT-SC-12', 'agrees', 'Same 0.3 dB per splice used in the SC-12 formula.'),
('SPT-CT-05', 'SPT-SC-11', 'refines', 'SC-11 states a typical 300 mm from unshielded power in open trays. CT-05 gives the BICSI 568 / TIA table by circuit size: 127 mm below 2 kVA, 305 mm for 2-5 kVA, 610 mm above 5 kVA. SC-11''s typical figure matches only the 2-5 kVA band.'),
('SPT-VE-08', 'SPT-FA-21', 'agrees', 'Both require Level 2 or 3 pathway survivability for partial-evacuation voice systems. VE-08 adds the Level 2 / Level 3 definitions.'),
('SPT-WL-05', 'SPT-NW-01', 'agrees', 'Same PoE figures: 30 / 60 / 90 W at the PSE, 25.5 / 51 / 71.3 W at the PD. WL-05 adds Class 5 (45 / 40 W) and the Wi-Fi 7 AP note.'),
('SPT-NS-01', 'SPT-NW-07', 'refines', 'NW-07 requires firewall-separated ELV/OT networks. NS-01 grounds the same requirement in NCA ECC-2:2024.'),
('SPT-NS-05', 'SPT-NW-07', 'refines', 'Adds the NCA OTCC-1:2022 OT requirements: zones by level, traffic through choke points, a DMZ between corporate and OT.'),
('SPT-SI-01', 'SPT-AC-03', 'refines', 'AC-03 requires the fire alarm to release egress locks through a hard-wired relay. SI-01 adds that the listed relay sits within 1 m (3 ft) of the controlled device; SI-02 adds that the FACP-to-relay wiring is monitored.'),
('SPT-NC-03', 'SPT-LP-29', 'agrees', 'LP-29 (MOH practice) calls for over-door corridor flashers; NC-03 (HTM 08-03) states the same over-door lamp at each calling location.')
  ) as t(from_code, to_code, kind, note)
  join public.engineering_rules a
    on a.organization_id = p_organization_id and a.rule_code = t.from_code
  join public.engineering_rules b
    on b.organization_id = p_organization_id and b.rule_code = t.to_code
  on conflict (from_rule_id, to_rule_id) do nothing;
  get diagnostics v_loaded = row_count;
  return v_loaded;
end $fn$;

-- ---------------------------------------------------------------------------
-- 4. Apply to organizations that already exist
-- ---------------------------------------------------------------------------
do $$
declare o record; n_r integer; n_i integer; n_rel integer;
begin
  for o in select id, name from organizations loop
    n_r := seed_spt_researched_rules(o.id);
    n_i := seed_spt_interfaces(o.id);
    n_rel := register_spt_researched_relationships(o.id);
    raise notice 'Researched rules for % (%): % rule version(s), % interface(s), % relationship(s) added, all unapproved',
      o.name, o.id, n_r, n_i, n_rel;
  end loop;
end $$;
