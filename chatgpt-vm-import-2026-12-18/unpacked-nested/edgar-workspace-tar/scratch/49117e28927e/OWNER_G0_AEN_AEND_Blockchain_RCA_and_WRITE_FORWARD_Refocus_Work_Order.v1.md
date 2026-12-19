# OWNER → G0 AEN/AEND Blockchain RCA and WRITE_FORWARD Refocus Work Order v1

**Issued:** 2026-08-07  
**Direct recipient:** G0 operative root, authenticated non-Cursor instance  
**Artifact class:** self-contained Owner steering, authority, and execution order  
**Operating mode:** `WRITE_FORWARD | WRITE_FIRST | AEN_AEND_PRIMARY | RCA_IN_PARALLEL | PORTAL_PARKED`

## 1. Controlling direct order

This is a direct authenticated Owner order to G0. It preserves every existing chain-integrity, signer-custody, secret, economic, idempotency, and no-destructive-reset ceiling. It supersedes only the former scheduling priority that placed the public portal ahead of the independently runnable AEN/AEND cone.

It does not erase or invalidate any effect already completed and verified. It does not require a G0 acknowledgement, PEACH injection, A1 acknowledgement, Cursor acknowledgement, historical packet, or reproduction of earlier order bytes before work begins.

```text
MISSION_ID = AGNG_G0_AEN_AEND_BLOCKCHAIN_REFOCUS_2026_08_07_V1
AUTHORITY_GENERATION = 1
INITIAL_MISSION_CUSTODIAN_ROLE = G0
CURRENT_MISSION_CUSTODIAN = ONE_PLATFORM_AUTHENTICATED_REGISTERED_G0_INSTANCE
PRIMARY_CURRENT_OPERATIVE_CONE = CANONICAL_AEN_AEND_RUNTIME_AND_LEDGER
G0_UI_SOURCE_PEN = NONE
A1_UI_IS_AEN_PREDECESSOR = false
NETLIFY_USAGE_EXCEEDED_BLOCKS_AEN = false
RCA_BLOCKS_AEN_BASELINE = false
CURSOR_PARTICIPATION_REQUIRED = false
NO_GENERIC_REAUTHORIZATION_REQUIRED = true
MISSION_CLOSE =
  (AEND_7_REAL_LEDGER_WRITE_FINALIZED_READBACK_AND_RECOVERY_GREEN
   AND NO_ACTIVE_PENDING_OR_UNKNOWN_RUNTIME_OR_ON_CHAIN_EFFECT
   AND NETLIFY_EFFECT_TERMINAL_OR_DURABLY_QUARANTINED_READ_ONLY
   AND ALL_ACTIVE_AEND_TARGET_PENS_RELEASED)
  OR AUTHENTICATED_OWNER_SUPERSESSION_OR_REVOCATION
```

`G0` is a role, not a bearer identity. Only the platform-authenticated G0 instance receiving this Owner order may claim the mission. A copied role label, hash, prompt, or local narrative receipt is not identity or authority. The authenticated Owner channel proves provenance; the detached SHA-256 sidecar proves byte integrity.

G0 shall immediately:

1. classify the previously unreported AEN execution state;
2. launch one independent read-only RCA sub-agent;
3. perform one bounded reconciliation of the open Netlify member attempt and park that cone;
4. bind the canonical AEN/AEND source, chain, runtime, signer, and listener baseline in parallel; and
5. execute the earliest missing safe AEN edge without waiting for the RCA, Netlify billing, A1, or another prompt.

Do not respond with a plan and stop.

After mission close or authenticated revocation, no new mutation may be released under this order. Any already-unknown effect remains read-only reconciliation work against its original bytes and effect ID; closure or revocation never authorizes retry, compensation, or replacement.

## 2. Executive interpretation and priority correction

The supplied continuation receipt shows substantial Netlify release engineering. It does not, by itself, show that G0 seized A1's UI source pen. It also does not prove that no AEN work occurred: AEN may be green but unreported, partially executed, not started, or blocked.

The defect requiring correction is that the prior order declared private AEN work independently runnable, yet the returned receipt reports no authoritative AEN/AEND axis, while several portal-release corrections consumed the control cycle and `NETLIFY_USAGE_EXCEEDED` became the global stopping point.

First classify with evidence:

```text
AEN_EXECUTION_ACCOUNTING =
  DONE_UNREPORTED
  | PARTIAL
  | NOT_STARTED
  | BLOCKED
  | GREEN
```

Then preserve the highest consecutively proven AEN state and execute its next missing edge. Receipt omission is `UNPROVEN`, not automatic failure and not permission to replay a completed chain effect.

The scheduling correction is:

```text
NETLIFY_CONE = PARKED_PROVIDER_BLOCKER_AFTER_ONE_RECONCILIATION
A1_UI_SOURCE_CONE = INDEPENDENT_AND_UNDISTURBED
AEN_AEND_CONE = ACTIVE_OWNER_PRIORITY
PUBLIC_PORTAL_IS_AEN_RUNTIME_PREDECESSOR = false
PROVIDER_GENERATION_IS_AEN_RUNTIME_PREDECESSOR = false
PRINCIPAL_TRANSFER_TERMS_ARE_AEN_RUNTIME_PREDECESSOR = false
OPTIONAL_PUBLIC_RPC_IS_AEN_PRIVATE_RUNTIME_PREDECESSOR = false
```

G0 shall not wait for Netlify credit restoration or A1 UI completion before advancing canonical chain identity, private runtime, signer fencing, recovery, deterministic AEN execution, or the narrow private transaction path.

## 3. Current checkpoint: evidence leads, not parent authority

Reconcile these reported facts once against the exact local receipt and current provider state. Preserve matching evidence; do not replay completed portal effects for ceremony.

```text
prior mission                         = AGNG_G0_MINIMUM_LIVE_FUNCTIONAL_AEN_2026_08_07_V1
reported admitted order digest        = 76cb6ae1a2dc2327820cff8603eb71cd13b2b33994fe2f956917cb16ee003c72
reported admission digest             = fa730ce7a95de14554abb8f99b3e2830b811e67a2ec2718f2073f597de050e84
reported continuation receipt digest  = c60dc7832ac0642cc47ae3ac8c34eb5495adc7f5b3914ceb61642f1a40a76121
reported release HEAD                 = 915f826bd5abcc580ff5e7caf3475f660d0989d7
reported release seal prefix          = 4e6b43b1
reported release ID prefix            = 2a4329f7
reported Netlify plan                 = Personal
reported Netlify state                = USAGE_EXCEEDED; no payment method on file
reported A1 successor UI              = independent; not a predecessor
```

Reported current deploy state:

```text
device            = deploy 6a764dc21830de6effe19b48; published
deletion-storage  = deploy 6a764df7e6d60fb4cb772b96; published
retention         = deploy 6a764e2ec567979949e8e380; published
member            = open attempt prefix 8b79d6fb; deployId reported null;
                    safe baseline deploy prefix 6a764ba4
```

Reported release corrections:

```text
TS18046 projector type correction     = commit 994345b
schedule-only authority projection    = commit 648f959
forest re-pin                         = commit 915f826
```

These are distinct reported fingerprints. Do not falsely call them one recurring bug merely because they occurred on the same portal edge. They still require the RCA because two or more correction cycles on that edge produced no portal terminal and the independent AEN axis disappeared from the receipt.

If the earlier receipt file is available, verify its exact bytes and use the untruncated identifiers there. If unavailable or if an earlier authoring copy has another digest, record that bounded evidence limitation and continue under this self-contained order. Do not ask the Owner to resend earlier packets to begin AEN work.

