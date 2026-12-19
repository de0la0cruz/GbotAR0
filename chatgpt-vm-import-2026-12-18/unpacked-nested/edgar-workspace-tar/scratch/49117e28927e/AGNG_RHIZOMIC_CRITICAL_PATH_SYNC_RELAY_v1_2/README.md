# AGNG rhizomic critical-path synchronization relay v1.2

This create-once successor gives `A0`, `C0`, `G0`, and the delegated child `A1` one evidence-bound critical-path map and an executable cross-domain coordination loop.

> Transport is delivery. ROOT awareness is awareness. A request is semantically received only when exact evidence proves action started, an exact blocker/RCA opened, or non-applicability was proved.

v1.2 preserves the sealed v1.1 package and adds three operational guarantees:

- every physical retry is a distinct PEACH nudge while replay of the same attempt is byte-identical;
- an immutable-attempt transactional outbox recovers publication after restart;
- a canonical-incoming result drain exact-admits replies and settles local intents without waiting for a manual paste.

The delivered `agng-workflow-sync-package.zip` is bound as reviewed design provenance. Its useful retry/correlation/outbox patterns are implemented here; its broad authority, recency, coarse join, and coordination-terminal RCA interpretations are explicitly rejected.

## Current reconciled spine

- A0's triad Wave-1 audit is discharged.
- G0's Owner-archive-bound successor triad head is the next triad action.
- Fork-A W5 is `REPAIR_REQUIRED` at C0.
- Wave-3 verifier seats: G0 verifies A0-C0; C0 verifies A0-G0; A0 verifies C0-G0.
- A1 is accountable to A0 and remains non-gating to production.
- Cursor/CUR0 is an optional bounded pen with required dependency count zero.

## Mandatory read order

1. `00_SUCCESSOR_LINEAGE_AND_MIGRATION.v1.2.md`
2. `inputs/DELIVERED_WORKFLOW_SYNC_PACKAGE_PROVENANCE.v1.2.json`
3. `inputs/DELIVERED_WORKFLOW_SYNC_PACKAGE_ADOPTION_REPORT.v1.2.md`
4. `OWNER_EXECUTIVE_RHIZOMIC_AUTONOMY_AUTHORIZATION.v1.md`
5. `RHIZOMIC_SYNC_AND_ACTION_PROOF_CONSTITUTION.v1.md`
6. `protocol/RHIZOMIC_EVIDENCE_STATE_MACHINE.v1.2.json`
7. `protocol/EVIDENCE_PRECEDENCE_AND_CONFLICT.v1.2.md`
8. `protocol/TRANSACTIONAL_OUTBOX_AND_RESULT_DRAIN.v1.2.md`
9. `maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.md` and `.json`
10. `execution/PASTE_THIS_TO_A0_C0_G0_OR_A1.v1.2.md`
11. `execution/INSTALL_AND_OPERATE_SYNC_WAVES.v1.2.md`
12. `execution/RHIZOMIC_SYNC_MACHINE_ORDER.v1.2.json`
13. research, contracts, templates, tools, and verification evidence
14. `PACKAGE_MANIFEST.v1.2.json`

## Verify and test

```sh
node bin/verify-package.mjs --package-root .
node bin/self-test.mjs
node bin/validate-map.mjs --map maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.json
```

## Runtime loop

```sh
node bin/relay-cycle.mjs --config "$CONFIG" --commit
node bin/drain-outbox.mjs --config "$CONFIG" --publish
node bin/drain-result-inbox.mjs --config "$CONFIG" --incoming "$CANONICAL_INCOMING"
node bin/settle-intents.mjs --config "$CONFIG"
node bin/health.mjs --config "$CONFIG"
```

Run under the existing bounded watcher/supervisor cadence. Do not busy-loop. The outbox and result drain are restart-safe scans, not process-local queues.

## Terminal

`RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_V1_2_GREEN` requires:

- zero due actionable requests without exact action/blocker/not-applicable evidence;
- zero join-ready sets without consumer-action proof;
- distinct immutable delivery attempts and byte-identical same-attempt replay;
- zero unpublished committed attempts after outbox drain;
- exact result admission and durable settlement;
- repeated lawful RCA strategy epochs rather than silent abandonment;
- typed evidence precedence and zero unresolved authoritative conflicts;
- Cursor/CUR0 required dependency count zero;
- no secrets, unknown effects, authority expansion, custody minting, or production deployment effect.
