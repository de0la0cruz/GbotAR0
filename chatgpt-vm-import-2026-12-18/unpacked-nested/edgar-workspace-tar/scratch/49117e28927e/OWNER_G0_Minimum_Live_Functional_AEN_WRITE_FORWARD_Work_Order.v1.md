# OWNER → G0 Minimum-Live and Functional-AEN WRITE_FORWARD Work Order v1

**Issued:** 2026-08-07  
**Coordination recipient:** G0, initial main operative  
**Authority recipients:** authenticated non-Cursor operative instances admitted below  
**Artifact class:** self-contained Owner authority and execution order  
**Operating mode:** `WRITE_FORWARD | WRITE_FIRST | SHORTEST_SAFE_ROUTE_TO_PUBLIC_MVP`

## 1. Controlling order

This document is the complete working order for the G0 route. It replaces the recursive handoff, form, addendum, and acknowledgement structure with one executable order. No earlier packet, handoff, local file, digest, role acknowledgement, or awareness message is an admission prerequisite.

Admit it from the authenticated Owner message carrying these exact bytes and the detached sidecar. If a peer merely relays a path, that path is not Owner provenance; a relay is admissible only when the platform preserves a verifiable envelope binding the original authenticated Owner event, these exact bytes, the sidecar, and the relay event. The normal route is direct Owner delivery to G0, not a new agent handoff.

```text
MISSION_ID = AGNG_G0_MINIMUM_LIVE_FUNCTIONAL_AEN_2026_08_07_V1
AUTHORITY_GENERATION = 1
INITIAL_MISSION_CUSTODIAN = G0
MISSION_CLOSE =
  (CORE_OWNER_OBJECTIVE_ACTIVE
   AND ALL_ACTIVE_SCOPES_TERMINAL_OR_RELEASED
   AND NO_ACTIVE_PENDING_OR_UNKNOWN_EXTERNAL_EFFECT)
  OR AUTHENTICATED_OWNER_SUPERSESSION_OR_REVOCATION
```

Owner supersession or revocation immediately forbids every new transmission and revokes operative capabilities. Any effect already in flight or unknown remains quarantined for read-only reconciliation; revocation never converts uncertainty into permission to retry.

“Admitted under this order” means uniquely bound from current source, runtime, provider, or public evidence; matched to a current authenticated capability; free of an unresolved custody conflict; and recorded under this mission/generation. It never means admitted by an absent historical document.

The detached SHA-256 sidecar delivered with this file protects these exact bytes in transit. It does not create a recursive self-hash field and it does not make any historical artifact a dependency.

G0 shall begin from current evidence, preserve every completed and still-valid effect, and execute the earliest missing edge. G0 shall not recreate paperwork merely to restate authority.

The controlling distinctions are:

```text
AUTHORITY GRANTED ≠ TARGET RESOLVED ≠ EFFECT EXECUTED ≠ TERMINAL VERIFIED
NOTIFICATION ≠ PERMISSION
PUBLIC URL REACHABLE ≠ FULL APPLICATION USABLE
READ-ONLY PUBLIC RPC ≠ READ-ONLY AEN
WALLET SESSION AUTHENTICATION ≠ PRODUCT-INTENT AUTHORIZATION
CHECKTX ACCEPTED ≠ TRANSACTION COMMITTED
PUBLIC MVP LIVE ≠ FUNCTIONAL PRODUCT ACTIVE ≠ REAL-VALUE EFFECT COMPLETE
```

Once an exact effect falls inside this order, has one current fenced custodian, and passes its factual and safety predicates, execute it without asking the Owner to authorize the same objective again. Login, MFA, secret transfer, payment entry, privacy approval, and wallet signing remain exact human-only actions because they supply credentials, consent, or an effect-specific signature; they are not renewed requests for general authority.

## 2. Objective and priority

The Owner’s objective is one real single-Arm A production system:

1. make the already-integrated full portal publicly reachable and Owner-usable as soon as possible;
2. keep or establish the actual AEN runtime and a protected minimal public read surface without exposing native validator RPC;
3. activate the exact wallet-bound application path and verify one real nonsensitive Owner-controlled production canary through provider generation, private archive, AEN commitment, finality, and readback;
4. complete one later exact bounded real-value effect when its factual terms and direct wallet signature exist; and
5. continue forward to the final production namespace and richer successor UI without taking the working MVP down.

The public MVP is the first terminal, not the last terminal. The following are independent unless current source proves a real dependency:

```text
PUBLIC_FULL_APP_REACHABLE → PUBLIC_MVP_LIVE
PRIVATE_AEN_AND_PROTECTED_READ
PRODUCT_PREPARATION
PROVIDER_CREDIT_RESOLUTION
A1_SUCCESSOR_UI
```

`A1_SUCCESSOR_UI` is not a predecessor of `PUBLIC_FULL_APP_REACHABLE` or `PUBLIC_MVP_LIVE`. Optional RPC widening is not a predecessor of any live or product terminal. Missing real-value terms in §7.6 do not block a no-principal-transfer product commitment after its actual chain-fee policy is green.

## 3. Current leads to verify, not prerequisites to admit

The following are useful reported leads. G0 must verify each against current source, runtime, provider, or external evidence before relying on it:

```text
reported fast-live release commit = 1eb556ca30e63002d7db8e5dc48f67589ff382a9
reported Product-1 commit          = 1deeafa7e961bf5233a19356ced62e22ecd16101
reported earlier A1 UI integrated  = true
reported stable member origin      = https://agng-preview-member.netlify.app
reported environment assignments   = 39 placements / 31 logical values
reported current member mode       = LIVE_PROXY rather than full application
reported safe-baseline failure     = safe-baseline-provider-candidate-invalid / prior runner-exit-1
reported four-site order           = device → deletion-storage → retention → member
reported pinned Node               = 24.18.0
reported pinned Netlify CLI        = 26.2.0
reported prior plan class          = LEGACY, now possibly stale after a credit upgrade
reported newer A1 source lineage   = divergent from the canonical release line
```

Prefer the reported release commit if it remains clean, reconstructible, reproducibly buildable, exact-target-bound, and provides the safe source-supported full application needed for the public Owner journey. Remote equality is required for a Git-triggered release; an exact immutable CLI/API artifact may be published without making unavailable Git authentication a false gate. Record whether Product-1 and earlier A1 UI are present, but do not make either historical lineage label a fast-portal admission predicate. Otherwise select the highest current safe full-application cut. Do not insert unfinished successor UI merely to make the first public cut newer.

## 4. Authority

### 4.1 Owner-granted effect classes

Within this order’s constraints, the Owner grants policy-bound authority to:

- inspect and modify the existing source, tests, build configuration, release line, and exact source-derived manifests;
- build, test, commit, integrate, and push exact bounded source changes;
- use current authenticated provider capability admitted under this order through a non-observable credential broker;
- reconcile, configure, publish, roll back, lock, unlock, or unpublish the exact existing Netlify sites, and create at most one persistent free Netlify site only if current inventory proves no matching site exists;
- configure the exact existing Supabase project through versioned migrations, least-privilege grants, RLS, Storage policies, key-reference placement, and security tests; no replacement Supabase project is authorized;
- install, load, start, gracefully stop, restart, or reload the same currently source/runtime-bound AEN service and restore only from an exact verified checkpoint with the old signer fenced;
- establish one no-paid-domain protected public HTTPS read ingress and its emergency disable route;
- resolve provider credits and apply exact bounded spending controls only after a verified shortfall and any required secure Owner payment action;
- enable only the source-derived product operation allowlist and execute one Owner-controlled production canary; and
- prepare and later submit one exact real-value transaction after all public terms are frozen and the Owner directly signs the exact transaction.

These grants do not authorize Arm B, a new or changed genesis, a paid domain, a second Supabase project, public native validator RPC, public generic transaction relay, destructive validator reset, blind economic retry, a third provider-budget window, unrestricted public product writes, or a compensation transaction without a new exact signature.

### 4.2 Non-Cursor operative-peer authority

The operative-peer eligibility class includes every current or future Grok, Codex, or Claude role, including G0, G3, C0, A0, and A1. A vendor/model/role label is not an identity or bearer credential. An active operative must be a platform-authenticated non-Cursor instance that verifies the authenticated Owner envelope and exact work-order sidecar, then atomically registers:

```text
platform actor/instance ID and role class
MISSION_ID, authority generation, order digest, and Owner-envelope event ID
parent actor and maximum inherited scope, or ROOT_OPERATIVE
current capability classes without credential values
registered_at, expires_at, and revocation/supersession state
```

Registration requires no G0 acknowledgement. The instance may self-register by CAS when its platform identity and Owner-envelope proof validate. Role-name self-assertion is insufficient. Every registration has an explicit bounded expiry and cannot survive mission close, generation supersession, or authenticated Owner revocation. A current capability probe is required before claiming credential-gated work; an equally authorized but incapable peer remains `AVAILABLE_NO_PEN`.

