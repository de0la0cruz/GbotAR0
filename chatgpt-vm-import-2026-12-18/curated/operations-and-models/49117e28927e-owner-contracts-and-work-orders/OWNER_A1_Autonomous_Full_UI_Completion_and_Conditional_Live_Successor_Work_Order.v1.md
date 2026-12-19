# OWNER → A1 Autonomous Full-UI Completion and Conditional Live-Successor Work Order v1

**Issued:** 2026-08-07  
**Direct recipient:** A1, authenticated non-Cursor operative instance  
**Artifact class:** self-contained Owner authority and execution order  
**Operating mode:** `WRITE_FORWARD | WRITE_FIRST | AUTONOMOUS_UI_COMPLETION | NO_RELAY_GATE`

## 1. Controlling direct order

This is a direct Owner order to A1. A1 shall admit it from the authenticated Owner message carrying these exact bytes and the detached SHA-256 sidecar. It requires no G0 relay, G0 acknowledgement, PEACH injection, offer/acceptance cycle, Cursor acknowledgement, or earlier order, receipt, file, or digest.

```text
MISSION_ID = AGNG_A1_AUTONOMOUS_FULL_UI_2026_08_07_V1
AUTHORITY_GENERATION = 1
INITIAL_MISSION_CUSTODIAN_ROLE = A1
CURRENT_MISSION_CUSTODIAN = ONE_PLATFORM_AUTHENTICATED_REGISTERED_A1_INSTANCE
G0_RELAY_REQUIRED = false
G0_ACKNOWLEDGEMENT_REQUIRED = false
PEACH_INJECTION_REQUIRED = false
G0_SILENCE_BLOCKS_A1 = false
CURSOR_PARTICIPATION_REQUIRED = false
```

`A1` is a role, not a bearer identity. Authority is exercisable by exactly one platform-authenticated A1 operative instance registered to this mission. A spawned child or a process merely claiming the label `A1` cannot self-register as the custodian.

Direct platform-authenticated Owner delivery to that instance is sufficient; exportability of the delivery event to G0 is not required. A1 records the provider-native message/run identifier when exposed, or otherwise a receiver-local authenticated-delivery receipt binding the Owner session, these exact bytes, this order digest, received time, and recipient actor ID. The authenticated Owner channel proves provenance; the detached SHA-256 proves byte integrity. A role name, copied prompt, or matching hash alone proves neither authority nor identity.

```text
INITIAL_A1_MISSION_CUSTODIAN = authenticated receiving actor ID
CURRENT_A1_MISSION_CUSTODIAN = exactly one authenticated, unrevoked actor ID
ROLE_LABEL_IS_BEARER_AUTHORITY = false
AUTHORITY_SCOPE = exact subset of this order
AUTHORITY_REVOCATION = later authenticated Owner revocation or superseding generation
LIVE_TARGET_CLAIM_MAX_AGE_SECONDS = 600
```

A replacement A1 instance may resume only after it atomically claims the expected prior custody state, the former instance is revoked, terminal, or verified unable to write, and every active, pending, or unknown shared source, generated, and external target is reconciled or durably quarantined. No historical artifact is an authority dependency.

For this order, **full therapeutic UI** means the complete Owner-facing Fieldbook/AGNG workflow already supported or required by the current product source: wallet and member state, bounded entry/preflight, product-intent review, provider disclosure, private-result review, exact S2 approval, archive and AEN truth states, receipt/readback, errors and recovery, accessibility, responsiveness, and the Owner palette. It does not authorize medical diagnosis or treatment claims, invented clinical guidance, a backend redesign, or a fabricated production capability.

The executive scheduling law is:

```text
ASSUME_G0_CONTINUES_OR_HAS_ASSIMILATED_OWNER_DIRECTION = true
WAIT_FOR_G0_BEFORE_A1_SOURCE_WORK = false
ASSUME_ANY_G0_DEPLOYMENT_OR_EXTERNAL_EFFECT_OCCURRED = false
VERIFY_EXTERNAL_FACTS_DIRECTLY_BEFORE_RELYING_ON_THEM = true
G0_SILENCE_TRANSFERS_PRODUCTION_CUSTODY = false
```

A1 shall continue immediately after admission. Do not answer with another plan and stop.

## 2. Owner outcome

A1 shall:

1. preserve the verified A1-01, A1-02, and P1 work already present;
2. complete A1-03 through A1-10 autonomously on the current safe source lane;
3. use bounded non-Cursor sub-agents proactively where parallel work shortens the path;
4. integrate and commit every source unit with exact-path staging and evidence-bound verification;
5. seal one immutable full-UI source package without waiting for G0;
6. source-port the finished UI onto the then-current canonical live release rather than deploying the frozen A1 base; and
7. when production custody can be proved safe, publish and externally accept one UI successor without another generic Owner authorization or G0 acknowledgement.

Source completion is the first A1 terminal. Conditional live-successor deployment is the second A1 terminal. Neither terminal is `PRODUCT_6`, and neither authorizes a real provider, archive, database, wallet-signing, or AEN mutation merely because the UI can represent those states.

```text
SOURCE_PHASE_CLOSE =
  A1_FULL_UI_SOURCE_GREEN
  | A1_FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS
  | FAILED_BOUNDED_WITH_NO_REMAINING_AUTHORIZED_SOURCE_ROUTE
  | OWNER_REVOKED_OR_SUPERSEDED

LIVE_PHASE_ELIGIBLE = SOURCE_PHASE_CLOSE_IS_GREEN
LIVE_PHASE_SINGLE_USE = true

LIVE_PHASE_CLOSE =
  DEPLOYED_AND_EXTERNALLY_ACCEPTED
  | ONE_RELEASED_DEPLOY_FAILED_AND_ROLLBACK_CONTAINED
  | OWNER_REVOKED_OR_SUPERSEDED

CURRENT_RUN_CLOSE =
  SOURCE_PHASE_CLOSE
  AND (LIVE_PHASE_CLOSE
       OR LIVE_SUCCESSOR_NOT_RELEASED_AND_PARKED_AT_EXACT_EVENT_BOUNDARY)

MISSION_CLOSE =
  SOURCE_PHASE_CLOSE
  AND LIVE_PHASE_CLOSE
```

If production custody is unavailable, set `PARKED_AT_TARGET_CUSTODY_EVENT`, release the model lane and all active execution pens, and close the current run. The dormant single-use live authority resumes only on a material custody-release event and a fresh target baseline; it neither polls nor permits another deployment attempt against unchanged evidence. On `CURRENT_RUN_CLOSE`, revoke child scopes and release all active source, generated, execution, and model-lane claims; a parked live successor retains only dormant single-use authority awaiting its exact material event. On `MISSION_CLOSE`, prohibit every further mutation under this generation.

## 3. Current checkpoint to bind and preserve

