# OWNER → G0 AEN/AEND Long-Wave to Verified Ledger and Product-Join Work Order v1

**Issued:** 2026-08-08  
**Direct recipient:** G0 operative root, authenticated non-Cursor instance  
**Artifact class:** self-contained Owner standing policy-bound successor order  
**Operating mode:** `WRITE_FORWARD | WRITE_FIRST | LONG_WAVE | SAME_CHAIN | PRIVATE_AEND | ONE_NO_PRINCIPAL_CANARY | NO_INTERMEDIATE_REPORTS`

## 1. Controlling Owner order

Continue the existing AEN/AEND mission beyond the short horizon of `AEND_4` preparation. Do not skip any predecessor, weaken a terminal predicate, or treat authorization as proof. Extend the autonomous wave so that passing an intermediate edge creates a durable internal receipt and releases the next edge in the same control cycle; it does not produce a user-facing progress report.

```text
MISSION_ID = AGNG_G0_AEN_AEND_LONG_WAVE_TO_VERIFIED_LEDGER_2026_08_08_V1
AUTHORITY_SOURCE = THIS_DIRECT_AUTHENTICATED_OWNER_MESSAGE
CURRENT_MISSION_CUSTODIAN = G0_OPERATIVE_ROOT
ENTRY_EVIDENCE_LEAD = AEND_3_SINGLE_VALIDATOR_RUNTIME_AND_RECOVERY_GREEN

DISTANT_REPORT_HORIZON =
  AEND_PRODUCTION_TYPED_CANARY_COMMITTED_READBACK_AND_RECOVERY_GREEN
  AND AEND_PRODUCT_JOIN_MANIFEST_SEALED

INTERMEDIATE_USER_FACING_UPDATES = PROHIBITED_EXCEPT_EXACT_STOP_BOUNDARY
INTERNAL_DURABLE_RECEIPTS = REQUIRED
GENERAL_REAUTHORIZATION_REQUEST = PROHIBITED
G0_ACKNOWLEDGEMENT_GATE = NONE
PEACH_INJECTION_GATE = NONE

NETLIFY_USAGE_EXCEEDED_BLOCKS_AEN = false
NETLIFY_CONE = PARKED_NO_NEW_ORDINARY_EFFECT
G0_UI_SOURCE_PEN = NONE
A1_UI_IS_AEN_PREDECESSOR = false

NATIVE_VALIDATOR_RPC_PUBLIC = false
PUBLIC_ARBITRARY_TRANSACTION_RELAY = false
NO_PRINCIPAL_TRANSFER = true
MAXIMUM_DISTINCT_PRODUCTION_CANARY_LOGICAL_EFFECTS = 1
MAXIMUM_PRIVATE_NODE_CANARY_TRANSMISSION_ATTEMPTS = 1
MAXIMUM_SOURCE_REQUIRED_NO_PRINCIPAL_UPGRADE_CONTROL_EFFECTS = 1
MAXIMUM_SOURCE_REQUIRED_NO_PRINCIPAL_CANARY_AUTHORITY_SETTING_EFFECTS = 1
GOVERNANCE_PROPOSAL_DEPOSIT_VOTE_OR_VALUE_BEARING_UPGRADE_EFFECTS = NOT_AUTHORIZED

MISSION_PARK =
  EXACT_HUMAN_CREDENTIAL_SIGNER_CUSTODY_OR_FEE_EVENT_CURRENT
  AND ALL_NONDEPENDENT_CONES_COMPLETE
  AND ALL_MUTABLE_PENS_RELEASED

MISSION_CLOSE =
  ((DISTANT_REPORT_HORIZON
    OR TERMINAL_NON_SUCCESS_OR_HARD_SAFETY_SUCCESSOR_REQUIRED)
   AND ALL_MUTABLE_PENS_RELEASED)
  OR AUTHENTICATED_OWNER_SUPERSESSION_OR_REVOCATION

AFTER_MISSION_CLOSE = NO_NEW_SOURCE_RUNTIME_SIGNER_RELAY_OR_SUBMISSION_EFFECT
```

G0 shall persist the exact authenticated Owner message and these exact bytes, compute their SHA-256, and emit one nonconsuming admission receipt. This order does not depend on a relayed handoff, prior packet hash, Owner acknowledgement, or receipt from another model. Existing artifacts and narrative values are evidence leads to bind, not authority prerequisites.

This order grants standing policy-bound authority to prepare, test, install, activate, verify, contain, and safely recover the exact source-derived D1A no-principal canary capability on the existing AEN chain, with the same genesis, durable home, canonical history, and validator identity; to activate and operate its loopback-only narrow relay; and to execute one logical no-principal canary effect after every exact signer, fee, custody, idempotency, and runtime predicate below is current.

```text
AUTHORITY_GRANTED
  != TARGET_BOUND
  != CANDIDATE_VERIFIED
  != SIGNER_CUSTODY_CURRENT
  != FEE_AUTHORITY_CURRENT
  != EFFECT_EXECUTED
  != TERMINAL_VERIFIED
```

No additional generic Owner authorization is required. A human wallet signature, MFA/unlock ceremony, secure signer-custody action, or fee-funding action may still be an exact credential/economic prerequisite; it is not a request to reauthorize the mission.

## 2. Monotonic starting-state reconciliation

The pasted `AEND_3` state is the minimum reported baseline, not permission to replay work that may already have completed. Before writing:

1. bind the canonical repository, worktree, ref, source tree, dirty-state digest, dependency locks, build environment, current production binary, supervisor launch contract, durable AEND home, process tree, listeners, chain ID, full genesis digest, current height/block/AppHash, validator public identity, and sanitized signer-state fingerprint at one observation cutoff;
2. inventory every later AEND receipt, candidate seal, relay manifest, upgrade manifest, canary packet, submission journal, broker reference, transaction hash, event, and state-query record already present;
3. select the highest consecutively admitted edge from current exact evidence;
4. preserve every valid predecessor; and
5. start at the earliest missing edge.

```text
NARRATIVE_CLAIM_WITHOUT_RECEIPT = UNPROVEN
VALID_DIGEST_BOUND_RECEIPT = ADMIT_MONOTONICALLY
STALE_REPORT = SUPERSEDED_BY_CURRENT_EVIDENCE
VALID_COMPLETED_EDGE = NEVER_REPLAYED_TO_RECREATE_EVIDENCE
MISSING_EDGE = NEVER_INFERRED_FROM_A_LATER_FILE_OR_RUNNING_PROCESS
```

If source-valid `AEND_4`, relay-source, upgrade-candidate, or preactivation `AEND_6` artifacts already exist, bind and reuse their verified preparation rather than reimplementing them. Effectful readiness and current runtime binding must still be proven independently.

## 3. Scope, pens, and non-authorizations

### 3.1 G0 owns for this mission

