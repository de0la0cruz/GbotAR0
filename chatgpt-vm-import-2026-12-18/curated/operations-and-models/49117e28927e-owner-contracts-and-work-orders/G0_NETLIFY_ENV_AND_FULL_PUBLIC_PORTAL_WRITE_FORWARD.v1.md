# G0 binding directive: resolve Netlify environment custody and continue to the full public portal

Version: 1.0  
Owner directive date: 2026-08-07  
Execution owner: G0  
UI role: A1.UI_BUILDER remains UI-source-only  
Immediate objective: freeze one clean release cut, close B1 without handing the Owner a 39-entry technical chore, then release B2 automatically when its exact predicates pass  
Terminal objective: the full public functional application; a reachable preview portal is an admitted nonterminal step

## 0. Plain-language ruling

The Owner's intent and authorization are not the missing element.

The current hold combines three different questions that must be separated:

1. **Authority** — the Owner authorizes G0 to configure the four existing AGNG Netlify sites and run the already-defined guarded deployment.
2. **Capability** — A1 is not the deploy or secret custodian; G0/ops is. The report says the Netlify CLI is already authenticated.
3. **Secret custody** — permission cannot manufacture a credential whose bytes are unknown. G0 must determine which values already exist in an approved store, which are safely derivable or generatable, and which truly require one brief Owner-only provider interaction.

The reported `39 names / 4 sites` are environment-variable **assignments**, not 39 Owner-supplied secrets. The source contract indicates that most are deterministic or public. The current audit also records five already-authorized runtime-database restorations from macOS Keychain service `AGNG Phase6B Supabase preview`, and records that two removed member-site secret values remain preserved in Keychain while the public values are source-derivable. G0 must validate this current state locally, but it must not route all 39 assignments to the Owner.

The documented source matrix reconstructs 39 required occurrences as 30 nonsecret/derivable occurrences and 9 sensitive occurrences. This is a discovery expectation, not permission to guess or deduplicate secret payloads: G0 must verify the exact names, key versions, component boundaries, and sharing rules from the current `deploy-units.json`. Current evidence proves that the member site's inventory is empty; it does not prove every support-site variable is absent. G0 must compute the actual delta.

In child-level language:

> Netlify has labeled boxes. G0 knows the labels. G0 must fill every box it safely can. The Owner should see one tiny private action only for a value that G0 truly cannot find, derive, generate, or transfer safely.

## 1. Owner objective and last-wins clarification

Bind the following as the Owner's current directive:

```text
OWNER_OBJECTIVE = FULL_PUBLIC_FUNCTIONAL_APPLICATION
OWNER_OBJECTIVE_CHANGED = false
INTENT_PREVIEW_PORTAL_REACHABLE_ONLY = NONTERMINAL_STEPPING_STONE_NOT_FINAL_OBJECTIVE

OWNER_REAFFIRMS_EXISTING_PORTAL_TARGET = true
PORTAL_TARGET_ORIGIN = https://agng-preview-member.netlify.app
CUSTOM_DOMAIN_REQUIRED_FOR_THIS_RELEASE = false
PAID_DOMAIN_PURCHASE = false
SITE_RENAME_REQUIRED = false

OWNER_AUTHORIZES_G0_NOT_A1_TO_COMPLETE_B1_AND_ROUTE_B2 = true
PRIOR_GENERAL_OWNER_AUTHORIZATION_ACKNOWLEDGED = true
NO_REDUNDANT_GENERIC_AUTHORIZATION_REQUEST = true
```

The word `preview` in a Netlify project name is not, by itself, a technical barrier. Netlify permits a production deployment at the default `[site-name].netlify.app` origin. However, the source contract currently distinguishes:

```text
Netlify deploy context/channel = production
application/data environment = preview
```

Therefore the existing four-site procedure can produce a stable, publicly reachable **preview-environment application**. That is useful and required, but it is not by itself the final production namespace or `PRODUCT_6`. G0 shall complete that admitted increment when required, while preserving the Owner's full-public objective and immediately materializing the next production-environment successor. G0 must not stop permanently at `PREVIEW_PORTAL_REACHABLE` or relabel preview-valued configuration as final production truth.

## 2. Binding evidence to inspect before mutation

Bind exact bytes and current authoritative provider state, including:

- `/private/tmp/agng-g0-product1-seal-and-portal-20260807T103844Z`
- `/private/tmp/agng-g0-a1-portal-up-routing-20260807T105418Z`
- routing digest `159480b914d0fd7b4b318bbfd6d2dc7cd77a0badc83fa5b76610afffcce0ec1d`
- portal-target packet digest `be077ac1b242d76b880869d9e7098f5dde88ac1405954b766221bb620a9a97f2`
- A1 UI candidate commit `2155ffe2555466b6c2af07c493df8fcf4d591e41`
- current canonical release branch and exact 40-hex source commit
- `apps/cloud-web/netlify/deploy-units.json`
- `apps/cloud-web/netlify/manual-targets.example.json`
- `/private/tmp/agng-netlify-manual-targets.json`
- `upload/CLOUD_DEPLOYMENT.md`
- `upload/CLOUD_LIVE_DEPLOYMENT_AUDIT.md`
- the current Netlify account/team/site metadata through a value-redacting projection
- the actual macOS Keychain item names and access predicates through opaque references only

