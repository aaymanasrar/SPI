-- 0033_provision_organization
--
-- THE DEFECT. Every library migration (0015-0032) seeds its rules, interfaces,
-- relationships, catalogue and calculator bindings with
--     for o in select id from organizations loop ... end loop;
-- so it reaches only the organizations that exist WHEN THAT MIGRATION RUNS.
-- The documented setup order is the opposite: apply migrations, then create
-- the organization (scripts/seed-dev-user.mjs). An organization created that
-- way gets 0 rules, 0 interfaces and an empty catalogue, and nothing reports
-- it. That is exactly the state the live project was found in.
--
-- THE FIX. One function, provision_organization(org), calls every seeder in
-- the order the migrations call them, and an AFTER INSERT trigger on
-- organizations runs it, so an organization cannot exist without its library.
-- Organizations that already exist are provisioned once at the end of this
-- file. Every seeder is idempotent (each skips what it has already written),
-- so re-running is safe and adds nothing.
--
-- Nothing here approves anything: every seeded rule version stays draft, and
-- the approval gates (tests, conflicts, scope) are untouched.
--
-- A FUTURE LIBRARY MIGRATION must add its seeder calls to this function (with
-- create or replace) as well as running its own loop, or new organizations
-- will miss its rules again.

create or replace function provision_organization(p_organization_id uuid)
returns jsonb
language plpgsql
set search_path = public, pg_temp
as $$
declare
  before_rules integer;
  before_ifaces integer;
  before_rels integer;
  before_products integer;
begin
  select count(*) into before_rules from engineering_rules where organization_id = p_organization_id;
  select count(*) into before_ifaces from interface_library where organization_id = p_organization_id;
  select count(*) into before_rels from rule_relationships where organization_id = p_organization_id;
  select count(*) into before_products from product_models pm join products p on p.id = pm.product_id join manufacturers m on m.id = p.manufacturer_id where m.organization_id = p_organization_id;

  -- 0015 / 0016: ELV installation rules, their tests, TIA-568-B verification, KSA CCTV
  perform seed_elv_installation_rules(p_organization_id);
  perform seed_elv_installation_rule_tests(p_organization_id);
  perform apply_tia568b_verification(p_organization_id);
  perform seed_elv_installation_rules_v2(p_organization_id);
  perform seed_elv_installation_rule_tests_v2(p_organization_id);
  -- 0017: SPT engineering rules library
  perform seed_spt_library(p_organization_id);
  perform register_spt_library_relationships(p_organization_id);
  perform seed_spt_precedence_policy(p_organization_id);
  -- 0018: Saudi project practice
  perform seed_saudi_practice(p_organization_id);
  perform register_saudi_practice_relationships(p_organization_id);
  -- 0019 / 0020-0021 / 0022: calculator bindings and Siemens catalogue
  perform bind_calculators(p_organization_id);
  perform seed_siemens_catalogue(p_organization_id);
  perform bind_new_calculators(p_organization_id);
  -- 0031: researched rules and interfaces
  perform seed_spt_researched_rules(p_organization_id);
  perform seed_spt_interfaces(p_organization_id);
  perform register_spt_researched_relationships(p_organization_id);
  -- 0032: gap rules, three new systems' rules
  perform seed_spt_gap_rules(p_organization_id);
  perform seed_spt_gap_interfaces(p_organization_id);
  perform register_spt_gap_relationships(p_organization_id);

  return jsonb_build_object(
    'rules_added',         (select count(*) from engineering_rules  where organization_id = p_organization_id) - before_rules,
    'interfaces_added',    (select count(*) from interface_library  where organization_id = p_organization_id) - before_ifaces,
    'relationships_added', (select count(*) from rule_relationships where organization_id = p_organization_id) - before_rels,
    'product_models_added',      (select count(*) from product_models pm join products p on p.id = pm.product_id join manufacturers m on m.id = p.manufacturer_id where m.organization_id = p_organization_id) - before_products
  );
end $$;

comment on function provision_organization(uuid) is
  'Seeds the full engineering library (rules, tests, relationships, interfaces, catalogue, calculator bindings) for one organization. Idempotent. Runs automatically on insert into organizations (trg_organizations_provision). Approves nothing.';

create or replace function trg_provision_organization()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
  perform provision_organization(new.id);
  return null;
end $$;

drop trigger if exists trg_organizations_provision on organizations;
create trigger trg_organizations_provision
  after insert on organizations
  for each row execute function trg_provision_organization();

do $$
declare o record; r jsonb;
begin
  for o in select id, name from organizations loop
    r := provision_organization(o.id);
    raise notice 'Provisioned % (%): %', o.name, o.id, r;
  end loop;
end $$;