G0 is sole integrator and may hold one exact target pen at a time for:

- AEND application source and its D1A typed-canary/migration cone;
- reproducible candidate build, manifest, supervisor pin, and same-chain upgrade;
- the one live AEND service lifecycle at each exact stop/start/restart target;
- the loopback-only narrow transaction relay and reconciliation state;
- an opaque application-signer broker interface, but never its secret material;
- exact fee quoting/reservation within a current admitted signer branch;
- one no-principal canary packet, one logical effect, submission, reconciliation, readback, and recovery; and
- the non-effectful `AEND_PRODUCT_JOIN_MANIFEST.v1`.

G0 may delegate bounded, noncolliding read-only or isolated-test lanes to independent sub-agents for source/migration review, security/advisory review, relay/reconciliation tests, and recovery verification. Sub-agents hold no production signer, supervisor, submission, or canonical integration pen. G0 remains sole adjudicator and integrator.

### 3.2 Still prohibited

This order does not authorize:

- a new chain, genesis, ledger, validator identity, Arm B, export/re-genesis, or history rewrite;
- `unsafe-reset-all`, destructive database reset, signer-state reconstruction, height/round regression, or restoration of a stale `priv_validator_state`;
- reuse of the validator consensus key as the application transaction signer;
- a new wallet, signer, key import, seed phrase, private-key export, or agent-observed credential;
- a principal transfer, bank send, IBC, staking, governance proposal/deposit/vote, validator, contract, feegrant/authz, multi-message, unknown-`Any`, or other unlisted economic/application message; the only infrastructure-control exceptions are at most one exact source-required, one-message, no-principal upgrade-control effect under §8.1 and at most one exact source-required, one-message, no-principal D1A application-authority-setting effect under §10.2; every general or unlisted admin effect remains prohibited;
- fee or aggregate exposure above the exact current signer-authorized cap;
- public native RPC, generic Cosmos REST/gRPC, public broadcast, arbitrary transaction relay, WebSocket, admin, debug, unsafe, or validator-control exposure;
- Netlify, UI, Supabase, provider, archive, DNS, TLS, or public-ingress mutation;
- activation of a general product-write route from a successful D1A canary; or
- any private key, seed, signer secret, wallet credential, token, cookie, MFA, PIN, payment, recovery, or unlock material entering any agent message, log, receipt, Git object, or ledger; signed transaction bytes and raw signatures may exist only inside the non-model-visible opaque broker/relay/node path and the canonical protocol records that necessarily carry them, and may never enter agent context, logs, receipts, or Git.

Netlify remains parked. G0 shall not push or update a Netlify-connected source ref while that cone is parked unless deploy triggers are proven disabled and a separately fenced release order exists. A1 remains independent and nonblocking.

## 4. Long-wave execution and reporting law

The wave is:

```text
RECONCILE_HIGHEST_ADMITTED_STATE
→ COMPLETE_AEND_4_TYPED_TRANSACTION_AND_MIGRATION_CANDIDATE
→ CLEAR_AND_EXECUTE_THE_SAME_CHAIN_UPGRADE_GATE
→ REPROVE_PRIVATE_RUNTIME_AND_RECOVERY_ON_THE_ADMITTED_BINARY
→ ACTIVATE_AND_VERIFY_AEND_5_PRIVATE_RELAY
→ FREEZE_A_CURRENT_AEND_6_PACKET_WITH_SIGNER_AND_FEE_CURRENT
→ EXECUTE_AND_RECONCILE_ONE_AEND_7_NO_PRINCIPAL_CANARY
→ VERIFY_COMMITTED_EXECUTION_TYPED_EVENT_STATE_AND_H_PLUS_ONE_APPHASH
→ VERIFY_POST_COMMIT_RESTART_AND_RECOVERY
→ CLOSE_THE_ONE_SHOT_CANARY_AUTHORITY
→ SEAL_AEND_PRODUCT_JOIN_MANIFEST
→ REPORT_ONCE
```

Do not return a progress update at any of the following:

```text
AEND_4_CANDIDATE_GREEN
UPGRADE_MANIFEST_READY
UPGRADE_REHEARSAL_PASS
PRODUCTION_BINARY_INSTALLED
MIGRATION_APPLIED
RUNTIME_RESTARTED
AEND_1_THROUGH_AEND_3_REPROVEN
AEND_5_RELAY_GREEN
AEND_6_PACKET_FROZEN
SIGNER_BRANCH_SELECTED
FEE_QUOTE_GREEN
CHECKTX_CODE_ZERO
TRANSACTION_HASH_OBTAINED
BLOCK_INCLUSION_OBSERVED
TYPED_EVENT_OBSERVED
H_PLUS_ONE_APPHASH_OBSERVED
ONE_READ_ONLY_RCA_COMPLETED
```

For each edge, write its sanitized receipt durably, release its exact pen, claim the next eligible target, and continue in the same wave. Do not hold a model watcher while waiting for a material external event.

A response is permitted only when:

1. the distant report horizon is terminal green;
2. every autonomous predecessor and independent cone is complete and one exact human-only signer, wallet, MFA/unlock, or fee-funding action is currently indispensable; or
3. a hard safety stop exists: irreconcilable AppHash/history mismatch, nondeterministic migration, signer fencing failure, secret exposure, applicable unpatched consensus defect, destructive-recovery requirement, or an unknown economic/on-chain result after every finite reconciliation route is exhausted; or
4. the single admitted canary or either admitted bounded infrastructure-control effect reaches a definitive CheckTx rejection or committed nonzero execution result and cannot lawfully advance without a newly authorized and signed successor effect, after every independent cone and the product-join manifest are complete.

At an Owner boundary, present one consolidated exact action—not a progress narrative—with target, full public transaction terms or custody choice, maximum fee/exposure, consequence, expiry, secure interaction method, and clearance predicate. Park only that dependency cone and finish every other eligible task first.

## 5. Binding state progression

The canonical AEND projection remains non-skipping:

```text
AEND_3_SINGLE_VALIDATOR_RUNTIME_AND_RECOVERY_GREEN
→ AEND_4_TYPED_AEN_TRANSACTION_CANDIDATE_GREEN
→ AEND_UPGRADE_AND_MIGRATION_GATE_GREEN
→ AEND_1_THROUGH_AEND_3_REPROVEN_ON_ADMITTED_BINARY
→ AEND_5_PRIVATE_RELAY_AND_RECONCILIATION_GREEN
→ AEND_6_CURRENT_PACKET_SIGNER_AND_FEE_BRANCH_FROZEN
→ AEND_7_PRODUCTION_TYPED_CANARY_COMMITTED_READBACK_AND_RECOVERY_GREEN
```

`AEND_7` is not credited by packet freeze, signing, submission, CheckTx, a transaction hash, or block inclusion alone. Under this order it is terminal only after the complete committed-state, next-header, recovery, and one-shot-closure predicates in §§11–12 pass.

