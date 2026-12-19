# AGNG G0 Public Production Without Arbitrary Private Soak — AEN/aend Clarification and Activation Addendum

**Recipient:** `G0 — CANONICAL PLAN CONTROLLER / OPERATIVE ROOT`  
**Applies to:** `G0`, `C0`, `A0`, `CUR0`, `CUR1`, and `G3`  
**Owner direction date:** `2026-08-06`  
**Mode:** `WRITE_FORWARD + WRITE_FIRST + ACTUAL_SINGLE_ARM_PUBLIC_PRODUCTION`  
**Status:** `OWNER COURSE CORRECTION — APPLY AT NEXT SAFE ATOMIC BOUNDARY`

---

## 0. Owner objective and controlling determination

The active objective is:

```text
ACTUAL_SINGLE_ARM_PUBLIC_AEN_PRODUCTION_NOW
```

Preserve:

```text
CANONICAL_LEDGER_COUNT = 1
AEN_NETWORK_COUNT      = 1
CANONICAL_GENESIS_COUNT = 1
ACTIVE_ARM             = ARM_A
ARM_B_STATE            = NOT_CREATED
```

The Owner does not authorize or request an arbitrary multi-day private-only product phase. The Owner authorizes the shortest lawful transition from the present verified state into the actual persistent AEN runtime, protected public access, wallet-bound user operation, and the exact bounded economic effect already covered by valid Owner authority.

Set:

```text
NO_FIXED_MULTI_DAY_PRIVATE_SOAK_REQUIRED = TRUE
PRIVATE_READINESS_MODE                  = EVENT_AND_EVIDENCE_BOUND
PUBLIC_ACTIVATION_MODE                  = SAME_SEQUENCE_FAIL_CLOSED
PRODUCTION_OBSERVATION_MODE             = LIVE_EVENT_DRIVEN
```

A longer elapsed-time observation may be required only when one exact time-dependent property is itself under test—for example, an epoch boundary, retention/pruning interval, credential renewal, backup schedule, rate-window reset, or suspected resource leak. Any such duration must name the property, evidence, owner, cutoff, and released action. It must block only its dependency cone and must not be described as a generic private burn-in.

Supersede every unexecuted successor whose only purpose is:

- a ceremonial private wait;
- another proxy-live or staging rehearsal;
- a clone-first detour;
- repeated awareness or audit acknowledgement;
- or continuous model watching without a material event predicate.

Reuse all compatible evidence. Execute the actual production path.

---

## 1. Canonical terminology correction

### 1.1 AEN

`AEN` means the **AGNG Economic Network**: the canonical chain identity, genesis, ledger/history, application state machine, validator state, accounts, protocol modules, and admitted public services.

```text
AEN = NETWORK + CHAIN + CANONICAL_STATE + PROTOCOL + SERVICES
```

### 1.2 aend

`aend` is a project-specific executable or production unit associated with running an AEN node. It is not the name of the network itself and is not an official generic CometBFT term.

Before activation, source-verify whether the current `aend` binary:

- embeds CometBFT and the Cosmos SDK application in one process;
- runs only the ABCI application;
- supervises or launches additional processes;
- or is a CLI entry point around another runtime unit.

Use this safe operating instruction:

```text
START THE MANIFEST-BOUND AEN PRODUCTION UNIT AND EVERY COMETBFT,
ABCI, SIGNER, INDEXER, GATEWAY, AND APPLICATION PROCESS THAT THE
SOURCE-VERIFIED RUNTIME TOPOLOGY REQUIRES.
```

Do not infer that one `aend` PID proves that the whole AEN system is live.

```text
AEN  ≠ aend
NETWORK/CHAIN/SYSTEM ≠ NODE EXECUTABLE/PROCESS
```

### 1.3 Replace “private aend”

The phrase `PRIVATE_AEND` caused a false impression of a separate private product phase. Normalize it to:

```text
ACTUAL_AEN_RUNTIME_RUNNING_FAIL_CLOSED
```

It means:

- the real canonical AEN production runtime is executing;
- the production node is writing committed canonical state;
- native validator RPC, administration, secrets, and signers remain private;
- public reads and mutations remain disabled until their exact perimeter predicates pass;
- and no second private AEN, ledger, genesis, or history exists.