Resolve truncated hashes from the cited packages. Do not admit a prefix as a complete digest.

The manual-targets JSON is a nonsecret inventory of exact site IDs, stable origins, and required environment **names**. It is not a secret file and must never receive values, tokens, passwords, API keys, database URLs, or a Netlify auth credential. The Owner must not be instructed to edit it.

## 3. Exact bounded authorization to G0

The Owner authorizes G0, for only the existing four AGNG Netlify sites bound by the current target inventory, to:

1. Read and classify the required variable names from source.
2. Set all source-derived nonsecret values.
3. Use the existing authenticated Netlify CLI/API session through the checked custody path.
4. Transfer an existing secret directly from an already-authorized Keychain, provider session, or verified secret-manager reference into the exact destination site through a deterministic no-output broker.
5. Generate required AGNG-owned cryptographic material offline when source proves the algorithm, placement, rotation, and recovery contract; place it directly into the exact target stores without revealing bytes to a model.
6. Configure the exact source-required member-site Identity settings while leaving Identity absent from the three nonmember sites.
7. Mark secrets as write-only/secret and apply the narrowest plan-supported site, context, and scope boundary.
8. Verify name, site, context, scope, maskedness, and runtime behavior without retrieving or displaying secret values.
9. Freeze and integrate the admitted PRODUCT_1 and A1 UI source through the separately claimed and fenced declared integrator.
10. Run the checked four-site guarded application deployment through the existing G0/ops token-custody route when all release predicates pass.
11. Reconcile an ambiguous mutation before retrying and restore the exact admitted rollback state when a terminal predicate fails.
12. Continue automatically from B1 to B2; do not ask the Owner again whether to run B2.

This authority does **not** authorize:

- secret disclosure to G0's model context, A1, chat, terminal transcript, stdout/stderr, shell history, process arguments, `.env` files, source, Git, logs, screenshots, DOM capture, clipboard observers, receipts, or general ledgers;
- team-shared environment variables or cross-site secret cloning;
- `env:import --replace-existing`, all-context import, or indiscriminate scope widening;
- a new Netlify account/team/site, a paid add-on, or a domain purchase;
- an unguarded deploy or an invented `--unit member` mode;
- a provider charge, payment-card capture, Section D transfer, Fork-A genesis/start, wallet private-key custody, or raw public transaction relay;
- treating HTTP 200, a deploy ID, or the word `production` as `PRODUCT_6` proof.

No chat-line capability amendment for A1 is needed or desired. A1's refusal remains correct. A1 builds UI source; G0/ops handles environment and release operations.

### 3.1 Lease, fence, and per-target consumption law

Before the first Identity or environment mutation, acquire one single-holder, expiring G0/ops release lease over the exact four site IDs. Bind its fence token, release commit, target-inventory digest, mutation idempotency keys, and expiry to every Identity change, environment write, and deploy invocation. On lease expiry or holder mismatch, stop and reconcile provider state before any retry. No A1 process or parallel release writer may mutate these targets during the lease.

Before every external mutation, G0 must emit and atomically consume the current authority packet's exact `POLICY_MATCH_EFFECT_CONSUMPTION_RECEIPT`. An aggregate work order does not collapse independent atomic targets. Require separate child receipts for:

- member-site Identity configuration;
- each site's environment mutation — four targets;
- every discrete provider deploy or publish invocation, including each function-free baseline publication, distinct-successor publication, baseline restoration when implemented as a new publication, and each final guarded-rollout target; a four-site logical group is not limited to four receipts when its provider mutation graph invokes more than four publishes;
- any project publication/visibility mutation;
- any credential generation or rotation;
- any rollback, deletion, or containment mutation.

Each receipt binds the authority-packet digest, logical effect and atomic target, exact site ID, current site/deploy/environment-metadata baseline, source/release digest, payload/name-manifest digest, custody and fence, idempotency key, issued/consumed timestamps, expiry, and terminal/rollback route. Consume it immediately before that target's first provider mutation, never during planning. One target's receipt neither consumes nor releases another target.

## 4. B1 work order — resolve the 39 assignments without burdening the Owner

### B1.0 Freeze the release source before the final environment manifest

Environment resolution may begin read-only in parallel, but the final environment manifest and any source-dependent value must bind one clean release cut first:

1. Resolve the working-tree PRODUCT_1 bindings into one narrow tested commit.
2. Through the separately claimed/fenced declared source integrator, integrate A1 candidate commit `2155ffe2555466b6c2af07c493df8fcf4d591e41` into the exact release line.
3. Prove `ProductTruthLegend` exists in the release tree and expected build artifact.
4. Commit and push the admitted changes, then bind one clean remote-equal 40-hex HEAD.
5. Use the source-pinned Node `24.18.0`, pnpm `11.13.0`, and checked Netlify CLI `26.2.0`; do not use ambient Node 26 or a global CLI.
6. Build from a fresh, clean `/private/tmp/agng-netlify-release` clone of that exact commit under the current physical/dependency/toolchain rules.

Do not derive `CLOUD_PORTAL_BUILD_ID`, freeze the final name manifest, or perform the privileged environment mutation against an uncommitted working tree or the old release pin that omits A1/PRODUCT_1.

### B1.1 Bind the exact name inventory

From the exact B1.0 release commit, compute the site/name assignment set and require it to match the independently reviewed target inventory digest.

Do not invoke `netlify env:get`, `netlify env:list`, a plaintext export, or any other operation whose raw result resolves values into agent-visible output. Use a deterministic value-redacting provider projection that emits names and metadata only.

For every site/name assignment, produce an internal record:

```text
site_name
site_id
variable_name
consuming_source_path
consumer = browser_build | server_function | build_only | provider_managed
required_for_this_release = true | false
logical_value_group_id
classification
opaque_source_ref_or_derivation
secret = true | false
required_deploy_context
required_scope_or_free_plan_site_isolation_rule
setter_mechanism
owner_action_required = true | false
verification_method
rollback_disposition
```

Use exactly these classifications:

```text
SOURCE_DERIVED_NONSECRET
PROVIDER_DERIVED_PUBLIC_METADATA
ALREADY_PRESENT_WRITE_ONLY
EXISTING_SECRET_OPAQUE_REF
AGNG_GENERATABLE_SECRET
IRREDUCIBLE_OWNER_PROVIDER_ACTION
OBSOLETE_OR_NOT_REQUIRED
CONFLICT_OR_UNSAFE
```

Before changing any existing assignment, freeze a value-blind rollback baseline containing its site, name, context, scope, secret flag, and opaque provider/Keychain version reference. An existing value may not be overwritten unless its exact prior value is recoverable through an approved opaque reference or source proves that deletion—not restoration—is the safe rollback.

`ALREADY_PRESENT_WRITE_ONLY` is not acceptance by presence, key name, maskedness, context, or scope. It requires an opaque provider/key version or independently bound source reference plus a sanitized consumer-specific proof. If provenance/version cannot be established, do not reuse or overwrite blindly: replace it only from an exact known opaque source under an admitted rotation work order and rollback plan, or classify it `CONFLICT_OR_UNSAFE` and park that target.

Deduplicate shared logical values. Thirty-nine site assignments must not become thirty-nine Owner prompts.

### B1.2 Automatically set all nonsecrets

G0 shall derive and set all safe values whose exact values are proven by source/provider state, including the applicable:

- portal/runtime environment labels;
- protocol and registration modes;
- exact stable site origins and callback/endpoint URLs;
- current full 40-hex build/source identity;
- Supabase public project URL and browser publishable value only if source requires it;
- exact preview schema/role/bucket names for the currently admitted preview environment;
- deletion verification public key;
- other source-proven safe metadata.

Do not invent any value. Do not put a Supabase secret/service-role key or privileged database URL into a browser-visible variable. Supabase publishable keys may be public only with the exact RLS and least-privilege contract; Supabase secret keys remain backend-only because they bypass RLS.

Use the current Supabase key model unless source compatibility proves a bounded exception:

- browser/member public code uses an `sb_publishable_...` key;
- member, device, and deletion/storage backend components default to separately named `sb_secret_...` keys so each can be rotated independently;
- identical environment-variable names on different Netlify sites do not imply identical secret bytes;
- every `sb_secret_...` key still has full project access and bypasses RLS; component separation reduces rotation/blast radius but does not reduce data privilege;
- legacy `anon`/`service_role` JWT keys are accepted only under an explicit, time-bounded compatibility disposition with a tested migration plan, because Supabase has announced their deprecation by the end of 2026;
- the standard Netlify Supabase integration is not acceptable merely because it emits `SUPABASE_SERVICE_ROLE_KEY`; exact AGNG names, component separation, project identity, key type, and source compatibility must match.

### B1.3 Restore already-authorized Keychain values

Reconcile the audit's existing authorization for Keychain service `AGNG Phase6B Supabase preview` and the exact accounts:

```text
portal-runtime
bridge-runtime
retention-runtime
deletion-runtime
owner-export-runtime
```

If each item, destination site, variable name, source baseline, and current authorization still match, restore it through an audited deterministic broker in memory. Emit only a sanitized receipt containing opaque Keychain item reference, destination site ID, variable name, context/scope metadata, mutation result class, and masked/present verification. Never emit the value or a reversible digest of low-entropy secret material.