## 4. Authority, role split, and effect ceiling

### 4.1 G0's AEN/AEND authority

Under this direct order, G0 may autonomously:

- inspect nonsecret source, manifests, dependency locks, build outputs, configuration metadata, process state, supervisor state, listeners, public chain identity, public signer identity, and sanitized receipts;
- modify, test, build, commit, and integrate source in the exact AEN daemon, Cosmos application/module, private relay, supervisor, recovery, and protected-read dependency cones;
- prepare and validate deterministic, provider-free AEN message, keeper, event, query, idempotency, relay, reconciliation, and recovery candidates;
- install, load, start, gracefully stop, restart, or reload the exact admitted AEND service using the same chain, genesis, durable home, data, configuration, and signer after the applicable baseline and fencing predicates pass;
- apply the newest source-compatible patched release on the existing dependency line after application, history, determinism, and recovery tests pass;
- correct loopback/private listener configuration and fail-closed supervisor behavior;
- run nonmutating external negative probes against native RPC, broadcast, gRPC, REST, EVM write, debug, metrics, and admin surfaces;
- cancel or disable exactly one source- and provider-proven hazardous Netlify schedule, hook, or background trigger only under current target custody, a just-in-time containment-effect receipt, expected-remote-state verification, and terminal disable verification; this authority permits no deploy, rollback rehearsal, or ordinary release mutation;
- prepare and freeze one exact provider-free, no-principal AEN production canary packet; and
- make at most one initial canary submission after the exact signer and fee branch in §8.8 is current; any later identical-byte retransmission is allowed only by the proven-noncommitment reconciliation law in §8.6 and a fresh submission receipt.

Each service lifecycle or transaction-submission effect receives its own just-in-time effect receipt. Source preparation and read-only discovery do not pre-consume later effect receipts.

### 4.2 A1 owns UI

```text
A1 owns:
  UI composition and visual design
  accessibility and responsive behavior
  wallet-facing and member-facing UI states
  A1-03 through A1-10
  UI source verification and immutable UI delta

G0 owns:
  AEN/AEND source and runtime
  chain and genesis identity
  daemon build and dependency security
  supervisor and service lifecycle
  validator and signer fencing
  private transaction relay
  typed ledger implementation
  recovery and committed-state/finality evidence
```

G0 may freeze exact API, schema, receipt, and state contracts for A1. It shall not redesign, restyle, or independently implement A1's UI. If an unavoidable AEN build correction touches an A1-owned path, G0 freezes the minimal interface delta and joins it only through an exact noncolliding source-port; it does not take the UI pen.

### 4.3 Prohibitions

This steering order does not authorize:

- ordinary Netlify deploy, redeploy, billing mutation, payment entry, new site, new domain, or portal redesign, except the exact emergency containment in §5;
- production Supabase schema, grant, RLS, Storage, key, or object changes;
- provider-generation calls, provider spend, private archive writes, or product activation;
- principal transfer, bank/IBC/staking/governance/validator/admin/contract/EVM economic transaction, or compensation;
- a new or changed genesis, chain ID, canonical ledger, Arm B, replacement chain, or second persistent ledger;
- `unsafe_reset_all`, validator-state reset, history erasure, unverified restore, or destructive database/WAL surgery;
- a second concurrently active instance of the same validator consensus signer or application-committer identity;
- public native validator RPC, raw gRPC/REST, arbitrary transaction relay, WebSocket, generic JSON-RPC POST, unsafe, debug, metrics, or admin exposure;
- private-key, seed, mnemonic, wallet secret, signer key, password, token, cookie, MFA material, recovery code, payment-card, or bank data entering any agent, prompt, log, receipt, command argument, clipboard capture, screenshot, or model-visible output;
- blind provider or transaction retry;
- any pre-broadcast raw transaction signature or signed transaction bytes entering agent/model context; or
- calling a fixture, test harness, process, empty block, transaction hash, or CheckTx result a verified AEN ledger write.

### 4.4 Secret and signer boundary

G0 may record only public signer identity, an opaque nonsecret custody reference, presence/version/permission metadata, and a fingerprint derived solely from the already-public consensus/application public key or issued by the custody provider as nonsecret metadata. It shall not fingerprint secret bytes, open, copy, print, hash into a low-entropy oracle, relocate, or expose the validator private-key file or application signer secret.

Before a real wallet unlock, password, MFA, PIN, recovery, or signing surface appears, every agent-controlled browser, screen, DOM, screenshot, OCR, clipboard, keystroke, recording, and logging observer stops. The Owner acts on a trusted out-of-band wallet surface. Before confirmed submission, any signature or signed transaction bytes are effect-capable authorization material. They may pass only from the trusted wallet or non-exportable committer into a typed, non-observable signer/relay broker outside model context. G0 receives only a public signer address, opaque signed-payload reference, signed-bytes digest, expiry, and sanitized verification status; after submission it may also receive the public transaction hash and public-chain evidence. The broker releases the exact bytes only to the currently fenced private relay after the submission receipt is consumed.

## 5. Park and quarantine the Netlify cone

G0 shall perform exactly one bounded read-only provider reconciliation of the member attempt identified by the exact local continuation receipt. Classify:

```text
MEMBER_DEPLOY_ATTEMPT =
  ABSENT
  | FAILED_TERMINAL
  | ACTIVE
  | PENDING
  | SUCCEEDED
  | UNKNOWN
```

Also perform one bounded safety inventory of the three published support units' current schedules, background functions, hooks, and triggers. Determine whether any current deployed function can mutate storage, Supabase, AEN, signer state, or another external target without a new request. This order authorizes one narrowly scoped emergency pause or disable only when a currently active trigger is source- and provider-proven capable of causing an unauthorized AEN, signer, secret, storage, database, or economic mutation. Before containment, bind the exact trigger and target, prove current Netlify custody, consume a target-specific emergency-containment receipt, and bind rollback/re-enable criteria. No deploy, build, environment change, billing change, or unrelated trigger modification is authorized. If exact containment custody is unavailable, quarantine the threatened dependent target and return one falsifiable containment blocker. Otherwise leave the published deployments untouched.

If the member attempt is `ABSENT` or `FAILED_TERMINAL`, close its release attempt, preserve the last known member baseline, release the active execution pen, and park at `NETLIFY_USAGE_RESTORED_AND_FRESH_TARGET_CUSTODY`.

If it is `ACTIVE`, `PENDING`, or `UNKNOWN`:

- retain G0's durable external fence and target quarantine for that exact Netlify target;
- issue no new deploy, build trigger, rollback rehearsal, or custody transfer;
- release the active model lane, but retain the external target custody, fence, and quarantine until the attempt is terminal and custody transfers explicitly;
- reconcile only on a provider event or exact manual resume; and
- prohibit A1 or another actor from deploying to the affected target until the attempt is terminal and custody transfers explicitly.

If it is `SUCCEEDED`, bind the actual deploy ID and published pointer, close the attempt, and still park new publication while `USAGE_EXCEEDED` persists.

```text
NETLIFY_CONE = PARKED_PROVIDER_BLOCKER
NETLIFY_ORDINARY_RELEASE_MUTATION = false
NETLIFY_EMERGENCY_CONTAINMENT_EFFECT = NONE | EXACT_RECEIPT_REFERENCE
NETLIFY_RESUME_EVENT =
  USAGE_EXCEEDED_CLEARED
  AND MEMBER_ATTEMPT_TERMINAL
  AND AUTOMATIC_TRIGGERS_RECONCILED
  AND FRESH_TARGET_CUSTODY_ACQUIRED
```