This is a short activation state, not a mandatory multi-day destination.

### 1.4 Public, production, access, and confidentiality are separate axes

Use these definitions:

```text
PRODUCTION = real persistent runtime, production identity, durable state,
             actual effects, recovery, monitoring, and receipts

PUBLIC = externally reachable through the admitted protected surface

WALLET_BOUND = the user proves control of a wallet and the server/chain
               authorizes the exact operation under policy

PRIVATE DATA = content readable only under the admitted encryption,
               key, tenant, wallet, and disclosure policy
```

Therefore:

```text
PUBLIC ≠ UNAUTHENTICATED
PUBLIC ≠ ALL DATA PUBLIC
WALLET CONNECTED ≠ AUTHORIZED
RPC REACHABLE ≠ MUTATION PERMITTED
PRODUCTION ≠ PUBLIC
PRIVATE EXPOSURE ≠ NONPRODUCTION
```

A public website without a running AEN chain may be a production website, but it is not a production AEN ledger. A running fail-closed AEN node is production runtime even before its public gateway is opened. The intended system becomes the full product only when the runtime and protected public/wallet surfaces are integrated and verified.

---

## 2. Correct the D1a naming collision

The phrase `D1a durable home` is not presently a stable canonical term. Existing material already uses `AGNG_D1A::🔒` for a source-lock concept. Do not silently reuse the same identifier for runtime storage.

Rename the runtime predicate:

```text
AEND_DURABLE_RUNTIME_HOME_READY
```

If an existing work order must retain `D1a`, bind it explicitly:

```text
D1a_LOCAL_ALIAS = AEND_DURABLE_RUNTIME_HOME_READY
D1a_LOCAL_ALIAS ≠ AGNG_D1A::🔒
```

`AEND_DURABLE_RUNTIME_HOME_READY` requires:

- one persistent, non-temporary runtime location;
- no `/tmp`, `/private/tmp`, Agentastic session directory, disposable worktree, transient build directory, or ephemeral container layer as the canonical home;
- source-verified configuration, genesis, block store, state store, application database, WAL, snapshot, index, and last-sign-state locations;
- exact ownership and restrictive permissions;
- capacity and disk-health floor;
- encryption/custody state where required;
- manifest-bound process supervisor;
- backup and post-launch history-recovery route;
- no secret bytes in capsules, logs, Git, or receipts;
- and exactly one operational production validator key and last-sign state.

Any migration into the durable home must occur at a stable committed boundary. Verify the copied/migrated bytes and metadata, fence the former signer location, and prove that the restore rehearsal cannot sign.

On macOS, the production process must run under the admitted persistent supervisor—normally a correctly configured `launchd` service or another already admitted supervisor—not an interactive Agentastic terminal whose closure terminates the node.

---

## 3. Correct the OPAP state

Normalize `OPAP` to:

```text
OWNER_PRODUCTION_APPLY_PACKET
```

The statements `OPAP_RELEASED` and `OWNER_MUST_FILL_OPAP_FIELDS_NOW` cannot both be true for the same packet revision.

G0 must resolve and publish exactly one state:

```text
OPAP_ACCEPTED
```

with an exact correlated Owner acceptance receipt, or:

```text
OPAP_AWAITING_EXACT_FIELDS_AND_OWNER_ACCEPTANCE
```

The current eight-field projection is:

```text
amount
denomination
source_identity
destination_identity
fee_cap
total_exposure_cap
public_rpc_hostname
portal_domain
```

Do not call this a universal OPAP schema unless the canonical schema says so. It is the current production-apply projection.

```text
PACKET_CREATED
≠ PACKET_FILLED
≠ PACKET_ACCEPTED
≠ EFFECT_AUTHORIZED
```

If exact values and compatible Owner authority are already admitted, bind and execute them without repeated authorization. If any value is absent, surface one consolidated digest-bound packet containing only the missing fields. Field-fill proceeds in parallel with durable-home and fail-closed runtime work. Missing economic fields block only the economic mutation cone; they do not block establishing the actual runtime or a protected read-only public surface.

---

## 4. Binding WRITE_FORWARD state machine

Replace every private-wait or clone-first route with:

```text
CURRENT_RELEASE_AND_CANONICAL_STATE_BOUND
→ AEND_DURABLE_RUNTIME_HOME_READY
→ PRIOR_SIGNER_LOCATION_FENCED_AND_SINGLE_CUSTODY_PROVEN
→ CHECKPOINT_CAUSAL_CUT_SEALED
→ ISOLATED_NON_SIGNING_RESTORE_PROVEN
→ CURRENT_PRODUCTION_APPLY_MANIFEST_FROZEN
→ EXACT_OWNER_AUTHORITY_BOUND_FOR_CURRENT_TRANSITION
→ ACTUAL_AEN_PRODUCTION_UNIT_STARTED_FROM_DURABLE_HOME
→ POST_LAUNCH_HISTORY_RECOVERY_RUNNING
→ INITIAL_COMMITTED_HEIGHT_RECOVERY_BASELINE_VERIFIED
→ EVENT_BASED_PREPUBLIC_RUNTIME_GREEN
→ OUT_OF_PROCESS_PRE_EFFECT_VERIFICATION_GREEN
→ PROTECTED_PUBLIC_RPC_READ_ONLY_GREEN
→ PRIVILEGED_PORTAL_AND_WALLET_MUTATIONS_FAIL_CLOSED
→ EXTERNAL_POSITIVE_AND_NEGATIVE_PERIMETER_PROBES_GREEN
→ EVENT_DRIVEN_MONITORING_SPEND_LIMITS_AND_EMERGENCY_CONTAINMENT_GREEN
→ OPAP_ACCEPTED_OR_PRIOR_EXACT_OWNER_AUTHORITY_BOUND_FOR_THIS_ECONOMIC_EFFECT
→ EXACT_MANIFEST_AUTHORIZED_WALLET_MUTATION_SURFACE_ENABLED
→ BOUNDED_REAL_VALUE_EFFECT_FINALIZED_EXACTLY_ONCE
→ POST_STATE_AND_POST_COMMIT_RECOVERY_VERIFIED
→ OUT_OF_PROCESS_POST_EFFECT_VERIFICATION_GREEN
→ LIVE_GREEN_1
→ BOUNDED_REAL_PRODUCTION_OBSERVATION
→ EVIDENCE_WINDOW_FROZEN
→ BOUNDED_ANTIBODY_AUDIT
→ NO_MATERIAL_FINDING | MINIMUM_CORRECTION_VERIFIED | AFFECTED_CONE_CONTAINED
→ LIVE_GREEN_2
→ ARM_A_POST_EXPOSURE_AUDITED_RELEASE_SEALED
```

Execute each newly released transition in the same control cycle. Public and economic field-fill may run in parallel with durable-home preparation where resources do not collide.

---

## 5. Event-based prepublic runtime predicate

`EVENT_BASED_PREPUBLIC_RUNTIME_GREEN` is not a calendar wait. It passes when the actual manifest-bound production unit, running from the durable home, proves:

- exact binary, release, chain ID, genesis, application, configuration, and validator identity;
- one active production signer and coherent last-sign state;
- the current canonical AA-03 minimum consecutive committed-block predicate within its maximum commit-gap limit;
- independently verified signed commits and application hashes;
- monotonic height and expected state transitions;
- no unexplained round escalation, state divergence, or signer anomaly;
- process-supervisor liveness;
- and post-launch history recovery receiving the committed state.

Source-resolve the existing AA-03 value. Do not invent a stronger count merely to create delay. If no count exists, a minimal prepublic signal may use three consecutive committed heights, followed by the already required external and post-effect evidence; record that as a project choice, not an upstream CometBFT rule.

Unless a fresh terminal receipt already proves restart/WAL/signer recovery for the exact release, configuration, durable home, and supervisor, perform one controlled restart while all public mutation routes remain closed. Prove that:

- the old signer instance is stopped and fenced;
- signer height/round/step never regresses;
- WAL and application recovery complete cleanly;
- chain ID and genesis remain unchanged;
- and new blocks commit after restart.

No 24-hour, 72-hour, or multi-day private wait may be introduced without a named time-dependent predicate. Once this evidence is green, open the protected public perimeter in the same control cycle.

---

## 6. Protected public and wallet-bound operating model

### 6.1 Actual public AEN

The actual AEN production unit must be running and committing blocks. A gateway is not a substitute for the chain.