The platform-derived creation and parent chain—not actor-supplied registration data—determines `ROOT_OPERATIVE`. A spawned instance must register its authenticated parent and an unforgeable subset grant; the register rejects `ROOT_OPERATIVE` or any scope beyond that grant.

All admitted operative instances have the same Owner-derived capacity to inspect, self-dispatch, claim a bounded lane, write, test, commit, use capability admitted under this order, execute authorized external effects, spawn a narrower sub-lane, verify, and return results.

Role names express domain affinity and current responsibility, not a permission tier. `CURRENT_MISSION_CUSTODIAN` is a CAS-transferable coordination role, initially G0. It owns state projection, critical-path continuity, canonical join sequencing, and Owner-action surfacing; it grants no global pen or veto. Target pens remain independent. Unless a clause is expressly identity-specific, every later “G0 shall” duty follows the authenticated current mission custodian after a safe custody transfer. G0 is not the source of another operative peer’s authority.

The effective authority of a particular effect is:

```text
THIS OWNER WORK ORDER
∩ EXACT CLAIMED TASK SCOPE
∩ CURRENT TARGET CUSTODY
∩ CURRENT BASELINE AND SAFETY PREDICATES
∩ ACTUALLY AVAILABLE ENVIRONMENT AND AUTHENTICATED CAPABILITY
```

G0 approval, a handoff, an offer/acceptance exchange, a result notification, and an awareness acknowledgement are not additional terms.

Current role projection:

```text
OWNER = objective, policy limits, and human-only credential/signature actions
G0    = INITIAL_MAIN_OPERATIVE; initial mission/integration/release claimant
A1    = AVAILABLE PORTAL/UI OUTCOME CUSTODIAN; SOURCE_ACTIVE only from a current scope record
G3    = AVAILABLE_OPERATIVE_PEER; implementation, remediation, continuity, or bounded failover
C0    = AVAILABLE_OPERATIVE_PEER; source, runtime, infrastructure, or provider lane
A0    = AVAILABLE_OPERATIVE_PEER; application, source, security, or data lane
OTHER NON-CURSOR CODEX/GROK/CLAUDE = AVAILABLE_OPERATIVE_PEER with the same ceiling
CUR0  = DORMANT NONOPERATIVE until a separate authenticated Owner order
CUR1  = DORMANT NONOPERATIVE until a separate authenticated Owner order
```

A non-Cursor peer with no current task is `AVAILABLE_NO_PEN`, not under-authorized. It may self-claim a useful unoccupied scope. G0 should fork work only when it shortens the critical path or provides genuinely independent verification; delegation ceremony must not outrun execution.

A spawned non-Cursor lane may inherit only an exact subset of its parent’s claimed scope. Give it a unique identity, exact targets, opening baseline, join predicate, and independent fence; it cannot enlarge its own authority or collide with the parent.

### 4.3 Cursor exclusion

CUR0 and CUR1 hold no source, integration, runtime, deployment, database, provider, registry, wallet, or release pen under this order. They cannot dispatch work, consume authority, release an effect, or create a barrier. Their silence, absence, or lack of acknowledgement is nonblocking. Reactivation requires a new separately authenticated Owner order binding the exact Cursor instance, scope, targets, generation, and expiry; a Cursor acknowledgement cannot activate itself.

### 4.4 One writer per target

Equal standing authority does not mean simultaneous writers to one mutable resource.

Read-only discovery requires no target pen. Before a first write, the actor must persist an active-scope record in the canonical atomic custody register containing:

```text
actor identity
mission and authority generation
logical effect ID
exact mutable targets
opening baseline or provider state
expected output and join point
rollback or containment route
lease epoch, registry-time deadline, and fence
expected remote/provider version and payload digest when applicable
state = PREPARED | IN_FLIGHT | UNKNOWN | TERMINAL
```

No acknowledgement is required. Pens are target-scoped, not global. One current writer is required for:

- the canonical release ref or integration manifest;
- overlapping source paths, dependency manifest, or lockfile;
- the AEN service, signer, gateway, or ingress configuration;
- each Netlify site and production deploy pointer;
- the Supabase project/schema/migration target;
- each provider billing or limit target;
- each durable intent, outbox, archive, queue, or registry record; and
- each wallet, signer, or on-chain logical effect.

Acquire collision-prone or external custody by compare-and-swap against the observed state with a monotonic fence. The register must be shared by the participating executors and provide linearizable conditional updates; a receipt file alone is evidence, not enforcement. Immediately before transmission, every external effect must pass a credential/custody broker that rereads and enforces the current actor, target, generation, fence, expected remote version, payload digest, and effect state. A provider-native expected-version check alone is not a custody fence: it may replace the broker only when the native primitive also rejects the prior actor/fence, or when the prior exclusive capability is already technically expired or revoked. A stale holder must be technically unable to transmit.

Before transmission, the applicable enforcement path atomically compare-and-swaps `PREPARED → IN_FLIGHT` and single-consumes `(mission, generation, target, effect_id, payload_digest)`. Only the winner may transmit. Response loss after this transition is `UNKNOWN`, never permission to issue a fresh effect.

If no shared linearizable register and fence-enforcing broker/native CAS exist for a target, use `SINGLE_EXTERNAL_EXECUTOR_MODE` for that entire cone: one fixed executor holds the only external capability through terminal and no failover or parallel external writer is permitted. Other peers may still perform disjoint source and provider-free work. Do not build a new coordination platform before the first portal publish merely to enable failover when the existing G0/ops route can safely remain the single executor.

In `SINGLE_EXTERNAL_EXECUTOR_MODE`, every later custody, controller, or CAS clause is satisfied only by the conjunction of: the fixed executor holding the sole opaque external capability; prior and competing capabilities technically revoked or absent; automatic and competing triggers disabled, cancelled, or drained; a durable local claim/allocation with atomic `PREPARED → IN_FLIGHT` single consumption; an immediate remote-state and headroom reread; and provider idempotency or conditional operation wherever the provider offers it. If sole capability or trigger exclusion cannot be proven, the external mutation is blocked.

Lease expiry forbids further writes; it does not prove safe transfer. Release, Owner redirection, or expiry changes only the intended next custodian. Every transfer, for every actor and target, additionally requires fresh CAS, revocation of the old fence/capability, reconciliation of all active/pending/unknown effects, and proof that no external or economic effect can still complete under the prior generation.

G0 is the default first eligible claimant for the current canonical release and the current Netlify publication target set: the reported four sites when they remain source-inseparable, or a smaller source-proven MVP set when it can be published without breaking or widening the support units. Custody becomes active only after the scope record and applicable CAS/fence are durable. No active, pending, or unknown effect from any actor may be preempted.

Mission custody transfers under the same AND-law: an authenticated eligible successor event, plus fresh mission-custody CAS, old generation/fence revocation, and proof that the outgoing custodian has no active or unknown coordination/integration effect. The successor inherits the coordination duties but not any target pen it has not separately claimed.

### 4.5 Safe fork and join

A fresh worktree is preferred isolation, not an authority predicate. If host policy denies worktree creation, use the safest writable alternative: a fenced existing worktree, branch, recovery-bound sibling checkout, or path-scoped in-place edit with exact preimage and rollback.

Every source lane returns:

```text
opening baseline
exact commit, patch, or reconstructible binary-safe material delta
complete changed paths and external targets
tests and probes
unresolved dependencies
rollback or containment
closing digest or target state
join instruction
```

Uncommitted bytes are not a transferable result without a reconstructible delta. Parallel lineages are joined from verified diffs. Matching subjects do not prove ancestry. If the A1 base is divergent, G0 source-ports the valid UI semantics onto the current release; it does not blindly merge or cherry-pick unrelated lineage.

### 4.6 Secrets and human-only interaction

Operational authority is distinct from secret custody:

```text
ROLE MAY EXECUTE AUTHORIZED EFFECT ≠ ROLE MAY SEE CREDENTIAL VALUE
```

Secrets travel only through a broker outside model-editable repositories and build/test hooks, or through direct Owner action. The broker retains non-exportable credentials and accepts only typed allowlisted operations binding the authenticated actor, mission/generation, current fence, exact provider/target/method, expected remote version, and payload digest. It pins official provider hosts and rejects stale actors/fences, raw read/export, arbitrary shell or URL use, debug/tracing, broker or Keychain ACL mutation, and untyped payloads. It returns only sanitized status, opaque IDs, versions/fingerprints, provider receipts, and error classes. Builds, tests, repository hooks, and model-authored code receive no production credentials.

Secret values, payment data, wallet seeds, private keys, passwords, MFA secrets, recovery codes, session cookies, bearer tokens, signing credentials, and broadcast-capable signed transaction bytes must not enter model context, prompts, logs, argv, shell history, Git, receipts, screenshots, OCR, clipboard inspection, or environment dumps.