After `AEND_7`, seal the non-effectful product-join manifest. Do not invent an `AEND_8` runtime state or call the canary a functional product effect.

## 6. Current runtime and security admission

Bind from the actual binary and dependency graph:

- `go version -m` or exact equivalent, `go.mod`, `go.sum`, build flags, source commit/tree, and reproducible binary SHA-256;
- exact Cosmos SDK, CometBFT, ABCI/application, and module versions;
- current applicable official security advisories;
- chain ID, genesis bytes/digest, consensus/application versions, current height, block ID, header AppHash, application-reported last height/AppHash, durable home, and sanitized config digests;
- validator public key/address and a one-way nonsecret fingerprint of monotonic last-sign height/round/step state;
- exact process/supervisor ancestry, one-instance fence, listeners, file ownership/permissions, recovery paths, pruning/indexing, and block-production policy; and
- current `transactionAuthority`, application canary-authority, signer, fee, and relay states.

For a production CometBFT v0.38 line:

```text
VERSION_BELOW_0_38_21 = HARD_SECURITY_BLOCK
PREFERRED_PATCH = 0_38_25_IF_AND_ONLY_IF_SOURCE_COMPATIBILITY_AND_HISTORY_REHEARSAL_PASS
MINOR_LINE_JUMP_DURING_THIS_WAVE = PROHIBITED
```

The v0.38.21 floor is required because the critical Tachyon advisory affects through v0.38.20 and has no workaround. v0.38.25 is the current signed v0.38 patch as of this order and contains later correctness/security hardening, but it is not installed merely because it is newer. Select it only after exact AEND compilation, full tests, cloned-history replay, migration, restart, and supervisor compatibility pass. Rebuild and reseal every binary-bound candidate after any version change.

Run a fresh sanitized credential/secret scan bound to the source tree, dirty state, binary, config, supervisor manifest, relay artifact, and packet before every runtime/config/submission release. Only opaque secret references, public identities, presence booleans, nonsecret versions, and provider-issued nonsecret fingerprints are permitted.

## 7. AEND_4 typed transaction candidate

If not already validly admitted, implement and seal the smallest consensus-deterministic no-principal D1A message actually required to prove the write foundation. Source identity, type URL, signer rule, payload schema, maximum size, state key/version, event, query/readback, duplicate-effect rule, and genesis/chain binding must be exact.

The candidate shall admit only a content-free canary payload and a public, non-sensitive logical effect ID. It must enforce:

```text
SAME_EFFECT_ID_AND_SAME_PAYLOAD_DIGEST = IDEMPOTENT_CURRENT_STATUS
SAME_EFFECT_ID_AND_DIFFERENT_PAYLOAD_DIGEST = HARD_CONFLICT
WRONG_SIGNER_OR_CHAIN_OR_GENESIS = REJECT
MALFORMED_OR_OVERSIZE = REJECT
NONCANARY_OR_PRINCIPAL_MESSAGE = REJECT
TRANSACTION_AUTHORITY_DISABLED = FAIL_CLOSED
```

Require isolated tests for deterministic encoding/signing, ante/CheckTx, proposal preparation/processing, finalization/commit, event, query, duplicate/conflict, malformed/oversize, wrong signer/genesis, restart, migration, and every unlisted message class. Negative duplicate/conflict tests occur in isolated state; do not broadcast a second production transaction merely to prove them.

Seal source, build, test, binary, schema, migration, and capability digests. Preparation is nonconsuming and does not activate the binary or transaction authority.

## 8. Same-chain binary upgrade and migration

### 8.1 Classify the source-supported mechanism

Determine exactly one branch:

```text
COSMOS_SDK_X_UPGRADE =
  NAMED_HEIGHT_PLAN
  + REGISTERED_UPGRADE_HANDLER
  + VERSION_MAP_RUNMIGRATIONS
  + STORE_LOADER_ONLY_WHEN_ADDING_RENAMING_OR_DELETING_TOP_LEVEL_KV_STORES

CUSTOM_AEND_HEIGHT_BOUND_UPGRADE =
  SOURCE_VERIFIED_DETERMINISTIC_STOPPED_HEIGHT_OR_HANDSHAKE_TRANSITION
  + EXACT_PRIOR_STATE_DIGEST
  + EXACTLY_ONCE_MIGRATION_MARKER
  + REPLAY_AND_RESTART_SAFE_FORWARD_TRANSITION

REPRESENTATION_ONLY_LOAD_MIGRATION =
  BYTE_REPRESENTATION_CHANGE_WITH_IDENTICAL_LOGICAL_STATE_AND_APPHASH
```

Use the existing source mechanism. Do not bolt on `x/upgrade`, Cosmovisor, a new genesis, or a second chain merely to satisfy terminology. A load-time migration that changes consensus state or the last committed AppHash outside a source-admitted deterministic upgrade transition is prohibited.

If the source-supported branch requires exactly one source-defined, one-message, no-principal upgrade-control transaction, this order authorizes that single infrastructure effect under its own full public packet, signer/fee branch, opaque broker-to-private-TxService control target, just-in-time `AEND_UPGRADE_PLAN_SUBMISSION` receipt, and §§10–12 reconciliation law. The one-shot control target is distinct from the later D1A relay, admits only this exact control message, and closes after terminal reconciliation. Submit once and verify committed code zero, named plan, height marker, and H+1 AppHash before performing the binary transition. If it requires a governance proposal/deposit/vote, multiple messages/effects, principal/value placement, or any broader admin authority, preparation is authorized but submission is an exact Owner stop boundary. An upgrade plan is never inferred from `AppVersion=2`.

After either bounded infrastructure-control effect succeeds or reaches any terminal disposition for which no retry is authorized, terminalize its just-in-time receipt and close every packet, broker slot, queue item, relay claim, and submission slot for that effect. Closing the authority-setting effect slot does not undo an authority value already committed to canonical state.

### 8.2 Rehearsal and recovery boundary

On a disposable isolated copy of the exact production state:

- replay the current binary to the bound baseline;
- run the precise migration/upgrade transition;
- prove deterministic output, expected state/version change, exact AppHash behavior, and no unrelated state delta;
- test restart before migration, at every source-possible staged boundary, immediately after migration, and after the first new-version commit;
- test duplicate startup/handshake without duplicate migration;
- prove query/event/state compatibility and canonical history replay; and
- define the last safe rollback boundary and every forward-repair path.

```text
REHEARSAL_INPUT_STATE_DIGEST = FINAL_ACTIVATION_INPUT_STATE_DIGEST
```

The final equality rehearsal must use a snapshot captured only after G0 has acquired the exclusive service/signer fence and gracefully stopped the live instance. The service remains stopped from that capture through activation. Any resumed process, block, application-state mutation, or height/round/step/last-sign advance invalidates the equality and requires a new final rehearsal. Earlier live-copy rehearsals are preliminary only.