Do not repeat the already-delivered Owner billing prompt. Do not hold a polling agent or consume another work wave while parked. G0 silence or inactivity never transfers Netlify custody to A1.

## 6. Mandatory independent self-critical RCA and anti-loop law

### 6.1 Launch now, without blocking AEN

G0 shall immediately admit exactly one independent non-Cursor read-only RCA sub-agent. Reconcile by the exact `RCA_ID` first; if no current instance exists, spawn one, and never create a duplicate instance merely to refresh the audit:

```text
RCA_ID = G0_PRIORITY_DRIFT_AND_REPEAT_FAILURE_RCA_V1
EXTERNAL_EFFECT_AUTHORITY = NONE
SOURCE_OR_TARGET_PEN = NONE
OVERALL_MISSION_DECISION_AUTHORITY = false
RCA_BLOCKS_AEN_BASELINE = false
```

The RCA runs concurrently with the AEN/AEND opening baseline. G0 remains the sole integrator and adjudicator. The RCA may inspect receipts, logs, diffs, tests, schedules, work queues, and nonsecret state; it may not edit source, invoke Netlify, touch the runtime, stop/start a service, access signer material, or become a synchronization barrier.

### 6.2 RCA trigger law

RCA is mandatory when any condition is true:

1. the same normalized failure fingerprint recurs after one targeted correction;
2. two correction attempts, whether the same or different fingerprints, occur on one dependency edge without advancing its declared state;
3. two consecutive control cycles omit advancement or an exact hard-stop receipt for the Owner-priority AEN/AEND cone while a runnable AEN edge exists;
4. a blocker on an independent cone causes global execution to stop;
5. an active pen or model lane is held while waiting for an Owner/provider event;
6. G0 modifies A1-owned UI paths without a proven AEN integration dependency and exact join;
7. a full rebuild, re-pin, deploy, or audit is repeated without new discriminating evidence or material baseline drift; or
8. the same logical edge and materially unchanged opening-baseline digest return without a new terminal result.

For this checkpoint, conditions 2 through 5 must be evaluated. Condition 1 is not presumed merely from the three distinct reported portal fingerprints.

### 6.3 RCA evidence and self-critical questions

The RCA binds:

- the admitted mission digest and current receipt;
- the last correction attempts, normalized fingerprints, exact commands, logs, commits, diffs, and pre/post state;
- the state each attempt advanced, or `NONE`;
- current active, pending, unknown, and terminal external effects;
- every pen, fence, lease, worker, hook, and automatic trigger;
- the prior dependency graph and last dispatched work waves;
- A1's exact current source scope; and
- current AEN manifest, binary/dependencies, home, chain/genesis, process/listeners, signer/last-sign metadata, height/AppHash, supervisor, recovery, and private-read state.

It answers:

1. Which exact Owner terminal did each correction advance?
2. Was each defect an immediate AEN predecessor, a later product join, or independent?
3. Why were independently runnable cones serialized?
4. Was portal-first priority incorrectly converted into a global barrier?
5. Was a toolchain, generated-state, projector, or provider defect misclassified as application/UI work?
6. What did each correction predict, and why did the next distinct failure escape that prediction?
7. Would bypassing or parking the defect falsify chain identity, determinism, signer uniqueness, history, recovery, perimeter, fee authority, finality, or readback?
8. Is the next proposed action a discriminating causal experiment or another full-cycle rerun?
9. Did G0 duplicate A1's lane?
10. What is the shortest safe AEND route that excludes the blocked portal?

### 6.4 Stop-weight and bypass analysis

For each defect, record:

```text
D = dependency on the next AEN edge
    0 independent | 1 later join | 2 immediate predecessor

H = harm if bypassed
    0 cosmetic/reversible | 1 contained functional loss | 2 integrity/custody/economic risk

U = unresolved effect or custody
    0 closed | 1 bounded local uncertainty | 2 external/signer/transaction outcome unknown

STOP_WEIGHT = D + H + U

0–2 = BYPASS_OR_DEFER_AND_CONTINUE_AEN
3–4 = ONE_BOUNDED_TARGETED_CORRECTION_THEN_REASSESS
5–6 = STOP_ONLY_THE_AFFECTED_DEPENDENCY_CONE
```

The score is an executive routing aid and never overrides these hard stops:

```text
CHAIN_OR_GENESIS_IDENTITY_MISMATCH
DUPLICATE_OR_UNFENCED_SIGNER
PRIV_VALIDATOR_LAST_SIGN_STATE_AMBIGUITY_OR_REGRESSION
DESTRUCTIVE_RESET_HISTORY_ERASURE_OR_UNVERIFIED_RESTORE_RISK
CURRENT_INADMISSIBLE_CONSENSUS_SECURITY_FLOOR
NONDETERMINISTIC_OR_INCOMPATIBLE_APPLICATION_STATE_TRANSITION
UNKNOWN_ON_CHAIN_OR_ECONOMIC_EFFECT
SECRET_OR_PRIVATE_KEY_EXPOSURE
UNRESOLVED_RUNTIME_TARGET_CUSTODY_COLLISION
```

`NETLIFY_USAGE_EXCEEDED` has dependency weight zero for AEND private runtime and the typed write candidate. It is parkable, not an AEN hard stop.

A bypass is permitted only when it proves the same terminal predicate without weakening an identity, determinism, signer, history, state-continuity, private-perimeter, fee/signature, idempotency, finality, or readback invariant. Otherwise contain or fix only the affected cone.

### 6.5 Anti-loop terminal

```text
CORRECTION_BUDGET_PER_FRESH_FAILURE_FINGERPRINT = 1
CORRECTION_ATTEMPTS_PER_EDGE_BEFORE_MANDATORY_RCA = 2
INDEPENDENT_RCA_RUNS_PER_UNCHANGED_TRIGGER = 1
POST_RCA_REMEDIATION_WITHOUT_NEW_EVIDENCE = 1
```

The RCA chooses exactly one disposition:

```text
MINIMUM_REPAIR
BYPASS_WITH_EQUIVALENT_TERMINAL_PROOF
SPLIT_DEPENDENCY
CONTAIN_AND_CONTINUE
PARK_AT_NAMED_EVENT
EXACT_OWNER_GATE_ALREADY_DELIVERED
TERMINAL_FAIL_CLOSED
RETIRE
```

`AUDIT_AGAIN`, `RETRY_LATER`, `WAITING_FOR_SOMEONE`, a new wave number, a new timestamp, or another full-cycle rerun against unchanged evidence are prohibited. An unknown external or on-chain result always reconciles and never retries.

The RCA emits one compact `G0_AEND_FOCUS_RCA.v1.json` with its timeline, causal chain, earliest bypass point, scheduling invariant violated or preserved, stop weights, chosen dispositions, and one durable routing correction. Then it terminates.

## 7. Canonical AEND state axis

G0 shall project exactly one noncomposite AEND state in every subsequent status. `UNPROVEN` means evidence is absent; it is not permission to replay an effect.

```text
AEN = the one canonical network, ledger, application state, and history.
aend = the project executable/service that participates in running AEN.
AEND_* = this work order's control-state axis; it is not a second network,
         ledger, daemon, or product.
```

