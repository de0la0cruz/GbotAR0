# AGNG triad canonicalization and Cursor hard-pen realignment

This is the executable governance-successor package for removing Cursor (`CUR0`, `CUR1`, and later Cursor instances) from every required autonomy, custody, handshake, quorum, PEACH, blockchain, and cloud-deployment gate.

The current canonical autonomous/custodial roots are:

- `A0` — Claude root; independent audit and Owner-facing verification.
- `C0` — Codex root; source, chain, bridge, and application integration.
- `G0` — Grok root; main operative/external-function root, provider operations, and production deployment.

The current canonical root-pair set is exactly `A0-C0`, `A0-G0`, and `C0-G0`. Cursor is an optional `BOUNDED_HARD_PEN`, not a fourth root.

## What this package does

It provides:

1. the Owner's explicit role and supersession decision;
2. a model-agnostic prompt for A0, C0, G0, their admitted children, and Cursor itself;
3. a wave-by-wave migration and green-lighting work order;
4. exact machine-readable role, quorum, PEACH, blockchain, and cloud rules;
5. a historical-package supersession registry and surface migration matrix;
6. a read-only Cursor-dependency scanner;
7. a PEACH `incoming/` publisher for triad notices and optional nonblocking Cursor notice;
8. schemas, fixtures, self-tests, strict package verification, and deterministic packaging.

## What it does not do merely by existing

It does not edit a target repository, rewrite historical sealed evidence, deploy a blockchain, mutate Netlify or Supabase, install a watcher, grant credentials, create custody, or claim that a live gate is green. Those effects occur only when an admitted executor runs the named waves against the real project and seals the required readbacks.

## Mandatory read order

1. `OWNER_TRIAD_CANONICALIZATION_AND_CURSOR_REALIGNMENT_AUTHORIZATION.v1.md`
2. `TRIAD_CANONICAL_CONSTITUTION.v1.md`
3. `execution/PASTE_THIS_TO_ANY_MODEL.v1.md`
4. `execution/TRIAD_REALIGNMENT_WAVES.v1.md`
5. `execution/TRIAD_REALIGNMENT_MACHINE_ORDER.v1.json`
6. `migration/HISTORICAL_PACKAGE_SUPERSESSION_REGISTRY.v1.json`
7. `migration/CURSOR_SURFACE_MIGRATION_MATRIX.v1.json`
8. `research/RESEARCH_BASIS.v1.md`
9. schemas, templates, tools, and verification evidence
10. `PACKAGE_MANIFEST.v1.json`

## Quick verification

```sh
node bin/verify-package.mjs --package-root .
```

## Applying it to a project

Give the exact text in `execution/PASTE_THIS_TO_ANY_MODEL.v1.md` to A0, C0, G0, or Cursor. The executor must discover its role from evidence, run only its allowed lane, and continue wave succession without waiting for Cursor.

The dependency scanner is read-only:

```sh
node bin/audit-cursor-dependencies.mjs \
  --target-root /absolute/path/to/project \
  --report /absolute/path/to/CURSOR_DEPENDENCY_AUDIT.v1.json
```

The PEACH publisher writes small referential envelopes to the recipient's `incoming/` directory. It does not execute the referenced work order:

```sh
node bin/emit-triad-realignment-peach.mjs \
  --agng-root /absolute/path/to/project/.agng \
  --sender C0 \
  --recipients A0,C0,G0 \
  --package-root /absolute/path/to/this/package
```

Add `--notify-cursor` only to send Cursor an optional nonblocking role notice. Cursor delivery or acknowledgment is never a prerequisite for progress.

## Terminal

The target migration is complete only at:

`TRIAD_CANONICAL_CURRENT_CURSOR_NONESSENTIAL_GREEN`

That terminal requires a clean current-authority dependency audit, three current root receipts for high-impact triad gates, preservation of direct Owner gates where applicable, exact blockchain/cloud readbacks, and zero hidden Cursor dependencies.