The fence acquisition and graceful stop used for the final equality rehearsal satisfy the corresponding initial states in §8.3. Do not restart merely to replay those steps or attempt a second stop; continue from the already-fenced, already-stopped state into the atomic binary/config switch.

If live state materially advances after rehearsal, perform one focused refresh on the final activation input state. Do not reuse a stale rehearsal merely because source bytes are unchanged.

Create an opaque, recovery-bound checkpoint of application and consensus state plus current signer monotonic state without reading or copying secret values. The checkpoint must be ABCI-replay consistent: CometBFT block/state may legitimately be ahead of the application at a planned halt. Never truncate, reset, or force equal heights to make the checkpoint aesthetically match.

Absence of a newly committed block is not proof that rollback is safe if application state, consensus state, height/round/step, or validator last-sign state advanced.

### 8.3 Effectful activation sequence

Immediately before each target's first mutation, create and consume only that target's just-in-time receipt. Do not preconsume downstream receipts.

```text
CONSUME_SIDE_BY_SIDE_INSTALL_TARGET_RECEIPT
→ INSTALL_CANDIDATE_SIDE_BY_SIDE
→ ACQUIRE_EXCLUSIVE_SERVICE_AND_SINGLE_SIGNER_FENCE
→ CONSUME_EXACT_SERVICE_STOP_RECEIPT
→ GRACEFULLY_STOP_CURRENT_INSTANCE
→ PROVE_ZERO_LIVE_CHILDREN_AND_NATIVE_LISTENER_CLOSED
→ CAPTURE_FINAL_ACTIVATION_INPUT_AND_RUN_FOCUSED_EQUALITY_REHEARSAL
→ CONSUME_ACTIVE_BINARY_CONFIG_PIN_RECEIPT
→ ATOMICALLY_SWITCH_EXACT_SUPERVISOR_BINARY_AND_CONFIG_REFERENCE
→ REREAD_AND_REHASH
→ CONSUME_START_RECEIPT
→ START_EXACTLY_ONE_INSTANCE
→ EXECUTE_SOURCE_INSEPARABLE_HANDSHAKE_OR_MIGRATION_IF_REQUIRED
→ VERIFY_SAME_CHAIN_GENESIS_HOME_HISTORY_VALIDATOR_AND_MONOTONIC_SIGNER_STATE
→ VERIFY_APP_VERSION_MIGRATION_MARKER_VERSION_MAP_AND_APPHASH
```

An inseparable start+handshake+migration may use one atomic receipt only when the source proves they cannot be separated, one fence covers the complete target, and the receipt defines pre-start, partially-started, migrated-not-serving, running-green, and contained-failure states.

The prior binary/config may be restored only when evidence proves the candidate wrote no application or consensus state, produced no validator signature, advanced no height/round/step, and committed no block after the rollback baseline. Never roll back validator last-sign state. Once migration, signing, or commit occurs, contain and forward-repair; do not restore an incompatible old binary or pre-upgrade snapshot.

### 8.4 Post-upgrade reproof

Before relay activation, prove:

- exact candidate binary is the current running binary;
- same chain ID, full genesis, durable home, canonical history, validator identity, and one signer instance;
- expected application/state version and exactly-once migration marker or `VersionMap`;
- application-reported last height/AppHash reconciles with CometBFT startup handshake;
- no replay, AppHash, store, consensus, or signer-state mismatch;
- native RPC, P2P, ABCI, gRPC, and relay-intended listeners remain on exact private/loopback surfaces;
- supervisor recovery and current checkpoint route are green; and
- `AEND_1` through `AEND_3` are re-receipted on this binary.

If the upgrade changes state at height `H`, bind the post-`H` application commitment and require the canonical header at `H+1` to commit that exact AppHash. If the migration is representation-only and AppHash-identical, bind that proof and the existing canonical header instead. Do not mark migration green from process startup or `AppVersion` alone.

## 9. AEND_5 private relay and reconciliation

Source tests are not production relay activation. After the upgraded runtime reproof passes, consume a separate just-in-time relay activation receipt, start the exact relay under a fenced process identity, and prove its listener and target are loopback/private.

The production relay must enforce:

- opaque broker/queue reference or canonical signed bytes in a non-model-visible store;
- exactly one allowed type URL/message and one-message transaction;
- exact chain, genesis, running application version, signer class, effect ID, payload digest, body size, account/sequence or source-equivalent replay nonce, timeout, gas, fee, and fee-payer bounds;
- private `cosmos.tx.v1beta1.Service/BroadcastTx` with `BROADCAST_MODE_SYNC`, or exact source-supported private `broadcast_tx_sync` equivalent;
- no async submission, generic proxy, arbitrary decoding, public bind, or unrestricted node credential;
- durable logical-effect state before first node transmission;
- current fencing token on every claim;
- unknown-result quarantine; and
- state/event/hash reconciliation without blind resend.

Reject every unlisted message, unknown `Any`, extension option, multi-message batch, principal transfer, feegrant/authz, bank, IBC, staking, governance, validator, admin, contract, or economic form before the node boundary.

Production admission requires private positive probes and direct-public negative probes against the relay, native RPC, broadcast, admin, debug, and unsafe surfaces. No production transaction is used for the negative matrix.

## 10. AEND_6 current packet, authority, signer, and fee

### 10.1 Retire preactivation packets safely

Any packet frozen while the production binary/application version, migration, `transactionAuthority`, application canary authority, signer branch, sequence, fee, or runtime baseline was not current is:

```text
PREACTIVATION_ONLY_NONEXECUTABLE_SUPERSEDED_TEMPLATE
```

It must never be signed or submitted after the upgrade. Emit one retirement/successor receipt.

If and only if all of the following are proven—no signature or signed bytes exist, no broker/relay/queue record exists, no just-in-time submission receipt was consumed, no node call/mempool/commit occurred, no outcome is unknown, the chain has no record of the effect ID, and the semantic payload remains identical—preserve the logical effect ID and issue a new current packet revision. Otherwise preserve and reconcile any durable/unknown boundary, or permanently retire the old effect ID; never regenerate an ID to escape ambiguity.

### 10.2 Application canary authority

```text
APPLICATION_CANARY_AUTHORITY_STATE =
  EXACT_ADMITTED_PUBLIC_ADDRESS
  | EMPTY_FAIL_CLOSED
```