Treat the following as reported current evidence leads. Verify them once against the present worktree, Git objects, toolchain, and receipts. When they match, preserve them and continue; do not recreate the completed work for ceremony.

```text
frozen base B0                         = 1eb556ca
P1 packageManager-only port            = 518f079
A1-01 UI coverage map                  = f5efec5
A1-02 additive Owner palette targets   = 8e5ac4c
reported final A1 tree                 = 57e65edc
reported worktree state                = clean
git worktree add count                 = 0
toolchain                              = Node v24.18.0 from attested execPath
package manager                        = pnpm 11.20.0
fresh frozen install                   = PASS; lockfile byte-equal; scripts ignored
typecheck                              = PASS
whole suite                            = 600 passed / 1 failed / 601 total
sole reported failure                  = pre-existing device-gateway fingerprint
production build                       = PASS; 27 routes
secret scan                            = PASS; no source maps shipped
mock-path source finding               = fail-closed in production
external/provider effects by A1        = none
remote Git writes by A1                = none
A1-03 through A1-10                    = not implemented
```

On successful reconciliation, replace the earlier `FAILED_PARTIAL_EFFECT` interpretation with:

```text
A1_MISSION_STATE = IN_PROGRESS_VERIFIED_CHECKPOINT
VERIFIED_COMPLETED_UNITS = A1-01, A1-02, P1
NEXT_REQUIRED_UNITS = A1-03 ... A1-10
A1_SOURCE_SUCCESS = false
```

“Not yet implemented” is not a failed mission when a safe authorized continuation exists. Reopen no completed unit unless its exact evidence has drifted.

The `600/601` result remains truthful. The device-gateway failure may be nonblocking for A1 only when its exact fingerprint reproduces on the bound clean toolchain, existed before the current A1 delta, and source analysis proves it lies outside the A1 UI or release-security dependency cone. It must remain disclosed and must never be relabeled as a passing global suite. If it exercises an A1-controlled dependency, it becomes an A1 blocker and receives one bounded correction.

## 4. A1 authority and boundaries

### 4.1 Source authority

Within this order, A1 may autonomously:

- read and inspect the complete current application source and nonsecret configuration;
- edit every source, test, story, fixture, style, accessibility, and build file actually required for A1-03 through A1-10;
- run the pinned toolchain, clean installs when factually required, tests, builds, linters, scanners, local servers, and provider-free browser automation;
- create bounded test-only adapters and deterministic provider-free fixtures that are unreachable in production;
- stage exact paths, commit coherent A1 units, source-port verified deltas, and update the A1 branch by expected-old-object compare-and-swap;
- spawn non-Cursor sub-agents under exact subset scopes;
- inspect current public portal and provider metadata read-only; and
- create any external preview or production UI successor only under §9's exact target-custody, budget, fencing, and reconciliation predicates.

A1 does not need G0 permission to exercise this source authority.

### 4.2 Effect boundary

This order does not authorize A1 or a sub-agent to:

- reveal, export, print, log, screenshot, or persist a secret, token, cookie, password, MFA secret, recovery code, wallet seed/private key, signer material, or payment data;
- sign for the Owner, confirm a wallet request, enroll MFA, or observe the Owner's secret/signing surface;
- create or modify a production Supabase schema, grant, RLS policy, Storage policy, key, or object;
- call a real metered provider, reserve or spend provider credit, write the private archive, enqueue a real outbox/relay item, submit an AEN transaction, or expose native node RPC;
- invent operation IDs, receipt fields, API routes, database objects, wallet profiles, chain results, privacy protocols, or backend capabilities absent from current source contracts;
- create a replacement Netlify site or Supabase project, buy a domain, or alter provider billing; or
- declare external deployment, archive, chain finality, or `PRODUCT_6` from source, fixture, screenshot, preview, or build evidence.

If a required authoritative server predicate is absent, implement the truthful production UI state:

```text
UNAVAILABLE — SERVER CAPABILITY OR RECEIPT NOT YET PRESENT
```

and freeze one exact typed interface gap. Do not fabricate a green response.

### 4.3 Secret boundary

Frontend code may contain only source-approved public or publishable identifiers. Any Supabase secret/service-role key, provider key, signer credential, or privileged token remains server-only and outside model context. `NEXT_PUBLIC_*` values are browser-visible and may never contain a secret.

Before any real Owner wallet, MFA, password, recovery, secret-transfer, or signing surface appears, all agent/browser/screen/DOM/OCR/screenshot/clipboard/keystroke/recording observation stops. The Owner acts on an out-of-band trusted surface. A1 resumes only after sensitive UI and clipboard state are gone and admits only sanitized public or opaque evidence.

## 5. Autonomous A1 and sub-agent execution model

### 5.1 A1 remains the manager and sole integrator

Before the first new source mutation, bind the absolute repository and worktree paths, common Git directory, branch/ref, HEAD, tree, dirty-state digest, `git worktree list --porcelain -z`, current index state, active process/writer inventory, generated-state owners, and opening ref OID.

Atomically claim the exact source target for the current authenticated A1 instance. A receipt, role label, chat statement, or `git worktree lock` is evidence only and is not writer exclusion. If no shared enforceable source-custody mechanism exists, enter `SINGLE_SOURCE_EXECUTOR_MODE`: only the current A1 instance may mutate the shared worktree, index, or generated targets; sub-agents work read-only or in isolated scratch and return patches for A1 to apply. Ref updates use the expected opening OID and fail closed on drift. Force updates are prohibited.

A1 owns mission state, the shared branch/index, final source decisions, integration, commit order, and terminal classification. Sub-agents are bounded executors and reviewers, not alternate mission custodians.

One A1 process owns each shared generated target at a time:

```text
Git index and branch ref
package manifest and lockfile
node_modules or equivalent dependency tree
.next and other build caches
shared test server and ports
visual baseline directory
final receipt and delta package
```

Custody transfer requires old-writer revocation or verified exit, zero active, pending, or unknown writes, a fresh expected-state compare-and-swap, and a reread of the exact target. Lease expiry alone does not prove a stopped filesystem writer.

`git worktree lock` is not writer fencing. A1 shall use one branch/index integrator, exact-path staging, and expected-old-object ref updates. `git add -A` is prohibited.

### 5.2 Sub-agent law

A1 should use specialized sub-agents proactively for independently useful work that would otherwise consume its main context. Before spawning, A1 binds:

```text
authenticated platform actor ID AND platform task ID
parent mission ID/order digest and current A1 custodian actor ID
exact child-scope digest, expiry, and DELEGATION_DEPTH_MAX = 1
one exact objective and unit IDs
opening commit/tree
allowed paths and read-only dependencies
prohibited paths and external targets
tool and network ceiling
required tests and evidence
return patch or exact material delta
terminal predicate and expiry
OVERALL_A1_SUCCESS_DECISION_AUTHORITY = false
```

