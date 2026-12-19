# OWNER → G0 AEND Production Upgrade and Real Canary Successor Work Order v1

**Issued:** 2026-08-08  
**Direct recipient:** G0 operative root, authenticated non-Cursor instance  
**Artifact class:** self-contained Owner successor steering and conditional effect authority  
**Operating mode:** `WRITE_FORWARD | AEND_4_TO_AEND_7 | EXISTING_HISTORY_ONLY | ONE_UPGRADE | ONE_REAL_CANARY | PORTAL_PARKED`

## 1. Controlling direct order

This is a direct authenticated Owner order to advance the existing canonical AEN/AEND chain from the sealed typed-transaction candidate to one real, committed, read-back AEN canary as quickly as the exact safety predicates permit.

It preserves every chain/genesis, history, signer-custody, secret, idempotency, private-perimeter, economic, no-blind-retry, and no-destructive-reset boundary. It supersedes only the prior dispatch that parked at the now-materialized production upgrade gate. It does not invalidate already-proven work, and it does not require PEACH injection, G0 acknowledgement, A1 acknowledgement, Cursor review, Netlify restoration, or another generic Owner authorization.

```text
MISSION_ID = AGNG_G0_AEND_PRODUCTION_UPGRADE_AND_REAL_CANARY_2026_08_08_V1
AUTHORITY_GENERATION = 1_FOR_THIS_SUCCESSOR_MISSION
CURRENT_MISSION_CUSTODIAN = AUTHENTICATED_G0_RECIPIENT
PRIMARY_CONE = CANONICAL_AEN_AEND_EXISTING_HISTORY
OPENING_TRUTH = AEND_4_TYPED_AEN_TRANSACTION_CANDIDATE_GREEN_PENDING_EXACT_RECONCILIATION
TARGET_TRUTH = AEND_7_REAL_LEDGER_WRITE_FINALIZED_READBACK_AND_RECOVERY_GREEN
RCA_REQUIRED_NOW = false
G0_UI_SOURCE_PEN = NONE
A1_UI_IS_PREDECESSOR = false
NETLIFY_CONE = PARKED
PUBLIC_NATIVE_RPC = false
PRINCIPAL_TRANSFER = false
PROVIDER_EFFECT = false
OLD_FROZEN_PACKET_EXECUTABLE = false
REPORTED_EFFECT_ID_DISPOSITION = PRESERVE_LOGICAL_ID_IF_ZERO_BOUNDARY_PROVEN
GENERIC_OWNER_REAUTHORIZATION_REQUIRED = false
OWNER_ACTION_BEFORE_POST_ACTIVATION_PACKET_FREEZE =
  NONE_UNLESS_SOURCE_PROVEN_UPGRADE_PLAN_TRANSACTION
  OR APPLICATION_AUTHORITY_SETTING_ACTION_IS_REQUIRED
```

G0 shall act, not return a plan:

1. reconcile the reported checkpoint and promote its sanitized evidence out of temporary storage;
2. dispose of the pre-activation canary packet truthfully;
3. run one production-shaped, non-signing upgrade rehearsal against an exact consistent state clone;
4. if and only if that rehearsal and the upgrade manifest pass, perform one controlled production activation on the same chain/genesis/history;
5. re-prove the affected AEND identity, security, runtime, signer, recovery, and private-perimeter predicates against the running candidate binary;
6. activate and verify the exact private relay;
7. freeze a fresh post-activation canary packet;
8. materialize the one exact signer/fee action if required; and
9. after that exact action is current, submit once and prove committed state, AppHash, readback, and recovery.

Do not stop at another recommendation, rehearsal-only report, active process, CheckTx response, transaction hash, or local query.

The authenticated message carrying this order is the Owner authority. The receiving G0 instance shall persist its exact bytes, channel provenance available to it, computed digest, and a local non-bearer admission receipt. Lack of an exportable platform event ID is not a blocker and must not cause a relay-envelope loop.

### 1.1 Parallel execution without a second command route

G0 retains the only production service, consensus-signer, relay-activation, and submission pens. It may immediately delegate noncolliding read-only or isolated work—current advisory resolution, upgrade-mechanism source inspection, clone-rehearsal verification, relay red-team, and receipt validation—to bounded sub-agents. Those agents return evidence to G0 and never acquire production credentials or mutate the runtime. No awareness acknowledgement or idle watcher is a gate.

### 1.2 Mission park, close, and revocation

```text
MISSION_PARK =
  EXACT_OWNER_UPGRADE_PLAN_TRANSACTION_ACTION_MATERIALIZED
  OR EXACT_OWNER_APPLICATION_AUTHORITY_ACTION_MATERIALIZED
  OR EXACT_OWNER_WALLET_ACTION_MATERIALIZED
  OR EXACT_OWNER_FEE_FUNDING_ACTION_MATERIALIZED
  OR BLOCKED_EXACT_AEND_UPGRADE_GATE
  OR PARKED_UNKNOWN_RUNTIME_OR_ON_CHAIN_EFFECT

MISSION_CLOSE =
  (AEND_7_REAL_LEDGER_WRITE_FINALIZED_READBACK_AND_RECOVERY_GREEN
   AND NO_ACTIVE_PENDING_OR_UNKNOWN_AEND_EFFECT
   AND ALL_AEND_TARGET_PENS_RELEASED)
  OR AUTHENTICATED_OWNER_SUPERSESSION_OR_REVOCATION
```

At `MISSION_PARK`, release every active model lane and mutation pen except a dormant target quarantine required to prevent collision. Resume only on the named material event. At mission close or revocation, release no new mutation; an already-unknown effect remains read-only reconciliation work against its original identity and bytes.

## 2. Executive disposition of the reported checkpoint

Treat the latest G0 report as an evidence lead. Bind the exact local files, full hashes, source commit/tree, and current runtime before admitting any field. Truncated hashes and `/private/tmp` paths are not durable activation custody.

Reported candidate:

```text
Type URL      = agng.aen.d1a.v1.MsgRecordCanaryEffect
payload       = NO_PRINCIPAL_CONTENT_FREE_CANARY only
state         = agng-aen-d1a-state-v2 with v1→v2 load migration
event         = agng.aen.d1a.v1.CanaryEffectRecorded
query         = /aen/d1a/canary/effect/{effectId}
idempotency   = same effect+digest returns exact status;
                same effect+different digest hard-conflicts
candidate     = reported SHA-256 prefix 07670dbe…8b6f; not installed
production    = reported SHA-256 prefix 38cef1cc…5a50; still running
runtime       = chain agng-aen-devnet-1; loopback RPC 127.0.0.1:27657;
                reported height approximately 65,000
```

Reported edge truth:

```text
AEND_4 = CANDIDATE_GREEN, subject to exact seal reconciliation
REPORTED_SOURCE_STAGE = SOURCE_AND_ISOLATED_RELAY_TESTS_GREEN
AEND_5 = NOT_ADMITTED; PRODUCTION_CANDIDATE_AND_RELAY_NOT_ACTIVE
AEND_6 = NOT_ADMITTED
AEND_7 = NOT_ADMITTED; ZERO_SUBMISSIONS_REPORTED
MONOTONIC_AEND_STATE = AEND_4_TYPED_AEN_TRANSACTION_CANDIDATE_GREEN
```

The reported `AEND_6_PRODUCTION_CANARY_PACKET_FROZEN.v1.json` is not executable authority. It was frozen before the candidate binary, AppVersion 2, state-v2 migration, production relay, signer branch, current sequence, final gas/fee, timeout, and post-activation AppHash were current. It is therefore a pre-activation template, not an `AEND_6` packet.

If exact local evidence contradicts a reported field, quarantine only that dependency cone and continue every unaffected step. Never manufacture a full digest from a prefix or admit a temporary file merely because its filename is expected.

## 3. Authority and prohibitions

### 3.1 Conditionally authorized now

This direct order authorizes G0, without another generic prompt, to:

- inspect and bind nonsecret source, build, dependency, runtime, supervisor, listener, chain, genesis, state, public signer, fee, and sanitized custody metadata;
- promote sanitized manifests and receipts to the existing canonical durable control root;
- build or reconstitute the exact sealed candidate from its frozen source if the temporary binary is unavailable, only when the resulting full digest matches the admitted candidate seal;
- create one consistent, non-signing, non-networked production-state clone for upgrade rehearsal without copying or exposing private-key material;
- prepare the exact same-history activation manifest and rollback/forward-containment routes;
- gracefully stop, stage, activate, start, and if necessary contain the exact AEND service once at the admitted upgrade boundary;
- run the deterministic v1→v2 migration only through the source-proven upgrade mechanism and only after §5 passes;
- activate one private loopback relay after the running v2 binary is green;
- prepare a fresh post-activation no-principal, provider-free canary;
- deliver one exact Owner-wallet action when Branch B is the only remaining predicate; and
- after exact signer and native-fee authority are current, make one initial submission and reconcile it to a terminal result.

Every service stop/start, binary/config activation, relay activation, migration, signer-broker release, and transaction submission is a separate just-in-time effect with its own receipt, except that a source-proven indivisible candidate-start-plus-migration operation may use one atomic bundle receipt bound to both targets, one fence, and an explicit partial-failure/unknown state machine. Preparation never pre-consumes a later effect.

### 3.2 Still prohibited

This order does not authorize:

- a new or changed genesis, chain ID, canonical ledger, Arm B, state export into a replacement chain, or history erasure;
- `unsafe_reset_all`, validator-state reset, unsigned database surgery, unverified restore, or downgrade after the new binary has signed or committed a block;
- a second concurrently active instance of the consensus signer or application committer;
- use of the validator consensus key as application-transaction authority without an already-explicit separate custody contract;
- creation or enrollment of a new wallet, committer, recovery secret, or signing factor;
- private key, seed, mnemonic, signer secret, password, token, cookie, MFA material, raw signature, or signed transaction bytes entering agent/model context;
- public native RPC, public transaction service, generic REST/gRPC, arbitrary JSON-RPC, broadcast, debug, metrics, unsafe, or admin exposure;
- Netlify mutation, UI work, Supabase mutation, provider call/spend, archive write, principal transfer, or unrestricted product activation;
- blind retransmission, changed-byte retry, compensation, or a replacement effect while any prior result is unknown; or
- calling a process start, migration log, empty block, CheckTx code, transaction hash, or block inclusion without successful execution and state readback `AEND_7`.

## 4. First action: make the checkpoint durable and retire or quarantine the old packet

### 4.1 Durable checkpoint admission

From the existing canonical control root, or exactly one durable owner-only root if none exists, seal:

- full candidate source commit/tree, dirty-state digest, dependency locks, build command/toolchain, binary path and 64-hex SHA-256;
- full current production binary and service/unit digests;
- exact `AEND_4_TYPED_CANARY_CANDIDATE_SEAL`, upgrade-gate manifest, relay source/test seal, pre-activation packet, and parked receipt bytes/digests;
- current chain ID, full genesis SHA-256, home/data/config paths, public consensus signer identity, last-sign metadata, height, block hash, AppHash, AppVersion, and listeners; and
- the observation cutoff.

Bind the exact ABCI replay relation, not a simplistic equal-height assertion. At an SDK upgrade halt, the CometBFT block/state store may contain work beyond the application's last successful `Commit`; record the block-store, state-store, ABCI `Info`, WAL, and signer height/round/step separately and prove that the candidate's normal handshake/replay closes the source-expected gap. Never truncate, reset, or edit state merely to make the heights look equal.

Copy only sanitized receipts/manifests from `/private/tmp`; do not treat temporary storage as a recovery location. If the candidate binary itself is temporary or missing, rebuild from the exact sealed source and require a byte-identical full digest. A different digest is a successor candidate requiring focused revalidation; it may not inherit the old seal.

### 4.2 Pre-activation packet disposition

Before generating any new effect ID, prove exactly whether `aen-canary-prod-initial-20260807` crossed an effect-capable boundary:

```text
NO_OWNER_OR_COMMITTER_SIGNATURE
NO_SIGNED_BYTES
NO_OPAQUE_BROKER_OR_RELAY_RECORD
NO_JIT_SUBMISSION_RECEIPT_CONSUMED
NO_NODE_CALL
NO_MEMPOOL_OBSERVATION
NO_COMMITTED_EVENT_OR_STATE
```

If every predicate passes, retire only the stale transaction-envelope revision and reserve the logical effect ID:

```text
NONEXECUTABLE_PREACTIVATION_TEMPLATE_SUPERSEDED
LOGICAL_EFFECT_ID = aen-canary-prod-initial-20260807
LOGICAL_EFFECT_ID_STATUS = RESERVED_FOR_POST_ACTIVATION_SUCCESSOR_REVISION
STALE_TRANSACTION_ENVELOPE_REUSABLE = false
SUBMISSION_AUTHORITY = false
```

If the application-level payload and digest remain source-valid after activation, preserve them with that logical effect ID and rebuild only the runtime-dependent transaction envelope. If the application payload itself must change, retire that application revision and generate a successor ID only after the same zero-boundary proof. If any boundary is present or unknown, preserve the effect ID, packet, and any broker-held bytes under `QUARANTINED_PREACTIVATION_EFFECT_UNKNOWN`; generate no replacement and reconcile. Never regenerate an ID to escape ambiguity.

## 5. Clear the production upgrade gate once

### 5.1 Admit one exact upgrade mechanism

Classify the implementation from current source, not from its filename:

```text
UPGRADE_MECHANISM =
  SDK_X_UPGRADE_OR_EQUIVALENT_COORDINATED_HANDLER
  | SOURCE_PROVEN_CUSTOM_EXISTING_HISTORY_BOUNDARY
  | NO_SAFE_MECHANISM_BLOCKED
```

If the application uses Cosmos SDK `x/upgrade` or an equivalent source-bound handler, bind the unique plan/handler name, exact activation height, persisted version map, migration order, store loader, binary-switch mechanism, and evidence that the due handler runs exactly once.

For an SDK upgrade, bind the registered upgrade handler, module migration and `VersionMap` transition, any `StoreUpgrades`/upgrade store loader, applied-plan marker, and old-binary halt/new-binary resume behavior. If scheduling the required plan is itself an on-chain transaction and no exact accepted plan is already present, prepare that transaction from current state, display its proposer, authority, height, message, fee, expiry, and consequences through the trusted wallet surface, then park at `EXACT_OWNER_UPGRADE_PLAN_TRANSACTION_ACTION_MATERIALIZED`. A general service order cannot manufacture the plan transaction's signature or fee authority.

Before rehearsal or activation, source-resolve the application-canary authority state. Prefer an already-existing Owner-controlled application address or already-fenced dedicated committer. If an exact public address is already available and the authority must be introduced by the upgrade result, bind it in the deterministic migration/handler and expected state delta to avoid an unnecessary second consensus mutation. Otherwise admit `EMPTY_FAIL_CLOSED`: it does not block safe v2 runtime or private relay activation, but it blocks `AEND_6` until one exact authority-setting action is completed and read back from canonical state. If the source has no post-activation authority-setting path, exact address selection is a preactivation gate because otherwise this mission cannot reach `AEND_7` without a second upgrade. Never invent an address or delay an otherwise-safe fail-closed runtime merely to fill the field. Public-address selection exposes no private key and does not authorize a transaction signature.

If it uses a custom load migration, classify that migration further:

```text
LOAD_REPRESENTATION_ONLY =
  SAME_LAST_COMMITTED_HEIGHT
  AND SAME_LOGICAL_STATE
  AND SAME_LAST_COMMITTED_APPHASH

CONSENSUS_STATE_MIGRATION =
  DETERMINISTIC_SOURCE_SUPPORTED_BLOCK_OR_UPGRADE_HANDLER_REQUIRED
```

A load-time conversion may change storage representation only when it preserves the exact logical state and AppHash of the last committed height. If v1→v2 changes canonical state or AppHash, it must run deterministically through the source-supported consensus upgrade boundary; it may not occur as an unrecorded startup mutation.

Likewise, `ResponseInfo.app_version = 2` is not a free local label. Bind how the exact CometBFT/application versions coordinate that transition, the last header/version under the old binary, the first permitted header/version under the candidate, and the startup-handshake expectation. A handshake, height, AppHash, or application-version mismatch is a hard activation blocker.

If a required upgrade-plan transaction is signed, the raw signature/bytes must travel directly through the same class of typed non-observable broker required by §8–§9. Immediately before transmission, consume a distinct `AEND_UPGRADE_PLAN_SUBMISSION` receipt bound to the plan payload, public authority, signed-bytes digest, chain/genesis, account/sequence, gas/fee/timeout, private target, broker/fence, and exact reconciliation route. CheckTx is nonterminal; only canonical inclusion, execution code zero, exact persisted plan/applied marker, state readback, and the next-header AppHash proof release the binary upgrade. Timeout or ambiguity becomes unknown and prohibits resubmission or activation until reconciled.

If no source-proven mechanism satisfies these rules, return `BLOCKED_EXACT_AEND_UPGRADE_GATE` with the first falsified predicate. Do not improvise a binary swap, edit the database, change genesis, or create a new chain.

### 5.2 One production-shaped non-signing rehearsal

Perform exactly one rehearsal on an exact consistent clone of current production state at a bound height `H_R`. Use a database-native consistent snapshot, filesystem snapshot, or a graceful quiescent copy supported by the actual storage engine. A live byte-copy of an open database is inadmissible unless the engine explicitly guarantees consistency.

Freeze a `MIGRATION_RELEVANT_INPUT_PROJECTION_DIGEST` for `H_R`. Immediately before production mutation, recompute it against the final activation input. Normal height/AppHash advancement is admissible only when source proof shows it cannot change migration inputs or outputs at the selected boundary. Any migration-relevant state/config/version drift requires one focused rehearsal refresh on the new input; it does not authorize a second unchanged full-suite wave.

The isolated rehearsal must:

- bind the old binary, candidate binary, state clone, height, block hash, AppHash, AppVersion, chain ID, genesis digest, and clone digest;
- omit the production consensus private key and every application signing secret;
- disable P2P, public listeners, transaction broadcast, production supervisor hooks, and automatic service starts;
- prevent the rehearsal process from reaching the canonical production database;
- run only the admitted upgrade/migration path once;
- prove migration atomicity and deterministic output from the same input, plus applied-plan/`VersionMap` exactly-once enforcement and restart safety; do not require an unsafe second live execution merely to call the migration idempotent;
- prove the last committed height and pre-upgrade AppHash remain compatible with the source-declared mechanism;
- prove old D1A state, balances, validator identity, sequence/nonces, and prior queries remain exact;
- prove the new state-v2 schema/AppVersion behavior, canary type, event, query, duplicate/conflict invariant, and non-canary fail-closed behavior;
- prove the canary effect ID is absent before any real transaction;
- prove a restart/handshake on the migrated clone returns the exact expected height/AppHash/version; and
- prove the pre-signing rollback or forward-containment procedure on the isolated clone.

Reuse the sealed unit/integration results when source, dependencies, toolchain, and candidate digest are unchanged. Do not rerun the entire test universe for ceremony. A material digest change invalidates only its affected proof cone and requires focused tests plus a new candidate seal.

### 5.3 Upgrade-admission terminal

```text
UPGRADE_GATE_GREEN =
  FULL_CANDIDATE_AND_PRODUCTION_DIGESTS_BOUND
  AND CURRENT_APPLICABLE_SECURITY_ADVISORIES_GREEN
  AND EXACT_UPGRADE_MECHANISM_SOURCE_PROVEN
  AND PRODUCTION_SHAPED_REHEARSAL_PASS
  AND LAST_COMMITTED_HEIGHT_APPHASH_AND_HISTORY_PRESERVED
  AND MIGRATION_ATOMIC_DETERMINISTIC_EXACTLY_ONCE_AND_RESTART_SAFE
  AND APPVERSION_HANDSHAKE_AND_HEADER_TRANSITION_PROVEN
  AND ONE_SIGNER_AND_RECOVERY_FENCES_GREEN
  AND PRE_SIGNING_ROLLBACK_AND_POST_COMMIT_FORWARD_CONTAINMENT_BOUND
```

For CometBFT `v0.38`, reject `v0.38.20` or earlier; the Tachyon advisory has no effective workaround and is fixed in `v0.38.21`. At issuance, the signed current `v0.38` patch observed is `v0.38.25`. Recheck the exact candidate dependency graph and every newer applicable official advisory at the activation cutoff; do not change minor lines merely to obtain novelty.

## 6. One controlled production activation on existing history

### 6.1 Freeze the activation manifest

After `UPGRADE_GATE_GREEN`, freeze one immutable activation manifest containing:

```text
upgrade logical effect ID
exact source/tree/dependency/candidate binary digests
exact old binary, service unit, config, home, data, genesis, and chain digests
upgrade mechanism, unique plan/boundary, and expected old/new AppVersion behavior
last old-binary committed height H_U_OLD, block hash, AppHash, and validator set
public consensus signer identity and last-sign height/round/step metadata
application-canary authority state =
  EXACT_ADMITTED_PUBLIC_ADDRESS with deterministic source
  | EMPTY_FAIL_CLOSED
state-v1 input and state-v2 expected-output digests
durable recovery checkpoint and filesystem-durability receipt
supervisor pointer change and one-instance fencing
secret-scan receipt
startup/handshake/migration/continuity probes
pre-signing rollback boundary
post-signing forward-only containment route
```

Before the effect, run a fresh sanitized secret/credential scan bound to the order, source, binaries, manifests, config, and receipts. Raw matches never enter model-visible output; only pass/fail, opaque references, public metadata, and sanitized locations may be recorded.

### 6.2 Execute the activation

G0 shall:

1. acquire exclusive AEND service and consensus-signer custody and prove no competing unit, process, worker, auto-start path, or stale supervisor can launch;
2. select the source-supported upgrade boundary and let the old binary reach only its mechanism-defined final safe state—commonly committed height `U-1` before an `x/upgrade` halt at `U`; do not require or claim that the old binary committed the upgrade block;
3. record the final old-binary committed height `H_U_OLD`, block hash, AppHash, AppVersion, application state/version, and current last-sign metadata, including any signer-state advancement associated with reaching the boundary;
4. gracefully stop the old service and prove the old PID and every signer-capable duplicate are gone;
5. take one quiescent, ABCI-replay-consistent final data/recovery checkpoint without exposing signer-key bytes; record CometBFT block-store/state heights, ABCI `Info` height/AppHash, WAL boundary, and validator last-sign height/round/step separately; compare its migration-relevant input projection to rehearsal `H_R`, and if material input drift exists, run one focused non-signing rehearsal against a clone of this stopped checkpoint before any binary switch;
6. verify the staged candidate full digest and atomically change only the admitted binary/service pointer and required source-proven upgrade metadata;
7. start the candidate once under the same process user, home, data, config, chain, genesis, and consensus signer;
8. require the exact startup handshake and migration/upgrade handler to complete once;
9. prove one signer instance, monotonic last-sign state, and no conflicting vote or history branch;
10. prove the same chain/genesis, current candidate binary digest, expected state-v2 and AppVersion 2 transition, preserved prior state, private listeners, and supervisor stability; and
11. prove the source-matched upgrade header rule: for a consensus-state migration at block `U`, require the canonical `U+1` header to commit the post-`U` AppHash; for a representation-only migration that preserves AppHash, `Info`/handshake proves the unchanged committed hash and, if empty blocks are disabled and no intervening transaction exists, record `POST_UPGRADE_HEADER_COMMITMENT_PENDING_FIRST_NATURAL_BLOCK` and bind that expected hash into the canary packet/JIT receipt so the canary inclusion header must commit it before any canary execution credit; and
12. prove block production and application-state continuity under the configured policy without manufacturing an economic transaction.