```text
AEND_UNPROVEN
AEND_0_UNBOUND
AEND_1_CANONICAL_IDENTITY_BOUND
AEND_2_SECURITY_AND_PRIVATE_PERIMETER_GREEN
AEND_3_SINGLE_VALIDATOR_RUNTIME_AND_RECOVERY_GREEN
AEND_4_TYPED_AEN_TRANSACTION_CANDIDATE_GREEN
AEND_5_PRIVATE_RELAY_AND_RECONCILIATION_GREEN
AEND_6_EXACT_PRODUCTION_CANARY_PACKET_FROZEN
AEND_7_REAL_LEDGER_WRITE_FINALIZED_READBACK_AND_RECOVERY_GREEN
```

The edge definitions are:

| State | Exact meaning |
|---|---|
| `AEND_0_UNBOUND` | Canonical source, runtime, data, service, and receipt locations are found or each has one falsifiable route. |
| `AEND_1_CANONICAL_IDENTITY_BOUND` | Source, binary, home, genesis, running chain, codecs, public signer identity, and actual listener identity agree. |
| `AEND_2_SECURITY_AND_PRIVATE_PERIMETER_GREEN` | The exact dependency graph satisfies current applicable advisories and native write/control surfaces remain private. |
| `AEND_3_SINGLE_VALIDATOR_RUNTIME_AND_RECOVERY_GREEN` | One fenced signer and one supervised private runtime follow the configured block policy and have current non-destructive recovery evidence. |
| `AEND_4_TYPED_AEN_TRANSACTION_CANDIDATE_GREEN` | One exact source-derived deterministic typed AEN state-transition candidate, event, query/readback, and duplicate-effect invariant pass isolated tests. |
| `AEND_5_PRIVATE_RELAY_AND_RECONCILIATION_GREEN` | The candidate is active in the current private runtime and one schema-bound relay can submit only the admitted transaction and reconcile rejection, commit, and unknown outcomes. |
| `AEND_6_EXACT_PRODUCTION_CANARY_PACKET_FROZEN` | One exact provider-free, content-free, no-principal canary is frozen and its exact signer/fee authority is current. If that authority is absent, remain at `AEND_5_PRIVATE_RELAY_AND_RECONCILIATION_GREEN` and park at the exact signer action. |
| `AEND_7_REAL_LEDGER_WRITE_FINALIZED_READBACK_AND_RECOVERY_GREEN` | The canary is submitted once, executes successfully in a committed block, is read back exactly, and leaves the current non-destructive recovery capability bound to the post-state. If any post-commit lifecycle event occurs, post-restart readback must also pass. |

State admission is monotonic only across consecutively proven edges. A later-looking height, process, URL, transaction hash, or receipt cannot skip an earlier missing edge. Preserve evidence still bound to the same source, binary, genesis, data, signer, and runtime baseline; do not recreate it for ceremony.

For compact edge headings only, `AEND_n` means the one full enum identifier with the same ordinal. Every machine receipt and state projection must emit the full identifier, never the abbreviated alias.

Keep separate truth axes:

```text
PORTAL = PARKED_USAGE_EXCEEDED | PUBLIC_MVP_LIVE | OTHER_EXACT_STATE
A1_UI = INDEPENDENT_CURRENT_STATE
AEND = ONE_AEND_STATE
PRODUCT = CURRENT_SOURCE_PROVEN_STATE
VALUE = CURRENT_SOURCE_PROVEN_STATE
```

`AEND_7` proves a real AEN ledger canary. It does not by itself prove `PRODUCT_6`, unrestricted public writes, UI completion, private-archive completion, provider-backed generation, or a principal-transfer `VALUE_6` effect.

## 8. Immediate AEND WRITE_FORWARD execution

### 8.1 Opening accounting and baseline

At the same atomic boundary as the RCA launch, G0 shall:

1. source-resolve one canonical durable, non-temporary, owner-controlled control/receipt root;
2. use an existing canonical root if one exists and never create a second to avoid reconciliation;
3. if none exists, create exactly one sanitized owner-only root at a durable recovery-bound location, with directory mode `0700` and receipt files mode `0600`;
4. bind repository, worktree, ref, HEAD, tree digest, dirty-state digest, runtime digest, listener digest, service/supervisor digest, chain-state observation height, and observation cutoff;
5. inventory prior AEN receipts and classify `AEN_EXECUTION_ACCOUNTING`; and
6. set the highest consecutively proven AEND state and dispatch only its earliest missing edge.

Source changes already owned by another active pen are not silently incorporated. Dirty bytes are classified by owner and dependency cone; unaffected AEND work continues. No repository-wide cleanup, reset, rebase, force push, or blanket staging is authorized.

While the Netlify cone is parked, AEND source work must use a source ref or worktree that cannot trigger a Netlify build or production publish. Do not push or update a deploy-connected ref unless its automatic triggers are proven disabled and a separate current Netlify target-custody and effect-release receipt passes.

The control root stores the authenticated Owner-event reference available to the receiver, these exact order bytes, their verified SHA-256, the detached sidecar, opening/closing state receipts, and no credential material. Failure to export a platform event identifier does not negate a direct authenticated Owner message, and G0 must not invent one.

### 8.2 `AEND_0 → AEND_1`: bind canonical identity

Resolve from current source, manifest, process, private runtime, and nonsecret public metadata:

- canonical repository/worktree/ref/HEAD/tree and relevant dirty bytes;
- exact `aend` source package/module, binary path, binary SHA-256, version/build information, dependency-lock digests, and build provenance;
- exact daemon home, configuration root, data root, genesis path, supervisor unit, process identity, and restart policy;
- full 64-hex genesis SHA-256 and exact Cosmos string chain ID from the manifest-bound genesis;
- the running private status network/chain ID, latest height, latest block hash, and application hash;
- Cosmos CAIP-2 only after the actual chain ID and Cosmos/CometBFT compatibility are proven;
- native Bech32 HRP, account address codec/length, public validator consensus address, and public application signer/committer identity where applicable;
- whether EVM is enabled; if enabled, separately verify private `eth_chainId`, decimal EIP-155 identity, EVM CAIP-2, and native/EVM address mapping;
- native fee denomination, decimal exponent, minimum gas-price/base-fee rules, and relevant public balances without reading keys;
- all actual listeners and transports for CometBFT RPC, ABCI, P2P, gRPC, REST, EVM JSON-RPC/WebSocket, Prometheus, pprof/debug, admin/control, and any application relay; and
- current height, block time, AppHash/state root, pruning/indexing posture, and signer last-sign height/round/step metadata without opening the signer key.

Treat `26657` only as the CometBFT default. Treat the reported `27657` only as a provisional candidate until the manifest, process, listener, and private status route agree. Never change a port merely to match an earlier report.

Identity conflicts stop only the dependent AEND cone and receive one exact conflict receipt. They may never be resolved by renaming the running chain, changing genesis, deleting data, resetting validator state, or starting a replacement ledger.

`AEND_1` passes only when source/genesis/runtime chain identity, address codecs, process/binary, data/home, signer identity, and listener inventory agree at the frozen cutoff.

### 8.3 `AEND_1 → AEND_2`: security and private perimeter

G0 shall bind the exact CometBFT, Cosmos SDK, Cosmos EVM, database, protobuf/gRPC, cryptography, and application dependency graph and evaluate all currently applicable official advisories. Every advisory receives exactly one evidence-backed disposition:

```text
NOT_AFFECTED_BY_VERSION
FEATURE_NOT_ENABLED_AND_PROVEN_UNREACHABLE
OFFICIAL_MITIGATION_APPLIED_AND_TESTED
PATCHED_SOURCE_COMPATIBLY
BLOCKED_EXACT_SECURITY_CONFLICT
```