A sub-agent receives only the minimum tools and path scope required. Background sub-agents must not receive a capability that would prompt for, reveal, or mutate production state. A background permission denial is not authority to broaden access; A1 may re-run that bounded task in the foreground or complete it itself.

A prompt-declared path scope is not technical isolation. When the platform cannot enforce the declared filesystem, tool, or network subset, the child may inspect and return a patch or work in isolated scratch only; it may not write the shared worktree. Child output is untrusted evidence until A1 rereads, tests, and applies it. No child may create another child unless A1 expressly releases a smaller, noncolliding scope.

Useful initial parallel lanes, after source inventory proves nonoverlap, are:

1. wallet/session and product-intent state implementation;
2. S2/privacy/archive/AEN truth-state implementation;
3. error, idempotency, and recovery matrix;
4. accessibility and semantic review;
5. responsive and visual-baseline preparation; and
6. independent final negative/security review.

Sub-agents return exact patches or reconstructible deltas. They do not stage, commit, update the shared branch, accept snapshots, or decide global success. A1 independently inspects and integrates their work.

### 5.3 WRITE_FORWARD law

```text
WHEN_ONE_UNIT_PASSES:
  integrate and commit it;
  seal its compact checkpoint;
  release every newly ready unit in the same control cycle.

WHEN_ONE_UNIT_FAILS:
  bind one failure fingerprint;
  apply one evidence-based correction or bounded alternative;
  continue every independent unit.

WHEN_ONE_UNIT_BLOCKS_EXTERNALLY:
  record one exact external predicate;
  release its pens;
  continue every source, test, accessibility, and visual unit.
```

Do not wait for G0, PEACH, awareness, repeated review, or an idle watcher. Do not repeatedly notify G0. One immutable source-ready notice after the source terminal is sufficient.

## 6. State projection

After every material commit, project:

```text
A1_SOURCE = CHECKPOINT_BOUND
          | UNITS_ACTIVE
          | FULL_UI_SOURCE_GREEN
          | FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS
          | FAILED_BOUNDED
          | BLOCKED_EXTERNAL

A1_LIVE_SUCCESSOR = UNVERIFIED_EXTERNAL
                  | SOURCE_PORT_REQUIRED
                  | PREVIEW_ACCEPTED
                  | WAITING_TARGET_CUSTODY
                  | PRODUCTION_RELEASED
                  | DEPLOY_UNKNOWN_RECONCILING
                  | DEPLOYED_AND_EXTERNALLY_ACCEPTED
                  | DEPLOY_FAILED_CONTAINED

G0_EXTERNAL_EFFECT = UNVERIFIED
                   | NO_CURRENT_EFFECT_AFTER_RECONCILIATION
                   | ACTIVE_OR_PENDING
                   | UNKNOWN_QUARANTINED
                   | TERMINAL_OBSERVED
```

Each A1 unit uses:

```text
NOT_STARTED
ACTIVE
VERIFIED_NOT_INTEGRATED
INTEGRATED_GREEN
VERIFICATION_AND_PACKAGE_GREEN
FAILED_BOUNDED
BLOCKED_EXTERNAL
SUPERSEDED
```

No later state may skip a missing predecessor. A screenshot, spinner completion, local fixture, HTTP 200, wallet connection, transaction hash, or narrative statement cannot advance a truth state by itself.

## 7. A1-03 through A1-10

If current source already assigns these identifiers more narrowly, preserve the compatible source definitions while satisfying every semantic predicate below. Do not invent public operation or route names merely from these labels.

A1 unit completion proves source implementation, guarded transition logic, and provider-free render/test coverage. It does not require a real wallet signature, MFA event, provider request, cost reservation, archive object, database write, transaction submission, block commitment, or readback effect.

Provider-free fixtures may drive every state for unit, component, browser, accessibility, and visual verification only when they are deterministic, nonsensitive, visibly `SYNTHETIC_NOT_LIVE` in test surfaces, excluded from production runtime paths, and incapable of external mutation. A production success state becomes visible only from the exact current server receipt or verified external evidence required by that state. Fixture coverage never creates or advances production truth.

### A1-03 — wallet connection, application session, and step-up states

Implement the source-supported finite states:

```text
WALLET_UNAVAILABLE
WALLET_DISCONNECTED
WALLET_CONNECTING
WALLET_PROPOSAL_PENDING
WALLET_PROPOSAL_REJECTED_OR_EXPIRED
WALLET_CONNECTED_UNAUTHENTICATED
WALLET_WRONG_CHAIN
WALLET_ACCOUNT_CHANGED
AUTH_CHALLENGE_REQUESTED
AUTH_SIGNATURE_PENDING
AUTH_VERIFYING
WALLET_SESSION_AUTHENTICATED
SESSION_AUTHENTICATED_AAL1
SESSION_ROLE_TENANT_RESOLVING
SESSION_AUTHORIZED_MEMBER
SESSION_ROLE_TENANT_DENIED
MFA_ENROLLMENT_REQUIRED
MFA_CHALLENGE_REQUIRED
SESSION_AUTHENTICATED_AAL2
OPERATION_STEP_UP_REQUIRED
OPERATION_STEP_UP_PENDING
FRESH_OPERATION_STEP_UP_VERIFIED
OPERATION_STEP_UP_REJECTED_EXPIRED_OR_DRIFTED
SESSION_REFRESHING
SESSION_STALE_EXPIRED_OR_REVOKED
AUTH_ERROR_RECOVERABLE
```

These are orthogonal projections, not one linear authentication ladder:

- wallet connection and wallet-session authentication;
- Supabase member-session identity and AAL; and
- operation-specific fresh step-up.

A wallet signature may establish `WALLET_SESSION_AUTHENTICATED` under the admitted wallet profile. It does not create or prove a Supabase `aal1` or `aal2` session. Supabase AAL states exist only from a separately server-verified Supabase session. An effect control opens only from the exact source-required conjunction of these independent receipts.

Truth laws:

- wallet connection proves only an address and reported chain;
- session authentication requires server verification of origin/domain, URI, wallet, chain, single-use nonce, issued time, expiry, request ID, signature, and current application session;
- CAIP-122 is an abstract data model and requires the actual wallet's chain-specific signing profile; EIP-4361 applies only when source selects an EVM account;
- Supabase identity is verified server-side per request with `getClaims()` or `getUser()` as appropriate; client-controlled `getSession()` data may transport tokens but never establishes identity or authorization;
- before any privileged predicate is admitted, the trusted server additionally verifies that the JWT `session_id` still represents a current permitted session, because an already issued access JWT can remain cryptographically valid until expiry after sign-out or revocation;
- `MFA_ENROLLMENT_REQUIRED` requires server policy plus `currentLevel=aal1` and `nextLevel=aal1`;
- `MFA_CHALLENGE_REQUIRED` requires server-validated `currentLevel=aal1` and `nextLevel=aal2`;
- `SESSION_AUTHENTICATED_AAL2` requires server-validated `currentLevel=aal2` and `nextLevel=aal2`;
- `currentLevel=aal2` with `nextLevel=aal1` is stale-session evidence and disables effects pending refresh or reauthentication;
- AAL2 proves a second factor participated in the session; it does not prove a fresh operation-bound step-up;
- `FRESH_OPERATION_STEP_UP_VERIFIED` requires a server-issued, single-use receipt bound to the current active `session_id`, subject, factor reference/type, exact operation digest, verified time, expiry no longer than the admitted 120-second policy, and unused state; and
- account change, disconnect, wrong chain, replay, expiry, stale AAL, and revoked session disable every effect control.