Each stop, binary activation/migration, and start receives its own just-in-time receipt. When source proves that candidate start and migration are inseparable, use exactly one atomic start-plus-migration bundle receipt and classify its outcomes as `NO_START_NO_MIGRATION`, `STARTED_MIGRATION_NOT_WRITTEN`, `MIGRATION_WRITTEN_HANDSHAKE_INCOMPLETE`, `RUNNING_GREEN`, or `UNKNOWN`; never pretend one half passed independently. If a local failure occurs after a receipt is consumed but before the mutation boundary, close it only as `FAILED_BEFORE_TARGET_MUTATION_PROVEN`; otherwise classify the effect as unknown and reconcile.

### 6.3 Rollback and forward-only boundary

```text
BEFORE_ACTIVATION_BOUNDARY_AND_BEFORE_ANY_SIGNER_STATE_ADVANCE =
  OLD_BINARY_POINTER_MAY_BE_RESTORED_IF_BASELINE_STILL_MATCHES

AFTER_MIGRATION_WRITE_BUT_BEFORE_ANY_VOTE_SIGN_OR_COMMIT =
  RESTORE_ONLY_THE_EXACT_PREUPGRADE_CHECKPOINT
  AND ONLY_WITH_PROOF_NO_NEW_BLOCK_VOTE_COMMIT_OR_EXTERNAL_WRITE_OCCURRED

AFTER_SIGNER_STATE_ADVANCES_AT_OR_BEYOND_THE_ACTIVATION_BOUNDARY
OR AFTER_CANDIDATE_SIGNS_OR_COMMITS_ANY_BLOCK =
  NO_OLD_BINARY_DOWNGRADE
  NO_PREUPGRADE_STATE_RESTORE
  HALT_OR_CONTAIN_AND_FORWARD_FIX_ONLY
```

Never combine old application state with new CometBFT state, or new application state with regressed `priv_validator_state`. An unknown signing, migration, or commit boundary freezes the runtime target for reconciliation; it never authorizes a second activation attempt.

Absence of a committed upgrade block is not rollback proof when consensus signer height/round/step or the CometBFT replay boundary advanced. The current signer state and source-supported handshake/replay relation control; never restore a lower signer state or truncate CometBFT history to fit an older application snapshot.

### 6.4 Re-prove `AEND_1` through `AEND_3`

Against the running candidate, bind and pass:

- exact source, candidate binary, dependency, config, home/data, chain, full genesis, address codecs, EVM-if-enabled, fee rules, and listener identity;
- the exact application-canary authority state. An admitted public address must be distinct from the consensus validator key and source-bound; an absent address must be proven `EMPTY_FAIL_CLOSED`, which does not block v2 runtime or relay admission but blocks `AEND_6` until its exact authority-setting action is committed and read back;
- exact CometBFT/Cosmos/security-advisory disposition;
- one consensus signer, monotonic last-sign state, same validator public identity, and supervisor fencing;
- startup handshake, state-v2/AppVersion transition, prior-state queries, height/block/AppHash continuity, WAL/database health, and recovery readiness;
- loopback/private native RPC, transaction service, relay target, metrics/debug/admin posture, and external negative probes; and
- no canary event/state before the authorized canary transaction.

Only then set:

```text
AEND_RUNNING_BINARY = EXACT_CANDIDATE_DIGEST
AEND_1_TO_AEND_3_REPROOF = PASS
PRODUCTION_TYPED_CANARY_CAPABILITY = ACTIVE_FAIL_CLOSED
```

## 7. Activate and prove the private relay

Bind the exact relay source/build digest to the running candidate. Activate it only on loopback or the admitted authenticated local transport under a separate relay-activation receipt.

Require:

- one fenced relay claimant and no stale worker;
- the exact `MsgRecordCanaryEffect` Type URL and single-message schema only;
- complete decoding and rejection of unknown `Any`, multi-message, bank, IBC, staking, governance, validator, authz, feegrant, contract, EVM, admin, and all other messages;
- chain, full genesis, signer, account/sequence, timeout, payload/effect digest, gas, fee, size, and one-effect enforcement;
- opaque broker reference only; signed bytes never become agent-readable;
- `broadcast_tx_sync` or source-equivalent synchronous precheck only; no async;
- durable intent and unknown-result reconciliation before any transmission;
- local positive decode/status probe and external native/write/admin negative probes; and
- no canary submission during relay activation.

Set `AEND_5_V2_RUNTIME_AND_PRIVATE_RELAY_GREEN` only after the production-private relay is actually active and the running `aend` binary equals the admitted candidate digest.

For a representation-only upgrade with no AppHash change and no naturally produced next header, `AEND_5` may carry `POST_UPGRADE_HEADER_COMMITMENT_PENDING_FIRST_NATURAL_BLOCK` only when `Info`/handshake proves the unchanged committed hash and the relay/canary release will require the first inclusion header to commit that exact hash. A consensus-state migration whose AppHash changed may not use this exception: CometBFT's no-empty-block policy produces a block when AppHash changes, so the next-header proof is required before `AEND_5`.

## 8. Freeze a fresh post-activation canary and obtain exact authority

### 8.1 Resolve, then freeze one fresh packet

After `AEND_5`, first require `APPLICATION_CANARY_AUTHORITY_STATE = EXACT_ADMITTED_PUBLIC_ADDRESS`. If it is `EMPTY_FAIL_CLOSED`, perform only the exact authority-resolution path in §8.2 and do not freeze an executable canary envelope yet. After the admitted public address is committed/read back, source-resolve and freeze together:

```text
reserved zero-boundary-proven logical effect ID, or one successor ID generated
only if the application payload revision must change
candidate source/binary and running runtime digests
chain ID and full genesis SHA-256
current height, block hash, AppHash, AppVersion 2, and expiry/timeout height
exact Type URL, state schema, payload, and canonical payload digest
public application signer and fee-payer address
account number/sequence or exact source-defined nonce
native fee denomination, current balance floor, gas simulation/quote,
exact gas limit, exact fee, maximum fee cap, and total exposure cap
private relay and opaque broker targets
expected state-v2 delta, event, query, post-state digest, and AppHash route
unknown-result reconciliation and identical-byte retransmission law
```

