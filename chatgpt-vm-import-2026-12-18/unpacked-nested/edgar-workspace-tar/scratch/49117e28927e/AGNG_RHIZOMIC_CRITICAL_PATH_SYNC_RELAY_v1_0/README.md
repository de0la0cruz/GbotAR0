# AGNG rhizomic critical-path synchronization relay v1.0

This package gives `A0`, `C0`, `G0`, and the currently delegated child `A1` one shared, evidence-bound critical-path map and one autonomous rule for crossing domain boundaries:

> A delivery is transport. A ROOT-aware acknowledgment is awareness. Work is semantically received only when the addressed executor publishes evidence that it started the action, opened an exact blocker/RCA, or proved the action inapplicable.

The package succeeds the notification layer in `AGNG_TRIAD_PEACH_ROOT_COREADER_v1_3`. It does not replace PEACH v1.2 transport, ROOT safe-edge co-reading, or the authority in a referenced work order. It closes the next gap: delivery, complement coordination, join assembly, evidence of action, bounded retry pressure, and strategy-changing RCA.

## Current reconciled spine

- A0's triad Wave-1 audit is already discharged; it is not a pending dependency.
- G0's archive-bound successor triad head is the next triad action.
- Fork-A W5 is `REPAIR_REQUIRED` at C0, not merely awaiting its first A0 audit.
- Wave-3 verifier seats are exact: G0 verifies A0-C0, C0 verifies A0-G0, and A0 verifies C0-G0.
- A1's UI lane is active under its Owner hard pen but remains non-gating to the production spine.
- Cursor/CUR0 is optional bounded hard pen only and has required dependency count zero.

The authoritative planning snapshot is `maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.json`. Abbreviated digests in the Owner-supplied status are locators only; an executor must resolve and verify exact bytes before any effect.

## Mandatory read order

1. `OWNER_EXECUTIVE_RHIZOMIC_AUTONOMY_AUTHORIZATION.v1.md`
2. `RHIZOMIC_SYNC_AND_ACTION_PROOF_CONSTITUTION.v1.md`
3. `maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.md`
4. `maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.json`
5. `execution/PASTE_THIS_TO_A0_C0_G0_OR_A1.v1.md`
6. `execution/INSTALL_AND_OPERATE_SYNC_WAVES.v1.md`
7. `execution/RHIZOMIC_SYNC_MACHINE_ORDER.v1.json`
8. `research/RESEARCH_AND_IMPLEMENTATION_BASIS.v1.md`
9. contracts, templates, tools, and tests
10. `PACKAGE_MANIFEST.v1.json`

## Verify and test

```sh
node bin/verify-package.mjs --package-root .
node bin/self-test.mjs
node bin/validate-map.mjs --map maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.json
```

Build a platform-independent deterministic USTAR/gzip delivery archive after verification:

```sh
node bin/build-deterministic-archive.mjs --package-root . --output ../AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_0.tar.gz
```

## Runtime tools

```text
record-event.mjs       append a create-once, digest-bound action/progress/blocker event
compile-state.mjs      compile node and join state from the immutable event history
plan-relays.mjs        calculate whom this endpoint must prompt, complement, or escalate
relay-cycle.mjs        create idempotent relay intents with backoff, jitter, and RCA epochs
health.mjs             detect silent delivery, stranded joins, conflicts, and stale progress
```

The relay writes intents. An installed PEACH v1.2 emitter publishes each intent referentially into the recipient's canonical `incoming/`; the v1.3 ROOT co-reader presents it at a safe edge. This package never executes a message-supplied command and never treats transport acceptance as a semantic outcome.

## Terminal

`RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_V1_GREEN` requires:

- zero delivered-but-unacted actionable requests past SLA;
- zero join-ready component sets without consumer action proof;
- every active join either progressing, exactly blocked with RCA, or terminal;
- stable idempotency keys across redelivery;
- retry storms impossible by capped exponential backoff plus deterministic jitter;
- permanent/authority failures fail closed into RCA instead of blind retry;
- Cursor/CUR0 required dependency count zero;
- no secret material and no authority expansion.