Before a payment, MFA enrollment, recovery, secret transfer, wallet unlock, PIN, or signing surface appears, close automation and sharing, pause every agent-controlled browser, screen, DOM, screenshot, OCR, clipboard, keystroke, recording, and logging observer, and move the action to an out-of-band Owner-controlled browser profile or device. The Owner acts in the verified official UI. Resume only after sensitive surfaces and clipboard contents are gone. Admit only opaque identifiers, presence/version/fingerprint metadata, public addresses or transaction hashes, and sanitized provider receipts. Secret scans emit redacted pass/fail metadata; raw matches never enter model-visible output.

If no non-observable route exists, park only that credential-dependent cone and release unrelated pens.

## 5. Execution law

### 5.1 WRITE_FORWARD

The current mission custodian—initially G0—shall:

1. bind the current source, runtime, provider, and public baselines;
2. identify the highest consecutive truthful state on each axis;
3. preserve valid completed effects;
4. execute the earliest missing edge on each independent cone;
5. join only at declared dependencies;
6. verify the actual effect, not the request or HTTP response; and
7. persist a terminal receipt and release the pen.

Do not replay an admitted edge, retry an unchanged failure fingerprint, create a multi-day soak, repeat corroboration without material drift, wait on awareness, or run an idle model watcher. A failed cone receives one evidence-based correction, containment, exact Owner action, bounded alternative, or terminal blocker. Unrelated cones continue.

### 5.2 Durable control record without bureaucracy

Use the existing canonical recovery-bound control root if one exists. If none exists and the host is macOS, create one owner-only control directory under `~/Library/Application Support/AGNG/control/g0-live/`; on another host, use the equivalent owner-only durable application-state directory. Do not use `/tmp`, a chat/session directory, a disposable checkout, build output, or a provider payload.

The durable evidence record needs only:

- the verifiable authenticated Owner envelope/event ID binding the admitted bytes and detached digest of this order;
- the mission roster snapshot and authority generation;
- current state projection;
- snapshots/receipts from the separate atomic custody register for collision-prone targets;
- compact before/effect/after receipts for external mutations;
- exact Owner-action packets when human action is the sole missing predicate; and
- terminal result packages.

Every operative peer verifies the stored Owner envelope and exact sidecar without a new handshake. Bytes plus a digest without the authenticated envelope are integrity evidence, not transferable Owner provenance.

The evidence directory is not the fence. Source-resolve one existing shared linearizable custody register and fence-enforcing broker/native expected-version path for multi-executor external work. If none exists, record `SINGLE_EXTERNAL_EXECUTOR_MODE` and keep the external capability with one fixed executor through that cone’s terminal. Ordinary disjoint local edits do not require a heavyweight global registry transaction. External, economic, signer, database, deploy-pointer, and canonical-integration targets do require enforceable CAS/fencing and durable reconciliation evidence.

### 5.3 Per-effect receipt

Immediately before the first mutation of an external or risk-bearing atomic target, persist one compact policy-match effect receipt containing:

```text
logical effect ID and effect class
exact target and opening state
source/runtime/target baseline digests
payload, manifest, or scope digest
current custodian, lease epoch, and fence
authority = this work order
idempotency/CAS key
issued and consumed time
success terminal and rollback/containment route
```

One receipt releases only its named target and becomes effective only when either the fence-enforcing broker/native primitive accepts its current actor/fence and atomically single-consumes it, or the fixed executor in `SINGLE_EXTERNAL_EXECUTOR_MODE` passes the complete sole-capability, trigger-exclusion, local single-consume, immediate remote-state/headroom, and idempotency preflight in §4.4. Drift invalidates only the affected receipt. Local source preparation, authority admission, and a future gate do not consume external-effect receipts.

## 6. State projection and terminals

Project these axes independently before and after every material effect:

```text
PORTAL = UNPROVEN | LIVE_PROXY | FULL_APP_PUBLISHED | OWNER_USABLE_MVP
BASE   = UNPROVEN | PRIVATE_AEN_GREEN | PROTECTED_READ_GREEN | POST_EXPOSURE_GREEN
PRODUCT = SOURCE_UNBOUND | FAIL_CLOSED_CANDIDATE_GREEN | ACTIVATED_CANARY_PENDING | ACTIVATION_FAILED_CONTAINED | END_TO_END_GREEN
BUDGET = UNRESOLVED | CREDITS_SUFFICIENT_NO_CHARGE | CAPPED_AND_FUNDED
VALUE  = UNRESOLVED | EXACT_PACKET_READY | OWNER_SIGNED | COMMITTED_AND_RECOVERED
FINAL_NAMESPACE = NOT_BOUND | PREPARED | ACTIVE
A1_SUCCESSOR_UI = UNPROVEN | NOT_STARTED | SOURCE_ACTIVE | DELTA_VERIFIED | INTEGRATED | DEPLOYED_AND_ACCEPTED
```

The first required terminal is:

```text
PUBLIC_MVP_LIVE =
  PORTAL = OWNER_USABLE_MVP
  ∧ full application replaced LIVE_PROXY
  ∧ stable public origin and deployed artifact are exact
  ∧ authentication and one sanitized authenticated read work
  ∧ mutation routes remain fail-closed unless separately activated
  ∧ no client, bundle, response, log, or deploy metadata exposes a secret
```

`PUBLIC_MVP_LIVE` does not wait for the newer A1 UI, optional RPC expansion, Product activation, a principal-transfer packet, or final production namespace when the existing stable public namespace is truthful and usable. If source proves the protected read gateway is required for the portal’s core initial load or authenticated read, that exact gateway edge joins the MVP predicate; otherwise it proceeds independently.

Record the earlier monotonic availability increment immediately when it occurs:

```text
PUBLIC_FULL_APP_REACHABLE =
  exact full application assets replace LIVE_PROXY at the stable external origin
  ∧ critical routes/assets load
  ∧ secret and forbidden-endpoint scans pass
```

`PUBLIC_FULL_APP_REACHABLE=true` is valuable and must be reported without waiting for login correction, but it is not yet `PUBLIC_MVP_LIVE` unless the authenticated Owner journey also passes.

The functional terminal is:

```text
FUNCTIONAL_PRODUCT_ACTIVE =
  PRODUCT = END_TO_END_GREEN
  ∧ one nonsensitive Owner-controlled production effect reached successful AEN commit
  ∧ exact private artifact and ledger receipt readback matched
  ∧ post-commit recovery passed
```

The core objective terminal is:

```text
CORE_OWNER_OBJECTIVE_ACTIVE =
  PUBLIC_MVP_LIVE
  ∧ BASE = POST_EXPOSURE_GREEN
  ∧ PRODUCT = END_TO_END_GREEN
  ∧ VALUE = COMMITTED_AND_RECOVERED
  ∧ BUDGET ∈ {CREDITS_SUFFICIENT_NO_CHARGE, CAPPED_AND_FUNDED}
  ∧ FINAL_NAMESPACE = ACTIVE
```

Optional RPC widening and the richer A1 UI are nonblocking successors outside the core terminal. They do not downgrade a truthful public, product, or value terminal; a current A1 scope must still reach its own `DEPLOYED_AND_ACCEPTED` or exact terminal disposition.

## 7. Immediate execution: parallel cones

### 7.1 Per-cone opening cuts

Do not create a global discovery barrier. Each cone binds only the opening state required before its first write, freezes its own observation cutoff, and may start while every unrelated axis remains `UNPROVEN`.

Cone A’s immediate cut contains only:

- canonical release repository/worktree/ref/HEAD/tree/dirty state, remote equality, and competing writers;
- build command, dependency lock, publish directories, Functions, schedules, redirects, headers, and current deploy dependency graph;
- the exact candidate Netlify team/site IDs, stable origins, deploy contexts, current and rollback deploy IDs, environment-name/auth metadata, auto-publish/build hooks, current plan/headroom, and pending/current provider effects; and
- the source/runtime facts strictly required by the external portal’s core load and authenticated read.

Then Cone A proceeds. Cone B independently binds AEN binary/runtime/chain/genesis/service/ingress state. Cone C independently binds Supabase, wallet, provider, privacy, fee, and Product source state. Cones D–F bind only their own payment, value, or UI targets. An unknown effect fences only the exact target and true successors that could collide with it.

Project each axis as its cone produces evidence. A URL, configured hostname, successful request, matching commit subject, or narrative `true` cannot advance an axis without its own source/runtime/provider/receipt evidence.

### 7.2 Cone A — publish the existing full application now

This is the shortest-path cone and receives first mutation priority.

#### A.1 Select the current release

Freeze the reported release commit if it still satisfies §3’s safe full-application predicate. For `GIT_ONLY`, require the selected commit to equal the expected remote release ref before the CAS push. For `CLI_API_ALLOWED`, require a clean, committed or otherwise exactly reconstructible immutable tree; remote equality is not an admission gate. Otherwise freeze the highest current release satisfying the applicable predicate. Product-1 and prior-A1 lineage remain recorded nonblocking leads. Use the smallest source correction only when required to make the portal release buildable or safe. Any new commit invalidates earlier HEAD-bound build, environment, deploy-proof, and deploy evidence.