Preserve `aen-canary-prod-initial-20260807` when §4.2 proves the old template crossed no effect-capable boundary and the exact application payload/digest remains valid. Freeze a successor *transaction-envelope revision* from current runtime state under that same logical effect ID. Generate a different logical effect ID only when the application payload itself must change and §4.2 first proves the old ID crossed no effect-capable boundary.

Any signed or effect-material field drift after freeze—payload, chain/genesis, binary/AppVersion policy, signer authority, account/sequence, gas, fee, timeout, relay, or broker—invalidates the envelope and signer display. Ordinary canonical height/AppHash advancement by itself does not invalidate a still-unexpired transaction when chain/genesis, relevant account/effect state, runtime policy, sequence, fee rules, and timeout validity remain unchanged; record the newer observation at release.

### 8.2 Application authority and signer branch

Perform one bounded inventory for an already-existing current non-exportable application-committer custody receipt. The report says none exists. Do not build or enroll a new committer merely to avoid the Owner-wallet gate.

Before choosing either signing branch, prove that the exact public application signer is already admitted by the running v2 state or deterministic upgrade result. The validator consensus key is not an application signer merely because both are local. If the state is `EMPTY_FAIL_CLOSED`, materialize that one exact address-selection or authority-setting gate, complete its source-supported state transition, and return to §8.1; remain below `AEND_6` throughout.

When authority setting is an on-chain action, treat it as a distinct fee-bearing logical effect: freeze the complete message and current authority/sequence/gas/fee/timeout, obtain the transaction-specific signature through the non-observable broker, consume its own JIT submission receipt, and require committed execution code zero, exact authority-state readback, and next-header AppHash proof. An unknown result blocks the canary and is reconciled without replacement or retry.

If no current Branch-A receipt exists, immediately materialize Branch B as the single top-level Owner action. Display through the trusted wallet surface:

- exact chain ID and full genesis digest;
- public wallet/source address;
- Type URL, schema, content-free payload, payload digest, and effect ID;
- account/sequence, gas, native fee denomination, exact fee/cap, total exposure, timeout, and consequence; and
- complete transaction digest and single-use status.

Before wallet unlock, password, MFA, PIN, recovery, or signing input appears, stop every agent-controlled browser, screen, DOM, screenshot, OCR, clipboard, keystroke, recording, and logging observer. The wallet sends the signature/signed bytes directly to a typed non-observable broker. G0 receives only the public signer address, opaque signed-payload reference, signed-bytes digest, expiry, and sanitized verification status.

This direct order supplies the policy authority for the exact no-principal AEN canary. The fresh wallet signature supplies the transaction-specific signer and native-fee authority; it is not a request to reauthorize the project.

If the Owner action is the only missing predicate, deliver it once, set `MISSION_PARK = EXACT_OWNER_WALLET_ACTION_MATERIALIZED`, release all active lanes and pens, and do not repeat the unchanged prompt. On the exact signed-broker event, revalidate baseline, sequence, fee, expiry, custody, and packet digest and continue in the same control cycle.

If the selected signer lacks the exact native-fee balance, do not conceal that fact or switch signers silently. Prepare one exact minimum funding action, bound to the public source and destination, denomination, amount, fee, exposure, chain, genesis, expiry, and effect identity, and park at `EXACT_OWNER_FEE_FUNDING_ACTION_MATERIALIZED`. Funding is a separate economic effect; it is not supplied by this no-principal canary order.

Set `AEND_6_EXACT_SIGNER_FEE_AND_TRANSACTION_CURRENT` only when the running binary, AppVersion, chain/genesis, logical effect, transaction envelope, application authority, signer branch, sequence, gas, fee, timeout, broker, and private relay are all simultaneously current. A source candidate, unsigned packet, old sequence, or pending wallet action remains `AEND_5`.

## 9. Submit once and prove `AEND_7`

### 9.1 Just-in-time submission release

Immediately before the first node transmission, append and atomically consume one `AEND_PRIVATE_CANARY_SUBMISSION` receipt bound to:

- the persisted authenticated Owner order event and exact order digest;
- the open, unrevoked mission and current authority generation;
- the exact running binary, source, AppVersion, chain, genesis, current height/AppHash, relay, and broker digests;
- the logical effect ID, canonical application payload digest, final signed-transaction digest, signer, account, sequence, gas, fee, and timeout;
- the current signer/fee authority receipt and nonsecret custody/fence references;
- proof that the effect is neither committed nor unknown and that no earlier submission receipt is active; and
- when `POST_UPGRADE_HEADER_COMMITMENT_PENDING_FIRST_NATURAL_BLOCK` applies, the exact expected pre-canary AppHash that the inclusion header must commit; and
- the exact reconciliation and terminal routes.

The non-observable broker must independently recheck those fields at final release. It accepts only the typed operation, opaque actor/fence, target, payload digest, and signed-payload reference; it exposes no arbitrary shell, URL, debug, secret-export, signature-export, or raw-byte interface. Build and test processes receive no production signing capability.

If the receipt is consumed but the broker proves that no bytes crossed any node or relay boundary, close it as `FAILED_BEFORE_TRANSMISSION_PROVEN_NO_NODE_CALL`; a fresh receipt may retry the still-current first transmission. If the broker cannot prove that negative, classify `SUBMISSION_UNKNOWN`. Do not infer non-transmission from an exception, timeout, missing response, or missing transaction hash.

### 9.2 Exactly-once state machine

```text
NOT_SUBMITTED
  → SUBMIT_EXACT_SIGNED_BYTES_ONCE
  → CHECKTX_REJECTED
      → RECEIPTED_REJECTED_NO_REPLAY
    | CHECKTX_ACCEPTED
      → COMMIT_RESULT_OBSERVED | COMMIT_RESULT_UNKNOWN
    | SUBMISSION_UNKNOWN

COMMIT_RESULT_UNKNOWN | SUBMISSION_UNKNOWN
  → RECONCILE_BY_LOGICAL_EFFECT_ID_TX_HASH_SEQUENCE_EVENT_AND_STATE
  → COMMIT_RESULT_OBSERVED | PROVEN_NOT_COMMITTED | PARKED_UNKNOWN_EFFECT

COMMIT_RESULT_OBSERVED
  → EXECUTION_CODE_ZERO | COMMITTED_EXECUTION_REJECTED
```

