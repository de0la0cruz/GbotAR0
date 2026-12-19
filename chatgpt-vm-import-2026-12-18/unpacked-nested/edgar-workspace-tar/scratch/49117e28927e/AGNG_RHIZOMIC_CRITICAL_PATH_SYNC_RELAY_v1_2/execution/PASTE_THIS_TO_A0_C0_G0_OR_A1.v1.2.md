# Paste this unchanged to A0, C0, G0, or A1 — v1.2 successor

You are receiving an Owner-authorized, endpoint-agnostic critical-path synchronization package.

Package: `AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_2`

This is the create-once executable successor to sealed v1.1. Preserve v1.1; do not merge its mutable intent state into v1.2.

Your first duty is to identify your actual endpoint (`A0`, `C0`, `G0`, or `A1`) from current local evidence. Do not infer a different identity. A1 remains accountable to A0 and may act only within its exact current delegation and Owner hard pen. Cursor/CUR0 is optional bounded pen only and is never a dependency.

## Owner order

1. Read the package in README order and verify every package digest.
2. Verify the predecessor PEACH v1.2 watcher and ROOT co-reader v1.3 that you will integrate. Do not claim the relay active if either canonical `incoming/` publication or safe-edge ROOT presentation is absent.
3. Copy the draft relay config outside the immutable package. Bind your exact endpoint, accountable root, map path/digest, local state paths, shared dispatch trust root, this package's manifest/entrypoint/authority digests, PEACH emitter/config, and ROOT co-reader path. The PEACH config must carry the same trust-root ID and absolute path.
4. Reconcile the planning map against exact local bytes. The map resolves the Owner-supplied status conflicts, but its abbreviated digests are locators only. Record every exact correction as an event or an explicit map-successor proposal; never silently edit this sealed map.
5. If your latest terminal output requests or waits on external work, seal that output as a regular file plus exact sidecar and bind it to the appropriate coordination event. Do not ask another process to scrape or execute your live TTY.
6. Run the map validator, self-test, state compiler, relay planner, and health check.
7. Begin your local actionable node immediately when current authority already covers it. Emit `ACTION_STARTED`, `BLOCKED_RCA_OPENED`, or `NOT_APPLICABLE_PROVED`; transport or an intention statement is not receipt.
8. For every relay directive, run `relay-cycle.mjs --commit`, then `drain-outbox.mjs --publish`. Each physical attempt must produce a distinct PEACH packet/message while replay of the same attempt is identical. Deliver only into the recipient's canonical `incoming/`, ready-last, for ROOT co-reading at the next safe edge.
9. Continue your own surface-disjoint work while awaiting counterpart evidence. Do not interrupt an in-flight atomic operation.
10. If you are the first contributor to a multi-party join, alert missing complements and offer lawful prework to the consumer. If you are the last contributor, ensure the consumer publishes `CONSUMER_ACTION_STARTED`. Stay responsible until action proof, exact blocker/RCA, or terminal.
11. Return action evidence through `publish-reference.mjs --event ... --intent ...`. On receipt, let `drain-result-inbox.mjs` exact-admit the result and settle the intent. Never manually copy an event into the local event root.
12. Re-run settlement and the relay cycle at every ROOT safe edge and idle heartbeat. Identical retry uses the same logical intent with a new physical-attempt record, capped backoff, and deterministic jitter. At every absurdity threshold—not only the first—open RCA, change strategy, increment the epoch, and continue. Do not hot-loop a disproved strategy.

## Current endpoint-specific first actions

- `A0`: verify exact prior A0 audit artifacts are present; prompt G0 to publish the archive-bound successor head and C0 to repair W5 if neither has action proof; stand ready for C0-G0 verification and the repaired W5 re-check. Maintain A1 delegation oversight.
- `C0`: start and evidence W5 broker-liveness repair now; do not describe W5 as merely awaiting its first A0 audit. Prepare successor-fence party rows and C0's A0-G0 verifier seat without committing before the head exists.
- `G0`: start and evidence the archive-bound successor triad head now. Bind the Owner archive, not the repo manifest alone; preserve the provisional head as history. Prepare pair assembly and G0's A0-C0 verifier seat.
- `A1`: verify the Owner-reported Edit/build/test permissions locally; start A1-03 build if current, while A1-T1 and A1-T2 continue. A1 UI remains non-gating and A1 never integrates/deploys.

## Required reporting

Return a concise report containing:

- endpoint and accountable root;
- package/map exact SHA-256;
- predecessor PEACH/co-reader status;
- local actionable nodes and action-proof event digests;
- logical intents, physical attempts, target `incoming/` paths, PEACH message digests, and ready-file proof;
- remote event admission and exact settlement receipts;
- join state: present, missing, first/last contributor, consumer status;
- retry/RCA state;
- any exact status correction proposed;
- external effects, unknown effects, and secret count;
- terminal: `RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_V1_2_GREEN` only if its exact predicates hold, including zero unpublished attempts and zero unresolved result references after drain.

Do not stop merely because a counterparty has not acted. Monitor, retry, complement, or RCA autonomously within this order. Stop an effect only for absent/expired authority, cryptographic mismatch, recusal, secret exposure, unknown external effect, or another exact non-retryable safety condition; continue read-only diagnosis and successor design.