The unfinished richer A1 redesign must not enter this cut. A proven P0 security or data-loss defect may block the exact unsafe route; visual preference or newer bytes may not.

#### A.2 Reconcile the failed safe-baseline attempt before retry

Treat historical invocation IDs, journals, command digests, and time windows as optional evidence leads, not prerequisites. Bind whatever local evidence remains, then inventory current target deploys, pending builds, published pointers, environment/auth metadata, and provider activity over one bounded visibility window.

Classify:

```text
PROVEN_NOT_ENTERED_PROVIDER
ONE_EXACT_PROVIDER_CANDIDATE
MULTIPLE_OR_MISMATCHED_CANDIDATES
UNKNOWN_PROVIDER_EFFECT
```

Absence from one immediate listing is not proof of `PROVEN_NOT_ENTERED_PROVIDER`. Conversely, missing historical records do not force `UNKNOWN_PROVIDER_EFFECT` forever. If bounded current-provider reconciliation finds no active, pending, ambiguous, or correlatable candidate and every target matches a known safe opening state, record `NO_CURRENT_PROVIDER_EFFECT_AFTER_BOUNDED_RECONCILIATION` and start one fresh fenced attempt.

- If not entered, correct only the proven selector/parser/launcher defect in provider-free tests and use a new attempt ID.
- If one candidate exists, verify or contain that exact site/deploy/environment/Identity state.
- If multiple or mismatched candidates exist, publish nothing else until the correlated candidates are reconciled.
- If unknown, perform bounded delayed-visibility reconciliation and park only the publication cone if it remains unknown. Do not blind-retry or keep an idle watcher.

#### A.3 Re-read current plan, balance, limits, and deploy method

The former `LEGACY` report is stale until reread. Immediately before the first new publication, classify:

```text
NETLIFY_PLAN_CLASS = LEGACY | CREDIT_BASED | UNKNOWN
PRODUCTION_DEPLOY_METHOD = CLI_API_ALLOWED | GIT_ONLY
```

No plan, billing, payment-method, add-on, or auto-recharge mutation is implicit.

For `CREDIT_BASED`, calculate future successors for planning but atomically allocate only the current dependency-complete MVP production rollout. Record—but do not require—remaining corrective headroom when an exact credit-free atomic rollback exists. A current implementation script cannot create additional paid policy edges. A factual production-only safety risk may add an edge only when a free preview cannot test it and the exact edge is necessary for this MVP; record that justification and cost. Future A1, final-namespace, optional-support, and other successors are re-read and funded only when released. Each successful production deploy currently consumes 15 credits; deploy previews, branch deploys, failed deploys, and a true republish of an existing atomic deploy as rollback are currently credit-free. Do not claim Netlify offers a reservation primitive unless the current account proves one. A four-site production rollout is 60 credits; no rehearsal multiplier is presumed.

For `LEGACY`, bind actual current usage/headroom, cycle cutoff, concurrency, build/deploy limits, and no-charge/no-pause proof for the selected full or minimum dependency-complete graph. `UNKNOWN` blocks publication until one read-only provider action resolves it.

If current verified headroom is insufficient for the minimum dependency-complete MVP graph itself, continue local build and product preparation, materialize one exact secure Owner provider action under §7.5, and hold no release lease while waiting.

Treat the Netlify team/account credit balance as one shared economic target across every site, publisher, and automatic trigger. The active enforcement path rereads headroom and atomically reserves the complete immediate fan-out before each trigger: use the fence-enforcing shared controller, or the fixed executor's durable local allocation and immediate provider preflight in `SINGLE_EXTERNAL_EXECUTOR_MODE`. A successful deploy reconciles actual charge; a failed free deploy releases its reservation; an unknown deploy retains the maximum possible 15-credit charge per affected target until reconciled. No auto-publish or peer may bypass this controller.

Read the site’s current `prevent_non_git_prod_deploys`, repository, and production-branch state rather than trusting an obsolete local enum. For `GIT_ONLY`, use the exact protected production ref path. Do not disable the protection or substitute direct CLI publication. For `CLI_API_ALLOWED`, use the source-pinned launcher and already-built exact artifacts; a manual CLI deploy uploads the selected build output and must not be assumed to perform the build.

#### A.4 Claim and fence the exact release window

Before the first provider mutation, the current Netlify executor shall freeze the minimal dependency-complete target graph and acquire its target bundle all-or-none, then claim one release window by shared CAS or, in `SINGLE_EXTERNAL_EXECUTOR_MODE`, by the complete sole-capability and trigger-exclusion procedure in §4.4, binding:

```text
exact target team/site IDs and dependency edges
release HEAD/tree and target manifest
current and rollback deploy IDs
environment-name and auth/Identity metadata digest
auto-publish/build-hook state and competing-publisher exclusion
plan headroom or local release-credit allocation
controller epoch, fence, expiry
effect and rollback routes
```

If exclusivity cannot be proven, publish nothing. A site, production pointer, environment configuration, Identity configuration, Git production ref, and auto-publish state are distinct targets even when coordinated in one dependency-complete bundle.

For `GIT_ONLY`, publisher custody is the indivisible bundle `{production ref, repository integration/webhook or selected build hook, linked target sites, auto-publish state, pending build/deploy queue, account-wide budget reservation}`. Push only with expected-remote-SHA CAS. Bind each resulting provider deploy ID to the exact commit SHA and attempt ID. An ambiguous hook is `UNKNOWN`; do not retrigger it. Reconcile, cancel, or drain stale candidates and revoke the outgoing publisher fence/capability before transfer or release.

Derive the target graph from current factual application dependencies and hosted state, not an old wrapper. A member-only MVP publish is eligible only if support dependencies are already compatible or separable, the artifact guard is not bypassed, and no invented mode is needed. If the four sites are inseparable, use all four. If they are separable, publish the smallest dependency-complete member graph first and complete support-site successors afterward.

On success, rollback, reconciled failure, or bounded blocker with no unknown effect, close the window, invalidate its fence, and record every target’s exact closing state. Do not retain the Netlify pen while waiting for A1. A later successor deploy claims a new window.

#### A.5 Prove the minimum deploy path

Current launchers, wrappers, and release scripts are implementation, not policy. They cannot require paid production baseline/successor/restore/rehearsal cycles or production environment/auth clearing merely because older code encoded them. Repair or minimally replace a stale launcher rather than obeying it.

The MVP deploy proof is:

1. one free Deploy Preview or branch deploy and external smoke when the topology supports it, otherwise the exact provider-free build/test proof;
2. the current exact atomic rollback deploy pointer, or the same-site unpublish/disable route only for a genuinely new site with no prior deploy; and
3. one minimal dependency-complete production rollout.

Add a production-only proof edge only for a specific current factual risk that cannot be tested in preview and cannot be contained by the exact rollback pointer. Bind its target, reason, cost, and terminal. Never clear production environment or auth merely because a launcher asks. On an unambiguous failure, restore the opening deploy and metadata. On timeout or lost response, fence the target and determine what is actually published before another effect.

#### A.6 Restore exact configuration without exposing values

Preserve every matching source-required environment assignment. Through the no-output broker, mutate only missing or drifted names/scopes/contexts/opaque versions. Never print, export, or gratuitously rewrite values.

Resolve the current authentication implementation from source. If the member site uses Netlify Identity, keep it only on member, use `@netlify/identity`, keep registration invite-only while that is current policy, bind exact callbacks, and test on a deployed Netlify origin because Identity is not available in local `netlify dev`. Do not use deprecated Identity libraries or enable Identity on support sites. If source instead uses Supabase Auth, preserve that exact design and do not add parallel Netlify Identity.

Configuration presence is not runtime proof. Any environment or auth metadata change requires the applicable new build/deploy before its consumer is verified.

#### A.7 Clean build and scan

From the selected current cut:

1. prove the exact Node/package-manager/Netlify CLI toolchain from source and locks;
2. perform a clean frozen dependency materialization;
3. run the source-declared typecheck, tests, lint, and production build;
4. package Functions and support artifacts from the same HEAD;
5. bind publish directories, artifacts, Functions, schedules, redirects, headers, and configuration digests; and
6. scan source, artifacts, bundles, source maps, fixtures, logs, and deploy metadata for secrets, private content, development origins, mock transports, and forbidden native/broadcast/admin endpoints.

Use the reported Node 24.18.0 and Netlify CLI 26.2.0 only if current source/launcher evidence still binds them. Do not use ambient `npx`, a global shim, unbound build output, a nonfrozen install, or uncommitted source.

#### A.8 Guarded rollout

Publish the minimal current dependency-complete graph. If current factual dependencies require all four reported units, use:

```text
device → deletion-storage → retention → member
```

Each publication has its own logical effect ID, attempt ID, target receipt, artifact digest, prior rollback ID, fence, and reconciliation route. Stop the rollout on an ambiguous earlier unit. Do not create a fifth site to route around a failure.