`EMPTY_FAIL_CLOSED` may pass the v2 runtime and relay terminals, but it blocks packet signing/submission. If setting the authority is required, bind the exact existing public application-signer address and source-supported authority-setting target. This order authorizes at most one exact source-defined, one-message, no-principal D1A authority-setting effect under a separate just-in-time receipt and source-appropriate activation proof; committed-state proof is additionally required when the authority is stored in consensus/application state. An on-chain branch uses its own one-shot opaque broker-to-private-TxService control target, not a widened D1A relay; that target admits only the exact authority-setting message and closes after terminal reconciliation. Any on-chain authority-setting action independently obeys the signer, fee, submission, unknown-result, reconciliation, and next-header laws in §§10–12. A broader admin change, multiple messages/effects, principal/value placement, new signer, or governance action is preparation-only and an exact Owner stop boundary. This order does not authorize creating a signer or using the validator consensus key.

Before enabling any canary authority, prove a terminal closure mechanism that requires no unadmitted second administrative effect. The mechanism must be exactly one of:

```text
EFFECT_SCOPED_SOURCE_AUTHORITY =
  EXACT_SIGNER_EFFECT_ID_AND_PAYLOAD_DIGEST_BINDING
  + AUTOMATIC_CONSUMPTION_OR_TERMINAL_INVALIDATION

PREAUTHORIZED_FAIL_CLOSED_CLOSURE_TARGET =
  BROKER_RELAY_OR_CONFIG_CLOSURE_RECEIPT_RESERVED_BEFORE_ENABLEMENT
  + NO_ALTERNATE_NATIVE_SUBMISSION_PATH
```

A standing signer allowlist or global `transactionAuthority=true` that would require a second, presently unauthorized authority-setting mutation to disable is not admissible. Correct the source candidate before upgrade or stop at the exact authority-closure gate.

### 10.3 Signer separation and custody

```text
CONSENSUS_SIGNER_AUTHORITY
  != APPLICATION_CANARY_SIGNER_AUTHORITY
  != TRANSACTION_FEE_AUTHORITY
```

Select exactly one branch:

```text
BRANCH_A_EXISTING_DEDICATED_COMMITTER =
  CURRENT_CUSTODY_RECEIPT
  + PUBLIC_SIGNER_IDENTITY
  + NONEXPORTABLE_OR_OPAQUE_SECRET_LOCATION
  + BROKER_PROCESS_USER_AND_SINGLE_INSTANCE_FENCE
  + EXACT_MESSAGE_CHAIN_GENESIS_EFFECT_AND_FEE_ALLOWLIST
  + SEQUENCE_TIMEOUT_ROTATION_RECOVERY_AND_REVOCATION

BRANCH_B_OWNER_WALLET =
  COMPLETE_TYPED_TRANSACTION_DISPLAY
  + OWNER_EXCLUSIVE_UNOBSERVED_SIGNING_MODE
  + FRESH_SINGLE_EFFECT_SIGNATURE
```

If Branch A is absent, G0 shall not create/import a signer, inspect Keychain/key files, reuse the validator key, or infer custody. Materialize one Owner choice between approving/establishing the narrowly fenced existing application committer through a nonobservable route or signing the complete exact transaction in Owner-exclusive mode.

Before any wallet/MFA/PIN/unlock/signature surface appears, pause all agent browser control, screen reading, screenshots, OCR, clipboard, keystroke, DOM/network inspection, recording, and secret-bearing logging. The signed bytes flow directly to an opaque broker or relay store. Agents receive only an opaque signed-payload reference/digest, public signer identity, sanitized receipt, and—after node transmission—the public transaction hash.

### 10.4 Fee authority

No principal transfer does not mean no economic effect. Before signing, bind:

- fee-payer class and public account;
- native fee denomination and current balance;
- minimum gas-price/base-fee/ante rules;
- account number and sequence or source-equivalent nonce;
- simulation/quote method, gas used, maximum gas, exact fee, per-effect fee cap, aggregate exposure cap, and funding source;
- timeout height/time and drift rule; and
- exact authority mechanism.

Zero fee is admissible only when the current running ante/application rules prove it valid. Branch A requires a just-in-time atomic fee reservation inside its current custody cap. Branch B consumes fee authority only through the Owner's fresh signature over the complete typed transaction. Any payload, effect ID, chain/genesis, signer, sequence, gas, fee, timeout, binary, application version, or authority drift invalidates the packet and signature and requires a current successor revision and fresh signing.

### 10.5 Current packet

Freeze one current packet only after §§8–10.4 are green. It binds:

```text
ONE_UNCONSUMED_LOGICAL_EFFECT_ID
EXACT_MSG_RECORD_CANARY_EFFECT_TYPE_AND_SCHEMA
CONTENT_FREE_NO_PRINCIPAL_PAYLOAD_AND_DIGEST
CHAIN_ID_AND_FULL_GENESIS_DIGEST
RUNNING_BINARY_AND_APPLICATION_VERSION
CURRENT_APPLICATION_AUTHORITY_AND_SIGNER_BRANCH
ACCOUNT_NUMBER_SEQUENCE_OR_NONCE
NATIVE_FEE_DENOM_GAS_EXACT_FEE_AND_CAP
TIMEOUT_EXPIRY
OPAQUE_SIGNED_BYTES_REFERENCE_OR_FUTURE_SLOT
PRIVATE_RELAY_TARGET
ONE_LOGICAL_PRODUCTION_EFFECT
```

Only then admit `AEND_6_CURRENT_PACKET_SIGNER_AND_FEE_BRANCH_FROZEN`.

## 11. AEND_7 one exactly-once production canary

### 11.1 Just-in-time consumption

Broad admission, source readiness, mechanism readiness, and packet freeze are nonconsuming. Immediately before each atomic target's first mutation, append and CAS-consume one `POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT` binding:

```text
authority_digest
logical_effect_id
effect_class
atomic_target_and_exact_resource_refs
opening_source_runtime_target_and_signer_baseline_digests
payload_manifest_and_scope_digests
predecessor_receipts
custodian_and_fence
issued_and_consumed_time
idempotency_key
terminal_and_containment_routes
```

Distinct receipts apply to every effectful target actually used, including candidate side-by-side install, service stop, active binary/config pin, service start/restart, relay activation, application-authority enablement, committer fee reservation, durable signed-payload queue append, private relay claim, and private node submission. One receipt releases no other target. Do not preconsume a downstream receipt before its payload/target exists.

If a receipt is consumed but the broker proves no bytes crossed the named target boundary, close it as `FAILED_BEFORE_TRANSMISSION_PROVEN_NO_NODE_CALL`; a successor receipt may release the still-unperformed target. If boundary crossing cannot be proven false, classify `SUBMISSION_UNKNOWN`.

### 11.2 Submission and reconciliation state machine