Also inventory, by opaque reference only, the two member-site secret values reported as independently preserved in Keychain. If they exactly satisfy the current source contract, transfer them through the same boundary. If they do not match, do not substitute them.

Do not copy one historical Supabase secret across member, device, and deletion/storage merely because the old source used the same variable name. Bind each destination to its exact current named-key ID/version. A legacy shared key may remain only under the explicit compatibility disposition above and must not be silently widened.

### B1.4 Generate AGNG-owned key material without Owner data entry

First resolve an existing opaque deletion-signing-pair reference and prove public/private pair identity inside the non-observable broker—for example, sign and verify a fixed domain-separated challenge while emitting only key ID/fingerprint and a boolean. Reuse the pair when it is current, valid, recoverable, and source-compatible.

Generate a new pair only when no valid pair exists or an exact rotation predicate is admitted. Generation is a credential-rotation effect with its own per-target receipts:

- bind the old opaque refs and recoverable rollback boundary;
- generate the successor offline in a trusted local nonlogging process;
- encode private PKCS8 DER and public SPKI DER exactly as source requires;
- update the deletion/private and member/public destinations as one fenced logical rotation across two independent provider targets;
- prove pair match and consumer behavior before release;
- never leave a mixed-key deploy candidate;
- retain the admitted recovery/rollback refs;
- output only key IDs/fingerprints and sanitized placement receipts;
- never copy either value into chat, Git, TOML, screenshots, or agent-visible output.

### B1.5 Safe transfer mechanism

Secret-setting must not place any secret—including the Netlify bearer credential—in a CLI positional argument, process environment, shell expansion, or model-visible configuration. The broker must obtain the Netlify credential through an approved opaque credential helper, bind it to the expected team and exact destination site before accepting a payload, reject redirects, and send only to an allowlisted HTTPS Netlify API origin. `Provider session` means an approved provider API credential or native provider integration; it never authorizes browser-cookie extraction, session-token scraping, DOM inspection, or copying authentication material from a browser profile.

Prefer, in order:

1. a source-reviewed AGNG broker that reads an opaque Keychain/provider reference and calls the Netlify API in-process with all request/response logging disabled;
2. an independently verified provider-to-provider integration only when its key types, names, project, privileges, contexts, and site boundaries exactly match the AGNG contract;
3. the Owner-exclusive provider UI ceremony in section 5.

The broker executable accepts only opaque source refs, destination site IDs, variable names, context/scope policy, and an idempotency key. It must not accept secret bytes on argv. It must use an allowlisted Netlify origin, suppress request bodies, disable debug/telemetry, zero transient buffers where feasible, and return only a sanitized outcome.

If no compliant broker exists, G0 is authorized to dispatch a separate fenced ops/source work order to implement and test the minimum deterministic broker with synthetic fixtures. That is an ops capability, not an A1 UI task. The real-secret execution follows only after source review and negative tests prove no stdout/stderr, argv, environment-dump, file, debug, retry-log, or response-body leak.

Do not use Netlify `env:clone`: the four-site design exists to prevent privileged values from crossing unit boundaries. Do not use `.env` import; it creates a secret-bearing file and can apply values too broadly.

### B1.6 Verify without reading values back

Do not mutate Identity or site environment during read-only name/value planning. At the exclusive release boundary execute exactly:

1. reprove the current Identity-free 404 state;
2. freeze the complete provider mutation graph, classify every planned deployment as production publish, draft/preview deploy, or provider rollback, then execute B2.0 and reserve credits for the entire graph before the first Identity, environment, or deploy mutation;
3. enter `PRIVILEGED_UNIT_CANDIDATE`;
4. consume the member-Identity effect receipt, enable Identity only on member, set Invite-only and confirmation-required, and verify the stable site URL plus `/auth/callback`;
5. consume separate just-in-time receipts for every actual publication and complete the same-commit, same-target function-free baseline → distinct successor → reverse-order baseline-restoration proof; then re-read all four exact current baseline deploy IDs and closed projections;
6. only then consume each per-site environment effect receipt and install the exact site-local bindings;
7. run the complete four-unit `build-scan`;
8. freshly revalidate the seal, current four-site partition, remaining credit reservation, and current rollback/compensation routes;
9. consume each final-rollout deploy receipt immediately before its atomic target and invoke the checked guarded aggregate deployment.

Any failure after the first mutation releases only the prebound compensation receipts needed to restore the exact changed targets, re-prove the zero-authority baseline, and restore their prior labels. No later forward step proceeds. Every forward receipt must have its matching dormant compensation receipt sealed before consumption, with a validity window covering the maximum reconciliation and rollback interval. Lease expiry blocks new forward work but must not invalidate already-sealed containment and compensation authority. Restoring privileged values changes the old zero-authority proxy posture into `PRIVILEGED_UNIT_CANDIDATE`; do not leave that candidate unattended.