Before production, use a free Deploy Preview or branch deploy for the complete candidate when the Git/site topology supports it, then perform external asset/auth/route smoke tests. A preview is evidence, not production. If an external blocker prevents the production publish after one bounded correction and the preview safely supports the Owner journey, surface the immutable exact preview as `OWNER_USABLE_PREVIEW=true` while continuing the production correction; never relabel it `PUBLIC_MVP_LIVE`.

Keep support-site roots and unlisted routes negative. Make the member origin publicly reachable; keep application mutations closed unless their separate Product receipts have been consumed. Reconcile auto-publish so it cannot overwrite a deliberate rollback; Netlify rollbacks republish an existing atomic deploy, but a later Git production deploy can replace it.

#### A.9 External MVP acceptance

From a fresh external client, verify against stable origins and exact deploy IDs:

- TLS, HTML, JS, CSS, assets, deep links, headers, redirects, status surfaces, and cache bypass;
- full application bytes replace `LIVE_PROXY`, a static shell, and mock data;
- member origin is publicly reachable and support roots/unlisted routes remain negative;
- source-defined auth callback and one sanitized authenticated read work;
- anonymous, wrong-origin, wrong-role/tenant, stale-session, and every authorization/data control actually exercised by the MVP path fail closed; grant/RLS negatives are required here only when this exact MVP read traverses Supabase, while the full Product matrix remains in C.2;
- all product mutation routes remain closed until Product activation;
- bundle, source map, response, log, screenshot, HTML/JSON, and metadata secret scans pass; and
- every site retains an exact rollback or same-site unpublish route.

When this passes, set `PORTAL=OWNER_USABLE_MVP` and `PUBLIC_MVP_LIVE=true`. Close the release window. Continue the other cones; do not wait for the newer A1 UI before making this portal available.

The English word `preview` in a provider subdomain does not determine deploy truth. Bind the actual Netlify site, primary domain, production deploy context, and published deploy ID. Report final namespace branding separately.

### 7.3 Cone B — private AEN and protected public reads

Run this cone in parallel. It joins the MVP only if current source proves it is required for the core portal journey.

#### B.1 Bind chain and service truth

Resolve from source, manifest, home, process, listener, genesis, and private runtime:

- exact AEN/aend, Cosmos SDK, Cosmos EVM, and CometBFT versions and binary/dependency digests;
- exact Cosmos string chain ID, full genesis SHA-256, CAIP-2 only after verification, Bech32 HRP, account codec/key type/address format;
- EVM enabled state and, only if enabled, the distinct private `eth_chainId`, decimal EIP-155 value, CAIP-2, and native/EVM mapping;
- exact private native RPC and transaction-service listener owners;
- signer identity, last-sign state, one-instance fencing, latest height, block/app hash, and recovery baseline; and
- production-fitness facts without inferring safety or production from a `devnet` substring.

Reported chain IDs, ports, HRP, EVM values, and truncated digests remain provisional until this reconciliation passes. A truncated genesis digest is never authoritative.

Pin the actual CometBFT dependency graph against all current advisories. If the application is on v0.38, v0.38.20 or older is inadmissible: the earlier BitArray network-halt issue was fixed in v0.38.19, but the later critical Tachyon consensus-time issue has no effective workaround and is fixed in v0.38.21. Prefer the current source-compatible v0.38 patch—v0.38.25 was the current signed patch release at issuance—after application/history/recovery tests. Do not cross an application-compatibility minor line merely to chase novelty.

If service lifecycle action is necessary, use the exact binary, configuration, durable home, data, genesis, signer, and last-sign state currently bound and admitted under this order. Each start/stop/restart/reload/restore is a distinct effect. Never run two signers, erase history, run `unsafe_reset_all`, reset validator state, or replace genesis. Verify monotonic commits, exact chain/genesis, one signer, app hash, and post-restart recovery.

When the current binary/dependency security floor, exact chain/genesis, one-signer runtime, monotonic commits, app state, supervisor, and recovery all pass, set `BASE=PRIVATE_AEN_GREEN`.

#### B.2 Establish the narrow read gateway when missing

Native validator RPC stays loopback/private. Public traffic reaches only a deny-by-default gateway with:

```text
methods: GET, HEAD
paths: /health, /status, /commit, /validators
global request limit: 60/minute
global upstream concurrency: 8
timeout: 5 seconds
request body: 0 bytes
WebSocket: disabled
response ceilings:
  /health 4096 bytes
  /status 65536 bytes
  /validators 65536 bytes
  /commit 262144 bytes
```

Sanitize `/status` if it exposes internal listeners, moniker, peers, filesystem, or other unnecessary operations data. Deny root JSON-RPC POST, search, generic `abci_query`, WebSocket, broadcast, P2P/consensus state, metrics, debug, admin, unsafe, and unlisted routes. Never trust arbitrary forwarded client-IP headers; additive per-IP limits require verified origin provenance and never replace global limits.

Prefer an already-owned stable managed HTTPS ingress. Tailscale Funnel is eligible only after current local help/version, account/tailnet, MagicDNS, HTTPS, Funnel policy, macOS variant, hostname privacy, bandwidth/port limits, reboot persistence, and emergency disable all pass. Funnel remains a beta, bandwidth-limited path; it exposes only TLS ports 443, 8443, or 10000 and publishes the `*.ts.net` name into certificate-transparency records. Review node and tailnet names for personal or sensitive material before certificate issuance. If the current macOS variant or sandbox cannot host Funnel reliably, do not improvise a temporary tunnel; use a stronger existing ingress or surface one exact ingress prerequisite.

With Funnel, TLS terminates in local `tailscaled` and forwards to the loopback HTTP gateway. Do not probe the loopback gateway as if it terminates TLS. Do not router-port-forward while a viable managed ingress exists. If a direct fallback is selected, expose only TCP 443 to the gateway; native RPC and the loopback gateway port remain externally negative.

CORS is `NONE` for a same-origin/server-side facade. If browser code must call a separate RPC origin, allow only the exact final portal HTTPS origin, omit credentials, permit GET/HEAD, and emit `Vary: Origin`; never use `*` as authorization.

#### B.3 External and recovery proof

Verify certificate hostname/validity, restart renewal/persistence, allowed-path positives, denied route/method/query/body/size/rate/concurrency negatives, external native RPC/broadcast/admin negatives, and the exact narrow disable route. A one-validator chain has zero Byzantine fault tolerance and no independent validator attestation. Report successful finality honestly as `SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED` only after application state and recovery are verified.

Set `BASE=PROTECTED_READ_GREEN`, then complete one bounded post-exposure audit and set `BASE=POST_EXPOSURE_GREEN`. Do not create an arbitrary soak.

### 7.4 Cone C — prepare and activate the functional product

Product preparation begins as soon as the source baseline is bound. It must not wait for the portal deploy or post-exposure terminal.

#### C.1 Freeze the source-derived operation candidate

Inventory the actual source identifiers, methods, schemas, resource scopes, and implementations for:

- wallet challenge and session establishment;
- regular-exchange/chat submission and bounded local transformation;
- provider-backed parable/artifact generation;
- private archive creation;
- typed AEN commitment submission;
- commit/finality resolution; and
- artifact/receipt readback.

These are semantic capabilities, not permission to invent route or operation names. Bind the exact immutable operation allowlist and keep it disabled. A local Regular Exchange/regex stage may be treated as read-only only after proof it is deterministic, bounded, and cannot access arbitrary regex, files, database, services, node controls, providers, or network. Otherwise its mutation is a separate target.

Use the smallest source-compatible architecture. Prefer a durable intent/outbox plus fenced outbound relay. A single narrow source-derived application endpoint is acceptable only when adding an outbox would create a second system and the endpoint preserves the same authorization, idempotency, privacy, cost, and relay controls. Never expose generic native RPC, `broadcast_tx_*`, full REST/gRPC, arbitrary TxRaw forwarding, or admin controls.

#### C.2 Secure the existing Supabase boundary

Correlate exactly one existing project. Do not create a replacement. Before mutation, bind backup/PITR posture, Storage recovery manifest, migration SQL, rollback/forward-repair, exposed schemas/tables, grants, RLS, views/functions, execute rights, buckets/policies, key types, and key placement. Test the migration/auth/storage matrix on an isolated target where available.

Apply explicit least-privilege grants and RLS independently. Treat every new Data-API object as requiring deliberate grants: the 2026 platform change already makes this the default for new projects and is scheduled to reach existing projects on 2026-10-30, so do not depend on legacy implicit grants. A grant controls whether a role can reach an object, while RLS controls which rows it can access. Use both. Require `USING` and `WITH CHECK` as applicable, remember that update generally also needs select, reject user-editable metadata as authorization, use security-invoker or unexposed/revoked views, and prohibit unreviewed `SECURITY DEFINER` or public function execution. Database backups do not cover Storage objects, so bind a separate Storage recovery manifest.