`broadcast_tx_sync`/`BROADCAST_MODE_SYNC` proves only synchronous precheck/CheckTx processing. It does not prove inclusion, application execution, durability, or state finality.

This mission permits one initial transmission. A timeout or disconnect never releases a second one. If reconciliation proves no bytes reached the node, §9.1 governs a fresh first-transmission receipt. If bytes reached the node but the effect is later proven not committed, this order authorizes at most one identical-byte retransmission and only when reconciliation proves: no commit, no still-unknown prior effect, bytes/signature still valid, sequence and timeout current, mission open and unrevoked, fee/exposure cap covering the attempt, current target custody/fence, and a fresh single-use retry receipt. If any predicate fails, retransmission authority is `NONE`. Changed payload, sequence, gas, fee, timeout, or signature is a new wallet display/signing revision, never a resend.

### 9.3 Committed-state and AppHash proof

For an inclusion block `C`, `AEND_7` requires all of the following:

1. exact transaction hash and logical effect ID;
2. canonical inclusion at height `C` and block hash;
   - if the canary is the first natural block after a representation-only upgrade, its header must commit the exact expected pre-canary AppHash bound in §9.1 before execution receives credit;
3. successful application execution code, not merely CheckTx code;
4. the exact `agng.aen.d1a.v1.CanaryEffectRecorded` event and source-defined attributes;
5. state-v2 query/readback returning the exact effect ID and application payload digest;
6. current same-ID/same-digest status idempotency, with same-ID/different-digest rejection bound from the unchanged sealed source/isolated negative tests or a non-transmitting production precheck—never a second production transaction;
7. the post-execution AppHash produced for `C`;
8. the canonical header at `C+1` committing that exact post-`C` AppHash under the bound CometBFT version's height semantics; and
9. current supervisor, signer-state, WAL/database, listener, and recovery-manifest health with no duplicate effect.

The AppHash in the header at `C` ordinarily commits the prior state; do not compare the new post-`C` hash to the wrong header. If `C+1` is not produced within the declared, source/configuration-bound block policy, remain below `AEND_7` at `BLOCKED_POST_STATE_APPHASH_NOT_HEADER_COMMITTED`. Observe `C+2` only when naturally expected by the configured policy. Never create a principal transfer or synthetic economic transaction merely to advance a height.

Do not add a ceremonial post-canary restart when current production recovery capability, the candidate's sealed restart tests, the actual upgrade start/handshake, durable state, and supervisor recovery manifest already bind the same binary and schema. If a real lifecycle event occurs after the canary, require the identical effect readback after that event before closing recovery green.

Only then set:

```text
AEND_STATE = AEND_7_COMMITTED_TYPED_EFFECT_AND_READBACK_GREEN
REAL_AEN_LEDGER_WRITE_VERIFIED = true
FINALITY_CLASS = SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED
BFT_FAULT_TOLERANCE = 0
INDEPENDENT_VALIDATOR_ATTESTATION = false
PUBLIC_NATIVE_RPC = false
PRINCIPAL_TRANSFER_PERFORMED = false
PROVIDER_EFFECT_PERFORMED = false
```

An included transaction with nonzero application code is a committed rejection: record its height, block, fee/gas/sequence consequences, grant no state credit, and never replay it. A correction requires a fresh exact transaction revision and signature.

## 10. Anti-loop and self-critical RCA law

A new broad RCA is not a prerequisite now. This checkpoint records a first successful source candidate and a newly reached production activation gate, not a repeated activation fingerprint. Do not spend another wave rediscovering the same candidate, rerunning an unchanged full test suite, relitigating Netlify, or asking whether AEN should be implemented.

For every fresh failure, emit one normalized fingerprint and permit one bounded correction. If the same fingerprint recurs after that correction, if two activation attempts reach the same terminal defect, or if G0 again diverts the AEND critical path into an unrelated parked cone, immediately delegate one read-only, no-pen self-critical sub-agent RCA in parallel with every unaffected write.

The RCA must report:

```text
FAILURE_FINGERPRINT
FIRST_OCCURRENCE_AND_REPEAT_COUNT
FACT_VS_INFERENCE
TERMINAL_NECESSITY = MANDATORY | EQUIVALENT_REPLACEABLE | NONBLOCKING
BLAST_RADIUS = CONSENSUS | SIGNER | STATE | TRANSPORT | REPORTING | EXTERNAL
CORRECTION_COST_AND_NEW_EVIDENCE
EQUIVALENT_BYPASS_CANDIDATE_AND_PROOF_OR_NONE
DECISION = CORRECT_MINIMALLY | BYPASS_EQUIVALENT | CONTAIN_AND_CONTINUE
           | PARK_EXTERNAL | EXACT_OWNER_GATE
ONE_TERMINATING_NEXT_ACTION
```

Bypass is never valid for chain/genesis identity, committed-history continuity, deterministic migration, one-signer fencing, application-authority correctness, fee/signature authority, logical-effect idempotency, unknown-result reconciliation, execution-code verification, or the next-header AppHash proof. Transport or tooling may be replaced only by a source-compatible equivalent that proves the same terminal predicate. A nonblocking external defect—such as Netlify credit exhaustion—must be parked outside this AEND cone.

The RCA does not acquire the service, signer, relay, or submission pen and does not become a discovery barrier. No retry is allowed against an unchanged fingerprint or an unknown runtime/on-chain boundary.

## 11. Meaning of success and the next shortest route to the live product

`AEND_7` proves one real, content-free, no-principal AEN application state transition on the existing canonical chain. It does **not** by itself prove:

- a publicly reachable or Owner-usable portal;
- protected public read RPC;
- wallet session authentication or product-intent authorization;
- provider generation, privacy approval, private archive, or the actual product commitment path;
- `PRODUCT_6`, `VALUE_6`, multi-user writes, BFT, high availability, or decentralization.

