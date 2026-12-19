# G0 BASE_PUBLIC_LIVE → FUNCTIONAL AEN WRITE course correction v1

G0 — OWNER OBJECTIVE CLARIFICATION, EXISTING-SUCCESSOR RELEASE, AND WRITE_FORWARD ORDER.

The reported status `BASE_PUBLIC_LIVE = true` is an unadmitted claim until its cited terminal receipt and source/runtime/gateway digests validate. The narrative statement and URL/HTTP reachability establish no LIVE state by themselves. Once classified against receipts, the resulting base state is still not the Owner's terminal objective. The Owner requires the publicly accessible application to accept its exact wallet-bound production workflow and cause real, verified AEN ledger entries—not mocks, proxy-live effects, UI-only acknowledgements, or merely readable chain state.

This instruction does **not** order a maximal or raw public RPC. Preserve the protected read-only public RPC. Release and execute the separate, narrowly authenticated product-write path already required by the canonical live-completion contract.

## Bind the existing authority and successor

Bind and verify the current exact bytes before action:

1. `AGNG_OPAP_WRITE_PROTOCOL_Live_Completion_Addendum.v1.json`  
   SHA-256: `383a2d35f97a38f3e33a3e31013199b24c4690130f63e4df588bf343847e807e`
2. `G0_WRITE_PROTOCOL_Live_Completion_Handoff.v2.md`  
   SHA-256: `03d5a02274c56d3c170084e58b20ff218a62c676822ae41fd0479b7c40071024`
3. `AGNG_OWNER_Public_Live_Authorization_and_Field_Resolution.v2.json`  
   SHA-256: `e0dffaf682c5d5cf3016170a84040ff63b060ce956c54fef28a499e7e4bbf0ca`
4. `G0_Public_Live_Effectful_Course_Correction_Handoff.v3.md`  
   SHA-256: `5994f5c3c4504b37ffe69d2e5fdd3eb58e8818facbef199e9fce3a4fa3325f2f`

Attempt to bind the cited `BASE_PUBLIC_LIVE` evidence and return exactly one of two mutually exclusive evidence results: (a) `VALIDATED_BASE_PUBLIC_TERMINAL_RECEIPT`, bound to an admitted `LIVE_5` or `LIVE_6` receipt plus its gateway/source/runtime digests; or (b) `NO_VALID_BASE_PUBLIC_TERMINAL_RECEIPT`, bound to the exact absence, mismatch, or incomplete-proof evidence. Never fabricate a receipt merely because the narrative report says `true`. Reject only on a real digest conflict; continue every unaffected discovery or preparation cone.

The canonical successor is already declared:

```text
successor_id      = OPAP-SUCC-BASE-TO-PRODUCT-ACTIVE-V1
logical_effect_id = WALLET_CHAT_PARABLE_ARCHIVE_AEN_PRODUCTION_PATH_V1
class             = FUNCTIONAL_PRODUCT_ACTIVATION
terminal          = PRODUCT_6_FUNCTIONAL_PRODUCT_ACTIVE_GREEN
```

A validated `LIVE_5_BASE_PUBLIC_FIRST_EXPOSURE_TERMINAL` receipt wakes this entry and may release PRODUCT preparation plus the bounded LIVE_5→LIVE_6 audit. It must not release effectful product activation. Activation releases only after `LIVE_6` and every declared product predecessor passes. Base-public status may not terminate the overall task.

## Controlling distinction

```text
READ_ONLY_PUBLIC_RPC != READ_ONLY_AEN
PUBLIC_QUERY_SURFACE != PRODUCT_MUTATION_SURFACE
LOCAL_REGEX_PROCESSING != PUBLIC_REGEX_OR_NODE_EXPOSURE
CHECKTX_ACCEPTED      != LEDGER_COMMITTED
WALLET_CONNECTED      != OPERATION_AUTHORIZED
HTTP_SUCCESS          != AEN_EFFECT_FINALIZED
BASE_PUBLIC_LIVE      != FUNCTIONAL_PRODUCT_ACTIVE
PRODUCT_6             != VALUE_6
```

RPC means Remote Procedure Call: an interface through which a client invokes named node functions. RPC is not inherently read-only. The currently public RPC is deliberately a query-only subset because it fronts the only validator. The AEN runtime may continue committing blocks and application transactions while that public subset remains read-only.

Do not add raw public `broadcast_tx_*`, generic JSON-RPC POST, generic Cosmos REST/gRPC, WebSocket, `abci_query`, search, unsafe, admin, debug, validator-control, or native-RPC exposure. Do not widen `RPCX` to solve product writes. The product obtains one separate application-specific, authenticated, schema-bound transaction ingress.

## Immediate state and release decision

First return—and then act on, not merely narrate—the exact five-axis projection:

```text
base               = UNPROVEN | LIVE_n
functional_product = PRODUCT_n
rpc_optional    = RPCX_n
provider_budget = BUDGET_n
economic_value  = VALUE_n
```

Classify monotonically across `UNPROVEN | LIVE_0 | LIVE_1 | LIVE_2 | LIVE_3 | LIVE_4 | LIVE_5 | LIVE_6`. Inventory the terminal receipt for every completed edge and select the highest *consecutively* admitted state. Preserve that state; never regress `LIVE_4` to `LIVE_3`, discard a valid predecessor, or skip a missing edge because a later URL happens to answer.

Apply these branches:

0. If no valid receipt proves even `LIVE_0`, report `UNPROVEN`, set `BASE_PUBLIC_LIVE=false`, and dispatch the exact discovery receipt needed for `LIVE_0`.
1. If the highest consecutively admitted state is `LIVE_0`, `LIVE_1`, `LIVE_2`, `LIVE_3`, or `LIVE_4`, set `BASE_PUBLIC_LIVE=false`, retain that exact state, and dispatch only its earliest missing successor: fail-closed candidates for `LIVE_1`; actual private AEN runtime for `LIVE_2`; protected read gateway plus external positive/negative probes and private native RPC proof for `LIVE_3`; production portal with mutations closed and wallet-auth profile green for `LIVE_4`; or first-exposure terminal evidence for `LIVE_5`. URL/HTTP reachability alone cannot skip any edge.
2. When `LIVE_3` is admitted, normalize only its stale CIDR label to `LIVE_3_PROTECTED_BASE_READ_RPC_GREEN` with `access_profile=OPEN_INTERNET_READ_ONLY_ALLOWLIST`. Do not change its ordinal or discard its receipt.
3. If the highest state is `LIVE_5`, admit `BASE_PUBLIC_LIVE=true`, complete the already-bounded post-exposure audit, and advance to `LIVE_6_BASE_PUBLIC_POST_EXPOSURE_AUDITED_GREEN`; do not invent a soak.
4. If the highest state is `LIVE_6`, admit `BASE_PUBLIC_LIVE=true` and release the functional-product successor in the same control cycle after all other declared predecessors pass.
5. If there is no valid `LIVE_5` or `LIVE_6` receipt, emit `NO_VALID_BASE_PUBLIC_TERMINAL_RECEIPT`; do not make an unconditional receipt field impossible. Preserve and advance from the highest lower admitted state.
6. If PRODUCT preparation is below `PRODUCT_1`, source-inventory and nonproduction-verify the exact operation candidate immediately; that preparation was never required to wait for `LIVE_6`.
7. If verified existing provider credits cover the bounded production canary, admit `BUDGET_1_CREDITS_SUFFICIENT_PROVEN_NOT_REQUIRED`; do not open or charge a funding window. The Owner reports at least USD 10 prefunding on every relevant provider account/project, but verify the exact fresh balances and expiry.
8. Section D principal-transfer amount/source/destination fields do **not** block a product commitment with no principal transfer. Actual AEN gas/base fees remain economic effects and must be bound as required below. `VALUE_6` remains a later, separately exact principal-transfer effect.

## Required production write architecture

Use the existing source implementation where present. Do not invent parallel routes, a second ledger, a second archive, or a new chain. Freeze source-derived operation IDs before enabling anything.

Prefer the shortest source-compatible path that does not expose an inbound validator write interface. The preferred topology is:

```text
Netlify production portal
→ session-authentication-only wallet challenge and authenticated member session
→ exact source-derived Netlify/server nonpersisting preflight
→ server-side operation, role, tenant, policy, size, cost, and replay revalidation
→ fixed source-bound local Regular Exchange/regex evaluation under exact input, time, output, and resource caps
→ transformed-output schema and bounds revalidation
→ canonical request, effect ID, raw-request digest, Regular Exchange revision, and output digest frozen
→ exact product-intent preview and fresh single-use wallet signature
→ intent/outbox target receipt consumed
→ durable Supabase intent plus outbox atomically created with unique effect claim
→ local outbound relay worker revalidates the frozen digests and current fence
→ real provider-backed parable/artifact generation
→ private content-addressed archive write
→ privacy-safe typed AEN commitment transaction
→ private native aend/CometBFT or Cosmos transaction service
→ CheckTx acceptance
→ block inclusion and successful application execution
→ committed state/readback and recovery verification
→ receipt returned to the authenticated application
```

If the current source cannot support that outbound-queue topology without building a second system, expose exactly one source-derived application endpoint through the existing protected gateway and retain all controls below. Never proxy generic JSON-RPC, native `/broadcast_tx_*`, full Cosmos REST/gRPC, or an arbitrary transaction relay.

The browser and Netlify public layer must never receive validator keys, committer keys, service-role secrets, wallet seeds, private keys, or unrestricted node credentials.

### Wallet boundary

Use the already implemented and reviewed compatible external-wallet or isolated signer path. Wallet possession authenticates the holder but does not by itself authorize every operation.

```text
WALLET_AUTH_RECEIPT != PRODUCT_OPERATION_AUTHORIZATION_RECEIPT
```

A combined wallet signature may satisfy authentication plus product-intent authorization only when it is single-use and binds exactly one server-canonicalized request: logical effect ID, exact raw-request digest, exact Regular Exchange/regex source identity/version/digest and transformed-output digest, operation/schema, origin, chain/full-genesis identity, wallet/tenant, target, selected provider/model and maximum provider cost, privacy/archive policy and commitment-schema revisions, maximum chain-fee bound, and expiry. It may not create reusable session write authority or authorize a client-supplied digest before server canonicalization. Any raw input, Regular Exchange/regex identity, policy, or transformed-output drift requires bounded re-evaluation, a new canonical request digest, and a fresh product-intent signature.

For the user-signed AEN branch, two permissions normally exist: (1) the wallet-signed product intent before provider generation/archive, and (2) a fresh signature over the exact final typed AEN transaction after the commitment, sequence, gas and fee are known. The second authorizes only the chain write; it cannot retrospectively authorize provider or archive effects. For the dedicated-committer branch, the wallet-signed product intent plus the fenced committer policy authorizes only the deterministically derived commitment inside the prebound message and fee caps.

The challenge must bind at least:

- service origin/domain;
- exact chain identity required by the implemented wallet profile;
- wallet public address;
- single-use nonce;
- issued-at and expiry;
- exact operation/request digest;
- intended target and economic bounds when applicable.

Verify signature, nonce consumption, freshness, domain/chain binding, current server-side session, tenant/role policy, exact operation allowlist, and caps. Client-supplied roles remain rejected.

If the source architecture uses a user-signed AEN transaction, the wallet receives a typed transaction for direct human confirmation and returns signed transaction bytes only. If the canonical privacy architecture instead requires a dedicated post-mix/application committer, login/session authentication alone is insufficient: require and atomically consume one wallet-signed exact product intent, and require an existing `DEDICATED_COMMITTER_CUSTODY_RECEIPT` binding the public committer identity, existing authority, non-exportable secret location, process/user identity, one-instance fencing, exact message allowlist, wallet-intent linkage, fee/gas/sequence limits, rotation/recovery route, and no agent access. If no already-authorized committer exists, stop only that branch at one exact Owner custody gate. Do not force a private artifact, user, account, session, IP, or ingress event to become publicly linked to a wallet merely to make the flow appear wallet-native.

The AEN execution path must cryptographically verify or state-bind the consumed wallet-signed product intent and logical effect ID where the source schema supports that invariant. If the chain validates only the application committer signature, report `CHAIN_PROVES_COMMITTER_ACTION_NOT_END_USER_SIGNATURE`; do not claim wallet-bound ledger authorization until the module-level wallet-intent invariant exists.

The portal may need sanitized pre-sign information such as admitted chain identity, supported operation schema, account number/sequence or nonce, fee/gas bounds, and timeout. Expose only exact source-derived application facades for those fields. Do not open generic `abci_query`, full REST/gRPC, indexer search, or raw node metadata merely for wallet convenience.