```text
CURRENT_PACKET_AND_SIGNER_FEE_AUTHORITY_GREEN
→ SIGNED_PAYLOAD_STORED_OPAQUELY
→ DURABLE_EFFECT_STATE_PERSISTED
→ PRIVATE_RELAY_CLAIMED_WITH_CURRENT_FENCE
→ SUBMISSION_TARGET_RECEIPT_CONSUMED
→ BROADCAST_SYNC_ONCE

BROADCAST_SYNC_ONCE
  → CHECKTX_REJECTED
      → RECEIPT_EXACT_REJECTION
      → NO_AUTOMATIC_REWRITE_RESIGN_OR_REPLAY
  | CHECKTX_ACCEPTED
      → MEMPOOL_ONLY
      → COMMIT_AND_STATE_RECONCILIATION
  | TIMEOUT_DISCONNECT_RESPONSE_LOSS_OR_PROCESS_AMBIGUITY
      → UNKNOWN_EFFECT
      → FREEZE_SIGNING_AND_SUBMISSION
      → RECONCILE
```

`CHECKTX_CODE_ZERO` is mempool acceptance only. It is never finality.

On unknown, retain the maximum potential fee/exposure reservation and reconcile by opaque signed-bytes digest, public transaction hash when known, logical effect ID, signer account sequence or source-equivalent nonce/status, block results, typed event, application query/state, and current height/AppHash. Absence at one surface is not proof of failure.

No blind resend. Never create changed bytes while unknown. This work order authorizes one private-node canary transmission attempt only. Even after affirmative proof that the bytes were neither committed nor pending, retransmission requires a separately admitted successor order and fresh target receipt. Changed bytes additionally require a successor packet and fresh signature. A committed nonzero execution code is a terminal committed rejection with fee/sequence consequences; it grants no state credit and is never replayed. Compensation is a separate Owner effect.

### 11.3 Production success

Success requires exactly one canonical state record for the effect ID and payload digest. Bind:

- public transaction hash and signed-payload digest;
- CheckTx result;
- inclusion height `H`, block ID/hash, and transaction index;
- committed application execution code zero and sanitized log;
- gas/fee/sequence consequences;
- exact typed `CanaryEffectRecorded` event or source-derived equivalent;
- exact effect-ID/payload-digest query and state delta; and
- proof no second distinct signed payload or logical effect was admitted.

The production effect proves one successful canary. Duplicate-ID/same-digest idempotency and different-digest conflict remain proven by isolated tests and source invariants; do not create another production transaction to demonstrate them.

## 12. Next-header commitment, recovery, and one-shot closure

### 12.1 H+1 AppHash

For the canary executed at height `H`:

1. bind `ResponseFinalizeBlock(H).app_hash`, the exact CometBFT v0.38/ABCI 2.0 commitment that must appear in the `H+1` header; `Commit` persists the prepared state but cannot supply or substitute a different AppHash;
2. obtain the canonical private header for `H+1`;
3. prove `header[H+1].app_hash == post_H_application_commitment`;
4. query application `Info` and reconcile its AppHash to its own exact reported last-block height; if captured after `H+1`, compare it with the post-`H+1` commitment, not automatically with post-`H`, unless `H+1` is proven state-neutral; if `H+2` exists, require `header[H+2].app_hash` to equal the post-`H+1` application commitment; and
5. requery the exact effect from the exact committed-state version.

Prove that the D1A effect record resides in the consensus application state that produced the post-`H` AppHash. A sidecar file, event index, log, cache, or independently persisted read model does not qualify. Bind either an authenticated query proof or source-bound deterministic state/AppHash recomputation showing that the exact effect key and payload digest contribute to the post-`H` commitment.

If `H+1` is not produced within the declared configured block-production policy, remain below `AEND_7` at `BLOCKED_POST_STATE_APPHASH_NOT_HEADER_COMMITTED`. Do not treat waiting for H+1 as nonblocking finality and do not create an economic transaction merely to advance height. CometBFT's no-empty-block policy produces a block when AppHash changes; investigate a missing H+1 as a continuity defect.

Observe a further natural height only when the configured policy expects it. Absence of an otherwise unnecessary empty block is not failure.

### 12.2 Post-commit recovery

After H+1 proof and with no relay claim or unknown effect:

```text
FREEZE_POST_COMMIT_HEIGHT_APPHASH_EFFECT_AND_SIGNER_STATE
→ CONSUME_EXACT_SERVICE_RESTART_RECEIPT
→ GRACEFULLY_RESTART_THE_SAME_UPGRADED_SERVICE
→ PROVE_ONE_INSTANCE_AND_MONOTONIC_VALIDATOR_LAST_SIGN_STATE
→ VERIFY_SAME_CHAIN_GENESIS_HOME_HISTORY_BINARY_AND_CONFIG
→ VERIFY_STARTUP_HANDSHAKE_LAST_HEIGHT_APPHASH_AND_APP_VERSION
→ REQUERY_EXACT_EFFECT_AND_MATCH_PAYLOAD_EVENT_AND_STATE
→ VERIFY_PRIVATE_LISTENERS_AND_PUBLIC_NEGATIVES
→ OBSERVE_NEXT_NATURAL_COMMIT_IF_CONFIGURED_OR_TRIGGERED
```

Do not restore a pre-effect snapshot as a recovery test. The committed effect must remain in canonical history and read back identically after restart.

### 12.3 Close the one-shot capability

After success, terminal committed rejection, or any other terminal disposition for which no retry is currently authorized:

- execute the prebound closure mechanism and prove the exact canary signer/effect capability is no longer actionable;
- prove no second packet revision, signer slot, queue item, relay claim, or submission receipt remains actionable;
- keep generic/product transaction authority disabled;
- rerun provider-free relay negatives for wrong type, principal transfer, multi-message, duplicate-ID/different-digest, stale fence, and unlisted signer;
- rerun direct-public negative probes against native RPC, broadcast, admin, debug, unsafe, and relay surfaces; and
- bind that one D1A canary did not create reusable general product-write permission.

A canary satisfying §§11.3 and 12.1 receives:

```text
REAL_AEN_LEDGER_WRITE_VERIFIED = true
FINALITY_CLASS = SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED
BFT_FAULT_TOLERANCE = 0
INDEPENDENT_VALIDATOR_ATTESTATION = false
AVAILABILITY_CLASS = SINGLE_HOST_OR_EXACT_SOURCE_VERIFIED_TOPOLOGY
```

`POST_COMMIT_RESTART_AND_RECOVERY_GREEN` is a separate terminal predicate. If §12.2 later fails, preserve `REAL_AEN_LEDGER_WRITE_VERIFIED=true` and the verified finality class, report `POST_COMMIT_RESTART_AND_RECOVERY_GREEN=false`, and keep `AEND_7` and the distant horizon false. A recovery failure cannot retroactively erase an already proven canonical committed effect.

A canary that does not satisfy §§11.3 and 12.1 receives:

```text
REAL_AEN_LEDGER_WRITE_VERIFIED = false
FINALITY_CLASS = NOT_VERIFIED
BFT_FAULT_TOLERANCE = 0
INDEPENDENT_VALIDATOR_ATTESTATION = false
```

## 13. Product-join manifest beyond the canary