At completion of step 7, set `B1_ENVIRONMENT_CONFIGURED=true` only if every required assignment passes these predeploy requirements:

```text
exact site ID matches
exact variable name exists
expected context exists
expected plan-supported scope or site-isolation rule holds
secret flag/write-only state holds when required
opaque source provenance/key version is bound
no value appears in source/build/output/log scan
static/preflight consumer contract passes
wrong-site and browser-bundle negative scans pass
value-blind rollback action or recoverable opaque prior version exists
```

`B1_ENVIRONMENT_CONFIGURED=true` releases the deployment needed to test hosted values. It is not runtime proof. Set `B1_ENVIRONMENT_RUNTIME_VERIFIED=true` only after B2's exact deployed consumer canaries pass while values remain unreadable. Presence alone is neither flag.

If the Netlify plan does not support granular scopes, do not purchase an upgrade automatically. Preserve the source-designed four-site isolation, exact site-local values, secret marking, production-context boundary, artifact scans, and negative cross-site tests. Report the plan limitation honestly.

Before marking a value as a Netlify write-only secret, source-prove compatibility with the checked local-build path: Netlify masks production secret values outside hosted Netlify systems. If the existing build incorrectly depends on reading a raw production secret locally, do not weaken or unmask the value. Correct the build boundary or park the affected cone at that exact predicate.

## 5. The only permitted Owner surface

Only a value classified `IRREDUCIBLE_OWNER_PROVIDER_ACTION` may reach this branch. A value is irreducible only if all are true:

```text
source proves the value is required now
no valid value already exists in an authorized opaque store
G0 cannot derive it from nonsecret authoritative state
G0 cannot safely generate it as AGNG-owned material
no exact provider-to-provider transfer satisfies the privilege contract
provider login, OAuth consent, MFA, or one-time secret display requires the Owner
```

When this branch is necessary, G0 must create **one consolidated secure ceremony**, not a file-path assignment and not 39 requests.

Before any sensitive value appears:

1. checkpoint all nonsensitive work;
2. pause A1 and every agent/browser/screen/DOM/OCR/screenshot/clipboard/keystroke/network-payload/recording/logging observer;
3. open the exact official provider page and exact Netlify project page, or open a locally verified hidden-input broker;
4. show the Owner only the plain-language action card below;
5. let the Owner copy/paste directly between trusted surfaces;
6. resume only after sensitive pages and clipboard content are cleared;
7. accept only `DONE` from the Owner, then verify via redacted metadata and behavior;
8. continue B2 automatically.

The Owner-facing card must use this exact reading level and shape:

```text
G0 needs [N] private item(s).

For item [1]:
1. I opened [official provider name and page].
2. Sign in if it asks.
3. Click [exact button].
4. Copy the key it shows.
5. Paste it into the private box I opened. Do not paste it into chat.
6. Press Save.
7. Close the page and tell me only: DONE.

G0 will do everything else.
```

If G0 cannot open the exact page or hidden-input box, it must report one blocker containing: the human-friendly credential purpose, official provider origin, destination Netlify site, exact variable name, exact context/scope selection, and why technical access is impossible. It must not tell the Owner to edit JSON, run architecture commands, or understand filesystem paths.

Payment and billing are not part of B1. If a provider truly needs funding, open its separate budget cone. A1 may show a safe link/handoff card, but the AGNG portal must never host debit-card, credit-card, bank, CVV, PIN, or MFA fields. The Owner enters payment data only in the verified provider-hosted billing page while all agent observation is paused.

## 6. B2 work order — integration and guarded full application deploy

B2.0 is a global early prerequisite and must pass during B1.6 step 2 before any Identity, environment, or production-publication mutation. After `B1_ENVIRONMENT_CONFIGURED=true`, release the final guarded rollout without another generic Owner prompt only if the exact reservation remains sufficient after reconciliation of every preceding invocation.

### B2.0 Complete included-credit and no-charge gate

Execute this read-only gate before B1.6 step 2—before entering `PRIVILEGED_UNIT_CANDIDATE`, enabling Identity, restoring environment values, or creating any rehearsal/provider deploy. Read only sanitized Netlify billing metadata and bind:

```text
plan_class = LEGACY | CREDIT_BASED | UNKNOWN
current_eligible_credit_balance
credit_expiry_or_cycle_cutoff
auto_recharge_state
credit_pack_or_paid_fallback_state
planned_provider_deploy_graph = <exact ordered invocations>
maximum_successful_production_publish_count = <integer>
draft_or_preview_deploy_count = <integer>
provider_rollback_count = <integer>
required_production_deploy_credit_reservation = 15 * maximum_successful_production_publish_count when credit-based
bounded postdeploy request_and_function_canary_headroom
```