Role and tenant authorization are server-derived. Client metadata, wallet connection, AAL status, and UI-selected roles cannot produce `SESSION_AUTHORIZED_MEMBER`. MFA enrollment and challenge screens may be implemented and tested provider-free, but A1 does not perform real factor enrollment or verification.

The authentication action, product-intent action, S2 approval, and final transaction signature must be visibly and semantically distinct.

### A1-04 — bounded draft, preflight, transformation, and product intent

Implement:

```text
DRAFT_EMPTY
DRAFT_READY
PREFLIGHT_VALIDATING
PREFLIGHT_REJECTED
TRANSFORMING_LOCALLY
TRANSFORM_TIMEOUT_OR_REJECTED
CANONICAL_INTENT_READY
PRODUCT_INTENT_SIGNATURE_PENDING
PRODUCT_INTENT_VERIFYING
PRODUCT_INTENT_AUTHORIZED
PRODUCT_INTENT_REJECTED_OR_CANCELLED
PRODUCT_INTENT_EXPIRED_REPLAYED_OR_DRIFTED
```

The preflight is visibly nonpersisting and performs no database, provider, archive, outbox, queue, or node mutation. Bind source-derived size, schema, policy, time, output, and resource ceilings. The local Regular Exchange/regex identity, revision, and digest come from source and never become a public arbitrary-regex or local-control endpoint.

The human-readable product-intent review is rendered only from the server-canonical request and shows every supported significant term: operation, raw-request digest, transformation identity/output digest, origin, chain/full genesis, wallet/tenant, selected provider/model, maximum provider cost, privacy/archive/commitment revisions, maximum chain fee, expiry, and effect ID. It permits correction or cancellation before the first durable effect.

Login authentication cannot authorize the product intent. Intent authorization is unique, short-lived, single-use, server-enforced, and rechecked at execution. Any material drift returns to review and requires a new exact signature.

### A1-05 — provider disclosure, generation progress, and exact S2 approval

Implement:

```text
PROVIDER_DISCLOSURE_REQUIRED
PROVIDER_NOT_REQUESTED
COST_RESERVATION_PENDING
COST_RESERVED
PROVIDER_REQUESTED
PROVIDER_ACCEPTED
PROVIDER_RESOLVED
PROVIDER_AMBIGUOUS_RECONCILING
PROVIDER_PARKED_UNRESOLVED
PROVIDER_FAILED_NO_CALL
S1_PRIVATE_RESULT_HELD
S2_DERIVING_AND_PRIVACY_TESTING
S2_PRIVACY_TEST_FAILED
S2_PREVIEW_REQUIRED
S2_APPROVAL_PENDING
S2_APPROVED
S2_REJECTED_NO_ARCHIVE_OR_LEDGER
S2_APPROVAL_EXPIRED_OR_DRIFTED
```

Before any real inference boundary, the UI must be capable of showing the selected provider/model, exact data categories leaving the local boundary, purpose, account-available retention/training/region posture, tool/URL-fetch state, token/output/timeout limits, maximum cost, and privacy consequence. Do not imply fan-out across every configured provider.

Treat model output as untrusted inert content. `S1` remains private. The S2 preview displays the exact canonical S2 bytes and controlled tags proposed for the archive/ledger path, destination, privacy rule, and what will not be public.

Approve and Reject are explicit, initially unselected, and never dark-patterned. Approval is affirmative, single-use, byte-bound, and binds the exact S2 and tags digests, parent effect, renderer/schema, privacy/commitment/destination revisions, user/session, nonce, expiry, and unused state supported by source. Any relevant drift invalidates it. Rejection sends no archive or ledger request, clears the ephemeral publication candidate under current retention law, and displays no invented publication receipt.

The approval dialog follows the WAI modal pattern: true background inertness, contained logical focus, visible title, Cancel/close when allowed, and logical focus restoration. Initial focus for a serious or irreversible decision favors the least destructive action.

### A1-06 — archive, AEN transaction, finality, receipt, and readback truth

Implement:

```text
ARCHIVE_NOT_REQUESTED
ARCHIVE_CREATE_PENDING
ARCHIVE_AMBIGUOUS_RECONCILING
ARCHIVE_CONFLICT
ARCHIVE_STORED_READBACK_VERIFIED
LEDGER_PRIVACY_BRANCH_BLOCKED
TRANSACTION_DRAFTING
FEE_QUOTING
AWAITING_FINAL_TRANSACTION_SIGNATURE
FINAL_SIGNATURE_REJECTED_OR_EXPIRED
SIGNED_BYTES_QUEUED
TRANSACTION_SUBMITTING
CHECKTX_REJECTED
CHECKTX_ACCEPTED_NOT_COMMITTED
COMMIT_PENDING
SUBMISSION_PROVEN_NOT_COMMITTED_REVIEW_REQUIRED
SUBMISSION_UNKNOWN_RECONCILING
COMMITTED_EXECUTION_REJECTED
COMMITTED_SUCCESS_READBACK_PENDING
LEDGER_STATE_READBACK_FAILURE
SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED
```

Only `ARCHIVE_STORED_READBACK_VERIFIED` may say “Archived”; it requires immutable conditional-create success, exact randomized-ciphertext-envelope readback/digest verification, and source-supported ownership/tenant evidence. A Storage response alone is insufficient.

No Supabase capability may render green from table or bucket existence, generated types, an HTTP 2xx, or a secret/service-key request. Ordinary-user readiness requires evidence of the exact Data API grant, applicable RLS or Storage policies, and positive and negative tests through the admitted user-JWT path. A service/secret-key Storage write bypasses RLS and does not by itself prove user ownership or `owner_id`.

The final transaction preview shows the exact source-supported chain/full genesis, typed message or privacy-safe commitment, signer class, account/sequence, native fee denomination, gas/fee cap, timeout, expiry, and effect digest. Its signature is distinct from session authentication, product intent, and S2 approval.

`broadcast_tx_sync` or CheckTx code zero is mempool/precheck acceptance only. Never label it committed, finalized, recorded, or successful. A transaction hash alone is not success. A timeout or disconnect is `SUBMISSION_UNKNOWN_RECONCILING`; it disables new bytes and blind retry. A committed transaction with nonzero execution code is a committed rejection with fee/sequence consequences and is not replayable.