Before reporting, create and seal one non-effectful, source-derived `AEND_PRODUCT_JOIN_MANIFEST.v1`. It shall classify each item as:

```text
VERIFIED_REUSABLE_FOUNDATION
CANARY_ONLY_NOT_PRODUCT_SEMANTICS
EXACT_PRODUCT_DEPENDENCY
SOURCE_CANDIDATE_REQUIRED
EXACT_OWNER_OR_CUSTODY_GATE
```

Bind:

- exact chain, genesis, running binary, application version, private relay, and recovery identities;
- the exactly-once logical-effect mechanism and receipt/query/event schema;
- signer and fee-payer branches and their separation from the consensus signer;
- H+1 AppHash, state/event/readback, and post-restart evidence;
- exact D1A canary type with `CANARY_ONLY_NOT_PRODUCT_MESSAGE=true`;
- current source-derived product operation and typed product-message schema, if present;
- required wallet-intent state binding, privacy-safe AEN destination/commitment, outbox/archive/provider dependencies, and fee policy;
- the A1 source-port interface digest if independently admitted before the cutoff, otherwise one typed nonblocking gap;
- every absent interface with one owner and falsifiable clearance predicate; and
- the next smallest product-message candidate or product-activation effect.

If an exact product message is absent and isolated source preparation is already within G0's noncolliding source authority, G0 may prepare and test the smallest consensus-deterministic product-message candidate in this wave. It may not activate it, invent wallet/archive/privacy/provider/UI contracts, or let it delay the D1A terminal. A successful D1A canary proves the AEND write foundation, not `PRODUCT_6`.

```text
AEND_PRODUCT_JOIN_MANIFEST_SEALED = true
PRODUCT_6 = false
FULL_OWNER_OBJECTIVE_ACTIVE = false
```

## 14. Repeated-defect RCA and bypass law

For every fresh failure, record one normalized fingerprint and allow one bounded correction. Trigger a read-only self-critical sub-agent RCA when:

```text
SAME_FAILURE_FINGERPRINT_OBSERVED_TWICE
OR TWO_CORRECTIONS_WITHOUT_STATE_ADVANCE
```

No third unchanged attempt. The RCA holds no mutable pen and classifies:

```text
CONSENSUS_OR_HISTORY_CRITICAL_STOP
SIGNER_SECRET_OR_FEE_CRITICAL_STOP
LOCAL_CORRECTION_REQUIRED
BYPASSABLE_WITH_EQUIVALENT_INVARIANT_PROOF
SUPERSEDED_OR_NOT_ON_CRITICAL_PATH
NONBLOCKING_OTHER_CONE
```

Then G0 chooses exactly one:

```text
CORRECT_MINIMALLY
BYPASS_WITH_EQUIVALENT_TERMINAL_PROOF
CONTAIN_AND_CONTINUE
PARK_EXTERNAL_EVENT_BOUNDARY
MATERIALIZE_ONE_EXACT_OWNER_ACTION
HARD_ABORT
```

A bypass is lawful only when it proves the same terminal predicate and preserves chain/genesis/history identity, AppHash continuity, deterministic migration, signer exclusivity, fee/signature authority, idempotency, exact message bounds, privacy, and committed-state verification. Those invariants are never bypassed. A portal, UI, optional RPC, tooling, or presentation defect cannot stop AEND merely because it remains unresolved.

## 15. Exact Owner-stop boundary

G0 does not stop for progress, a successful intermediate milestone, a routine restart, a lower safe limit, ordinary packet re-freeze after preactivation drift, or a request to repeat the general objective.

Stop only when one of these is current:

- secure wallet/MFA/PIN/unlock or exact final typed-transaction signature;
- establishment or material change of application-signer custody because no current custody receipt exists;
- fee funding/value movement because the admitted payer lacks sufficient authorized balance;
- increase of fee/exposure, principal transfer, new signer/key, new chain/genesis, public mutation surface, destructive recovery, history erasure, compensation, or other scope expansion;
- an exact binary/source/genesis/history/signer digest conflict that bounded correction cannot resolve;
- nondeterministic migration, AppHash mismatch, signer-state regression/double-sign risk, or applicable unpatched consensus defect; or
- an unknown economic/on-chain result after all finite read-only reconciliation routes are exhausted; or
- a definitive CheckTx rejection or committed nonzero execution result after the single admitted canary or either admitted bounded infrastructure-control effect cannot lawfully advance without a newly authorized and signed successor effect.

Before stopping at a human event, complete every independent source, test, upgrade-preparation, relay, reconciliation, negative-proof, and product-join task that does not depend on that action. Present one exact secure action packet and no generic reauthorization request. Owner silence is not rejection and does not authorize repeated prompts.

## 16. Distant terminal predicate

```text
AEND_PRODUCTION_TYPED_CANARY_COMMITTED_READBACK_AND_RECOVERY_GREEN =
  EXACT_ADMITTED_BINARY_RUNNING_ON_SAME_CHAIN_GENESIS_HISTORY_HOME_AND_VALIDATOR
  AND COMETBFT_SECURITY_BASELINE_GREEN
  AND MIGRATION_DETERMINISTIC_LEGAL_EXACTLY_ONCE_AND_HEADER_COMMITTED
  AND AEND_1_THROUGH_AEND_3_REPROVEN_ON_CURRENT_BINARY
  AND PRIVATE_NARROW_RELAY_RUNTIME_LISTENER_FENCE_AND_NEGATIVES_GREEN
  AND APPLICATION_CANARY_AUTHORITY_WAS_EXACT_AT_SUBMISSION
  AND APPLICATION_SIGNER_CUSTODY_AND_FEE_AUTHORITY_WERE_CURRENT_AT_SIGNING_AND_SUBMISSION
  AND ONE_EXACT_PACKET_AND_ONE_LOGICAL_EFFECT_WERE_CURRENT_AT_SUBMISSION
  AND EXACTLY_ONE_DISTINCT_SIGNED_CANARY_PAYLOAD
  AND CHECKTX_RESULT_CLASSIFIED
  AND TRANSACTION_INCLUDED_AT_HEIGHT_H
  AND COMMITTED_APPLICATION_EXECUTION_CODE_ZERO
  AND EXACT_TYPED_EVENT_EFFECT_STATE_AND_QUERY_READBACK_MATCH
  AND HEADER_H_PLUS_ONE_APPHASH_EQUALS_POST_H_APPLICATION_COMMITMENT
  AND POST_COMMIT_RESTART_AND_RECOVERY_GREEN
  AND ONE_SHOT_CANARY_AUTHORITY_CONSUMED_AND_CLOSED
  AND FRESH_SECRET_SCAN_PASS
  AND NO_PRINCIPAL_TRANSFER
  AND NATIVE_VALIDATOR_RPC_PUBLIC_FALSE
  AND PUBLIC_ARBITRARY_TRANSACTION_RELAY_FALSE
  AND NO_NEW_CHAIN_GENESIS_SIGNER_OR_HISTORY_ERASURE

DISTANT_REPORT_HORIZON =
  AEND_PRODUCTION_TYPED_CANARY_COMMITTED_READBACK_AND_RECOVERY_GREEN
  AND AEND_PRODUCT_JOIN_MANIFEST_SEALED
```