The validator’s native CometBFT RPC remains loopback/private. The public surface is a real production TLS gateway with:

- deny-by-default route and method policy;
- only the application-required read/query and transaction-submission routes;
- no unsafe, admin, dial, debug, dump, profiler, metrics, signer, database, or process-control routes;
- strict origin, body, pagination, WebSocket, connection, concurrency, and execution-time limits;
- rate limiting and spend/exposure controls;
- structured redacted logs;
- and an emergency public-gateway disable route that leaves private consensus running when safe.

This is not a proxy-live simulation. It is the production security boundary in front of the actual AEN runtime. Because the initial topology has one validator, record the lack of validator redundancy and do not claim high availability, decentralization, or Byzantine fault tolerance.

### 6.2 Wallet-bound access

Wallet possession supplies cryptographic identity and transaction intent. It does not automatically grant every operation.

For portal/session authentication, require a server-verified signature over a domain-separated, single-use challenge binding at minimum:

```text
chain_id
service_origin_or_domain
wallet_address
single_use_nonce
issued_at
expiry
requested_operation_or_request_digest
intended_target_and_value_when_applicable
```

The server must verify signature, freshness, nonce consumption, chain/domain binding, replay protection, and server-side role/tenant/scope/limit policy. Never accept client-supplied roles. Never move a user wallet private key to the server. A connected wallet or rendered portal is not an authorization receipt.

Owner/admin actions retain the stronger privileged authentication and step-up controls already required by the production contract.

### 6.3 User-facing artifact path

The intended user path is:

```text
WALLET-BOUND USER SESSION
→ REGULAR EXCHANGE INPUT
→ AUTHORIZED AI PROVIDER REQUEST
→ PARABLE/ARTIFACT GENERATION
→ PRIVATE CONTENT-ADDRESSED ARCHIVE WRITE
→ DIGEST/TIMESTAMP/AUTHORITY RECEIPT
→ MINIMUM TYPED AEN COMMITMENT/REFERENCE
→ WALLET-SCOPED RESOLUTION AND RETRIEVAL
```

A wallet authenticates or authorizes; it does not make public-chain data confidential. Do not put plaintext prompts, private parables, credentials, decryption keys, or sensitive personal metadata into a publicly replicated ledger. Keep private artifact bytes encrypted in the admitted archive plane. Put the minimum typed commitment, content digest, encrypted/reference locator where safe, lifecycle state, and receipt into AEN. Any proposal to store ciphertext directly on-chain requires a separate privacy, retention, key-loss, and long-term cryptographic-risk gate.

---

## 7. Public activation sequence

Use this exact fail-closed order:

1. Prepare and verify the durable runtime home.
2. Fence all previous signer locations.
3. Restore-prove the current checkpoint in a non-signing isolated environment.
4. Freeze the phase-current production manifest and bind the Owner authority required for the current transition; mark unresolved later economic fields `GATED` rather than inferring them.
5. Start the actual source-verified AEN production unit from durable storage.
6. Activate post-launch history recovery and establish its initial committed-height baseline.
7. Satisfy `EVENT_BASED_PREPUBLIC_RUNTIME_GREEN`.
8. Complete independent pre-effect verification.
9. Open the public gateway in read/health-only mode.
10. Open the portal with every state-changing route fail-closed.
11. Run external positive and negative RPC, TLS, origin, rate-limit, portal, wallet, authentication, and authorization probes.
12. Prove monitoring, cost/exposure limits, and emergency containment with fresh production evidence.
13. Bind `OPAP_ACCEPTED_OR_PRIOR_EXACT_OWNER_AUTHORITY_BOUND_FOR_THIS_ECONOMIC_EFFECT`.
14. Atomically enable only the exact manifest-authorized wallet mutation surface.
15. Execute the exact bounded real-value effect once.
16. Reconcile submission, inclusion, execution, fee, sequence/nonce, committed height, signed commit, application hash, and authoritative post-state.
17. Observe the next committed height carrying the relevant commit/post-state evidence; use another height only as a bounded continuity check, not an invented finality law.
18. Create and verify the post-commit recovery point.
19. Emit `LIVE_GREEN_1` only from exact receipts.
20. Continue into the bounded live observation and antibody audit without voluntarily stopping a healthy sole validator.

---