Before any wallet unlock, seed, password, MFA, PIN, recovery, or signing input, enter the already-admitted Owner-exclusive or user-exclusive wallet mode. No agent, browser-control process, screenshot/OCR system, logger, analytics tool, clipboard observer, or model may observe secret input. No unadmitted unattended signer is permitted. Interactive user signing is per effect; a separately admitted dedicated committer may operate unattended only inside its fenced custody receipt and exact wallet-intent/message/cap constraints.

### Product mutation allowlist

The current authoritative mutation allowlist is empty and fail-closed. Source-resolve the existing exact operation identifiers that implement these semantic capabilities:

```text
wallet challenge/session establishment
regular-exchange or chat submission
source-bound local Regular Exchange/regex evaluation
provider-backed parable/artifact generation
private archive creation
AEN typed commitment submission
commit/finality status resolution
exact artifact and receipt readback
```

These are semantic requirements, not permission to invent those strings as route or operation names. Freeze the actual source IDs, methods, schemas, resource scopes, Regular Exchange/regex identity/version/digest, transformed-output schema and output-digest construction in a successor manifest. Enable only that immutable set after the existing Supabase grants/RLS/Storage/key-placement terminal, wallet negative-test matrix, provider-budget terminal, nonconsuming policy-match mechanism readiness, the just-in-time route-enablement target receipt, and fenced target custody pass.

The Regular Exchange/regex step may remain receipt-free only when source and runtime proof show it is deterministic, read-only, bounded, and incapable of filesystem, database, service, node, provider, or network mutation. Any mutation by that step is a separate atomic target requiring its own just-in-time policy-match receipt.

The preflight is nonpersisting and non-effectful: it may not write Supabase or an outbox, invoke a provider, create/archive an object, enqueue a relay payload, submit a transaction, or call a node mutation. If the actual implementation cannot perform the preflight without durable raw-input storage, that encrypted, retention-bounded storage is a separate atomic target requiring exact authority and its own just-in-time receipt; it may not be relabeled as the already-authorized canonical intent/outbox.

### Provider data-handling boundary

Before the first real inference call, freeze one `PROVIDER_DATA_HANDLING_BINDING_RECEIPT`: exact selected provider, model and opaque project; precise request fields disclosed; retention/training/logging and region posture actually available for that account; data minimization; token, output, timeout and worst-case cost ceilings; tool/URL-fetch posture; and Owner-facing disclosure/consent where the governing privacy mode requires it. Do not automatically fan the content across OpenAI, Anthropic and xAI merely because all are configured. Use only the selected provider(s) admitted for that effect. Prohibit prompt/output in logs, capsules, metrics and ledger. Disable external tools and URL fetching unless the exact operation separately admits them. Treat model output as untrusted inert content and sanitize it at every render and archive boundary.

### AEN record boundary

The product write must create an actual deterministic application transaction that the source-verified AEN application accepts and commits. Use the existing typed commitment/event schema. If implementation inspection proves it does not exist, implement the smallest consensus-deterministic typed transaction needed by the declared product successor and verify it locally before production activation.

Before `PRODUCT_1`, emit one `LEDGER_DESTINATION_AND_PRIVACY_MODE_BINDING_RECEIPT`. It must reconcile the latest AEN product-path direction with the still-binding privacy rules: identify the exact processing mode, exact AEN destination and message schema, archive encryption/commitment construction, committer or user-signer class, prohibited fields, and readback mapping. `OWNER_HOSTED` is explicitly non-Sacred but does **not** bypass the publication boundary. In every processing mode, each S1 proposed for this archive/ledger path must undergo the sole permitted S1→S2 path: local derivation and minimization, privacy testing, an exact user-visible S2 preview, and per-artifact explicit user approval before encryption, archive creation, or ledger commitment. Rejection produces no publication/archive network request, transmitted tag, archive object, publication receipt, commitment, or ledger trace. If the current adapter still targets UOL or automatically hashes raw chat/S0/S1, correct only that adapter/schema; do not perform a broad architecture rewrite and do not silently weaken the privacy law.

The local per-artifact approval capability must be single-use and bind the exact canonical S2 bytes and controlled-tags digest, parent effect ID, preview renderer and schema revision, privacy-policy revision, commitment-construction revision, destination revision, user/session decision, nonce, issued-at, expiry, and consumed state. Archive authorization must prove that its plaintext input and randomized ciphertext envelope derive from exactly those approved bytes. Any S2, tag, renderer, policy, commitment, destination, or effect-ID drift invalidates approval and returns to a new exact preview. On rejection, purge the ephemeral S1/S2 publication candidate under the existing retention law and keep only the minimum content-free local cancellation/tombstone necessary to block replay—never the content or a publication/archive/ledger receipt.

The same destination receipt must preserve the still-binding S2/S3/S4 privacy semantics. It must prove exactly one eligible branch: (a) the AEN transaction carries only the existing permitted blinded, padded batch-level commitment after the required anonymous/mix boundary, with S2 owner-visible only and S3 remaining off-chain; or (b) a later, exact, digest-bound Owner privacy release expressly supersedes the cited batch/linkability clauses for this precise schema and audience. A direct user-wallet per-artifact AEN transaction is ineligible when it creates a stable wallet/artifact/timing link. User approval of S2 alone does not waive that invariant. If no eligible padded-batch implementation and no exact superseding privacy release exists, stop only the chain-commit cone at `LEDGER_PRIVACY_MODE_EXACT_OWNER_GATE`; do not fake padding, contributors, mixing, or privacy.

The chain entry may contain only the privacy-safe fields permitted by the governing AEN/privacy contracts—for example, a schema/version identity, approved commitment, policy/configuration digest, disposition/status, and other already-admitted content-free fields. It must not put raw prompt text, raw parable/artifact text, a raw/plaintext content digest, private archive object keys, secret references, user/session/IP metadata, or a forbidden wallet-to-private-artifact link on-chain. A hash is not confidentiality: dictionary or known-content guessing can disclose low-entropy text. Encrypt the private artifact with authenticated randomized encryption and commit only the already-admitted versioned, domain-separated randomized-ciphertext-envelope or post-mix blinded commitment. Keep nonce, salt, key and exact object locator private. The artifact remains in the admitted private content-addressed archive, addressed over the permitted encrypted envelope rather than raw private plaintext; the ledger records the permitted commitment/status and produces an independently resolvable receipt.