After `AEND_7`, G0 shall emit one sanitized `AEND_TO_FUNCTIONAL_PRODUCT_JOIN_READY` contract containing the exact chain/genesis, running binary/AppVersion, private relay class, Type URL/schema, application-authority model, fee model, idempotency rule, event/query/readback mapping, finality/error states, and nonsecret interface digest. This is the bounded blockchain interface for the separately owned application lane; it is not permission for G0 to take A1's UI source pen.

Netlify remains parked while the account returns `usage_exceeded`. Do not spend AEND waves on a new host, site, domain, provider account, or UI workaround. When the external billing/credit event clears, the portal release cone may resume from its preserved member-deploy state under its own custody and receipt. A1 may continue its independent source lane without being a predecessor to `AEND_7`.

The next minimum post-`AEND_7` WRITE_FORWARD effect is a digest-bound product join using the existing narrow authenticated application path—not public validator broadcast—with A1 owning UI presentation and G0 owning only the private AEND interface/finality cone. The real-value principal-transfer ladder remains separate and last.

## 12. Required terminal report

Return one compact execution report, with exact paths and full SHA-256 values rather than prefixes, containing:

1. admitted order path/digest and persisted authenticated Owner event/admission receipt;
2. opening and closing source, binary, runtime, chain/genesis, height/block/AppHash, AppVersion, signer, listener, and dirty-state baselines;
3. durable disposition of the old packet and logical effect ID, including every zero-boundary or unknown-effect proof;
4. exact upgrade mechanism, plan/handler/boundary, VersionMap/store-loader disposition, rehearsal receipt, expected/actual state delta, and upgrade-gate result;
5. activation manifest and separate stop, migration/binary-switch, start, fencing, checkpoint, and recovery receipts;
6. running candidate binary, migration marker, post-upgrade next-header AppHash proof, and `AEND_1`–`AEND_3` reproof;
7. production-private relay identity, activation/fence receipt, allowed Type URL, and local-positive/external-negative probes;
8. fresh post-activation transaction revision, logical effect ID, application signer branch, fee payer/denomination/gas/fee/cap, opaque broker reference, and packet/scope digests;
9. exact Owner wallet, upgrade-plan, or fee-funding action packet if parked, or `NONE`;
10. submission receipt and, if transmitted, transaction hash, CheckTx result, inclusion height/block hash, execution code, event, state delta/readback, post-state AppHash, `C+1` header proof, and recovery result;
11. any failure fingerprint, RCA trigger/result, and bounded disposition;
12. `AEND_TO_FUNCTIONAL_PRODUCT_JOIN_READY` path/digest if `AEND_7` passes;
13. the truthful monotonic opening and closing AEND states; and
14. exactly one next material event or WRITE_FORWARD effect.

End with these explicit flags:

```text
AEND_4_CANDIDATE_GREEN = true | false
AEND_5_V2_RUNTIME_AND_PRIVATE_RELAY_GREEN = true | false
AEND_6_EXACT_SIGNER_FEE_AND_TRANSACTION_CURRENT = true | false
AEND_7_COMMITTED_TYPED_EFFECT_AND_READBACK_GREEN = true | false
REAL_AEN_LEDGER_WRITE_VERIFIED = true | false
FINALITY_CLASS = SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED | NOT_VERIFIED
BFT_FAULT_TOLERANCE = 0
INDEPENDENT_VALIDATOR_ATTESTATION = false
PUBLIC_NATIVE_RPC_EXPOSED = false
NETLIFY_NEW_EXTERNAL_MUTATION = false
G0_UI_SOURCE_PEN_USED = false
PRINCIPAL_TRANSFER_PERFORMED = false
NO_BLIND_RETRY = true
NO_PRIVATE_KEY_SEED_MFA_TOKEN_RAW_SIGNATURE_OR_SIGNED_BYTES_ENTERED_AGENT_CONTEXT = true
```

## 13. Primary technical basis

- Cosmos SDK production upgrades use an exact upgrade plan/height, matching binary handler, module migrations and version map; an in-place upgrade is not proven merely by changing a version label: <https://docs.cosmos.network/sdk/latest/guides/upgrades/upgrade>
- Cosmos SDK in-place store migrations require deterministic, versioned module migration handling: <https://docs.cosmos.network/sdk/latest/reference/architecture/adr-041-in-place-store-migrations>
- CometBFT requires application `Info` to match the latest committed height/AppHash during handshake and requires state to persist at `Commit`, not `FinalizeBlock`: <https://docs.cosmos.network/cometbft/latest/spec/abci/Requirements-for-the-Application>
- ABCI `Info`/header version fields and AppHash semantics must be bound to the exact running version: <https://docs.cosmos.network/cometbft/latest/spec/abci/Methods>
- Synchronous Cosmos/CometBFT broadcast proves CheckTx processing, while committed execution requires later inclusion and state reconciliation: <https://docs.cosmos.network/sdk/latest/node/txs>
- The critical Tachyon consensus-time advisory affects CometBFT through `v0.38.20`, has no workaround, and is fixed in `v0.38.21`: <https://github.com/cometbft/cometbft/security/advisories/GHSA-c32p-wcqj-j677>
- The signed `v0.38.25` release was the current observed `v0.38` patch at issuance; use only if source-compatible and still current at activation: <https://github.com/cometbft/cometbft/releases/tag/v0.38.25>
- With `create_empty_blocks=false`, CometBFT still creates a block when transactions arrive **or the AppHash changes**; this is why a state-changing migration/canary must produce the next canonical header rather than leaving its AppHash indefinitely uncommitted: <https://docs.cometbft.com/v0.38/core/using-cometbft#no-empty-blocks>

## 14. Final command

Persist and admit these exact bytes from the authenticated Owner channel, then execute immediately from the earliest missing predicate. Do not return a plan, request the same general authorization, wait for A1, reopen Netlify, or stop at a source/test/frozen-packet checkpoint.

If a transaction-specific Owner action becomes the sole missing predicate, materialize it once in the trusted non-observable surface, park at that exact event boundary, and release all model lanes. Otherwise continue through the running v2 private relay and one real canary until `AEND_7` is either proven or one irreducible safety predicate is falsified.