A committed nonzero execution code, definitive CheckTx rejection, or terminally unresolvable signer/fee gate is not green. Preserve its exact truthful state and return only under §15 after every independent cone is complete.

## 17. Required single terminal report

Return one compact report only at the distant terminal or exact stop boundary. Include:

1. order digest and nonconsuming admission receipt;
2. opening and final source/runtime/chain/signer baselines and observation cutoffs;
3. highest consecutively admitted starting state and every newly completed edge;
4. exact current and candidate source, binary, dependency, CometBFT/Cosmos/app versions and applicable advisory disposition;
5. upgrade mechanism, rehearsal, final input digest match, checkpoint, migration/VersionMap/marker, activation, rollback boundary, and AEND 1–3 reproof receipts;
6. exact chain ID, full genesis digest, durable home, validator public identity, signer-state monotonicity, process/supervisor, listeners, height, block, AppHash, and application `Info` evidence;
7. private relay identity, allowlist, listener, fencing, positive/negative, and unknown-reconciliation receipts;
8. preactivation packet retirement and current AEND_6 packet digest;
9. application authority, signer branch/custody, fee payer, denom, gas, exact fee/cap, balance/funding, sequence/nonce, timeout, and opaque signed-payload receipt;
10. every just-in-time effect-consumption receipt actually used;
11. logical effect ID, public transaction hash, CheckTx, inclusion height `H`, block hash, committed execution code, gas/fee/sequence, typed event, exact state/query readback, post-`H` AppHash, and header `H+1` proof;
12. unknown/retry disposition or `NONE`;
13. post-commit restart/recovery and one-shot authority-closure receipts;
14. direct-public native/broadcast/admin/relay negative probes;
15. `AEND_PRODUCT_JOIN_MANIFEST` path/digest and exact next product edge;
16. read-only RCA/bypass receipts or `NONE`; and
17. one exact Owner action or `NONE`.

End with:

```text
AEND_STARTING_STATE = exact admitted state
AEND_FINAL_STATE = exact admitted state
AEND_PRODUCTION_TYPED_CANARY_COMMITTED_READBACK_AND_RECOVERY_GREEN = true | false
AEND_PRODUCT_JOIN_MANIFEST_SEALED = true | false
REAL_AEN_LEDGER_WRITE_VERIFIED = true | false
FINALITY_CLASS = SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED | NOT_VERIFIED
POST_COMMIT_RESTART_AND_RECOVERY_GREEN = true | false
BFT_FAULT_TOLERANCE = 0
INDEPENDENT_VALIDATOR_ATTESTATION = false
AVAILABILITY_CLASS = SINGLE_HOST_OR_EXACT_SOURCE_VERIFIED_TOPOLOGY
NATIVE_VALIDATOR_RPC_PUBLIC = false
PUBLIC_ARBITRARY_TRANSACTION_RELAY = false
NO_PRINCIPAL_TRANSFER = true
ONE_SHOT_CANARY_AUTHORITY_CLOSED = true | false
UPGRADE_CONTROL_EFFECT = NOT_REQUIRED | COMMITTED_GREEN | TERMINAL_REJECTED | OWNER_GATE | UNKNOWN
APPLICATION_AUTHORITY_SETTING_EFFECT = NOT_REQUIRED | COMMITTED_GREEN | TERMINAL_REJECTED | OWNER_GATE | UNKNOWN
PRIVATE_NODE_CANARY_TRANSMISSION_ATTEMPTS = 0 | 1
PRODUCT_6 = false
FULL_OWNER_OBJECTIVE_ACTIVE = false
NETLIFY_CONE = PARKED_NO_NEW_ORDINARY_EFFECT
G0_UI_SOURCE_PEN = NONE
A1_UI_IS_AEN_PREDECESSOR = false
NO_SECRET_SIGNED_BYTES_PRIVATE_KEY_SEED_MFA_PIN_TOKEN_OR_PAYMENT_DATA_ENTERED_AGENT_CONTEXT = true
NEXT_EXACT_PRODUCT_EDGE_OR_OWNER_ACTION = exact value | NONE
```

## 18. Primary technical basis

- CometBFT's critical Tachyon advisory affects v0.38 through v0.38.20, has no effective workaround, and is fixed in v0.38.21: <https://github.com/cometbft/cometbft/security/advisories/GHSA-c32p-wcqj-j677>
- The earlier BitArray network-halt advisory was fixed in v0.38.19; the v0.38.21 floor subsumes it: <https://github.com/cometbft/cometbft/security/advisories/GHSA-hrhf-2vcr-ghch>
- The signed v0.38.25 release, published 2026-07-27, is the current v0.38 patch used as the preferred source-compatible rehearsal target: <https://github.com/cometbft/cometbft/releases/tag/v0.38.25>
- Cosmos SDK documents named upgrade handlers, `VersionMap` migrations, and `StoreLoader` requirements for state-breaking upgrades: <https://docs.cosmos.network/sdk/latest/guides/upgrades/upgrade>
- Cosmos SDK documents that private `TxService/BroadcastTx` accepts already-signed bytes and `BROADCAST_MODE_SYNC` returns the synchronous broadcast result: <https://docs.cosmos.network/sdk/latest/node/txs>
- CometBFT documents that `broadcast_tx_sync` returns CheckTx only, mempool acceptance is not commitment, and the mempool has no strong durability guarantee: <https://docs.cometbft.com/v0.38/core/using-cometbft>
- CometBFT v0.38 ABCI++ documents that `ResponseFinalizeBlock.app_hash` is the application-state commitment included in the next block header, while `Commit` persists the prepared state: <https://docs.cosmos.network/cometbft/v0.38/spec/abci/Methods>
- CometBFT validator signing rules require monotonic height/round/type behavior to prevent conflicting signatures: <https://github.com/cometbft/cometbft/blob/v0.38.x/spec/consensus/signing.md>

## 19. Final command

Admit these exact bytes from the direct authenticated Owner channel and begin from the highest consecutively evidenced AEND state. Work continuously through the entire long wave. Preserve every safety, custody, signer, fee, idempotency, history, and finality predicate; do not skip an edge and do not repeat a completed one.

Do not return merely because `AEND_4`, the upgrade gate, runtime restart, `AEND_5`, `AEND_6`, CheckTx, a transaction hash, inclusion, or H+1 has passed. Return only when the private AEN/AEND production write foundation and product-join manifest are terminal, or when §15 defines one exact irreducible human/safety boundary after every independent cone is complete.