This is nevertheless a real write: the transaction must change or append the canonical AEN application state and be included in a committed block. An application log, Supabase row, archive object, HTTP response, or UI badge alone is not an AEN ledger entry.

### Product-transaction fee authority

Before activation, source-verify whether the user wallet or dedicated application committer pays the actual AEN gas/base fee and make `PRODUCT_TRANSACTION_FEE_POLICY_AND_FUNDING_GREEN`: bind the allowed fee-payer class/account, native fee denomination, balance floor, maximum gas, per-effect fee cap, aggregate exposure/funding source, quote/simulation method, drift rule and authority mechanism. This is policy readiness, not a canary-specific fee-consumption receipt.

For each effect, first draft the exact chain payload, then obtain sequence/account state, simulate or quote gas/fee, and verify the quote is inside the prebound cap. In the user-wallet-payer branch, freeze the exact payload for display and signing; the verified signature over that complete typed transaction consumes the user's fee authority. In the dedicated-committer branch, an effect-specific CAS receipt consumes and reserves its pre-authorized fee cap before the committer freezes and signs the payload. Both branches then join at a durable signed-bytes queue target receipt; a later current-fenced relay claim consumes a separate private AEN submission target receipt. Any payload, commitment, sequence, gas or fee drift invalidates the branch signature/consumption and restarts from payload drafting. If AEN enforces a positive base fee, zero-fee shortcuts are prohibited. Section D principal-transfer fields remain nonblocking only when the product commitment transfers no principal; product-chain fees may not be hidden or relabeled non-economic.

### Narrow transaction relay

Prefer the source-supported private Cosmos transaction service (`cosmos.tx.v1beta1.Service/BroadcastTx`) with `BROADCAST_MODE_SYNC`, or the exact private CometBFT `broadcast_tx_sync` client behind the application boundary. Prohibit async submission. Do not use a long-held commit-mode request as the terminal; sync precheck must be followed by transaction-hash and application-state reconciliation. Accept only canonical signed bytes or the exact canonical committer request produced by the admitted signer model.

Before relay, validate:

- exact allowed message/type URL or application transaction type;
- chain/genesis and application schema version;
- signer/committer class;
- signature and canonical encoding;
- account number/sequence or nonce where applicable;
- expiry/timeout height;
- gas and fee ceilings when applicable;
- maximum body size and deterministic decoding;
- one logical effect/idempotency ID;
- no prior committed or unknown effect with that ID;
- server-side wallet/session/operation authorization;
- rate, concurrency, cost, and abuse bounds.

The relay is not an open arbitrary-transaction forwarder. Reject all unlisted message types, methods, actors, targets, values, and schemas before they reach the private node.

If accepting signed Cosmos `TxRaw`, decode and enforce the complete message set before relay: reject multi-message batches unless that exact batch is admitted; reject unknown `Any`, extension options, feegrant/authz, bank transfer, IBC, staking, governance, validator/admin, contract, and economic messages unless the frozen product scope expressly admits them. Signature validity alone does not prove that the bytes belong to this product. The AEN application's `CheckTx`/ante and execution logic must independently enforce signer, sequence/replay, fee/gas, operation type, and duplicate-effect invariants; gateway checks alone are insufficient.

Use synchronous precheck where supported, but treat a successful `CheckTx`/sync response only as mempool acceptance. It is not finality. Persist the logical effect before first relay, capture the transaction hash, then verify block inclusion, successful execution code, committed height/block hash, application hash/state delta, typed event/receipt, exact readback, and post-commit recovery. A timeout or disconnect is `UNKNOWN_EFFECT`, not failure: reconcile by logical effect ID, transaction hash, sequence/nonce, event, and state before any retransmission. Never blind-resend. Retransmit identical signed bytes only after proof they were not committed and remain valid; changed bytes require a fresh wallet confirmation where the signer model requires it.

Pin and verify the actual CometBFT/AEN versions against current security advisories before opening the write plane. If the runtime is in the v0.38 line, it must be at least the source-compatible patched release required by current advisories; do not silently upgrade across application compatibility boundaries during activation.

### Per-target effect consumption

`OWNER_AUTHORITY_REVISION_ADMITTED` and product-policy/mechanism readiness are nonconsuming. They authorize preparation and policy matching; they are not receipts for a provider call, archive write, queue mutation, route enablement, or chain transaction.

Before the first mutation of each logical effect and atomic target, append and atomically consume its own `POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT` under the canonical parent schema. Correlate all receipts to the same parent canary/effect ID and server-canonical request digest, but give each a distinct logical effect ID, exact target, payload/scope digest, baseline, custody/fencing reference, CAS/idempotency key, terminal route, and rollback/containment route. At minimum the canary requires separate just-in-time receipts for:

- enabling the exact product-route/operation-policy revision;
- creating the canonical intent plus outbox record in one atomic application transaction;
- reserving worst-case provider cost in the exact budget-counter target;
- invoking the selected provider-generation target after that reservation succeeds;
- the approved S2 private-archive conditional create;
- the durable signed-bytes relay-queue target; and
- the private AEN transaction-submission target after a current fenced relay claim; fee authority and user approval are separate decisions as defined above.

One receipt neither consumes nor releases another target. A receipt is consumed immediately before its named target's first mutation, never during broad authority admission or candidate preparation. Drift invalidates only the affected target receipt. The per-artifact S2 approval and final wallet transaction signature remain separate user decisions; neither is replaced by a G0 policy receipt.

### Durable cross-system saga

Archive, provider and chain effects are not one atomic database transaction. Persist and reconcile an exact saga/outbox state machine:

```text
RECEIVED
→ SESSION_AUTHENTICATED
→ INGRESS_OPERATION_TENANT_POLICY_SIZE_COST_AND_REPLAY_VALIDATED
→ REGULAR_EXCHANGE_SOURCE_ID_VERSION_AND_DIGEST_BOUND
→ REGULAR_EXCHANGE_EVALUATED_READ_ONLY_UNDER_FIXED_INPUT_TIME_OUTPUT_AND_RESOURCE_CAPS
→ TRANSFORMED_REQUEST_SCHEMA_AND_BOUNDS_VERIFIED
→ CANONICAL_REQUEST_FROZEN_WITH_RAW_REQUEST_DIGEST_REGULAR_EXCHANGE_REVISION_AND_OUTPUT_DIGEST
→ PRODUCT_INTENT_AUTHORIZED
→ INTENT_OUTBOX_POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT_CONSUMED
→ EFFECT_AND_OUTBOX_ATOMICALLY_CLAIMED
→ PROVIDER_COST_RESERVATION_POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT_CONSUMED
→ PROVIDER_COST_RESERVED
→ PROVIDER_GENERATION_POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT_CONSUMED
→ GENERATION_REQUESTED

GENERATION_REQUESTED
→ GENERATION_ACCEPTED
  → GENERATION_RESOLVED
| GENERATION_AMBIGUOUS
  → GENERATION_RECONCILIATION
  → GENERATION_RESOLVED | PARKED_GENERATION_UNRESOLVED

GENERATION_RESOLVED
→ S1_PRIVATE_RESULT_HELD
→ S1_TO_S2_LOCAL_DERIVATION_MINIMIZATION_AND_PRIVACY_TEST_PASS
→ EXACT_S2_PREVIEW_PRESENTED_TO_USER
→ PER_ARTIFACT_USER_DECISION
  → S2_PER_ARTIFACT_APPROVED
  | S2_REJECTED_NO_ARCHIVE_OR_LEDGER_TRACE

S2_PER_ARTIFACT_APPROVED
→ RANDOMIZED_ENCRYPTION_COMPLETE
→ ARCHIVE_CREATE_POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT_CONSUMED
→ PRIVATE_ARCHIVE_CREATE_REQUESTED

PRIVATE_ARCHIVE_CREATE_REQUESTED
→ ARCHIVE_CREATE_ACCEPTED
  → PRIVATE_ARCHIVE_STORED_AND_READBACK_VERIFIED
| ARCHIVE_RESULT_AMBIGUOUS
  → ARCHIVE_RECONCILIATION
  → PRIVATE_ARCHIVE_STORED_AND_READBACK_VERIFIED | PARKED_ARCHIVE_UNRESOLVED

PRIVATE_ARCHIVE_STORED_AND_READBACK_VERIFIED
→ LEDGER_PRIVACY_BRANCH
  | EXISTING_BLINDED_PADDED_BATCH_PATH
    → REQUIRED_ANONYMOUS_OR_MIX_BOUNDARY_VERIFIED
    → PADDED_BATCH_COMMITMENT_BUILT_WITHOUT_FALSE_CONTRIBUTOR_CLAIMS
    → PRIVACY_ELIGIBLE_CHAIN_COMMITMENT_READY
  | EXACT_SUPERSEDING_OWNER_PRIVACY_RELEASE_PATH
    → EXACT_RELEASE_DIGEST_SCOPE_AND_LINKABILITY_DISCLOSURE_VERIFIED
    → PRIVACY_ELIGIBLE_CHAIN_COMMITMENT_READY

PRIVACY_ELIGIBLE_CHAIN_COMMITMENT_READY
→ CHAIN_PAYLOAD_DRAFTED
→ GAS_FEE_QUOTED_AND_CAP_VALIDATED
→ FEE_PAYER_BRANCH
  | USER_WALLET_PAYER
    → CHAIN_PAYLOAD_FROZEN_FOR_USER_SIGNING
    → COMPLETE_TYPED_TRANSACTION_DISPLAYED
    → USER_SIGNATURE_VERIFIED_AND_FEE_AUTHORITY_CONSUMED
    → SIGNED_CHAIN_PAYLOAD_READY
  | DEDICATED_COMMITTER_PAYER
    → COMMITTER_FEE_CAP_EFFECT_RECEIPT_CONSUMED
    → COMMITTER_FEE_CAP_CAS_RESERVED
    → CHAIN_PAYLOAD_FROZEN_FOR_COMMITTER
    → COMMITTER_SIGNATURE_VERIFIED
    → SIGNED_CHAIN_PAYLOAD_READY

SIGNED_CHAIN_PAYLOAD_READY
→ AEN_SIGNED_BYTES_QUEUE_POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT_CONSUMED
→ PRIVATE_RELAY_QUEUED
→ PRIVATE_RELAY_CLAIMED_WITH_CURRENT_FENCING_TOKEN
→ AEN_TRANSACTION_SUBMISSION_POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT_CONSUMED
→ BROADCAST_ONCE
→ CHECKTX_REJECTED
  → RECEIPTED_REJECTED
| CHECKTX_ACCEPTED
  → COMMIT_RESULT_OBSERVED | COMMIT_RESULT_UNKNOWN
| SUBMISSION_UNKNOWN

COMMIT_RESULT_UNKNOWN | SUBMISSION_UNKNOWN
→ CHAIN_RECONCILIATION
→ COMMIT_RESULT_OBSERVED | PROVEN_NOT_COMMITTED | PARKED_CHAIN_UNRESOLVED

COMMIT_RESULT_OBSERVED
→ COMMITTED_EXECUTION_CODE_CLASSIFIED
  | COMMITTED_EXECUTION_CODE_ZERO
    → EXPECTED_APPLICATION_STATE_AND_TYPED_EVENT_READBACK_VERIFIED
    → RECEIPTED_COMMITTED_SUCCESS
  | COMMITTED_EXECUTION_CODE_NONZERO
    → RECEIPTED_COMMITTED_EXECUTION_REJECTED_NO_REPLAY
```

No ambiguous or unknown state may fall through to a later effect. Only a source-verified resolved-success state releases its successor. Every reconciled success rejoins at the same named success merge state and must traverse all intermediate privacy, authority and verification predicates. `PROVEN_NOT_COMMITTED` does not itself authorize retransmission; identical bytes must also remain valid and the exact retry law must release them.

The durable relay queue and the private-node submission are distinct atomic targets. Reclaiming an immutable queued payload may reuse its queue record under the queue's CAS/fencing law, but every submission attempt requires its own target receipt consumed only after reconciliation proves there is no committed or still-unknown prior effect and the exact signed bytes remain valid. A stale relay claimant cannot consume a submission receipt or broadcast.

