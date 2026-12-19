# Installation and operation waves v1.2

## Wave 0 — verify and freeze inputs

1. Verify this package manifest and sidecars.
2. Verify the current PEACH v1.2 watcher package and ROOT co-reader v1.3 package independently.
3. Verify the local PEACH endpoint's handshake/custody or delegated-child gate is current. If it is not, transport remains fail-closed; do not fabricate it.
4. Hash the map and bind that exact digest into a local config copy.

Pass: strict JSON, no duplicate keys, no nulls where forbidden, sidecars exact, no secret material, Cursor required count zero.

## Wave 1 — local state and config

Create endpoint-local directories outside the package:

```text
.agng/state/<endpoint>/rhizomic-sync-v1-2/
  events/
  intents/logical/
  intents/attempts/
  intents/state/
  intents/publications/
  admissions/
  compiled.current.json
.agng/ledger-backlog/<endpoint>/rhizomic-sync-v1-2.jsonl
```

Copy `templates/RHIZOMIC_RELAY_CONFIG.draft.json`, fill exact absolute paths, replace the map/package/entrypoint/authority digests, and choose `TEST_ONLY`. The dispatch directory and the sealed source package must both be beneath the exact shared trust root configured under the same ID in PEACH v1.2. Validate the config by running `compile-state.mjs`.

The same verified event may be replicated to each endpoint, but event identity and bytes must remain identical. Never write peer state directories.

## Wave 2 — action-proof canary

Use a no-effect canary node in an isolated test state:

1. create `PUBLISHED` and show it does not satisfy semantic receipt;
2. create `ROOT_AWARE` and show it still does not satisfy semantic receipt;
3. create `ACTION_STARTED` with an exact subject/readback and show it does;
4. redeliver the same event and prove create-once identity;
5. change parameters under the same idempotency key and prove rejection.

## Wave 3 — join canary

Exercise an `INCREMENTAL_ALL_OF` join:

1. first contributor commits;
2. planner emits complement and partial-prework directives;
3. consumer may start prework but cannot emit final integration;
4. last contributor commits;
5. planner emits join-ready directive;
6. consumer starts, integrates, and reaches terminal;
7. compiler proves no missing contributions.

## Wave 4 — retry and RCA canary

1. Run the same due relay repeatedly at simulated due times.
2. Confirm one stable semantic intent per strategy epoch.
3. Confirm delay rises exponentially, is capped, and includes deterministic jitter.
4. On the seventh unchanged attempt under the production default, confirm `RCA_STRATEGY_CHANGE_REQUIRED` and a new strategy epoch.
5. Confirm a non-retryable blocker suppresses blind retry and requests a lawful successor.
6. Confirm at least one further unchanged threshold advances a second time; RCA is not a one-time epoch.

## Wave 5 — PEACH and ROOT adapter bind

For every committed relay intent:

1. run `relay-cycle.mjs --commit`; this atomically creates one stable logical intent and one immutable physical-attempt record;
2. run `drain-outbox.mjs --publish`; it discovers every committed attempt lacking an exact publication receipt and publishes it through PEACH v1.2;
3. prove two different physical attempts have different packet/message/idempotency digests while replaying either one is byte-identical;
4. keep message effect `READ_ONLY_AUDIT_OR_QUERY` and external effect maximum zero—the target relies on its own existing work order for substantive action;
5. publish into the exact peer `incoming/`, ready-last; record `PUBLISHED`; require ROOT safe-edge presentation; record `ROOT_AWARE` only from exact acknowledgment;
6. the target records its event with `record-event.mjs --intent <exact-intent>` and returns it with `publish-reference.mjs --event <event> --intent <intent>`;
7. the requester runs `drain-result-inbox.mjs --incoming <canonical-incoming>`; exact admission invokes settlement;
8. restart after attempt commit but before publication and prove the outbox finds and publishes the attempt;
9. restart after result arrival and prove result drain admits it once and settles durably;
10. keep relaying only while no exact satisfying event is admitted.

Pass: canonical incoming path, non-empty ready, no flat-inbox-only delivery, no message command execution, no silent self-promotion.

## Wave 6 — current map activation

Switch config to `ACTIVE_CURRENT` only after Waves 0-5 pass. Then execute current actions:

- A0 monitors G0 successor-head and C0 W5 action proof.
- G0 publishes the exact Owner-archive-bound successor head.
- C0 repairs W5 liveness.
- A1 executes its non-gating UI lane inside its current hard pen.

At each emitted contribution, compile join state and apply first/intermediate/last contributor duties.

## Wave 7 — continuous operation

At every mandatory ROOT safe edge:

```sh
node bin/compile-state.mjs --config "$CONFIG"
node bin/plan-relays.mjs --config "$CONFIG"
node bin/relay-cycle.mjs --config "$CONFIG" --commit
node bin/drain-outbox.mjs --config "$CONFIG" --publish
node bin/drain-result-inbox.mjs --config "$CONFIG" --incoming "$CANONICAL_INCOMING"
node bin/settle-intents.mjs --config "$CONFIG"
node bin/health.mjs --config "$CONFIG"
```

The loop is bounded and supervisor-driven, never a busy wait. Successful counterpart events settle the exact logical intent; transport receipts never do. Event history and ledger backlog remain append-only until the blockchain ledger adapter can anchor their hashes after launch.

## Wave 8 — map revision

A map revision is required when nodes, joins, authorities, verifier seats, production gates, or exact status truth change. It must:

1. preserve the prior map by digest;
2. cite the exact receipts that changed status;
3. increment schema/map revision;
4. reject events from the old map for new effects unless explicitly migrated;
5. never reintroduce Cursor/CUR0 as a required dependency without a new Owner decision.

## Wave 9 — v1.1 to v1.2 cutover and rollback

1. Stop the v1.1 relay loop; never share a mutable intent root across versions.
2. Preserve v1.1 package, archive, receipts, event history, intents, attempts, and packets by digest.
3. Re-admit only strictly valid, resolvable v1.1 events; regenerate unsatisfied logical intents and all physical attempts in v1.2.
4. Start v1.2 in `TEST_ONLY`, execute attempt → outbox → PEACH → reply → result drain → settlement across two endpoints, and restart both sides.
5. Move the endpoint pointer to `ACTIVE_CURRENT` only after the restart state has the same exact intent/event high water.
6. Roll back by stopping v1.2 and restoring the prior v1.1 executable pointer; never rewrite either version's events, attempts, packets, or receipts.