For a CometBFT `v0.38` runtime, `v0.38.19` is no longer a sufficient floor. Versions through `v0.38.20` are affected by the later Tachyon consensus-time advisory; the minimum patched floor is `v0.38.21`. At issuance, the current signed `v0.38` patch release is `v0.38.25`. Prefer the newest source-compatible patch on the existing minor line after deterministic application, history, state, and recovery tests; do not jump minor lines during launch merely because a newer line exists.

Also check, when present in the exact graph:

- the Cosmos SDK `x/distribution` integer-overflow advisory and its fixed patch line;
- the Cosmos EVM ICS-20 precompile advisory, feature enablement, and the official fixed version or disable mitigation; and
- every newer official advisory applicable at the actual observation cutoff.

Do not infer safety from a package manifest alone. Bind the running binary and its compiled/build dependency evidence.

Private-perimeter predicates:

- native validator RPC, transaction service, REST/gRPC, EVM write interfaces, debug, metrics, admin, and unsafe routes bind only to loopback, an authenticated local socket, or a source-proven private interface;
- CometBFT unsafe RPC remains disabled;
- no public gateway can reach broadcast, mempool mutation, generic `abci_query`, arbitrary transaction, peer-control, consensus-control, debug, or admin functions;
- bounded negative probes from outside the host fail for native RPC and every write/control surface;
- one-validator topology and zero BFT fault tolerance are reported honestly; and
- optional protected public read RPC is a separate successor and not an `AEND_2` barrier.

Any listener correction is minimal, fail-closed, rollback-bound, and followed by local positive and external negative probes. `AEND_2` passes only when the exact running graph and perimeter are green.

### 8.4 `AEND_2 → AEND_3`: one signer, supervised runtime, and recovery

First determine whether the current runtime is already green. Do not restart a healthy validator solely to produce a newer ceremonial receipt.

Required evidence:

- exactly one consensus-validator signer process can access the admitted consensus signer capability;
- process user, supervisor unit, binary/config/home/data/genesis, public signer identity, and nonsecret custody reference are exact;
- competing service units, stale workers, duplicate processes, auto-start paths, and recovery copies cannot sign concurrently;
- `priv_validator_state` height/round/step is preserved and monotonic, while key bytes remain unobserved;
- WAL, application database, block/state stores, permissions, disk headroom, file-descriptor headroom, and time synchronization are within declared bounds;
- the supervisor has bounded restart/backoff and no crash loop;
- block production matches the configured consensus policy: consecutive commits advance when expected, while a no-empty-block configuration may leave height stable without transactions and must be reported without manufacturing an effect; and
- a current recovery manifest binds the same chain, genesis, binary compatibility, data, WAL/state, signer fencing, restore preconditions, and rollback/abort route.

If a lifecycle action is necessary, immediately before it G0 creates and consumes one target-specific service effect receipt containing the order digest, effect ID, exact unit and baseline, expected binary/config/home/data/genesis/signer, fencing evidence, intended transition, abort/rollback route, and expiry. Source preparation never pre-consumes this receipt.

After a start/restart/reload, prove one signer only, the same chain/genesis and state, no last-sign regression, block continuity, application-state continuity, supervisor stability, and private listeners. A restore is permitted only from an exact verified checkpoint with the signer fenced and only when recovery is actually required; never restore merely to rehearse production.

`unsafe_reset_all`, genesis replacement, state deletion, history erasure, and signer-state rollback are hard prohibitions. `AEND_3` passes on existing current evidence or one necessary bounded lifecycle correction—not on repeated restarts.

### 8.5 `AEND_3 → AEND_4`: exact typed AEN state transition

Inventory the current source before implementing anything. Freeze the exact existing:

- module/package and consensus-state store;
- protobuf message or application transaction type and Type URL;
- signer rule, `ValidateBasic`/ante/`CheckTx` rule, `MsgServer`/handler, keeper mutation, and deterministic validation;
- logical effect/idempotency field and uniqueness constraint;
- typed event, query/readback method, and state-delta construction; and
- authorization, fee/gas, size, timeout-height, and schema limits.

If a suitable existing content-free, no-principal typed AEN transition already exists, use and test it. Do not create a parallel module, alternate ledger, second database, UI-only receipt, or generic transaction route.

If no suitable transition exists, G0 may implement the smallest isolated deterministic source candidate required for one AEN canary. It must include:

```text
versioned typed message
public nonsensitive logical effect ID
canonical payload digest over a domain-separated schema
full-genesis binding as a typed field or a source-proven application-domain invariant
server/chain-side signer and field validation
duplicate effect ID + same digest = existing exact status
duplicate effect ID + different digest = hard conflict
one deterministic keeper state mutation
one typed content-free event
one exact query/readback mapping
bounded encoded size and gas
```

The transition may not use wall-clock time, network/provider calls, local filesystem reads, randomness not supplied and validated by consensus rules, floating-point behavior, nondeterministic iteration, private content, raw chat/artifact data, wallet/session/IP metadata, object locators, secret references, principal transfer, or another module's economic powers.

Run deterministic unit, keeper, ante/CheckTx, encoding/signing, duplicate-effect, malformed/unknown field, wrong signer, wrong chain, over-size, over-gas, replay, event, query, state-export/import, and restart/readback tests on isolated nonproduction state. A transaction accepted only by a mock or fixture is not green.

If activation would require a new store, store-key change, consensus version, migration, or coordinated binary upgrade on existing history, freeze the candidate plus migration/upgrade manifest and stop only activation at `BLOCKED_EXACT_AEND_UPGRADE_GATE`. Do not silently change genesis or run an incompatible binary. Otherwise integrate the smallest source-compatible change and seal its binary/source/test digests.

Any relevant source, dependency, build, or binary change after admission of `AEND_1`, `AEND_2`, or `AEND_3` invalidates those receipts for its affected dependency cone. Every consensus-application binary change is an activation effect even when it needs no new store or migration. Before the changed implementation may join `AEND_5` or `AEND_6`, freeze an exact activation/upgrade manifest, consume one binary/config activation receipt and any necessary service-lifecycle receipt, preserve the same genesis, data, history, signer and last-sign state, activate only at a source-supported safe boundary, and re-prove the affected `AEND_1` through `AEND_3` predicates against the new binary. If no safe activation mechanism is source-proven, park at `BLOCKED_EXACT_AEND_UPGRADE_GATE`.

`AEND_4` passes only when the integrated candidate and reproducible binary are sealed and isolated deterministic execution proves that the exact source-derived typed transaction would change the canonical AEN state model and that its event/query/readback and duplicate-effect invariant are green. It does not prove that the production binary is active or that a production mutation occurred.

### 8.6 `AEND_4 → AEND_5`: narrow private relay and unknown-result reconciliation

Prefer the source-supported private Cosmos transaction service, `cosmos.tx.v1beta1.Service/BroadcastTx`, using `BROADCAST_MODE_SYNC` synchronous precheck, or the exact private CometBFT `broadcast_tx_sync` client behind the application boundary. Do not use asynchronous submission. Do not expose either route publicly.

Before `AEND_5`, prove that the current running `aend` binary digest is the binary containing the admitted `AEND_4` candidate and that its revalidated identity, security, one-signer runtime, history/state continuity, recovery, and private perimeter predicates pass. A source/build/test receipt alone cannot release a production transaction.