`S2_REJECTED_NO_ARCHIVE_OR_LEDGER_TRACE` is a user-device-local terminal UI disposition, not a durable owner publication/archive/ledger state or receipt. Clear the publication candidate after displaying the rejection outcome. Any provider-side operational/billing record already inherent to the disclosed processing mode must not be copied into, correlated with, or repurposed by the publication path.

`RECEIPTED_COMMITTED_EXECUTION_REJECTED_NO_REPLAY` must bind the transaction hash, committed height and block hash, sanitized execution code/log, gas/fee and account-sequence consequences, and zero product-state credit. A corrected transaction is a new explicitly authorized and re-signed effect; it is never a replay of the committed rejection.

Create the canonical intent/effect row and its outbox event in one atomic database transaction. Every worker claim and state transition uses compare-and-swap with a bounded lease and fencing token; a stale or duplicate worker must be unable to invoke the provider, archive or relay. Require negative canaries for a stale fencing token and two workers racing the same effect.

For generation, bind the provider request/reference and idempotency key where supported. `GENERATION_AMBIGUOUS` retains the maximum cost reservation and reconciles status; it never automatically regenerates. If the provider offers neither lookup nor idempotency, park the original effect. A new generation is a new explicitly authorized revision/effect.

If provider cost reservation fails after its target receipt is consumed, close that receipt as `FAILED_NO_PROVIDER_CALL`; leave the provider-generation receipt unconsumed and make no provider request. A later attempt after any cap, balance, baseline, or target drift requires a successor reservation receipt bound to the changed evidence.

For the archive, use immutable conditional create keyed by `(tenant,effect_id)` plus the randomized ciphertext-envelope digest—never upsert. A timeout reconciles the exact stored bytes and digest. Same key with different digest is a hard conflict; never create a second object for the same effect. Bind retention/deletion disposition for an encrypted orphan that never receives a chain commitment. Require negative canaries for timeout-after-provider-accept, timeout-after-archive-store, duplicate worker and committed-result response loss.

Require a unique durable application constraint and an AEN module-level duplicate-effect invariant. Same logical effect ID plus same request digest returns current status/receipt. The same ID with a different digest is a hard conflict. Account sequence alone is not business-effect idempotency because the same intent can be re-signed at a new sequence.

## Binding WRITE_FORWARD state machine

```text
CITED_BASE_STATUS_EVIDENCE_BOUND
→ EVIDENCE_RESULT_VALIDATED_LIVE_5_OR_LIVE_6_RECEIPT_OR_NO_VALID_BASE_PUBLIC_TERMINAL_RECEIPT
→ CLASSIFY_MONOTONICALLY_AS_UNPROVEN_OR_LIVE_0_OR_LIVE_1_OR_LIVE_2_OR_LIVE_3_OR_LIVE_4_OR_LIVE_5_OR_LIVE_6
→ FIVE_AXIS_STATE_PROJECTED

PARALLEL_BASE_CONE:
  CURRENT = HIGHEST_CONSECUTIVE_ADMITTED_STATE_PRESERVED
  ORDER = UNPROVEN
  → LIVE_0_NOT_LIVE_DISCOVERY
  → LIVE_1_FAIL_CLOSED_CANDIDATES_READY
  → LIVE_2_ACTUAL_AEN_RUNTIME_PRIVATE_GREEN
  → LIVE_3_PROTECTED_BASE_READ_RPC_GREEN
  → LIVE_4_PUBLIC_PORTAL_GREEN_MUTATIONS_CLOSED_AND_WALLET_AUTH_PROFILE_GREEN
  → LIVE_5_BASE_PUBLIC_FIRST_EXPOSURE_TERMINAL
  → LIVE_6_BASE_PUBLIC_POST_EXPOSURE_AUDITED_GREEN
  EXECUTE_ONLY_THE_EDGE_IMMEDIATELY_AFTER_CURRENT;NEVER_REPLAY_OR_REGRESS_AN_ADMITTED_EDGE

PARALLEL_PRODUCT_PREP_CONE:
  SOURCE_BASELINE_BOUND
  → PRODUCT_OPERATION_SOURCE_INVENTORY_FROZEN
  → LEDGER_DESTINATION_AND_PRIVACY_MODE_BINDING_RECEIPT
  → PROVIDER_DATA_HANDLING_BINDING_RECEIPT
  → PRODUCT_1_FAIL_CLOSED_OPERATION_CANDIDATE_VERIFIED

PARALLEL_BUDGET_CONE:
  PROVIDER_AND_CREDIT_RESOLUTION
  → BUDGET_1_CREDITS_SUFFICIENT_PROVEN_NOT_REQUIRED
     | BUDGET_6_CAPS_COUNTER_EXHAUSTION_AND_ALERT_CONTROLS_GREEN

JOIN:
  LIVE_6
  ∧ PRODUCT_1
  ∧ WALLET_AUTH_AND_PRODUCT_INTENT_AUTHORIZATION_MECHANISM_GREEN
  ∧ SUPABASE_GRANTS_RLS_STORAGE_AND_SECRET_PLACEMENT_GREEN
  ∧ BUDGET_TERMINAL
  ∧ LEDGER_PRIVACY_BATCH_OR_EXACT_SUPERSEDING_OWNER_RELEASE_GREEN
  ∧ PRODUCT_TRANSACTION_FEE_POLICY_AND_FUNDING_GREEN
  ∧ EXACT_CURRENT_OWNER_AUTHORITY_AND_FENCED_CUSTODY
  ∧ PRODUCT_POLICY_MATCH_CONSUMPTION_MECHANISM_GREEN_NONCONSUMING
→ PRODUCT_3_EFFECTFUL_PRODUCT_ACTIVATION_RELEASED
→ PRODUCT_ROUTE_ENABLEMENT_POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT_CONSUMED
→ EXACT_MUTATION_ALLOWLIST_ENABLED
→ ONE_NONSENSITIVE_REAL_PRODUCTION_WALLET_CHAT_PARABLE_ARCHIVE_AEN_CANARY_EXECUTED
→ AEN_TRANSACTION_ACCEPTED
→ AEN_TRANSACTION_INCLUDED_AND_EXECUTION_CODE_ZERO_WITH_RECEIPTED_COMMITTED_SUCCESS
→ AEN_STATE_COMMITTED_AND_TYPED_EVENT_RESOLVED
→ PRIVATE_ARTIFACT_AND_LEDGER_RECEIPT_READBACK_DIGEST_MATCH
→ POST_COMMIT_RECOVERY_GREEN
→ PRODUCT_5_END_TO_END_RECEIPT_AND_READBACK_VERIFIED
→ PRODUCT_6_FUNCTIONAL_PRODUCT_ACTIVE_GREEN
```