Use a publishable key plus verified user JWT and RLS for ordinary browser/user operations. Secret/service-role keys remain backend-only, never appear in a public/Vite variable, and may perform only exact privileged operations after independent server verification. Do not directly modify Supabase-managed Storage schema. Use a private archive bucket, operation-specific object policies, immutable conditional create, and an application ownership/tenant record when server-created objects would otherwise bypass ordinary ownership.

Run positive and negative tests for anonymous, authenticated non-owner, Owner AAL1, Owner AAL2 with stale step-up, wrong wallet/origin/chain/tenant, replayed nonce, expired challenge, and exact valid operation. If a compliant current Owner factor is absent, present one secure MFA enrollment action; do not weaken the policy.

Privileged Owner operations require a verified current Supabase session, server-verified AAL2, fresh verification within 120 seconds of the exact current factor admitted under this order, a single-use step-up receipt bound to the exact operation digest, and the applicable wallet signature. AAL2 alone does not prove operation freshness.

#### C.3 Separate wallet decisions

Use an external wallet or an isolated signer currently source/runtime-bound and admitted under this order. At least these decisions remain distinct:

1. session-authentication signature;
2. single-use product-intent signature over the server-canonical request;
3. exact per-artifact minimized S2 preview approval; and
4. final typed AEN transaction signature, unless a fenced committer path is current, source-proven, and policy-authorized under this order.

The product-intent signature binds the effect ID, raw request digest, exact transformation version/digest and output digest, operation/schema, portal origin, chain/full genesis, wallet/tenant, provider/model and maximum cost, archive/privacy/commitment revisions, maximum chain fee, and expiry. It cannot authorize a client-supplied digest before server canonicalization or create reusable standing write authority.

If a dedicated committer is used, bind its public identity, existing authority, non-exportable secret location, process/user identity, one-instance fence, exact message allowlist, wallet-intent linkage, fee/gas/sequence limits, and recovery/rotation. If the chain proves only committer action, report that exact limitation; do not claim end-user transaction signature.

#### C.4 Bind provider use and budget terminal

Select only the source-required provider/project/model for the canary. Before inference, bind exact disclosed request fields, account retention/training/logging/region posture, data minimization, tool/URL-fetch state, token/output/timeout ceilings, worst-case cost, and Owner-facing disclosure. Do not fan content across configured providers. Keep prompt/output out of logs, metrics, general receipts, and ledger; treat output as untrusted content.

Resolve current balances and expiry on the exact opaque provider accounts/projects. Consumer subscriptions are not API credit. If verified current credit covers the complete worst-case canary and observation/reconciliation graph, set `BUDGET=CREDITS_SUFFICIENT_NO_CHARGE` and do not charge merely because spending is authorized.

If a verified shortfall is on the released critical path, freeze one exact provider action with:

```text
at most $20.00 new cash per exact 28-day window, taxes/fees included
at most two contiguous windows
at most $40.00 lifetime new cash across those windows
at most one auto-reload event
no third or indefinite window
no overage or account fallback
provider subcaps whose sum is within each active window cap
atomic worst-case reservation before every metered request
```

Auto-reload is eligible only when provider hard/prepaid limits plus the local aggregate controller make exceeding the active-window and lifetime caps impossible; otherwise keep it disabled. Before payment, present one top-level secure Owner action with the verified official origin, opaque account/project, minimum purchase, subcap, exact window, lifetime exposure, taxes/fees treatment, and released service. The Owner enters payment data unobserved. Verify only sanitized balance/limit state afterward. An ambiguous charge reserves the maximum possible exposure and prohibits retry until reconciled.

Set `BUDGET=CAPPED_AND_FUNDED` only after caps, reservation, exhaustion fail-closed behavior, auto-reload/overage/fallback state, and one test alert pass.

#### C.5 Bind ledger destination, privacy, and fee policy

Before Product activation, prove the exact AEN message schema and privacy branch. Provider private result `S1` must be locally minimized and privacy-tested into exact user-visible `S2`. Present the exact S2 preview and obtain single-use per-artifact approval before archive or ledger mutation. Rejection creates no archive or ledger trace and clears the publication candidate except for a content-free replay tombstone.

The ledger may carry only the source-admitted privacy-safe typed commitment/status fields. It must not carry raw prompt or artifact text, a raw/plaintext digest, private object key, secret reference, user/session/IP metadata, or a prohibited wallet-artifact-timing link. A hash alone is not confidentiality. Encrypt the approved artifact with randomized authenticated encryption and address the private archive over the permitted encrypted envelope.

Use only a source-proven eligible blinded/padded/mix commitment path or an exact Owner privacy release for the precise schema/audience/linkability change. Do not fake padding, contributors, or anonymity. If neither exists, park only the chain-commit cone at `LEDGER_PRIVACY_GATE`; preserve the public portal and all safe preparation.

Bind who pays real AEN gas/base fees, native fee denomination, balance floor, maximum gas, per-effect fee cap, aggregate exposure/funding source, quote/simulation method, drift rule, and authority mechanism. A no-principal-transfer product commitment still has an economic fee when the chain requires one. Zero-fee shortcuts are prohibited if the chain enforces a positive fee.

After C.1–C.5, run the entire candidate disabled-by-default on isolated/provider-free surfaces. Prove route and operation allowlisting, server authorization, grants/RLS/Storage, wallet/session/intent replay negatives, deterministic bounded transformation, budget reservation, idempotency, archive conditional create, queue/relay fencing, transaction decode/allowlist, privacy/fee gates, rollback, and recovery. Inject provider-timeout-after-acceptance, archive-timeout-after-store, duplicate-worker, unknown-broadcast, and committed-response-loss faults only through provider-free fakes or isolated nonproduction targets; no real provider charge, production archive object, or node transaction may result. When every required positive and negative test passes and the production route remains disabled, set `PRODUCT=FAIL_CLOSED_CANDIDATE_GREEN`.

#### C.6 Join and activate

Activation requires:

```text
PUBLIC_MVP_LIVE
∧ BASE is sufficient for the source-required product path
∧ PRODUCT = FAIL_CLOSED_CANDIDATE_GREEN
∧ exact Supabase grants/RLS/Storage/key-placement terminal
∧ wallet session and product-intent mechanisms green
∧ BUDGET ∈ {CREDITS_SUFFICIENT_NO_CHARGE, CAPPED_AND_FUNDED}
∧ eligible ledger privacy branch
∧ product transaction fee policy/funding green
∧ a current fenced custodian and enforcing per-target receipt mechanism for every mutable target
```

Initial write audience is `OWNER_CONTROLLED_CANARY_ONLY`. Public site reachability never authorizes anonymous or multi-user writes.

At each canary step, immediately before that target’s own first mutation, create and consume only that target’s receipt after its exact payload/scope digest exists. Never pre-consume a downstream receipt. The sequence requires separate receipts for at least:

- enabling the exact route/operation-policy revision;
- atomically creating the canonical intent plus outbox;
- reserving worst-case provider cost;
- invoking the selected provider;
- conditionally creating the approved-S2 private archive object;
- appending the immutable signed-bytes relay queue target; and
- submitting through the private AEN transaction target after a current relay claim.

One receipt neither consumes nor releases another target. User product intent, per-artifact S2 approval, and final transaction signature remain separate decisions.

After the exact route/operation-policy receipt is accepted and the immutable Owner-canary allowlist is enabled, set `PRODUCT=ACTIVATED_CANARY_PENDING`. If activation or canary verification fails, disable the route, reconcile every started effect, and set `PRODUCT=ACTIVATION_FAILED_CONTAINED`; do not claim end-to-end success.

#### C.7 Run one real production canary

From outside the host through the actual public portal:

1. authenticate the exact test wallet and session without exposing secrets;
2. run the nonpersisting bounded preflight and local source-bound transformation;
3. freeze and display the canonical product intent, then obtain its single-use wallet signature;
4. consume the now-current intent/outbox receipt, atomically create the intent/outbox, and claim it under the current fence;
5. consume the cost-reservation receipt, reserve worst-case cost, then consume the provider-call receipt, call one real selected provider, and reconcile ambiguous results without regeneration;
6. derive/minimize/test S1→S2, display exact S2, and obtain per-artifact approval;
7. encrypt, consume the exact archive receipt, conditionally create, and read back the private archive object;
8. prove the admitted privacy branch, draft the exact typed AEN payload, quote gas/fee, and obtain the applicable exact signature or fenced committer authorization;
9. consume the exact signed-bytes queue receipt and append the immutable payload to the durable private relay queue;
10. claim it with a current fence, consume the exact submission receipt, and submit once through private Cosmos `TxService/BroadcastTx` in sync mode or the exact source-compatible private equivalent;
11. treat sync/CheckTx code zero as precheck only, then verify transaction hash, block inclusion, execution code zero, committed height/block hash, app hash/state delta, typed event/record, and post-commit recovery; and
12. read back the exact authorized artifact and receipt and match their digests.

