# Agents Read First — Sector 13 A

Read `docs/NORMATIVE_ADDENDUM.md`, `config/routing-map.v1.0.json`, and the
active project-root instructions before taking any action.

This package is a parallel routing addendum. Do not modify, rebuild, or
rearchive the accepted Sector 13 v2 package. Do not infer acceptance from the
presence of these files.

The only permitted constitutional change is:

```text
new Sector 13 materialized generation artifacts
  -> GENERATIONS/RLDLOMLAN/<wave-set-id>/<run-id>/
```

Preserve the existing runtime root, stores, component locks, schemas, roles,
AEN custody, WRITE_FORWARD, source immutability, and noncanonical status.

Fail closed if the canonical project root is ambiguous, if the exact
case-sensitive `GENERATIONS` root conflicts with another generation root, if
the destination overlaps source/canon/runtime, or if any stage cannot produce
a digest-addressed artifact envelope.

Never print or route secrets, credentials, signing material, database
passwords, raw environment dumps, private keys, or G0 writer leases into the
generation surface.
