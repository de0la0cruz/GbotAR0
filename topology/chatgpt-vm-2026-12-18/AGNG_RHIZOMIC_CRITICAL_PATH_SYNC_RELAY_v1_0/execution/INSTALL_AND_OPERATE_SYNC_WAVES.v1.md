# Installation and operation waves

## Wave 0 — verify and freeze inputs

1. Verify this package manifest and sidecars.
2. Verify the current PEACH v1.2 watcher package and ROOT co-reader v1.3 package independently.
3. Verify the local PEACH endpoint's handshake/custody or delegated-child gate is current. If it is not, transport remains fail-closed; do not fabricate it.
4. Hash the map and bind that exact digest into a local config copy.

Pass: strict JSON, no duplicate keys, no nulls where forbidden, sidecars exact, no secret material, Cursor required count zero.

## Wave 1 — local state and config

Create endpoint-local directories outside the package:

```text
.agng/state/<endpoint>/rhizomic-sync-v1/
  events/
  intents/
  compiled.current.json
.agng/ledger-backlog/<endpoint>/rhizomic-sync-v1.jsonl
```

Copy `templates/RHIZOMIC_RELAY_CONFIG.draft.json`, fill exact absolute paths, replace the map digest placeholder, and choose `TEST_ONLY`. Validate it by running `compile-state.mjs`.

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
4. At attempt seven, confirm `RCA_STRATEGY_CHANGE_REQUIRED` and a new strategy epoch.
5. Confirm a non-retryable blocker suppresses blind retry and requests a lawful successor.

## Wave 5 — PEACH and ROOT adapter bind

For every committed relay intent:

1. render a PEACH v1.2 referential envelope using the current local watcher config;
2. keep message effect `READ_ONLY_AUDIT_OR_QUERY` and external effect maximum zero—the target relies on its own existing work order for substantive action;
3. publish with the admitted v1.2 emitter into the exact peer `incoming/`, ready-last;
4. record `PUBLISHED` with PEACH digest and destination;
5. require v1.3 ROOT co-reader safe-edge presentation;
6. record `ROOT_AWARE` only from its digest-bound acknowledgment;
7. keep relaying until semantic action proof arrives.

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
node bin/health.mjs --config "$CONFIG"
```

The PEACH adapter publishes newly committed intents. Successful counterpart events satisfy them. Event history and ledger backlog remain append-only until the blockchain ledger adapter can anchor their hashes after launch.

## Wave 8 — map revision

A map revision is required when nodes, joins, authorities, verifier seats, production gates, or exact status truth change. It must:

1. preserve the prior map by digest;
2. cite the exact receipts that changed status;
3. increment schema/map revision;
4. reject events from the old map for new effects unless explicitly migrated;
5. never reintroduce Cursor/CUR0 as a required dependency without a new Owner decision.