The relay accepts only canonical signed bytes or the exact canonical committer request produced by the admitted signer branch and non-observable signing broker. Standard Cosmos `TxRaw` does not itself carry every signing-domain fact: the relay must bind the persisted canonical intent, reconstruct and verify the exact sign document against the admitted chain ID/account number, and verify the full-genesis invariant separately. It may not infer chain or genesis from the transaction hash. Before private submission it decodes and enforces:

- the one admitted complete message set and exact Type URL;
- no multi-message batch unless that exact batch is frozen;
- no unknown `Any`, extension option, feegrant, authz, bank, IBC, staking, governance, validator, admin, smart-contract, EVM, or economic message;
- exact chain/genesis, application schema, signer class, signature, account number/sequence or nonce, timeout height, gas, fee denomination/cap, body size, logical effect ID, and payload digest;
- current source/runtime/signer fence and one current relay claimant; and
- no already committed or still-unknown effect with that logical effect ID.

Persist the intent and exact signed-bytes digest before first submission. The exact signed bytes reside only in the opaque relay store or broker and never in an agent-readable file, prompt, log, stdout, stderr, argument vector, shell history, receipt, or clipboard. G0 records only their digest and opaque reference. Worker/relay claims use a bounded lease and fencing token; stale or duplicate claimants cannot submit. Negative tests prove two workers racing, stale fencing, same ID/different digest, unlisted Type URL, malformed bytes, stale sequence, excessive gas/fee, and public access all fail before a node mutation.

Use this state machine:

```text
FROZEN_NOT_SUBMITTED
  → SUBMISSION_RECEIPT_CONSUMED
      → FAILED_BEFORE_TRANSMISSION_PROVEN_NO_NODE_CALL
      | SUBMITTED_ONCE
          → CHECKTX_REJECTED_TERMINAL
          | CHECKTX_ACCEPTED_PENDING_COMMIT
          | SUBMISSION_UNKNOWN
CHECKTX_ACCEPTED_PENDING_COMMIT | SUBMISSION_UNKNOWN
  → RECONCILE_BY_TX_HASH_EFFECT_ID_SEQUENCE_EVENT_AND_STATE
      → COMMITTED_EXECUTION_SUCCESS
      | COMMITTED_EXECUTION_REJECTED_TERMINAL
      | PROVEN_NOT_COMMITTED_BYTES_STILL_VALID
      | PARKED_UNKNOWN_EFFECT
```

`FAILED_BEFORE_TRANSMISSION_PROVEN_NO_NODE_CALL` is admissible only when the enforcing broker proves that no bytes crossed the node boundary. Otherwise the result is `SUBMISSION_UNKNOWN`. Any later attempt requires a fresh current submission receipt and may not reuse the consumed receipt.

CheckTx/synchronous acceptance is not finality. A timeout, disconnect, missing response, or ambiguous provider/node result is `SUBMISSION_UNKNOWN`; it never becomes automatic failure. Identical signed bytes may be retransmitted only after proof of non-commitment, absence of any unknown prior effect, continuing validity, and a fresh submission-target receipt. Changed bytes require a new frozen transaction and signer authorization. A committed rejection is never replayed.

The relay implementation and reconciliation branches may first be proven on isolated provider-free surfaces. `AEND_5` passes only after the exact production-private relay binary and configuration run under fenced custody on the admitted private listener, with a local positive probe and external native/write-route negative probes. If the relay was not already active, consume a separate just-in-time relay-activation effect receipt before starting it. A transaction-submission receipt cannot substitute for relay activation. Do not intentionally create a production ambiguity or open a public write route.

### 8.7 `AEND_5 → AEND_6`: freeze one exact production canary

Prepare one nonsensitive, provider-free, content-free, no-principal AEN canary. It must not depend on Netlify, A1, Supabase, a model provider, a private archive, separate principal-transfer terms, optional RPC expansion, or public transaction ingress.

Freeze together:

```text
canary logical effect ID and idempotency key
current source tree and binary digest
chain ID and full genesis SHA-256
current height/state observation and expiry/timeout height
exact Type URL, schema version, canonical typed payload, and payload digest
signer branch and public signer identity
account number/sequence or application nonce
fee payer class and public address
native fee denomination, gas limit, exact fee cap, and total fee exposure cap
simulation/quote evidence and drift rule
exact signed-bytes construction or wallet display contract
relay target and private transport class
expected keeper state delta, typed event, and query/readback digest
unknown-result reconciliation and no-blind-retry law
service recovery evidence or exact post-commit recovery action
```

Generate the logical effect ID once after every other factual field is exact and before packet digest freeze. Preserve it through reconciliation; never regenerate it to escape an unknown result.

The canary must cause a real deterministic application-state change. A zero-state-change no-op, empty block, fixture, mock, log line, Supabase row, UI acknowledgement, transaction hash alone, or fabricated receipt is ineligible.

### 8.8 Exact signer and fee branch

No agent may self-supply a signature or fee authority. Choose exactly one source-compatible branch:

**Branch A — existing fenced application committer.** Use only if a current custody receipt binds the public identity, this Owner policy, non-exportable opaque key reference, process/user, one-instance fencing, exact AEN Type URL/message allowlist, effect-ID linkage, chain/genesis, account/sequence, gas and per-effect/aggregate fee caps, signing broker behavior, rotation/recovery, and proof that no agent can export or observe the key. The broker signs only the frozen typed payload and rejects stale actor, fence, baseline, scope, or digest. Validator voting power or access to the consensus signer never implies application-transaction authority; the validator consensus key is ineligible as the canary transaction signer unless an existing explicit source-and-Owner custody contract independently binds that separate role.

**Branch B — Owner wallet.** Materialize one top-level trusted-wallet action showing the exact chain, full genesis digest, public source, Type URL/schema, content-free payload and digest, effect ID, sequence, gas, native fee denomination, exact fee and total exposure, timeout/expiry, and consequence. Enter the exclusive wallet interval in §4.4 before any credential or signing surface. The wallet sends the exact signature or signed bytes directly to the non-observable broker; pasting, uploading, printing, or returning them through an agent-visible channel is prohibited. The broker returns only an opaque reference and digest, releases only to the fenced private relay, and authorizes only this transaction.

Any drift in chain ID, genesis digest, signer, account number, sequence, Type URL, payload, logical effect ID, gas, fee, timeout, or complete transaction bytes invalidates the display and signature branch and requires a newly frozen packet plus fresh Owner display and signing. It is never repaired by rewriting or partially reusing the prior signature.

A positive chain fee is an economic effect even when no principal transfers. If neither a current Branch-A fee cap nor an exact Branch-B display/signature is available, park only the production submission at:

```text
BLOCKED_EXACT_AEND_CANARY_SIGNER_AND_FEE_ACTION
owner = OWNER_OR_EXISTING_NONEXPORTABLE_COMMITTER_CUSTODIAN
clearance = EXACT_FROZEN_TRANSACTION_SIGNATURE_AND_FEE_AUTHORITY
```

Do not request generic project authorization again. Do not substitute the Netlify budget, provider credits, a USD allowance, or a separate principal-transfer amount for the native transaction fee.

When the signer/fee branch is exact and current, set `AEND_6_EXACT_PRODUCTION_CANARY_PACKET_FROZEN`.

### 8.9 `AEND_6 → AEND_7`: initial submit once, commit, read back, recover

Immediately before the first node mutation, create and atomically consume one transaction-submission effect receipt bound to these exact order bytes and digest, canary/effect ID, target, baseline, payload and signed-bytes digests, chain/genesis, signer/fee evidence, current relay fence, predecessor receipts, issued/consumed timestamps, terminal routes, and unknown-result quarantine.