The relay decodes and enforces the complete transaction: exact allowed message/type, single-message or explicitly admitted batch, chain/genesis, signer class, signature/encoding, account/sequence, timeout, gas/fee cap, size, effect ID, wallet/session/tenant/operation authorization, and absence of a prior committed or unknown effect. Reject unlisted `Any`, feegrant/authz, bank, IBC, staking, governance, validator/admin, contract, and other economic messages unless the frozen product scope expressly admits them.

Require both a unique durable application constraint on `(logical_effect_id, canonical_request_digest)` and an AEN module-level duplicate-effect invariant. The same effect ID plus the same digest returns current status; the same ID plus a different digest is a hard conflict. Account sequence alone is not business-effect idempotency.

In production, run only nonmutating negatives that fail before a provider, archive, queue, or node effect: replay, wrong origin/chain/genesis/wallet/tenant, changed transformation version/output, catastrophic input, local evaluation timeout, oversized/schema-invalid data, arbitrary regex/local controls, unlisted or multi-message transaction, missing/over-cap fee, stale fence, same effect ID with different digest, stale sequence, and direct public native/broadcast/admin access. The effectful ambiguity/failure scenarios were already proven by isolated fault injection; do not intentionally create a paid or ambiguous production effect merely to test recovery.

On complete success, set `PRODUCT=END_TO_END_GREEN` and `FUNCTIONAL_PRODUCT_ACTIVE=true` with finality class `SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED`. Do not infer Byzantine fault tolerance or an independent validator attestation.

### 7.5 Cone D — secure provider action, only if needed

This cone exists only after exact shortfall proof. The top-level Owner action must contain one provider, one opaque account/project, official HTTPS billing origin, exact minimum amount or reload, provider and aggregate caps, window start/end, lifetime exposure, taxes/fees treatment, service released, expiry, and single-use identifier.

Pause all observation before payment fields appear. The Owner navigates and enters details. On “done,” independently reread only sanitized balance/credit/limit state. Owner narration is a reassessment trigger, not proof. Unknown payment result reserves maximum exposure and blocks retry.

Waiting for the Owner holds no provider, Netlify, source, or integration pen and no model watcher.

### 7.6 Cone E — later one-shot real-value effect

This cone follows functional activation but may be prepared in parallel. It never borrows the provider-budget denomination or amount.

First prove retained-genesis fitness: no leaked development signer, unsafe allocation, incompatible chain identity, duplicate signer, unrecoverable state, or other factual defect. A `devnet` name alone neither proves nor disproves fitness. A failed fitness audit blocks only real value; no new genesis is authorized.

Resolve exact:

- Cosmos chain ID, full genesis digest, and EVM identity if enabled;
- asset denomination and base-unit exponent;
- integer base-unit amount;
- public source and destination addresses;
- account/sequence or nonce, timeout, memo, fee cap, and total exposure cap;
- expected state and balance changes; and
- signer custody and current step-up health.

After every other field is exact, generate one logical effect/idempotency ID, freeze one immutable transaction packet, and present one trusted wallet action showing every term and expiry. Set production parameters approved only for those verified exact terms. The Owner’s fresh step-up and wallet signature over the complete transaction are effect-specific authority.

The trusted broker, not the model, retains broadcast-capable signed bytes. Submit once. A timeout or disconnect is `UNKNOWN_EFFECT`: close the route and reconcile transaction hash, effect ID, account sequence, committed event/state, and balances. Retransmit identical bytes only after proof they did not commit and remain valid. Changed sequence, fee, timeout, amount, destination, memo, chain, or genesis creates new bytes and requires a new display/signature. Compensation is a separate exact Owner effect.

On success, verify transaction hash, committed height/block hash, execution code, fee, state delta, app hash, two later heights, and recovery, then set `VALUE=COMMITTED_AND_RECOVERED`.

### 7.7 Cone F — A1 successor UI without delaying live

A1 may continue a source/UI lane under the same independent operative authority only when a current active-scope record binds its authenticated instance, exact paths, opening baseline, lease, and expected result. Otherwise set `A1_SUCCESSOR_UI=UNPROVEN` or `NOT_STARTED`; preserve any discovered bytes but reserve no lane or pen. The current mission custodian shall not interrupt a valid A1 lane, and A1 shall never hold or block the MVP release window while doing source work.

A1 returns one compact reconstructible delta package with its opening base, exact preimage/index/worktree preservation where dirty state existed, exact changed paths/operations, before/after hashes, binary-safe patch or blobs, source/interface expectations, toolchain, tests/build/accessibility/security results, forbidden-path/secret scan, closing state, correlation ID, and detached digest. An optional result notice may announce it; the notice is neither authority nor proof of integration.

After `PUBLIC_MVP_LIVE`, or earlier only if it cannot delay that terminal, the current mission custodian source-ports the valid A1 semantics into a clean then-current release cut, resolves interface drift, rebuilds and revalidates, claims a new release window, and deploys the successor while preserving the working portal. Old HEAD-bound build, deploy-proof, and deploy receipts cannot be reused for the successor.

A1, or another authenticated independent operative peer when A1 is unavailable, performs read-only external acceptance. An exact UI-only failure may reopen one bounded UI hotfix lane; the current mission custodian then joins and republishes under a fresh current-cut receipt. On success set `A1_SUCCESSOR_UI=DEPLOYED_AND_ACCEPTED`.

### 7.8 Cone G — final production namespace successor

This successor never delays `PUBLIC_FULL_APP_REACHABLE`, `PUBLIC_MVP_LIVE`, or Product activation. First determine whether the currently published Netlify production deploy already uses the exact source/Owner-selected final free provider subdomain and production environment. A hostname containing the word `preview` is not automatically nonproduction, but it is not the final namespace unless current source/Owner selection says so.

Set `FINAL_NAMESPACE=PREPARED` only after binding one existing matching site and exact free `*.netlify.app` origin, production deploy method/ref, environment contexts, auth/Identity and Supabase callback origins, TLS, redirects/canonical URLs, source configuration, current deploy, rollback pointer, and external acceptance plan. Do not purchase a domain, add a paid feature, create a duplicate site, or take down the working MVP.

Under a fresh target bundle, plan/headroom read, and release window, apply the minimal namespace/environment/callback cut, publish once, and verify TLS, routing, callbacks, authenticated journey, full application, support dependencies, canonical URLs, and rollback from outside the host. Preserve or restore the working MVP on failure. On success set `FINAL_NAMESPACE=ACTIVE`.

## 8. Failure and ambiguity law

- Unknown provider, archive, queue, wallet, or transaction result blocks only that target and every true dependent successor. Reconcile before retry or takeover.
- Portal/auth failure closes product mutation routes and preserves sound private consensus and public reads.
- Public-gateway failure disables only ingress and preserves sound private consensus and the independent portal.
- Provider reservation failure makes no provider call. Provider ambiguity retains the maximum reservation and original effect; no automatic regeneration.
- Per-artifact rejection makes no archive or ledger mutation.
- Archive ambiguity reads and verifies the exact conditional-create key/digest; never upsert or create a second object for one effect.
- An encrypted archive object that never receives its eligible chain commitment follows a prebound retention/deletion disposition; never invent a second object or silently publish the orphan.
- CheckTx rejection is not a commit. A committed transaction with nonzero execution code is a committed rejection with fee/sequence consequences and receives no product-state credit; a correction is a new signed effect.
- Committed transaction plus readback failure preserves canonical history and repairs only the read/index path; never replay the effect.
- Missing privacy eligibility blocks chain commitment before broadcast; never weaken the publication boundary to obtain a green badge.
- One-validator halt is loss of availability. Never claim high availability, decentralization, independent attestation, or BFT.
- Baseline drift invalidates only its dependency cone. Rebase that cone and continue the rest.
- Environment denial does not fabricate an authority blocker. Use another capable non-Cursor peer/environment, a safer isolation method, or one exact Owner clearance action.
- No waiting lane holds a pen, consumes a model lane, or repeats an unchanged Owner prompt.

## 9. Explicit anti-substitutions

None of these satisfy this order:

- a public URL serving `LIVE_PROXY`, a screenshot, a static design, fixture, or mock;
- renaming a read-only RPC surface “writable” without a committed application transaction;
- exposing native validator RPC or generic broadcast to make product writes possible;
- a wallet-connect UI without server-side operation and tenant enforcement;
- reusing login signature as standing product authority;
- a Supabase row, archive object, UI badge, HTTP 200, transaction hash, or empty block without successful AEN application-state change and readback;
- CheckTx/mempool acceptance without committed execution;
- a raw/private artifact, plaintext digest, object key, or forbidden wallet-artifact link on-chain;
- hiding a real chain fee by calling the product “no-principal-transfer”;
- blindly retrying an unchanged failure or unknown effect;
- creating a second site/project/ledger to avoid reconciliation;
- waiting for optional RPC widening, A1 redesign, Cursor acknowledgement, repeated audit, multi-day soak, or §7.6 real-value terms before the first safe public portal or eligible Product canary; or
- declaring the full Owner objective complete from portal reachability alone.