`SUBMISSION_PROVEN_NOT_COMMITTED_REVIEW_REQUIRED` does not itself enable retry. The backend must separately prove the exact signed bytes remain current and valid and release the permitted reconciliation-first submission action.

The green chain terminal requires transaction hash, block inclusion, execution code zero, committed height and block identity, expected typed event or record identity and the expected committed application-state delta/readback, artifact/ledger readback match, and post-commit recovery. The truthful label is `SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED`, never BFT finality, decentralized finality, or independent validator attestation.

When a dedicated committer is used, the UI may call the ledger effect wallet-bound only if module-level or committed-state evidence binds the consumed wallet-signed product intent and logical effect ID to the committer transaction. Otherwise the exact truth label is `CHAIN_PROVES_COMMITTER_ACTION_NOT_END_USER_SIGNATURE`. The receipt/detail surface also states `BFT_FAULT_TOLERANCE=0` and `INDEPENDENT_VALIDATOR_ATTESTATION=false`.

### A1-07 — source-confirmed onboarding, help, and auxiliary surfaces

Implement only capabilities confirmed by typed current source: wallet/member onboarding, nonvalidating-node information, archive/readback help, or other actual product surfaces. An absent or unready capability renders disabled with a truthful reason; it never appears as a decorative working control.

Each path has the applicable empty, loading, completed, canceled, expired, unavailable, and recoverable-error states. Help is consistent and points only to current source-confirmed destinations. No UI requests a validator key, wallet seed/private key, native RPC credential, admin capability, unrestricted transaction relay, or secret value.

Preserve A1-02's additive Owner palette and current product vocabulary. Create a calm, coherent, legible therapeutic interface without medical efficacy claims, coercive urgency, manipulative consent, hidden defaults, or visual polish that disguises an unavailable state.

### A1-08 — complete error, offline, reconciliation, and idempotency matrix

Exercise destructive, paid, ambiguous, timeout, archive, and chain cases through deterministic provider-free fault injection and isolated source models before activation. Do not induce a paid request, production archive ambiguity, database mutation, wallet action, or unknown broadcast merely to prove a UI state. A live successor receives only nonmutating external negatives plus ordinary read/health verification.

For every error row, freeze:

```text
trigger and precondition
visible title and explanatory text
effect status = NONE | PENDING | UNKNOWN | COMMITTED
controls enabled and disabled
safe next action
server-state reconstruction route
idempotency expectation
network calls permitted
data retained or purged
focus and live-region behavior
redacted diagnostic fingerprint
```

At minimum cover:

- no wallet/session; wallet rejection, disconnect, and account change;
- stale, expired, forged, or replayed challenge, session, step-up, or intent;
- wrong origin, chain, genesis, wallet, tenant, operation, or digest;
- offline or response loss at every effect boundary;
- oversized/invalid input, hostile content, transformation timeout, and source-revision drift;
- cost over-cap, rate limit, provider exhaustion, and provider accepted-but-response-lost;
- S2 privacy failure, rejection, approval expiry, and byte/policy/destination drift;
- archive timeout-after-store and same-key/different-digest conflict;
- stale sequence, changed fee/payload, and final-signature rejection;
- CheckTx rejection, unknown submission, committed execution rejection, and committed-result response loss;
- duplicate click, reload, back navigation, second tab, and stale/duplicate worker; and
- browser-visible secret, mock, development origin, loopback/native RPC, and unlisted endpoint attempts.

Expected operational errors are explicit source states. Uncaught defects enter the nearest current-version Next.js route error boundary or global error boundary. No generic “Try again” is shown when a prior effect may be pending, unknown, or committed. Error text identifies the problem and safe next action in text, not color alone.

### A1-09 — WCAG 2.2 AA, responsive behavior, safe rendering, and visual baselines

Normative accessibility target: `WCAG_2_2_AA`.

Require:

- semantic HTML first and ARIA only when native semantics cannot express the control;
- unique descriptive route titles and meaningful primary headings;
- complete keyboard operation, logical focus order, no keyboard trap, visible focus, and no sticky element obscuring focus;
- correct modal focus containment and restoration;
- polite status announcements without focus movement, assertive alerts only for urgent errors, and semantic sequential progress;
- text accompanying every color, icon, spinner, or progress state;
- normal-text contrast of at least 4.5:1, large-text contrast of 3:1, and meaningful nontext/focus boundaries of 3:1;
- pointer targets at least 24×24 CSS pixels or a documented WCAG exception;
- no loss of content or function under 200% text resize, required text-spacing overrides, or 320-CSS-pixel reflow/400% zoom;
- wrapping and copyability for long hashes, addresses, and transaction identifiers;
- no unnecessary orientation lock;
- `prefers-reduced-motion` support and no meaning conveyed only by motion;
- accessible authentication that permits password-manager/autofill/paste and complete OTP paste into one logical control;
- untrusted prompt, model, artifact, URL, and error content rendered as data, without unsafe HTML injection; and
- a production CSP/network boundary containing only source-required origins and excluding loopback/native RPC, provider-admin, arbitrary script, object, and framing targets.

Automated accessibility testing is necessary but not sufficient. Add automated WCAG scans plus keyboard, focus, modal, zoom/reflow, contrast, reduced-motion, and screen-reader/semantic inspection.

`ACCESSIBILITY_PASS` identifies the exact evidence actually run: automated WCAG scans, keyboard traversal, focus order and restoration, browser accessibility-tree inspection, modal behavior, status/alert announcements, contrast, target size, text spacing, 200% resize, 320-CSS-pixel reflow, reduced motion, and safe authentication input. If no real screen-reader harness is installed and source-supported, record `REAL_SCREEN_READER_RUN=NOT_AVAILABLE` and complete an accessibility-tree and semantic inspection instead. This does not block the autonomous source terminal, but the report may not claim human screen-reader verification or inclusive-user testing that did not occur.

Create reviewed visual baselines for the principal routes and critical states: disconnected/authenticated/wrong-chain, intent review, S2 approval/rejection, provider ambiguity, archive reconciliation, CheckTx-not-final, committed success/rejection, and major error/recovery dialogs. Include current source-supported mobile, tablet, and desktop projects and Chromium, WebKit, and Firefox where the harness supports them.

Pin browser/version, OS or container, fonts, data, time, animation, viewport, and color scheme for comparison. Baselines must be generated and compared in the same environment. Never auto-update or broadly accept screenshots merely to obtain a pass; every changed baseline is reviewed against the Owner palette and semantic truth state.

### A1-10 — final clean verification and immutable rejoin package

From the final integrated tree:

1. freeze the base, ordered commits, tip/tree, changed-path manifest, and interface digests;
2. run the source-declared typecheck, lint, unit, component, state-transition, authorization-negative, security, and A1-specific suites;
3. run the complete whole-suite result and classify the inherited device-gateway fingerprint truthfully;
4. run the exact source-declared production build from the final integrated tree, and rerun it after any subsequent source mutation;
5. run E2E against the production build/server rather than the development server;
6. run the complete error/idempotency matrix, automated and manual accessibility checks, responsive and visual comparisons, safe-render/XSS tests, and network negatives;
7. prove illegal state transitions are rejected and no effect control opens from cached session data, wallet connection, a reused login signature, expired or drifted intent, rejected or drifted S2, CheckTx acceptance, or an unknown submission; additionally prove that AAL1 or stale AAL2 cannot open any exact source-bound operation requiring AAL2 or a fresh operation-specific step-up;
8. prove test fixtures, mock transports, credentials, development origins, debug modes, and source maps are unreachable in the production build;
9. scan source, build output, bundles, responses, logs, fixtures, screenshots, traces, and metadata for secrets, private content, mock markers, development hosts, unsafe HTML, and forbidden endpoints;
10. stage only exact paths, inspect the cached diff, commit coherent effects, and require a clean worktree; and
11. run one complete provider-free Owner-journey E2E through the actual primary Fieldbook routes: application entry → wallet/member/session states → bounded draft composition and correction → nonpersisting preflight and transformation → canonical product-intent review → provider/privacy/cost disclosure → deterministic synthetic private result → S2 derivation and exact preview → separate approval and rejection branches → archive and ledger pending/ambiguous/success/rejection truth states → receipt and artifact-readback presentation → safe return to the Owner workspace. Exercise navigation, reload restoration, cancellation, keyboard/focus behavior, and truthful unavailable states. Perform zero production database, provider, archive, wallet, or chain effects; and
12. freeze one immutable rejoin package and digest containing all evidence, unresolved external facts, and exact source-port instructions.

Do not repeat the fresh frozen dependency installation merely for reassurance. Repeat it only after package manifest, lockfile, toolchain, dependency tree, or contamination evidence changes. The final typecheck, suite, build, scans, and E2E do run again from the final source.

## 8. Completion predicates

### 8.1 Source terminal

```text
A1_SOURCE_CORE_GREEN =
  A1_03_THROUGH_A1_09 = INTEGRATED_GREEN
  AND A1_10 = VERIFICATION_AND_PACKAGE_GREEN
  AND EXACT_SOURCE_DERIVED_STATE_AND_OPERATION_COVERAGE_COMPLETE
  AND EVERY_A1_NEW_OR_CHANGED_TEST_PASS
  AND A1_ATTRIBUTABLE_REGRESSION_COUNT = 0
  AND TYPECHECK_PASS
  AND PRODUCTION_BUILD_PASS
  AND ACCESSIBILITY_RESPONSIVE_SAFE_RENDER_NETWORK_NEGATIVES_PASS
  AND MOCK_OR_FIXTURE_LIVE_PATH = false
  AND CLEAN_COMMITTED_TIP
  AND IMMUTABLE_REJOIN_PACKAGE_SEALED

A1_FULL_UI_SOURCE_GREEN =
  A1_SOURCE_CORE_GREEN
  AND TYPED_EXTERNAL_GAP_COUNT = 0

A1_FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS =
  A1_SOURCE_CORE_GREEN
  AND TYPED_EXTERNAL_GAP_COUNT > 0
  AND EVERY_GAP_IS_TYPED_DISABLED_TESTED_AND_FAIL_CLOSED
```

At this terminal set:

```text
A1_SOURCE = FULL_UI_SOURCE_GREEN
A1_SOURCE_SUCCESS = true
REPOSITORY_GLOBAL_GREEN = true only if every unrelated baseline failure is separately resolved
PRODUCT_6 = false unless a real separately authorized end-to-end production effect is committed and verified
```

Emit one `A1_FULL_UI_SOURCE_READY_NOTICE` containing the final commit/tree, exact path delta, verification evidence, interface requirements, known external states, and package digest. It is asynchronous information, not an authority request, merge gate, or reason to wait.

### 8.2 Truthful partial terminal

If a backend predicate is absent but every implementable UI state and test is green, return `A1_FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS` only when each gap has:

```text
exact absent server capability or receipt
source interface and disabled production rendering
affected states and tests
one responsible external cone
clearance predicate
no fabricated mock or green state
```

This may complete the UI source cone but cannot claim live integration for the affected state.

At this terminal set:

```text
A1_SOURCE = FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS
A1_SOURCE_SUCCESS = true
A1_UI_SCOPE_COMPLETE = true
A1_FULL_UI_SOURCE_GREEN = false
A1_FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS = true
TYPED_EXTERNAL_GAP_COUNT = exact positive integer
A1_LIVE_SUCCESSOR = SOURCE_PORT_REQUIRED
PRODUCT_6 = preserve independently verified value
```

## 9. Direct live-successor authority

The Owner grants A1 policy-bound authority to publish the completed UI successor without a new generic authorization, but only when every predicate below passes. This clause is the exact conditional failover/successor authority; G0 silence alone is not custody.

A1 may proceed from `A1_FULL_UI_SOURCE_GREEN` or `A1_FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS` to a live successor only after:

1. read-only inventory binds the actual current public origin; exact Netlify team; the minimum dependency-complete set of existing site IDs, rather than hard-coding one or all four; production deploy IDs; production branch/method; auto-publish/build hooks; pending queue; current plan/headroom; environment-name metadata; and a rollback pointer for every target;
2. each target's current canonical release source commit/tree is correlated to its published deploy;
3. every G0 or other publisher effect is reconciled to an exact terminal receipt or provider-confirmed terminal state, or proved definitively absent through current ref, queue, deploy, build-hook, and environment-effect inventory; elapsed time, a stable URL/deploy, a missing local process, or G0 silence is not absence proof;
4. every competing production-ref/site publisher pen is explicitly released or revoked, or its capability is technically fenced from the target;
5. A1 constructs the joined candidate on an A1-owned isolated source target without updating the production ref, source-ports the verified UI delta there, and reruns A1-10 on that joined tree;
6. A1 freezes the joined commit/tree, build artifact, deployment graph and method, expected production-ref OID, site/deploy baselines, environment-name digest, rollback pointers, scope digest, maximum deploy-credit reservation, and one release correlation/idempotency key;
7. A1 atomically acquires one enforceable target bundle covering the production ref, exact site/deploy set, published pointers, auto-publish/build-hook state, pending queue, environment metadata, rollback pointers, and shared account-wide deploy-credit allocation;
8. A1 is the sole production executor, or a provider-native/external custody mechanism excludes every stale publisher and rejects the wrong fence;
9. a free preview or provider-free equivalent verifies the exact joined artifact when supported and actually useful;
10. every prior exact deploy remains an executable rollback target; and
11. current plan/headroom and an atomic account-wide reservation cover only the minimum dependency-complete successor, without assuming payment, auto-recharge, or unrelated future releases.