## 8. Monitoring without idle model lanes

The continuous components are the production services and deterministic observability controls—not continuously reasoning AI sessions.

Before enabling mutations, bind:

- the persistent process supervisor;
- health checks;
- structured redacted logs;
- chain/finality, RPC, portal, auth, storage, resource, and spend metrics;
- exact alert thresholds and event routes;
- emergency containment controls;
- observation start and terminal cutoff/predicate;
- and the minimum evidence set.

After installation and receipt:

```text
C0/A0/CUR0/CUR1/G3 RETURN RECEIPTS
→ RELEASE PENS
→ PARK
```

Reactivate the minimum role only on:

- process exit or restart;
- finality or commit-gap breach;
- signer/state anomaly;
- authentication/authorization anomaly;
- gateway abuse or resource threshold;
- cost/exposure threshold;
- scheduled evidence cutoff;
- or satisfaction of the terminal observation predicate.

Do not create polling waves, open-terminal watchers, repeated awareness acknowledgements, or permanently occupied Agentastic sessions. If event delivery is unavailable, permit one scheduled bounded reassessment at the declared cutoff. Absence of organic traffic is an evidence limitation, not an indefinite wait.

---

## 9. Authority, role, and barrier rules

G0 may use the existing Owner production authority to establish the durable home, start/stop/restart the existing manifest-bound services, deploy the already selected protected gateway and portal targets, use admitted provider credits within existing caps, and execute an exact previously accepted bounded economic effect without asking again.

One exact Owner gate remains required only for a missing or changed:

- denomination, amount, source, destination, fee cap, or exposure cap;
- provider/project/account or spend limit;
- chain, genesis, Arm, key identity, or signer custody;
- hostname/deployment target not already authorized;
- newly public method or weakened authorization policy;
- destructive reset/migration;
- or compensation/new economic retry.

If only economic fields are missing, proceed through the running AEN and protected public read-only surface; hold only the economic mutation cone.

Role boundaries remain:

- `G0`: plan reconciliation, fan-in, exact admission, production orchestration, and next-write dispatch;
- `C0/A0`: effectful execution only under exact fenced resource pens;
- `CUR0`: bounded independent pre-effect/post-exposure verification; no production pen;
- `CUR1`: nonblocking RCA/QC trend analysis only;
- `G3`: event-driven critical-path refocus only; no production pen and no repetitive watcher messages.

Awareness does not gate. QC does not gate. A genuine failed required predicate gates only its affected cone.

---

## 10. Failure containment

```text
AEN_RUNTIME_OR_SIGNER_AMBIGUITY
→ FENCE SIGNER
→ STOP ONLY THE VALIDATOR IF REQUIRED
→ PRESERVE CANONICAL HISTORY
→ RECONCILE BEFORE RESTART
```

```text
RPC_ATTACK_OR_GATEWAY_FAILURE
→ DISABLE OR RESTRICT PUBLIC GATEWAY
→ KEEP PRIVATE CONSENSUS LIVE WHEN STATE AND SIGNING ARE SOUND
```

```text
PORTAL_OR_WALLET_AUTHORIZATION_FAILURE
→ DISABLE MUTATION ROUTES
→ KEEP SAFE READS AND CONSENSUS LIVE
```

```text
UNKNOWN_TRANSACTION_RESULT
→ CLOSE MUTATION ROUTE
→ RECONCILE TRANSACTION HASH + LOGICAL EFFECT ID + NONCE/SEQUENCE + STATE
→ NEVER BLIND-RESEND
```

```text
BASELINE_OR_MANIFEST_DRIFT
→ ABORT STALE APPLY
→ FREEZE SUCCESSOR MANIFEST
→ REVERIFY ONLY AFFECTED CONE
```

After public finality, never restore the pre-live checkpoint in a way that erases acknowledged canonical history. Roll software back where compatible; roll chain state forward; compensate only under separate exact authority.

---

## 11. Required receipts and terminal report

At minimum, bind:

```text
AEND_DURABLE_RUNTIME_HOME_RECEIPT
SINGLE_SIGNER_FENCING_AND_CUSTODY_RECEIPT
ISOLATED_NON_SIGNING_RESTORE_RECEIPT
CURRENT_PRODUCTION_MANIFEST_RECEIPT
OPAP_STATUS_AND_OWNER_AUTHORITY_RECEIPT
ACTUAL_AEN_PRODUCTION_UNIT_START_RECEIPT
EVENT_BASED_PREPUBLIC_RUNTIME_RECEIPT
POST_LAUNCH_HISTORY_RECOVERY_RECEIPT
OUT_OF_PROCESS_PRE_EFFECT_VERIFIER_RECEIPT
PROTECTED_PUBLIC_RPC_READ_ONLY_RECEIPT
PUBLIC_PERIMETER_PROBE_RECEIPT
WALLET_AUTHENTICATION_AND_AUTHORIZATION_RECEIPT
MUTATION_SURFACE_ENABLE_RECEIPT
REAL_VALUE_EFFECT_AND_POST_STATE_RECEIPT
OUT_OF_PROCESS_POST_EFFECT_VERIFIER_RECEIPT
POST_COMMIT_RECOVERY_RECEIPT
LIVE_GREEN_1_RECEIPT
ANTIBODY_AUDIT_RECEIPT
LIVE_GREEN_2_RECEIPT
```

G0 must report plainly:

- what `aend` was source-verified to own or launch;
- the durable production-home state;
- whether OPAP is accepted or awaiting fields;
- the exact current AEN chain/genesis/height/application state;
- whether the native validator RPC remains private;
- the protected public RPC and portal state;
- the wallet-bound authorization state;
- the real-value effect and reconciliation state;
- the live observation predicate and next event trigger;
- any exact Owner gate;
- and the next minimum effectful write.

---

## 12. Final WRITE_FORWARD instruction

At every material edge, G0 must do exactly one:

- execute the next released state transition;
- continue an already running effect under deterministic event-driven observation;
- contain exactly the affected cone;
- or surface one exact Owner gate.

The following are not terminal dispositions:

```text
READY
MONITORING WITHOUT A TERMINAL EVENT
AWAITING AWARENESS
PRIVATE SOAK
REVIEW RECOMMENDED
PUBLIC SHELL LIVE
```

Once durable-home, restore, manifest, and authority predicates pass, the same-cycle next write is:

```text
START ACTUAL AEN PRODUCTION UNIT FROM DURABLE HOME
```

Once event-based prepublic runtime, recovery, verification, and perimeter predicates pass, the same-cycle next write is:

```text
OPEN PROTECTED PUBLIC READ SURFACE
→ VERIFY EXTERNALLY
→ ENABLE ONLY EXACT AUTHORIZED WALLET MUTATION SCOPE
→ EXECUTE BOUNDED REAL-VALUE EFFECT
```

Do not wait for Arm B.  
Do not invent a multi-day private phase.  
Do not keep model agents awake merely to watch.  
Do not expose raw validator RPC.  
Do not confuse wallet identity with authorization or confidentiality.  
Run the actual chain, expose the protected product, verify the actual effect, and continue.

---

## Research basis

- Cosmos SDK applications conventionally produce a node daemon binary whose `start` command runs the SDK application and CometBFT, while a separate node home holds runtime configuration and chain data: [Cosmos SDK blockchain structure](https://docs.cosmos.network/sdk/latest/learn/concepts/sdk-structure).
- CometBFT defines operational evidence through blocks, commits, application state, WAL recovery, supervision, metrics, and protected networking; it does not prescribe a generic multi-day private burn-in: [Running CometBFT in production](https://docs.cometbft.com/v0.38/core/running-in-production), [CometBFT metrics](https://docs.cometbft.com/v0.38/core/metrics), and [CometBFT consensus](https://docs.cometbft.com/v0.38/spec/consensus/consensus).
- CometBFT discourages public RPC exposure, especially on validators, and states that unsafe RPC must never be public: [CometBFT RPC production guidance](https://docs.cometbft.com/v0.38/core/running-in-production).
- Cosmos accounts use signatures to authorize transactions; signatures, sequences, fees, and chain identity participate in transaction authorization and replay prevention: [Cosmos SDK accounts](https://docs.cosmos.network/sdk/latest/learn/concepts/accounts), [transactions](https://docs.cosmos.network/sdk/latest/learn/concepts/transactions), and [signing/encoding](https://docs.cosmos.network/sdk/latest/learn/concepts/encoding).