## 10. Required compact G0 reports

### 10.1 Nonblocking opening projection

Return a compact opening report containing:

- admitted work-order path and detached digest;
- each started cone’s independent observation cutoff;
- selected release commit/tree or exact selection blocker;
- truthful `PORTAL`, `BASE`, `PRODUCT`, `BUDGET`, `VALUE`, `FINAL_NAMESPACE`, and `A1_SUCCESSOR_UI` states, allowing `UNPROVEN` or not-yet-observed values for cones not yet cut;
- reconciled state of the prior failed deploy attempt, or `CURRENT_RECONCILIATION_NOT_YET_OBSERVED` while Cone A is beginning;
- current Netlify plan class, deploy method, selected immediate MVP publication graph and headroom, nonblocking future-graph estimate, and exact discovered site IDs/origins without secrets;
- current release/integration and external-target custodians, leases, and fences;
- known durable active scopes only; do not wait for, poll, or inventory every eligible peer;
- current next minimum write; and
- at most one exact Owner action per currently actionable human-only cone.

Emit from facts already bound; do not delay a first write to complete it. This projection is not a pause, awareness barrier, or peer census. Continue every released cone in the same control cycle.

### 10.2 Public MVP terminal

When the full portal is live, return:

- exact release commit/tree/build/artifact digest;
- every selected site ID, deploy ID, stable origin, dependency/publication order, and rollback/unpublish route, plus the disposition of any deferred support site;
- environment-name/auth metadata receipts without values;
- external full-app, authenticated-read, support-route, path-applicable authorization/data-control negatives, and secret-scan receipts; grant/RLS evidence appears here only when the MVP path used Supabase;
- Netlify release-window close receipt;
- `LIVE_PROXY_REPLACED=true`;
- `PUBLIC_FULL_APP_REACHABLE=true`;
- `PUBLIC_UI_REACHABLE=true`;
- `OWNER_USABLE_PORTAL=true`;
- `PUBLIC_MVP_LIVE=true`; and
- next minimum Product/Base/namespace write.

### 10.3 Functional Product terminal

Return:

- frozen source-derived operation allowlist and digest;
- Supabase project/migration/grants/RLS/Storage/key-placement/auth receipts;
- wallet session, product-intent, per-artifact approval, and final transaction/committer proof classes without secrets;
- provider data-handling, credit/budget, reservation, and ambiguity controls;
- privacy branch and negative wallet/artifact/linkability proof;
- per-target route, intent/outbox, cost, provider, archive, queue, and submission receipts;
- canary effect ID, transaction hash, CheckTx result, committed height/block hash, execution code, app-state delta/app hash, typed event, recovery receipt, and archive/readback digest match;
- `READ_ONLY_PUBLIC_RPC_RETAINED=true`;
- `PUBLIC_ARBITRARY_TRANSACTION_RELAY=false`;
- `WRITE_AUDIENCE=OWNER_CONTROLLED_CANARY_ONLY`;
- `REAL_AEN_LEDGER_WRITE_VERIFIED=true`;
- `FINALITY_CLASS=SINGLE_VALIDATOR_COMMIT_AND_APP_STATE_VERIFIED`;
- `BFT_FAULT_TOLERANCE=0`;
- `INDEPENDENT_VALIDATOR_ATTESTATION=false`;
- `FUNCTIONAL_PRODUCT_ACTIVE=true`; and
- next minimum namespace/value write.

### 10.4 Core, namespace, and real-value terminal

When the remaining core axes finish, return:

- final free provider namespace, exact site/domain/deploy and rollback receipts;
- final `PORTAL`, `BASE`, `PRODUCT`, `BUDGET`, `VALUE`, `FINAL_NAMESPACE`, and `A1_SUCCESSOR_UI` states, keeping the A1 successor state separate from the core terminal;
- the real-value packet digest and public terms, direct-wallet action receipt, transaction hash, committed height/block hash, execution code, fee, state delta/app hash, later-height and recovery receipts, without signed bytes or credentials;
- `CORE_OWNER_OBJECTIVE_ACTIVE=true` only when the exact §6 conjunction passes; and
- the next nonblocking A1 or optional-capability successor, or `NONE`.

### 10.5 Blocked terminal

If an axis reaches an irreducible external blocker, report only:

```text
blocked axis and exact target
highest truthful state preserved
failure fingerprint or missing fact
evidence that the effect is not active or the exact unknown-effect quarantine
single owner/capable-role action
clearance predicate
pens released
unaffected cones still executing
```

Never return `AUDIT_AGAIN`, `WAITING_FOR_SOMEONE`, `AWARENESS_ONLY`, or an unchanged generic authorization request.

## 11. Invariants at every terminal

```text
G0_INITIAL_MAIN_OPERATIVE = true
CURRENT_MISSION_CUSTODIAN = ONE_AUTHENTICATED_UNEXPIRED_REGISTERED_OPERATIVE_INSTANCE
MISSION_CUSTODY_GRANTS_GLOBAL_TARGET_PEN = false
ALL_NON_CURSOR_MODEL_ROLES_HAVE_EQUAL_OWNER_DERIVED_OPERATIVE_CAPACITY = true
G0_IS_PERMISSION_ISSUER_FOR_PEERS = false
ONE_MUTABLE_TARGET_ONE_CURRENT_FENCED_WRITER = true
EVERY_EXTERNAL_CALL_REVALIDATES_CURRENT_FENCE_OR_SINGLE_EXECUTOR_MODE = true
CURSOR_ACKNOWLEDGEMENT_REQUIRED = false
WAITING_LANES_HOLD_PENS = false
NATIVE_VALIDATOR_RPC_PUBLIC = false
PUBLIC_ARBITRARY_TRANSACTION_RELAY = false
NO_ARM_B = true
NO_NEW_OR_CHANGED_GENESIS = true
NO_PAID_DOMAIN_PURCHASE = true
NO_SECOND_SUPABASE_PROJECT = true
NO_DESTRUCTIVE_VALIDATOR_RESET = true
NO_BLIND_PROVIDER_OR_ON_CHAIN_RETRY = true
NO_PRIVATE_KEY_SEED_MFA_CARD_PASSWORD_TOKEN_OR_SERVER_SECRET_ENTERED_MODEL_CONTEXT = true
NO_EFFECT_EXECUTED_OUTSIDE_EXACT_POLICY_TARGET_CUSTODY_AND_SAFETY_PREDICATES = true
```

The final operating rule is:

```text
Publish the already-integrated usable application first.
Keep sound private consensus and protected reads.
Prepare independent product prerequisites in parallel.
When the exact Product join is green, write and verify one real AEN effect immediately.
When the exact real-value terms and direct wallet signature exist, execute once.
If one cone fails, contain only that cone and continue every independent write.
```

## 12. Current primary-source constraints to re-check at execution

- Netlify production deploys, deploy types, and manual/Git behavior: https://docs.netlify.com/deploy/deploy-types/production-deploy/
- Netlify credit meters, production-deploy cost, free previews/failed deploys, and free rollback republish: https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/
- Netlify rollback and auto-publish behavior: https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/
- Netlify Identity registration and current library: https://docs.netlify.com/manage/security/secure-access-to-sites/identity/registration-login/
- Supabase 2026 explicit-grants change: https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically
- Supabase RLS: https://supabase.com/docs/guides/database/postgres/row-level-security
- Supabase API and key security: https://supabase.com/docs/guides/database/secure-data
- Supabase MFA: https://supabase.com/docs/guides/auth/auth-mfa
- Supabase Storage access control: https://supabase.com/docs/guides/storage/security/access-control
- Tailscale Funnel capabilities and limits: https://tailscale.com/docs/features/tailscale-funnel
- Tailscale HTTPS and certificate-transparency privacy: https://tailscale.com/docs/how-to/set-up-https-certificates
- Current CometBFT production RPC guidance: https://docs.cosmos.network/cometbft/latest/docs/core/Running-in-production
- Current CometBFT use/finality guidance: https://docs.cosmos.network/cometbft/latest/docs/core/Using-CometBFT
- CometBFT BitArray network-halt advisory: https://github.com/cometbft/cometbft/security/advisories/GHSA-hrhf-2vcr-ghch
- CometBFT critical Tachyon advisory and v0.38.21 floor: https://github.com/cometbft/cometbft/security/advisories/GHSA-c32p-wcqj-j677
- CometBFT signed v0.38.25 release: https://github.com/cometbft/cometbft/releases/tag/v0.38.25
- Cosmos SDK transaction generation, signing, simulation, and sync broadcast: https://docs.cosmos.network/sdk/latest/node/txs

These links are evidence sources, not parent authority artifacts. Current local CLI help, exact installed versions, current provider state, and the bound application source remain authoritative for executable syntax and target-specific behavior.