On a credit-based plan, reserve credits for every planned successful production publication in the complete B1.6/B2 graph—not merely the final four-site rollout. The final rollout alone requires 60 credits, but function-free baselines, distinct successors, or restorations also require 15 credits each whenever implemented as new production publications. Exclude an operation only when provider/source evidence proves it is a non-production draft/preview deploy or an actual provider rollback that consumes no production-deploy credits.

Bind every planned invocation by exact unit, purpose, and classification. The currently reported unsealed four-site rehearsal plus four-site final rollout would require up to 8 successful production publications and 120 credits before canary headroom, unless exact source/provider evidence proves a lower count. This is an evidence-derived bound, not a fixed assumption.

Execute this read-only gate before B1.6's first provider mutation. Use existing included/eligible credits only. Keep auto-recharge off. Do not purchase a pack, upgrade a plan, enable paid fallback, charge a card, or use the Owner's API-credit statement as Netlify-balance evidence.

If eligible credits cannot cover the complete total reservation plus bounded headroom, park before B1.6 step 2 and open only the separate provider-budget cone. Do not partially spend the release reservation. Reconcile actual provider accounting after the rehearsal and each mutation before releasing the remaining reservation.

If the balance or accounting becomes insufficient or unknown after a mutation, stop all forward work, use only the presealed compensation receipts to restore and reprove the zero-authority baseline, and only then open the separate budget cone. Never leave Identity, privileged environment bindings, or a rehearsal successor exposed while waiting for funding.

For a legacy plan, bind the actual deploy/usage limit and prove the rollout cannot trigger a new charge. If plan class or billing result is unknown, fail closed without touching payment settings.

### B2.1 Revalidate the frozen source and integration cut

1. Recompute the exact B1.0 40-hex HEAD and prove it still equals the remote release branch.
2. Reprove that the A1 candidate, PRODUCT_1 bindings, and `ProductTruthLegend` are present in that exact tree.
3. Reprove the target-inventory, dependency, dataless, toolchain, artifact-guard, and environment-name digests immediately before mutation.
4. Do not treat later uncommitted source, a copied worktree, or the sovereign tree alone as release input.

Before deploy, bind the source-derived intended publication/visibility state for each exact Netlify site. The member origin must be externally public for this objective. A support site is public only to the extent its exact authenticated Function route is source-required; its root and every unlisted route remain negative. A production deploy does not itself prove public visibility. Any provider visibility change is its own atomic target and requires an exact per-target receipt; do not make all four projects broadly public by default.

Also bind the Supabase access path for every deployed operation. For each `supabase-js`, PostgREST, or GraphQL path, verify exposed-schema configuration and explicit SQL grants separately from RLS, then verify the exact RLS policies. A direct-Postgres-only path records `DATA_API_EXPOSURE_AND_GRANTS=N/A` with proof. Missing Data API exposure, missing grants, or green RLS without the needed grants cannot pass the security terminal.

The B1.6 nine-step exclusive-release sequence is mandatory. B2.0 passes inside step 2 before the first mutation and remains freshly valid through step 9. Steps 1–8 are the release predicates for step 9; step 9 is the ordered final-rollout mutation itself. Every actual publication receives its own just-in-time receipt. B2 may not skip, complete circularly, or reorder this sequence.

### B2.2 Use the source-proven deployment scope

Current documentation describes one aggregate guarded build and the deploy order:

```text
device -> deletion-storage -> retention -> member
```

It does not prove an independent `--unit member` release. Therefore:

- use a current source-proven member-only mode only if source actually contains and tests it;
- otherwise use the admitted canonical four-site guarded rollout;
- never invent a member-only flag or bypass the aggregate artifact guard.

The checked deployment must use the exact target-inventory digest, valid `AGNG_ARTIFACT_GUARD_INVOCATION_ID`, exact 40-hex commit, and source-supported deploy mode. Preserve the current rollback deploy; do not overwrite or destroy rollback evidence.

### B2.3 Preview environment versus final production environment

For the currently admitted four-site procedure, preserve source truth:

```text
CLOUD_PORTAL_ENVIRONMENT=preview
PORTAL_RUNTIME_MODE=preview
deploy context=production
stable public Netlify origin=true
```

Do not silently change those values during B2. On successful deployment report:

```text
PUBLIC_STABLE_PREVIEW_APPLICATION_REACHABLE=true
FINAL_PRODUCTION_NAMESPACE_ACTIVE=false
```

unless a separate source-derived production-environment work order, security terminal, target set, data namespace, and exact authority have actually passed.

In parallel, materialize the shortest successor for the final production environment. If the current source already implements a production mode and all required security/data/provider predicates pass, release it under its own exact work order. If production mode is absent, route the smallest source change to the declared source custodian; do not ask the Owner to design it and do not let the preview milestone become the final stopping point.

### B2.4 Post-deploy evidence

After the guarded rollout, prove at minimum:

- each provider-issued deploy ID and artifact/source equivalence;
- the member origin serves the full application rather than `LIVE_PROXY_UNPRIVILEGED`;
- expected routes, including `/status` and the admitted truth legend;
- Identity enabled only on member, Invite-only while current policy requires it, and callback origin exact;
- anonymous and wrong-role mutation denial;
- one exact authorized positive application/Data-API canary where applicable, paired with anonymous, wrong-role, wrong-tenant, wrong-grant, and RLS negative probes;
- member-project public visibility and fresh stable-origin reachability;
- each support site's source-required exact Function-route behavior plus negative root and unlisted-route behavior, without inferring that all support projects should be public;
- `B1_ENVIRONMENT_RUNTIME_VERIFIED=true` only after every hosted consumer's redacted behavior matches its opaque source/key version;
- no secret in browser bundle, source maps, build output, logs, error bodies, or cross-site config;
- rollback route and prior deploy reference remain usable;
- public read-only RPC remains green and native RPC remains loopback-only;
- HTTP success is not misreported as product activation.

A deployment baseline change requires a current-cut post-exposure audit. Do not reuse a stale LIVE_6 receipt from a prior deploy.

`ROLLBACK_READY=true` requires both: (a) a verified prior deploy reference that can be republished and (b) a complete value-blind environment/Identity rollback manifest for every mutation in this release. A deploy rollback alone does not prove environment rollback. For newly created assignments record exact unset actions; for modified assignments require recoverable opaque prior-version references.

On failure, contain the affected portal cone, restore its environment and Identity baseline, restore the admitted deploy, and re-probe the stable origin. Preserve the public read RPC and AEN history. On an ambiguous environment or deploy result, reconcile provider state by the exact fence token and invocation/idempotency identity before any retry.

## 7. Truth flags during and after this work

Maintain:

```text
READ_ONLY_PUBLIC_RPC_RETAINED = true
PUBLIC_ARBITRARY_TRANSACTION_RELAY = false
NO_SURFACE_TAKE_DOWN = true
A1_DEPLOY_OR_SECRET_AUTHORITY = false
```

Do not set any of the following solely from B1/B2:

```text
FUNCTIONAL_PRODUCT_ACTIVE = true
PRODUCT_STATE = PRODUCT_6
LIVE_6 = true
REAL_AEN_LEDGER_WRITE_VERIFIED = true
FINALITY_CLASS = verified
FULL_OWNER_OBJECTIVE_LIVE_ACTIVE = true
```

The public portal may be reachable by everyone while its member operations remain authenticated and its write routes remain closed. Product activation continues through the already-bound sequence: exact operation allowlist, wallet/origin/challenge negatives, single-use product intent, fee/privacy authority, per-target consumption receipts, one Owner-controlled canary, committed execution code zero, application-state readback, and recovery proof.

## 8. Required G0 terminal response

G0 must return a short action report with these exact fields:

Terminal-field anti-false-green definitions:

- `B1_ENVIRONMENT_CONFIGURED=true` only when every required assignment is source-bound, applied to the exact site/context/scope, preflight/static verified, leak-negative, provenance/version-proven, and rollback-covered. It releases deployment but does not prove runtime behavior.
- `B1_ENVIRONMENT_RUNTIME_VERIFIED=true` only after the exact deployed cut passes consumer-specific sanitized positive and negative canaries for every required value.
- `APPLICATION_ENVIRONMENT` describes the exact deployed artifact and data namespace proven by provider/build readback. If no successful exact-cut deployment exists, report `NOT_DEPLOYED`; an intended or merely configured value is insufficient.
- `MEMBER_FULL_APPLICATION_VERIFIED=true` means only that the exact full member portal artifact and expected portal routes replaced LIVE_PROXY and passed its auth/secret negative probes. It does not imply open mutations, AEN write, PRODUCT_6, LIVE_6, or the full Owner objective.
- `PUBLIC_STABLE_PREVIEW_APPLICATION_REACHABLE=true` requires a fresh unauthenticated probe of the stable member origin bound to the exact deploy ID; a deploy permalink, cached response, or dashboard status is insufficient.
- `FINAL_PRODUCTION_NAMESPACE_ACTIVE=true` requires the separately admitted production-environment target, data namespace, security terminal, exact deploy readback, and stable-origin probe. Neither a production deploy channel nor a preview-valued application at a production URL satisfies it.
- `ROLLBACK_READY=true` only under the dual deploy-plus-environment definition in B2.4.