Then:

1. cause the non-observable broker to make the one initial submission of the exact frozen bytes through the private narrow relay;
2. capture transaction hash and synchronous CheckTx result;
3. if CheckTx rejects, receipt the deterministic rejection and stop that effect without replay;
4. if accepted or ambiguous, reconcile rather than resubmit;
5. prove inclusion in committed block `H`, its block hash, execution code, gas/fee and sequence consequences;
6. require the committed execution code at `H` to be zero for success;
7. resolve the exact typed event and logical effect ID at `H`;
8. query canonical application state at height `H` and verify the exact expected delta and readback digest;
9. bind the post-execution AppHash produced for height `H` and verify that the header at `H+1` commits that exact AppHash. If `H+1` is not produced within the declared bounded block-production policy, remain below `AEND_7` at `BLOCKED_POST_STATE_APPHASH_NOT_HEADER_COMMITTED`. Observe `H+2` only when naturally or configurationally expected; do not create an additional economic transaction merely to produce it; and
10. revalidate the current recovery manifest, signer fence, and checkpoint compatibility against the post-state. Do not restart a healthy validator solely for this canary. If a lifecycle action becomes independently necessary after commitment, use a fresh service-effect receipt and require identical canary readback after restart.

Do not claim the canary survived a restart unless a post-canary restart actually occurred and its readback passed. `POST_COMMIT_CONTINUITY_UNDER_CONFIGURED_BLOCK_POLICY_AND_RECOVERY_GREEN` proves current recovery readiness; it proves actual restart survival only when a post-commit restart was performed and readback passed. On unknown submission or commit result, set `PARKED_UNKNOWN_EFFECT`, reserve the maximum fee/exposure, retain the effect ID and opaque broker-held exact bytes, and reconcile. Never create a replacement transaction while the original outcome is unknown.

`AEND_7` passes only on actual successful application execution and exact state/event/readback/recovery verification. Its truthful labels are:

```text
REAL_AEN_LEDGER_WRITE_VERIFIED = true
FINALITY_CLASS = SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED
BFT_FAULT_TOLERANCE = 0
INDEPENDENT_VALIDATOR_ATTESTATION = false
PUBLIC_ARBITRARY_TRANSACTION_RELAY = false
NATIVE_VALIDATOR_RPC_PUBLIC = false
```

## 9. Per-effect custody and receipt law

Discovery, RCA, source preparation, tests, and packet freeze are nonconsuming. A service lifecycle, listener/config activation, dependency binary activation, or transaction submission is a distinct external/runtime effect and receives its own just-in-time receipt immediately before that target's first mutation.

Before every runtime, listener/config, active-binary, signer-broker, or transaction-submission effect, run a fresh sanitized secret and credential scan bound to the current order, source, binary, configuration, packet, and receipt digests. Raw matches never enter model-visible output. Effect release requires a pass showing only permitted opaque references and public metadata.

Every effect receipt includes:

```text
order SHA-256 and authenticated Owner-event reference if available
unique logical effect ID and effect class
exact mutable target and opening target baseline
source, binary, config, data, chain, genesis, and payload/scope digests as applicable
predecessor evidence
current actor, target custody, and fencing evidence
expected transition and terminal predicate
CAS/idempotency key or single-executor exclusion proof
issued, consumed, and expiry timestamps
rollback, containment, reconciliation, and terminal receipt routes
contains secret/private-key/bearer/payment material = false
```

Create and consume only the receipt for the current target when its payload and target are exact. Never pre-consume downstream receipts. One receipt cannot release another target or a changed baseline.

G0 is the single external AEND executor for this mission. The RCA and A1 hold no AEND target capability. If target custody is ambiguous, stop only that mutable target, reconcile custody, and continue read-only/source work. A local narrative lock that cannot exclude a competing signer or service is not fencing.

## 10. Failure containment and next-route law

Each failed AEND edge emits one normalized fingerprint, the evidence discriminating it from earlier failures, its stop weight, one disposition from §6.5, and one terminating next route. Then:

- chain/genesis conflict: preserve data and stop identity-dependent edges;
- security-floor conflict: prepare/test the smallest source-compatible patch; if incompatible, freeze one exact upgrade gate;
- signer ambiguity: prevent any signing or service start while source/read-only work continues;
- runtime failure: preserve state/signing metadata and repair only supervisor/binary/config/recovery cone;
- typed-message absence: implement isolated candidate; do not activate incompatible consensus changes;
- relay failure: keep native node private and correct only relay/encoding/reconciliation;
- fee/signature absence: freeze the exact packet and park at one Owner/committer action;
- CheckTx rejection: receipt terminal rejection, no replay;
- unknown submission: quarantine exact bytes/effect, reconcile, never replace blindly;
- committed execution rejection: record fee/sequence consequences, grant no state-success credit, never replay; and
- committed readback failure: preserve canonical history, repair query/index/read path, never resubmit the committed effect.

A full source rebuild, dependency reinstall, forest re-pin, service restart, or transaction resubmission is not a default remedy. It requires new discriminating evidence or material baseline drift and remains subject to the anti-loop budget.

## 11. Terminal predicates

```text
AEND_IDENTITY_TERMINAL =
  SOURCE_BINARY_HOME_GENESIS_RUNTIME_CODEC_SIGNER_AND_LISTENER_IDENTITIES_MATCH

AEND_PRIVATE_RUNTIME_TERMINAL =
  AEND_IDENTITY_TERMINAL
  AND CURRENT_APPLICABLE_SECURITY_ADVISORIES_GREEN
  AND ONE_CONSENSUS_SIGNER_FENCED
  AND PRIVATE_PERIMETER_GREEN
  AND SUPERVISED_COMMIT_CONTINUITY_GREEN
  AND NONDESTRUCTIVE_RECOVERY_GREEN

AEND_TYPED_WRITE_CANDIDATE_TERMINAL =
  DETERMINISTIC_TYPED_STATE_TRANSITION_GREEN
  AND EFFECT_ID_UNIQUENESS_GREEN
  AND EVENT_QUERY_READBACK_GREEN

AEND_PRIVATE_RELAY_TERMINAL =
  AEND_PRIVATE_RUNTIME_TERMINAL
  AND AEND_TYPED_WRITE_CANDIDATE_TERMINAL
  AND CURRENT_RUNNING_BINARY_DIGEST_EQUALS_TYPED_WRITE_CANDIDATE_BINARY_DIGEST
  AND POST_ACTIVATION_CHAIN_SIGNER_STATE_AND_PRIVATE_PERIMETER_GREEN
  AND PRIVATE_NARROW_RELAY_AND_UNKNOWN_RECONCILIATION_GREEN

AEND_CANARY_FREEZE_TERMINAL =
  AEND_PRIVATE_RELAY_TERMINAL
  AND EXACT_PROVIDER_FREE_NO_PRINCIPAL_PACKET_FROZEN
  AND EXACT_SIGNER_AND_FEE_BRANCH_CURRENT

AEND_REAL_WRITE_TERMINAL =
  AEND_CANARY_FREEZE_TERMINAL
  AND EXACT_BYTES_SUBMISSION_HISTORY_COMPLIES_WITH_RECONCILIATION_LAW
  AND COMMITTED_EXECUTION_CODE_ZERO
  AND EXPECTED_STATE_EVENT_AND_READBACK_MATCH
  AND POST_STATE_APPHASH_HEADER_COMMITMENT_GREEN
  AND POST_COMMIT_CONTINUITY_UNDER_CONFIGURED_BLOCK_POLICY_AND_RECOVERY_GREEN
```