Once the predecessor predicates are green, no additional generic Owner authorization is required for this exact source-derived product effect. The Owner has now explicitly clarified that real production ledger writes are part of the intended product. Any direct wallet signature, login/MFA action, or secure provider UI interaction remains a transaction-specific credential action, not a reauthorization of the objective.

Initial activation audience is one nonsensitive Owner-controlled wallet canary. For this packet through terminal, `WRITE_AUDIENCE = OWNER_CONTROLLED_CANARY_ONLY`. Do not infer anonymous or unrestricted public writes merely from a publicly reachable website. `MULTI_USER_OR_PUBLIC_MUTATION_ACCESS` always requires a separately frozen Owner authority/policy release; source capability, tenant support, privacy disclosure and abuse controls are necessary but cannot themselves create that authority. A later member release must not downgrade the working Owner path.

Do not wait for Section D principal-transfer amount/source/destination to activate this no-principal-transfer product commitment once its exact transaction-fee authority is bound. After `PRODUCT_6`, continue the already-declared `VALUE` ladder separately when its exact principal-transfer terms are materialized and directly wallet-signed.

## External acceptance canary

Run one nonsensitive, owner-controlled, real production canary from outside the host through the actual public portal:

1. open the production Netlify origin;
2. connect the exact test wallet without exposing secrets;
3. obtain and sign the domain-separated challenge for session authentication only; do not treat it as product-intent authority;
4. submit one bounded nonsensitive draft through the nonpersisting preflight; validate ingress policy/size/replay, run the exact bounded read-only Regular Exchange/regex version, validate the transformed output, and freeze the canonical request with raw-request, Regular Exchange revision, and transformed-output digests plus disclosed provider/privacy/cost/maximum-fee bounds;
5. display that exact canonical product intent and obtain a fresh, single-use wallet signature over it;
6. consume the intent/outbox target receipt, atomically persist the exact authorized intent plus outbox, and claim it under the current fence;
7. consume the separate provider-cost-reservation receipt, reserve the worst-case cost, then consume the provider-generation receipt and obtain one real provider-generated private S1 parable/artifact;
8. perform the local S1→S2 derivation/minimization and privacy tests, present the exact S2 preview, and obtain explicit per-artifact user approval; rejection terminates with no archive or ledger trace;
9. encrypt the approved S2, consume the archive-target policy-match receipt, and conditionally create/read back the real private content-addressed archive object;
10. prove the admitted blinded/padded batch/mix privacy branch or an exact superseding privacy release, then draft the exact typed AEN commitment transaction and quote/validate its sequence, gas and fee against the bound policy;
11. only when the privacy branch permits it, display the complete final user-wallet transaction—including chain/full genesis, commitment, sequence, gas/fee and expiry—and obtain the fresh user signature; otherwise consume the exact dedicated-committer fee cap, reserve it by CAS, and verify the committer signature over the eligible batch commitment;
12. consume the durable signed-bytes relay-queue target receipt and append the exact immutable signed payload;
13. claim that queue item with a current fencing token, then consume the distinct private AEN transaction-submission target receipt and submit through the narrow relay;
14. observe the transaction hash and successful committed block;
15. resolve the typed ledger event/record;
16. read back the exact artifact through the authorized portal and verify its digest against the archive and ledger receipt.

The session-authentication signature in step 3 cannot satisfy the product-intent signature in step 5. Neither can satisfy the final transaction signature in step 11 unless the complete final transaction was already frozen—which ordinarily cannot occur before generation, encryption and archive commitment.

Also prove negative cases: no wallet/session; login signature reused as write authority; wrong origin, chain, full genesis, wallet or tenant; expired/replayed nonce; altered operation or commitment digest; stale or mismatched local Regular Exchange/regex version; changed Regular Exchange output after signing; catastrophic-backtracking input; evaluation timeout; oversized or schema-invalid transformed output; direct attempts to invoke arbitrary regex, local files, database, or node controls; unlisted/multi-message transaction; missing or over-cap gas/fee authority; unadmitted committer; stale fencing token; duplicate worker; provider timeout after acceptance; archive timeout after store; same effect ID with different digest; oversized body; excessive rate; stale sequence; unknown broadcast result; committed-result response loss; and direct public attempts against native/broadcast/admin routes. Each must reach its exact bounded disposition without creating an unauthorized duplicate ledger entry.

## Failure containment

- Portal/auth failure: close only product mutation routes; preserve sound base public reads and private consensus.
- Archive failure before broadcast: do not broadcast; reconcile or discard the uncommitted effect under policy.
- Provider result ambiguous: retain maximum reservation and original effect; reconcile by provider reference/idempotency key or park without regeneration.
- S2 rejected or not explicitly approved: perform no archive or ledger mutation and retain no publication-path receipt or trace.
- Archive result ambiguous: read and verify the conditional-create key and exact ciphertext-envelope digest; never create or upsert a second object.
- Broadcast rejected by CheckTx: record the exact deterministic rejection; do not label it committed or automatically retry.
- Unknown broadcast result: freeze that logical effect, reconcile, and never create new bytes blindly.
- Included transaction with nonzero execution code: receipt the committed rejection and its fee/gas/sequence consequences, grant no product-state credit, and never replay it; a correction is a new signed effect.
- Committed transaction but readback failure: preserve canonical history, repair the read/index path, and do not replay the effect.
- Privacy-schema failure: block the commitment before broadcast; do not weaken the content boundary.
- Provider exhaustion: fail before request under the admitted reservation controller; continue all non-provider cones.
- One-validator halt: report loss of availability honestly; do not claim BFT, HA, or decentralization.

For every successful write, use the truthful finality label `SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED`. One validator can commit while healthy because it holds all voting power, but it supplies no independent Byzantine fault tolerance or validator redundancy.

## Anti-substitutions

The following do not satisfy this instruction:

- changing the public RPC label from read-only to writable without an actual committed transaction;
- publicly exposing raw validator broadcast routes;
- a wallet-connect UI with no authenticated server enforcement;
- a wallet-login signature reused as standing write authority;
- a Supabase/archive write with no AEN transaction;
- an empty block with no application effect;
- CheckTx/mempool acceptance without block inclusion;
- a transaction hash without successful execution and state readback;
- a product commitment whose fee payer, native fee denom, gas/fee cap or authority is implicit;
- a fixture, mock provider, local-only request, proxy-live run, or manually inserted receipt;
- a raw artifact or wallet-private-artifact link on-chain;
- a direct per-artifact wallet transaction that bypasses the admitted padded-batch/mix boundary or lacks an exact superseding privacy release;
- waiting for optional RPC expansion, CUR1 awareness, repeated audit, a multi-day soak, or Section D principal-transfer fields before the functional no-principal-transfer product write after exact transaction-fee authority;
- declaring `FUNCTIONAL_PRODUCT_ACTIVE` from `BASE_PUBLIC_LIVE` alone.

## Primary research basis

- CometBFT advises against publicly exposing validator RPC, requires protection and least endpoint exposure where RPC is public, and prohibits public unsafe RPC: <https://docs.cometbft.com/v0.38/core/running-in-production>
- CometBFT distinguishes async submission, `CheckTx`/sync acceptance, and committed block execution; mempool acceptance has no durability guarantee: <https://docs.cometbft.com/v0.38/core/using-cometbft>
- Cosmos SDK documents generation, direct signing, preferred private TxService broadcast, REST broadcast equivalence, and the need to send already-signed encoded bytes: <https://docs.cosmos.network/sdk/latest/node/txs>
- Cosmos `SignDoc` binds body/auth information, sequence, chain ID and account number; sequence supplies transaction replay/order protection but does not replace application idempotency: <https://docs.cosmos.network/sdk/latest/learn/concepts/encoding>
- CometBFT's application architecture separates end-user REST/application surfaces, node RPC and deterministic ABCI state transitions: <https://docs.cometbft.com/v0.38/app-dev/app-architecture>
- Wallet-auth messages should bind domain, URI, account, chain, nonce and expiry; wallet disclosure is privacy-significant: <https://standards.chainagnostic.org/CAIPs/caip-122>
- Hash-based naming does not itself provide confidentiality against guessed or indexed content: <https://datatracker.ietf.org/doc/rfc6920/>
- Verify the deployed CometBFT patch line against current security advisories before write activation: <https://github.com/cometbft/cometbft/security/advisories>

## Required terminal response

Return one compact terminal report containing:

- either the exact validated `LIVE_5`/`LIVE_6` base-public terminal receipt and base state, or `NO_VALID_BASE_PUBLIC_TERMINAL_RECEIPT` plus the preserved highest consecutively admitted `UNPROVEN | LIVE_0 ... LIVE_4` state and earliest missing successor;
- all five current noncomposite axes before and after action;
- durable successor-registry transition receipts for `OPAP-SUCC-BASE-TO-PRODUCT-ACTIVE-V1`;
- frozen source-derived product operation allowlist and digest;
- exact local Regular Exchange/regex implementation identity, version/digest, admitted operation binding, and proof that it is not a public arbitrary-regex or local-control endpoint;
- wallet profile, chain/origin binding, challenge-policy and negative-test receipts;
- separate single-use product-intent authorization receipt; byte-bound per-artifact S2 preview/approval capability (approval only—no content or rejection receipt in the publication path); final typed-transaction signature/fee-consumption receipt; and, if used, dedicated-committer custody/fencing receipt;
- the correlated per-logical-effect, per-atomic-target policy-match consumption receipt set for route enablement, intent/outbox, provider-cost reservation, provider generation, approved-S2 archive creation, durable signed-bytes relay queue, and separate private AEN transaction submission; no blanket product receipt;
- the exact ledger privacy branch: blinded/padded batch and anonymous/mix evidence, or the exact digest-bound superseding Owner privacy release; plus a negative proof that no forbidden wallet/artifact/timing link was created;
- exact public portal origin and exact application mutation endpoint class, without secrets;
- exact durable write-intent/outbox and local outbound-relay identities, or the source-proven reason the direct narrow application endpoint was required;
- exact internal relay implementation and private-node target class, without credentials;
- provider-credit terminal receipt and reservation-control receipt;
- provider data-handling binding and provider ambiguity/idempotency receipt;
- product-transaction fee payer, denom, gas/fee cap, exposure and authority receipt;
- production canary logical effect ID;
- AEN transaction hash, CheckTx result, committed height, block hash, execution code, application hash/state delta, typed event/record identity, and post-commit recovery receipt;
- private archive and authorized artifact-readback digest match;
- direct-public native/broadcast/admin negative probes;
- `READ_ONLY_PUBLIC_RPC_RETAINED = true`;
- `PUBLIC_ARBITRARY_TRANSACTION_RELAY = false`;
- `WRITE_AUDIENCE = OWNER_CONTROLLED_CANARY_ONLY`;
- `CHAIN_AUTHORIZATION_PROOF = USER_TRANSACTION_SIGNATURE | WALLET_INTENT_STATE_BOUND_TO_COMMITTER | CHAIN_PROVES_COMMITTER_ACTION_NOT_END_USER_SIGNATURE`;
- `REAL_AEN_LEDGER_WRITE_VERIFIED = true | false`;
- `FINALITY_CLASS = SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED | NOT_VERIFIED`;
- `BFT_FAULT_TOLERANCE = 0`;
- `INDEPENDENT_VALIDATOR_ATTESTATION = false`;
- `AVAILABILITY_CLASS = SINGLE_HOST_OR_EXACT_SOURCE_VERIFIED_TOPOLOGY`;
- `FUNCTIONAL_PRODUCT_ACTIVE = true | false`;
- `PRODUCT_STATE = PRODUCT_n`;
- `ECONOMIC_VALUE_STATE = VALUE_n`;
- `NO_PRIVATE_KEY_SEED_MFA_CARD_OR_SERVER_SECRET_ENTERED_AGENT_CONTEXT = true`;
- the next minimum WRITE_FORWARD effect, or one exact irreducible blocker with owner and clearance predicate.

Terminal law:

```text
If READ_ONLY_PUBLIC_RPC is healthy, keep it.
If PRODUCT prerequisites are green, write now.
If one prerequisite fails, correct or contain only that cone.
Do not stop at BASE_PUBLIC_LIVE while PRODUCT_6 remains the admitted Owner objective.
```
