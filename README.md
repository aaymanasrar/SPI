# SmartPage Intelligence

Pre-sales engineering platform for SmartPage Technology Arabia's ELV, ICT, fire
and power work. It reads drawings, specs and client BOQs and checks them against
a sourced rules library. It sizes equipment with deterministic calculators and
writes the BOQ, review workbook and marked-up DXF an engineer then signs off.

The design is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). The rule that
governs everything: no engineering value without a source. Every rule cites its
document, every default is reported as an assumption, and nothing is approved
automatically.

## Layout

| Path | What it is |
|---|---|
| `src/` | Next.js 16 app (App Router, server actions). Read `node_modules/next/dist/docs/` before changing Next code; see `AGENTS.md` |
| `supabase/migrations/` | The schema, RLS, approval gates and the seeded rules library, as numbered SQL |
| `engines/` | Python craft engines (DXF, IFC, PDF, Word, Excel, review), an HTTP service on loopback |
| `calc_engine/` | Deterministic calculators the rules bind to (battery, UPS, PoE, storage, voltage drop, cable sizing…) |
| `knowledge/` | Source documents and research behind every rule |
| `simulator/`, `viewer/` | The 3D building viewer and its generator |
| `scripts/` | Migration, RLS, licence and tenant-isolation checks; dev seeding |

## Setup

```bash
npm install
cp .env.example .env              # fill DATABASE_URL (direct, port 5432) and the SUPABASE_* keys
./scripts/migrate.sh              # applies every migration in order
node scripts/seed-dev-user.mjs    # creates the organization and a sign-in
cd engines && python -m venv .venv && .venv/bin/pip install -e ".[dev]" && cd ..
npm run dev
```

The order does not matter for the rules library. Since migration 0033, creating
an organization seeds it with the full library: rules, tests, relationships,
interfaces, catalogue and calculator bindings. Before 0033, an organization
created after the migrations got none of it.

Every seeded rule starts as a **draft**. A rule reaches `approved` only after an
engineer approves it, it has passing tests, and it has no unresolved conflict.

## Checks

```bash
npm test                                          # typecheck, lint, policy checks, engine + calc_engine tests
npm run build
./scripts/check-rls "$DATABASE_URL"               # every table has RLS, every view is security_invoker
bash scripts/tests/tenant-isolation.test.sh "$DATABASE_URL"
```