The absence of a portal, public read gateway, provider, private archive, A1 UI, or principal-transfer packet is not part of these predicates.

## 12. Required durable outputs and compact terminal response

Write sanitized durable receipts as each edge closes; do not wait until the end to reconstruct them. At minimum:

```text
G0_AEND_OPENING_BASELINE.v1.json
G0_AEND_EXECUTION_ACCOUNTING.v1.json
G0_AEND_FOCUS_RCA.v1.json
G0_NETLIFY_MEMBER_ATTEMPT_PARK.v1.json
G0_AEND_IDENTITY_AND_LISTENERS.v1.json
G0_AEND_SECURITY_ADVISORY_DISPOSITION.v1.json
G0_AEND_SIGNER_RUNTIME_RECOVERY.v1.json
G0_AEND_TYPED_TRANSACTION_CANDIDATE.v1.json
G0_AEND_PRIVATE_RELAY_RECONCILIATION.v1.json
G0_AEND_CANARY_PACKET.v1.json | exact not-yet-materializable receipt
one just-in-time receipt per executed service/config/submission effect
G0_AEND_TERMINAL.v1.json
```

Return one compact report containing:

- exact order path, SHA-256, authenticated Owner-event reference if exportable, control root, opening baseline, and observation cutoff;
- `AEN_EXECUTION_ACCOUNTING` with evidence;
- before/after `PORTAL`, `A1_UI`, `AEND`, `PRODUCT`, and `VALUE` axes;
- highest consecutively proven AEND state and earliest missing edge;
- the member-attempt classification, external fence/quarantine state, Netlify resume event, `NETLIFY_ORDINARY_RELEASE_MUTATION = false`, and `NETLIFY_EMERGENCY_CONTAINMENT_EFFECT = NONE | exact receipt`;
- RCA trigger(s), proximate causes, contributing conditions, control gap, stop weights, dispositions, and durable scheduling correction;
- exact source/binary/home/genesis/chain/codec/EVM-if-enabled/listener identities and evidence digests;
- CometBFT, Cosmos SDK, Cosmos EVM and other applicable advisory dispositions;
- signer uniqueness, supervisor, height/AppHash continuity, and recovery receipts;
- exact typed message/Type URL, logical-effect invariant, keeper mutation, event, query/readback, source/binary/test digests;
- exact private relay, allowlist, fencing, negative-test, and unknown-result reconciliation receipt;
- exact canary, signer branch, fee payer/denom/gas/fee/exposure, opaque signed-payload reference and digest, and submission receipt references, or one exact signer/fee/upgrade blocker;
- if submitted: transaction hash, CheckTx result, transaction inclusion height `H` and block hash, execution code, post-execution AppHash for `H`, required `H+1` header/AppHash commitment, `H+2` evidence only when expected, typed event, state delta/readback digest, and recovery result;
- `G0_UI_SOURCE_PEN = NONE`;
- `NETLIFY_USAGE_EXCEEDED_BLOCKS_AEN = false`;
- `NATIVE_VALIDATOR_RPC_PUBLIC = false`;
- `PUBLIC_ARBITRARY_TRANSACTION_RELAY = false`;
- `REAL_AEN_LEDGER_WRITE_VERIFIED = true | false`;
- `FINALITY_CLASS = SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED | NOT_VERIFIED`;
- `BFT_FAULT_TOLERANCE = 0`;
- `INDEPENDENT_VALIDATOR_ATTESTATION = false`;
- `NO_PRIVATE_KEY_SEED_MFA_CARD_TOKEN_OR_SERVER_SECRET_ENTERED_AGENT_CONTEXT = true`; and
- the next minimum WRITE_FORWARD effect, or one irreducible blocker with owner and falsifiable clearance predicate.

Do not make the terminal report depend on an A1 acknowledgement, Cursor review, awareness projection, optional public RPC, Netlify billing, or a generic Owner reauthorization.

## 13. Research-bound operating corrections

The following are controlling technical facts for this order and shall be rechecked against the exact versions at execution time:

1. CometBFT production guidance requires protecting RPC, exposing only what is needed, and never exposing unsafe validator RPC publicly. Native validator/write RPC stays private.  
   <https://docs.cosmos.network/cometbft/latest/docs/core/Running-in-production>
2. Synchronous broadcast proves CheckTx/precheck only; mempool acceptance is not a durable committed application result.  
   <https://docs.cosmos.network/cometbft/latest/docs/core/Using-CometBFT>
3. Cosmos SDK transaction tooling signs outside the node service and supports submission of already-signed protobuf bytes through the transaction service; the private relay still must decode and constrain the full message set.  
   <https://docs.cosmos.network/sdk/latest/node/txs>
4. Cosmos signing binds the transaction body, authorization information including fee and sequence, chain ID, and account number; sequence does not replace application-level logical-effect idempotency.  
   <https://docs.cosmos.network/sdk/latest/learn/concepts/encoding>
5. The CometBFT Tachyon advisory affects releases through `v0.38.20`, has no workaround, and is fixed in `v0.38.21`; the earlier `v0.38.19` BitArray fix alone is insufficient.  
   <https://github.com/cometbft/cometbft/security/advisories/GHSA-c32p-wcqj-j677>  
   <https://github.com/cometbft/cometbft/security/advisories/GHSA-hrhf-2vcr-ghch>
6. The signed `v0.38.25` release is the current `v0.38` patch observed at this order's issuance; compatibility and the then-current advisory set still require verification before activation.  
   <https://github.com/cometbft/cometbft/releases/tag/v0.38.25>
7. When the exact dependency graph includes the affected Cosmos SDK distribution module or Cosmos EVM ICS-20 precompile, apply the official fixed patch line or proven official mitigation rather than assuming feature safety.  
   <https://github.com/cosmos/cosmos-sdk/security/advisories/GHSA-p22h-3m2v-cmgh>  
   <https://github.com/cosmos/evm/security/advisories/GHSA-54gx-3cgr-7mfm>

## 14. Final command

```text
PARK_NETLIFY_AFTER_ONE_RECONCILIATION.
LEAVE_A1_UI_UNDISTURBED.
RUN_ONE_READ_ONLY_SELF_CRITICAL_RCA_IN_PARALLEL.
ACCOUNT_FOR_ALL_PRIOR_AEN_WORK_WITHOUT_REPLAY.
BIND_THE_CANONICAL_AEND_IDENTITY_AND_PRIVATE_RUNTIME_NOW.
ADVANCE_THE_EARLIEST_MISSING_AEND_EDGE.
FIX_ONCE_PER_FRESH_FINGERPRINT; OTHERWISE BYPASS_EQUIVALENTLY, CONTAIN, OR PARK.
NEVER_BYPASS_CHAIN_IDENTITY, GENESIS, SIGNER_FENCING, HISTORY, SECURITY, FEE_OR_SIGNATURE_AUTHORITY, IDEMPOTENCY, OR COMMITTED_STATE_VERIFICATION.
IF_THE_EXACT_SIGNER_AND_FEE_BRANCH_IS_CURRENT, MAKE_ONE_INITIAL_SUBMISSION_OF_ONE_PROVIDER_FREE_NO_PRINCIPAL_AEN_CANARY AND VERIFY_REAL_COMMITTED_STATE.
DO_NOT_STOP_AT_A_PLAN, ANOTHER_AUDIT, CHECKTX, A_TRANSACTION_HASH, OR_NETLIFY_USAGE_EXCEEDED.
```