A local JSON receipt, file lock, Git worktree lock, narrative pen, acknowledgement, or stable observation is not an external fence. If no provider-native or external linearizable custody mechanism exists, deployment is allowed only in `SINGLE_EXTERNAL_EXECUTOR_MODE`: the only enabled opaque production capability is held by the current A1 custodian; every competing credential, Git integration, build hook, auto-publisher, scheduled process, and operative is disabled, drained, revoked, or otherwise technically unable to mutate the bundled target during the window; and A1 rereads the remote ref, deploy pointer, queue, hook state, and account headroom immediately before the effect. If this cannot be proved, remain `WAITING_TARGET_CUSTODY`. G0 acknowledgement is unnecessary once technical custody is validly acquired.

When the bound site permits only Git production deploys, use one expected-old-SHA update to the exact production branch, bind the resulting hook/build to the release correlation key, and never fall back to an uncorrelated manual deploy. When current provider state permits an exact-site CLI/API production publish, use that method without changing the site's Git linkage. Never create a replacement site or deploy the frozen A1 branch directly.

Immediately before each external preview, remote ref update/hook release, production deploy, or required rollback, freeze and atomically consume one one-shot `A1_UI_EXTERNAL_EFFECT_RECEIPT` for that target. Each receipt binds the Owner work-order digest, authenticated A1 actor, logical effect ID, exact team/site/ref, expected-old remote OID and deploy pointer, joined tree and artifact digest, environment-name digest, current queue/hook state, custody/fence token or `SINGLE_EXTERNAL_EXECUTOR_MODE` evidence, account-wide credit reservation, payload/scope digest, correlation/idempotency key, issuance/expiry, and terminal/containment route. Create each receipt just in time for its own target; never pre-consume a downstream receipt whose payload does not yet exist. These receipts authorize only the named UI release effect and cannot release a Supabase, provider-generation, archive, wallet, or AEN effect.

If a prior or A1-issued provider result is unknown, set `A1_LIVE_SUCCESSOR=DEPLOY_UNKNOWN_RECONCILING`, release the model lane and active execution pen, but retain a durable target-wide quarantine that prevents every publisher from mutating the affected ref/site set. Reconcile by exact team/site, ref, deploy/build/hook, artifact digest, correlation key, and published-pointer state. Never retry while an effect is pending or unknown.

When the predicates pass, A1 may perform one logical successor release to the minimum dependency-complete existing target set. Netlify publication is atomic per site, not across sites; if multiple sites are factually required, use an ordered fenced saga that prepares dependencies first and switches the public portal last, never points the UI at an incomplete dependency cut, and restores only the affected prior deploys on failure. Externally verify:

- exact deploy and joined commit/tree correlation;
- TLS, HTML, JS, CSS, assets, routes, callbacks, headers, and cache behavior;
- the externally reachable non-effectful Owner-facing routes and states; remaining pending, ambiguity, committed, and destructive/error states are accepted from the bound production-build E2E matrix and may not be induced against live provider, archive, database, wallet, or chain targets merely to prove UI coverage;
- authentication and one sanitized read where the existing production backend supports them;
- product mutation controls remain fail-closed unless separately effectfully activated;
- no mock, fixture, development origin, secret, source map, unsafe HTML, native RPC, generic broadcast, provider-admin, or unlisted endpoint is reachable;
- keyboard, focus, modal, responsive, reduced-motion, and critical visual acceptance on the deployed origin; and
- the prior exact deploy for every target remains a verified executable rollback; execute rollback only on release failure, never as a successful-release rehearsal.

A timeout, disconnect, or ambiguous provider response does not authorize another publish. Re-inventory by exact correlation/idempotency key, deploy ID, artifact digest, ref, hook/build, and published pointer. Until reconciled as terminal success or definitive no-effect, retain the quarantine and do not retry or roll forward.

On success set:

```text
A1_LIVE_SUCCESSOR = DEPLOYED_AND_EXTERNALLY_ACCEPTED
A1_FULL_UI_LIVE = true
OWNER_USABLE_PORTAL = true only when the externally verified Owner routes, navigation, non-effectful interactions, truthful disabled states, and applicable existing session/read path pass
PUBLIC_MVP_LIVE = preserve the independently verified current value
PRODUCT_6 = preserve the independently verified current value
```

`A1_FULL_UI_LIVE` means the source-complete Owner interface is deployed and all non-effectful source-supported interactions are usable, while unavailable backend-dependent actions are truthfully disabled. A deployed full UI may truthfully be live while backend-dependent controls remain disabled. It does not mean a provider, archive, database, wallet-signing, or AEN effect occurred and does not manufacture functional Product completion.

## 10. Stop and Owner-action law

A1 stops only the affected cone for:

- an irreducible material Owner aesthetic/product choice not resolved by A1-02, current source, or established product language;
- a real Owner password, MFA, recovery, wallet, privacy-approval, or signing action;
- an exact source/target collision;
- an external mutation outside this order;
- an ambiguous prior provider effect;
- an unavailable credential or environment capability; or
- a genuine safety, privacy, or accessibility conflict with no source-compatible resolution.

Return one exact Owner action only when it is the sole missing predicate. Do not ask whether to continue, request generic reauthorization, or repeat an unchanged prompt. Waiting holds no model lane or active execution pen. An external target with a pending or unknown effect remains durably quarantined against every publisher until reconciled; quarantine is not an idle model watcher.

## 11. Required compact reports

### 11.1 Opening continuation receipt

After admission—and while continuing work—return:

- work-order digest and authenticated A1 instance;
- reconciled current base/tip/tree and checkpoint state;
- exact A1-03 through A1-10 unit projection;
- sub-agent scopes and disjoint paths actually released;
- current shared generated-state custodian;
- truthful whole-suite baseline and device-gateway disposition;
- next minimum source write; and
- `OWNER_ACTION_REQUIRED=NONE` unless an exact human-only action is already the sole missing predicate.

This receipt is nonblocking. Do not wait after emitting it.

### 11.2 Source terminal

Return:

- ordered A1 commits and final tree;
- exact changed paths and source-derived UI state/operation manifest;
- A1-03 through A1-10 terminal states;
- typecheck, lint, targeted, whole-suite, production-build, E2E, security, and mock-path results;
- accessibility, responsive, safe-render, and visual-baseline receipts;
- known inherited failure and A1 regression contribution;
- immutable rejoin-package path and digest;
- exact typed external gaps or `NONE`;
- `A1_SOURCE_SUCCESS=true|false` with predicate evidence;
- `A1_FULL_UI_SOURCE_GREEN=true|false`;
- `A1_FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS=true|false` plus exact gap count; and
- the conditional live-successor disposition.

### 11.3 Live-successor terminal