```text
OWNER_OBJECTIVE = FULL_PUBLIC_FUNCTIONAL_APPLICATION
ENV_REQUIRED_ASSIGNMENT_COUNT = <integer>
ENV_UNIQUE_LOGICAL_VALUE_COUNT = <integer>
ENV_SOURCE_DERIVED_NONSECRET_COUNT = <integer>
ENV_EXISTING_OPAQUE_SECRET_COUNT = <integer>
ENV_GENERATABLE_SECRET_COUNT = <integer>
ENV_OBSOLETE_COUNT = <integer>
OWNER_SECRET_SURFACE_COUNT = <integer>
OWNER_SECRET_SURFACE_NAMES_ONLY = <names or NONE>
B1_ENVIRONMENT_CONFIGURED = true | false
B1_ENVIRONMENT_RUNTIME_VERIFIED = true | false
NETLIFY_PLAN_CLASS = LEGACY | CREDIT_BASED | UNKNOWN
NETLIFY_ELIGIBLE_CREDITS_AVAILABLE = <integer or N/A>
NETLIFY_MAX_SUCCESSFUL_PRODUCTION_PUBLISH_COUNT = <integer or N/A>
NETLIFY_GUARDED_FOUR_SITE_DEPLOY_CREDITS = 60 | N/A
NETLIFY_REQUIRED_PRODUCTION_DEPLOY_CREDIT_RESERVATION = <integer or N/A>
NETLIFY_CREDITS_CONSUMED_SO_FAR = <integer or UNKNOWN>
NETLIFY_CREDITS_REMAINING_RESERVED = <integer or N/A>
NETLIFY_CANARY_HEADROOM_RESERVED = <integer or N/A>
NETLIFY_AUTO_RECHARGE = false | NOT_APPLICABLE | UNKNOWN
PRODUCT_1_COMMIT = <40-hex or NOT_FROZEN>
A1_UI_INTEGRATED_IN_RELEASE_LINE = true | false
RELEASE_COMMIT = <40-hex or NOT_FROZEN>
APPLICATION_ENVIRONMENT = preview | production | NOT_DEPLOYED
NETLIFY_DEPLOY_CONTEXT = production | NOT_DEPLOYED
FOUR_SITE_GUARDED_DEPLOY = PASS | FAIL | NOT_RELEASED | RESULT_UNKNOWN
MEMBER_ORIGIN = https://agng-preview-member.netlify.app
MEMBER_FULL_APPLICATION_VERIFIED = true | false
LIVE_PROXY_REPLACED = true | false
ROLLBACK_READY = true | false
PUBLIC_READ_RPC_RETAINED = true | false
PUBLIC_STABLE_PREVIEW_APPLICATION_REACHABLE = true | false
FINAL_PRODUCTION_NAMESPACE_ACTIVE = true | false
FUNCTIONAL_PRODUCT_ACTIVE = true | false
NEXT_MACHINE_ACTION = <one action or NONE>
NEXT_OWNER_ACTION = <one tiny ceremony or NONE>
```

If `OWNER_SECRET_SURFACE_COUNT=0`, `NEXT_OWNER_ACTION` must be `NONE` and G0 continues automatically.

If it is greater than zero, surface only the section-5 card. Missing technical access or an unknown credential must be named accurately; it must not be mislabeled as missing Owner authorization.

Do the maximum safe, authorized work now. Do not return another generic authorization request, a list of 39 names for the Owner, or a conceptual status report in place of execution.

## 9. Research basis

- Netlify permits site environment variables to be created and updated using its UI, CLI, or API; changes take effect after build/deploy: https://docs.netlify.com/build/environment-variables/get-started/
- Netlify secret values can be write-only and require explicit context/scope policy; they are masked after setting: https://docs.netlify.com/build/environment-variables/secrets-controller/
- Netlify CLI `env:set` accepts a positional value and supports `--site`, `--context`, `--scope`, and `--secret`; this is why a model-generated command line must not carry secret bytes: https://cli.netlify.com/commands/env/
- Netlify's default `[site-name].netlify.app` URL can serve a production deployment; a purchased custom domain is optional: https://docs.netlify.com/manage/domains/domains-fundamentals/understand-domains/
- A Netlify production deploy replaces the production version, is served at the primary/default domain, and can be rolled back: https://docs.netlify.com/deploy/deploy-types/production-deploy/
- On credit-based Netlify plans, a successful production deploy uses 15 credits; failed deploys and rollback to a prior deploy do not: https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/
- Netlify offers a Supabase OAuth integration, but it creates standard Supabase variables and may not satisfy AGNG's custom names and restricted-role design without source proof: https://docs.netlify.com/extend/install-and-use/setup-guides/supabase-integration/
- Supabase publishable keys are suitable for public clients with correct RLS; secret/service-role keys are backend-only and bypass RLS: https://supabase.com/docs/guides/getting-started/api-keys
- Supabase recommends migration from legacy `anon`/`service_role` keys to publishable/named secret keys, with separate backend keys available for independent rotation: https://supabase.com/docs/guides/getting-started/migrating-to-new-api-keys
- Supabase now separates Data/GraphQL API exposure and explicit SQL grants from RLS: https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically
- Netlify project publication/visibility must be verified separately from deploy success: https://docs.netlify.com/manage/projects/how-projects-work/