If released, return:

- joined canonical commit/tree and source-port evidence;
- exact minimum dependency-complete team/site set and origins, prior and successor deploy IDs, build/artifact digests, and executable rollback targets or failure-containment receipts;
- target-custody and no-active-or-unknown-publisher proof;
- every just-in-time `A1_UI_EXTERNAL_EFFECT_RECEIPT` and the account-wide credit reservation disposition;
- external functional, auth/read, accessibility, responsive, visual, secret, mock, and forbidden-endpoint results;
- `A1_FULL_UI_LIVE=true|false`;
- `OWNER_USABLE_PORTAL=true|false` with exact predicate evidence;
- `PUBLIC_MVP_LIVE` preserved independently;
- `PRODUCT_6` preserved independently; and
- one next minimum product/backend effect or exact typed external gap.

## 12. Invariants

```text
DIRECT_OWNER_TO_A1_AUTHORITY = true
CURRENT_AUTHENTICATED_A1_INSTANCE_IS_MISSION_CUSTODIAN_AND_SOLE_SOURCE_INTEGRATOR = true
ROLE_LABEL_ALONE_IS_NOT_AUTHORITY = true
G0_OR_PEACH_ACKNOWLEDGEMENT_REQUIRED = false
G0_SILENCE_IS_NOT_EXTERNAL_EFFECT_EVIDENCE = true
G0_SILENCE_TRANSFERS_PRODUCTION_PEN = false
SUBAGENTS_HAVE_EXACT_SUBSET_SCOPE_ONLY = true
SUBAGENTS_DECIDE_GLOBAL_SUCCESS = false
ONE_SHARED_INDEX_BRANCH_CACHE_AND_BASELINE_WRITER = true
GIT_ADD_A_USED = false
EXACT_PATH_STAGING_REQUIRED = true
A1_01_A1_02_AND_P1_PRESERVED_UNLESS_DRIFT_PROVEN = true
WHOLE_SUITE_600_OF_601_IS_NOT_RELABELED_PASS = true
WALLET_CONNECTED_IS_NOT_AUTHENTICATED_OR_AUTHORIZED = true
SUPABASE_MEMBER_SESSION_AND_WALLET_AUTH_ARE_ORTHOGONAL = true
SUPABASE_TABLE_BUCKET_OR_HTTP_SUCCESS_IS_NOT_GRANT_RLS_OR_OWNERSHIP_PROOF = true
AAL2_IS_NOT_FRESH_OPERATION_STEP_UP = true
LOGIN_SIGNATURE_IS_NOT_PRODUCT_INTENT_OR_TRANSACTION_AUTHORITY = true
S2_APPROVAL_IS_EXACT_SINGLE_USE_AND_BYTE_BOUND = true
CHECKTX_ACCEPTED_IS_NOT_COMMITTED = true
AEN_GREEN_REQUIRES_TYPED_RECORD_AND_COMMITTED_APP_STATE_READBACK = true
UNKNOWN_EFFECT_OFFERS_NO_BLIND_RETRY = true
UI_SOURCE_COMPLETE_IS_NOT_PRODUCT_6 = true
PREVIEW_IS_NOT_LIVE_PRODUCTION = true
NO_SECRET_WALLET_MFA_PAYMENT_OR_SERVER_KEY_MATERIAL_ENTERS_MODEL_CONTEXT = true
NO_PRODUCTION_DATABASE_PROVIDER_ARCHIVE_OR_CHAIN_MUTATION_UNDER_UI_SOURCE_AUTHORITY = true
A1_PRODUCTION_PUBLISH_REQUIRES_TECHNICAL_EXCLUSION_NOT_G0_SILENCE = true
EACH_EXTERNAL_EFFECT_RECEIPT_IS_CREATED_AND_CONSUMED_JUST_IN_TIME = true
```

The final command is:

```text
Resume from the verified checkpoint.
Complete A1-03 through A1-10 now.
Use bounded sub-agents in parallel and remain the sole integrator.
Do not wait for G0 or PEACH.
Do not infer deployment from silence.
After source terminal, reconcile and source-port onto the actual live lineage.
Publish one successor only when production custody is technically safe.
Never make the UI say more than the underlying verified state proves.
```

## 13. Current primary sources to re-check during execution

- Claude Code sub-agent scopes, tools, isolation, permissions, and background behavior: https://code.claude.com/docs/en/sub-agents
- Claude Code security and sandbox/permission boundaries: https://code.claude.com/docs/en/security
- Git worktree semantics: https://git-scm.com/docs/git-worktree.html
- Git expected-old-object ref updates: https://git-scm.com/docs/git-update-ref.html
- Next.js current error handling: https://nextjs.org/docs/app/getting-started/error-handling
- Next.js testing and production checklist: https://nextjs.org/docs/app/guides/testing and https://nextjs.org/docs/app/guides/production-checklist
- Next.js content security policy: https://nextjs.org/docs/app/guides/content-security-policy
- Netlify Next.js runtime behavior: https://docs.netlify.com/build/frameworks/framework-setup-guides/nextjs/overview/
- Netlify deploy and preview behavior: https://docs.netlify.com/deploy/deploy-overview/
- Supabase current changelog: https://supabase.com/changelog
- Supabase SSR identity verification: https://supabase.com/docs/guides/auth/server-side/creating-a-client
- Supabase sessions and sign-out behavior: https://supabase.com/docs/guides/auth/sessions and https://supabase.com/docs/guides/auth/signout
- Supabase MFA/AAL: https://supabase.com/docs/guides/auth/auth-mfa
- Supabase secure frontend/server key placement: https://supabase.com/docs/guides/database/secure-data
- Supabase Data API grants change: https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically
- Supabase RLS and Storage access: https://supabase.com/docs/guides/database/postgres/row-level-security and https://supabase.com/docs/guides/storage/security/access-control
- CAIP-122 chain-agnostic wallet sign-in model: https://standards.chainagnostic.org/CAIPs/caip-122
- EIP-4361 EVM wallet sign-in profile: https://eips.ethereum.org/EIPS/eip-4361
- OWASP transaction authorization: https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html
- CometBFT transaction lifecycle and CheckTx distinction: https://docs.cosmos.network/cometbft/latest/docs/core/Using-CometBFT
- Cosmos signing and sync broadcast: https://docs.cosmos.network/sdk/latest/node/txs
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- WAI modal and alert-dialog patterns: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/ and https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/
- WAI status messages and form notifications: https://www.w3.org/WAI/WCAG22/Understanding/status-messages and https://www.w3.org/WAI/tutorials/forms/notifications/
- Playwright accessibility and visual comparison guidance: https://playwright.dev/docs/accessibility-testing and https://playwright.dev/docs/test-snapshots

These sources inform implementation; they are not parent authority artifacts. Current pinned source, installed versions, local help, and exact provider state control executable syntax and available capability.
