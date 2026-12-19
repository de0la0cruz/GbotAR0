# OWNER → G0 + A1 Netlify Production-Deploy Credit Incident: Read-Only RCA, Zero-Credit Containment, and Bounded Release-Governor Work Order v1

**Issued:** 2026-08-08  
**Direct recipients:** G0 operative root and A1 UI-builder operative root; submit these identical authenticated Owner bytes directly to both recipients  
**Artifact class:** temporary dual-recipient incident overlay, read-only forensic work order, and future-governor design requirement  
**Operating mode:** `READ_ONLY_PROVIDER_RCA | ZERO_NETLIFY_MUTATIONS_OR_CREDIT_BEARING_REQUESTS | PARALLEL_NON_NETLIFY_WORK_CONTINUES | INDEPENDENT_G0_A1_FINDINGS | REPORT_ONCE | NO_CREDIT_PURCHASE`

## 1. Owner command and decision

The Netlify credit balance was exhausted or exceeded during a period in which the account dashboard attributed roughly 1,400 credits to deploy activity. The Owner observed approximately eight deploy items on one day, but does not yet know whether those were the complete production-deploy population, eight release waves, a subset of sites, previews, or a different billing window. The Owner intends to move to a Pro plan with 3,000 monthly credits **only after** this incident is causally reconstructed and a bounded deploy governor is proven safe.

Do not buy credits, change the plan, enable auto recharge, or create any mutating or credit-bearing Netlify effect under this order. Do not interpret the present credit exhaustion as permission to leave latent triggers queued for automatic execution after replenishment. Diagnose exactly what happened, identify every resume hazard, and return two independent reports to the Owner for external fan-in.

This is a containment of the **Netlify effect cone**, not a global stop:

- G0 continues all safe AEN/AEND, backend, contract, source, test, local-rehearsal, and receipt work that neither touches Netlify nor moves a deploy-connected ref.
- A1 continues all safe local UI, integration-candidate, build, unit, browser, accessibility, guard, and source-package work that neither touches Netlify nor moves a deploy-connected ref.
- If a canonical or remote ref is Netlify-connected or its trigger status is not proven, do not push or move it during this incident wave. Continue on a proven local/non-deploying branch or park only that external-ref cone.

```text
MISSION_ID =
  AGNG_G0_A1_NETLIFY_PRODUCTION_DEPLOY_CREDIT_INCIDENT_RCA_2026_08_08_V1

AUTHORITY_SOURCE = THIS_DIRECT_AUTHENTICATED_OWNER_MESSAGE
DIRECT_RECIPIENTS = G0_OPERATIVE_ROOT + A1_UI_BUILDER_ROOT
IDENTICAL_BYTES_REQUIRED_AT_BOTH_RECIPIENTS = true
RESUME_TRIGGER = ADMISSION_OF_THIS_ORDER

INCIDENT_CLASS_AT_ADMISSION = ACCOUNTING_AND_TRIGGER_CAUSALITY_UNRESOLVED
RUNAWAY_OR_RECURSIVE_DEPLOY_PROVEN = false
EXCESSIVE_SUCCESSFUL_PRODUCTION_PUBLICATIONS_SUSPECTED = true
NETLIFY_SAFE_TO_PURCHASE_CREDITS = false
OWNER_PRO_PLAN_3000_CREDIT_INTENT = DEFERRED_UNTIL_EXTERNAL_FANIN_CLEARANCE

NETLIFY_EXTERNAL_MUTATION_ALLOWANCE = 0
NETLIFY_PRODUCTION_DEPLOY_ALLOWANCE = 0
NETLIFY_PREVIEW_OR_BRANCH_DEPLOY_ALLOWANCE = 0
NETLIFY_BUILD_HOOK_INVOCATION_ALLOWANCE = 0
NETLIFY_DEPLOY_RETRY_ALLOWANCE = 0
NETLIFY_PLAN_PAYMENT_CREDIT_PACK_OR_AUTO_RECHARGE_ALLOWANCE = 0
GIT_PUSH_TO_NETLIFY_CONNECTED_OR_UNKNOWN_REF_ALLOWANCE = 0
NETLIFY_READ_ONLY_PROVIDER_METADATA_QUERY_ALLOWANCE = BOUNDED_REQUIRED_ONLY
LIVE_DEPLOYED_ORIGIN_REQUEST_ALLOWANCE = 0

G0_NON_NETLIFY_WORK_CONTINUES = true
A1_LOCAL_NON_NETLIFY_WORK_CONTINUES = true
NO_SHORT_PROGRESS_REPORTS = true
REPORT_ONCE_PER_RECIPIENT = true
```

Persist the exact received bytes, SHA-256, authenticated-channel provenance, recipient identity, admission cutoff, and one nonconsuming admission receipt. A prior narrative, short digest, or other agent's admission is not admission of these bytes.

## 2. Temporary precedence and exact scope

This order temporarily supersedes only those portions of earlier G0 or A1 orders that would permit, schedule, trigger, retry, publish, preview, roll back, unlock, reactivate, or otherwise mutate Netlify or a Netlify-connected ref before this incident is externally cleared by the Owner.

In particular:

```text
A1_PRIOR_NETLIFY_RELEASE_ELIGIBILITY = SUSPENDED_FOR_EXTERNAL_EFFECTS_ONLY
A1_LOCAL_UI_AND_RELEASE_CANDIDATE_WORK = PRESERVED
G0_PRIOR_NETLIFY_CAPABILITY = NONE_AND_REAFFIRMED
G0_BACKEND_AEND_AND_PRODUCT_SOURCE_WORK = PRESERVED
PRIOR_PRODUCTION_RELEASE_COUNTS = NOT_CONSUMED_BY_THIS_READ_ONLY_ORDER
FUTURE_LEGITIMATE_DEPLOYMENT = NOT_PROHIBITED_AFTER_SEPARATE_CLEARANCE
```

This order does not revoke the Owner's broader objective of bringing the portal and AEN product live. It prevents a new credit balance from becoming fuel for an unresolved publication loop.

Authority is narrower than access. If either recipient still possesses an opaque credential, CLI linkage, MCP capability, API token reference, Git push capability, hook URL, or provider session, it may use only a safe read-only surface under this order. Capability possession does not authorize a write.

The continuity statements above preserve availability of independently admitted work; they do not create, renew, widen, transfer, or resurrect any non-Netlify mutation pen. G0 and A1 may continue only work already authorized by a separate current order and within that order's custody, path, effect, and stop laws. If no such authority is current, the recipient may perform only read-only/local diagnostic work and prepare a successor request.

## 3. Immediate zero-credit containment law

### 3.1 No Netlify mutations or credit-bearing requests

Until the Owner issues a separate post-RCA clearance, neither recipient nor any sub-agent, script, scheduler, CI job, MCP tool, CLI process, browser session, webhook tester, or delegated worker may:

- run `netlify deploy`, `netlify deploy --prod`, a Netlify build, retry, publish, promote, rollback, restore, cancel, lock, unlock, stop, activate, unlink, relink, or site-setting mutation;
- call a Netlify POST, PATCH, PUT, or DELETE endpoint, including build, deploy, hook, environment, site, team, billing, or project endpoints;
- invoke, probe, replay, rotate, delete, or create a build-hook URL;
- push, merge, fast-forward, force, tag, or otherwise move a ref that is Netlify-connected or whose connection status is unknown;
- use the Netlify UI to trigger, retry, publish, promote, roll back, unlock, reactivate, or change a project setting;
- create a preview, branch deploy, production deploy, agent-runner deploy, new site, replacement site, or manual upload;
- fetch, crawl, health-check, browser-test, or repeatedly request any deployed site origin, asset, function, edge endpoint, preview URL, or branch-deploy URL; obtain origins and deploy truth from bounded provider metadata instead;
- purchase a plan, credit pack, add-on, or domain; add or change payment data; enable auto recharge; or ask the Owner to do so during this wave; or
- delete pending evidence or alter the trigger topology before it is captured.

Provider-reported project pause or `usage_exceeded` is containment evidence only. Do not assume it cancels, expires, or terminalizes queued builds, Git events, hook invocations, retries, or automation. Inventory them as possible resume hazards.

### 3.2 No secret observation

No recipient or sub-agent may read, print, copy, log, receipt, commit, transmit, screenshot, OCR, or place into agent context any Netlify token, build-hook URL, cookie, password, payment data, MFA/PIN, environment value, private repository credential, or other secret. Record only sanitized provider IDs, hashed hook identities, environment **names**, public deploy IDs, public commit identities, and opaque credential references.

If a read-only API path requires an existing secret, it may be consumed only by an already-admitted non-model-visible broker that returns sanitized read-only records. Never place a token in argv, shell history, logs, receipts, Git, or chat. If no such path exists, use the provider UI's Owner-export path in §14; do not improvise credential handling.

### 3.3 Evidence preservation

Do not repair, disable, delete, relink, deduplicate, or normalize hooks or automation in this wave. Preserve exact state before proposing a correction. Local analysis artifacts and proposed patches are permitted, but they must be clearly `NOT_APPLIED` and must not be placed on a deploy-connected ref.

Read-only calls, local filesystem inspection, local Git inspection, source searches, receipt reconciliation, arithmetic, timelines, and local builds/tests are permitted. Avoid repeated identical provider polling; take one bounded snapshot per necessary cutoff and use cached evidence.

Provider inspection is limited to management-plane `GET`/equivalent read-only UI views that cannot trigger a build, deploy, retry, restore, publish, or configuration write. Do not use a public-site availability loop as a substitute for provider state; repeated website probing is unnecessary and may consume separately metered requests or compute.

If an already-running **local** G0/A1/CI process is proven poised to emit another prohibited Netlify call, terminate or fence that local process before it transmits, while preserving its command identity, PID/supervisor identity, start time, logs, queue state, and causal evidence. This narrow local containment does not authorize deleting provider records, canceling provider work, changing Netlify configuration, or declaring an already-transmitted result absent.

### 3.4 Local-execution side-effect preflight

“Local” does not mean effect-free. Before any install, build, test, browser, package-script, task-runner, release-script, or generated command is executed, inspect its declared pre/main/post lifecycle scripts, task graph, configuration, hooks/plugins, and known reachable commands. Do not execute it if an identified path can push Git, invoke Netlify or another provider, call HTTP/build hooks, use MCP/API mutation tools, or run an uninspected external plugin.

Permitted local execution must, where feasible, run with provider/deploy credentials removed and egress to Netlify, build-hook, remote-Git-write, and other provider-mutation endpoints denied. Loopback and separately authorized private non-Netlify endpoints remain permitted under their independent orders. If those prohibited effect paths cannot be excluded, an uninspected dynamic external path remains, or safety cannot be established without exposing a secret, perform source inspection only. This preflight is superior to every permission elsewhere in this order to run a local build, test, browser, install, or package command.

### 3.5 Active-effect emergency exception

If either recipient observes any deploy or build created after the admission cutoff, a production-deploy meter increase, a continuing trigger, an imminent automatic billing-cycle credit restoration/resume, or an automatic recharge or plan change, it must not wait for `REPORT_ONCE`. Immediately stop potentially causal optional local execution and send one `EARLY_ACTIVE_EFFECT_ALERT` containing only sanitized IDs, timestamps, observed state, maximum known exposure, and the exact Owner containment decision required.

This alert is an express exception to `NO_SHORT_PROGRESS_REPORTS`. It grants no provider mutation authority. Continue only disjoint read-only and independently authorized non-Netlify work until separately cleared.

## 4. Official Netlify facts controlling the RCA

At the 2026-08-08 documentation cutoff, Netlify's standard credit plans state:

```text
PERSONAL_MONTHLY_CREDITS = 1000
PRO_STARTING_MONTHLY_CREDITS = 3000
BILLABLE_PRODUCTION_DEPLOY_CREDITS = 15 each
DEPLOY_PREVIEW_DEPLOYMENT_CREDITS = 0
BRANCH_DEPLOY_DEPLOYMENT_CREDITS = 0
FAILED_DEPLOY_DEPLOYMENT_CREDITS = 0
ROLLBACK_TO_EXISTING_PRODUCTION_DEPLOY_CREDITS = 0
```

Therefore, under the current 15-credit rate:

```text
8 billable production deploys = 120 credits
93 billable production deploys = 1395 credits
94 billable production deploys = 1410 credits
1400 exact credits / 15 = non-integral
```

For each event, define:

```text
BILLABLE_PRODUCTION_DEPLOY =
  context_is_production
  AND deploy_completed_successfully
  AND (
    auto_publishing_was_not_locked_at_the_event
    OR published_at_is_present_under_a_locked_project
  )
  AND the exact contemporaneous provider pricing rule admits the event
```

Netlify's general rule bills a successful production deploy. Its locked-project special case states that when a project is pinned to an older production deploy, only production deploys actually published still cost 15 credits. Preserve successful/ready-but-unpublished rows and the exact lock state; do not universally discard them or universally charge them.

The Owner's approximate “eight deploys” and “about 1,400 deploy credits” do **not** yet reconcile as one complete population. Do not force them to match. Test whether:

- there were additional production publications across other team sites;
- one source event fanned out to multiple sites;
- the eight visible entries were waves, days, builds, or a filtered subset;
- the windows or timezones differ;
- the 1,400 figure was rounded;
- another meter was included;
- the plan or historical rate differed at the event cutoff; or
- Netlify's meter and deploy ledger disagree.

Use the exact rate, plan, publication lock, and provider rule effective at each event. If the complete team-wide billable-production-deploy ledger still cannot explain the provider meter, preserve the mismatch for a Netlify billing-support case; do not relabel it an agent bug or provider bug without evidence.

Hosting an already-published site does not itself repeatedly consume “production deploy” credits. Serving traffic, functions, AI inference, bandwidth, and web requests are separately metered. A production-deploy charge therefore points to a discrete production-deploy event satisfying the contemporaneous billing rule, not the mere fact that the site stayed hosted.

Officially documented trigger surfaces include Git pushes to a production branch, CLI production deployment, API/MCP deployment, UI/manual actions, build-hook POSTs, CMS/Zapier/other automation, manual uploads, and several Netlify sites reacting to one repository change. Agent Runner file-changing work commonly creates Deploy Previews; those do not consume the 15-credit production-deploy meter, though they may consume other meters.

## 5. Historical antecedents are hypotheses, not conclusions

Netlify's own documentation and support history establish several real precedents:

1. Duplicate Git-provider webhook/notification deliveries—documented particularly in GitLab-linked cases—can cause two builds for the same commit, including after link/relink operations.
2. In a monorepo, root changes can trigger every connected site unless exact site-specific change gating is configured.
3. One Git push can be accompanied by a separate CLI/API/MCP production path, producing two independent publication intents.
4. Repeated manual uploads can publish byte-identical artifacts; publication is not inherently content-idempotent.
5. Each **accepted** build-hook POST is an independent trigger request; when the account/project and builds are active, it can start a new build/deploy. Stopped builds block the build-hook build and paused accounts pause deploys. A custom `ignore` command does not cancel a build-hook-triggered build.
6. A deploy-success or schedule path that indirectly calls a build hook can amplify or loop. This is a technical inference to test, not an official finding about this account.
7. An ambiguous response followed by blind retry can produce multiple provider-side publications for one logical release.

None of these antecedents establishes this incident's root cause. The deploy IDs, site IDs, commit/artifact identities, trigger metadata, and timestamps must prove or falsify them.

## 6. Organized dual-lane long wave

```text
N0_IDENTICAL_ORDER_ADMISSION_AND_INCIDENT_CUTOFF
→ PARALLEL:
    G0_N1_TEAM_WIDE_PROVIDER_DEPLOY_AND_CREDIT_LEDGER
    A1_N1_SOURCE_GIT_AUTOMATION_AND_AGENT_EFFECT_FORENSICS
→ G0_N2_TRIGGER_TO_SITE_PUBLICATION_CAUSAL_GRAPH
→ A1_N2_INDEPENDENT_ATTRIBUTION_AND_FANOUT_RECONSTRUCTION
→ EACH_RECIPIENT_N3_EXACT_CREDIT_RECONCILIATION_AND_HYPOTHESIS_TESTS
→ EACH_RECIPIENT_N4_RESUME_HAZARD_AND_FUTURE_GOVERNOR_ASSESSMENT
→ TWO_INDEPENDENT_REPORTS_TO_OWNER
→ EXTERNAL_OWNER_FAN_IN_REQUIRED
```

G0 and A1 may share immutable raw evidence references, but neither may copy the other's conclusion or treat it as proof. Each report must state what that recipient independently proved, what it inferred, and what it could not access.

Neither recipient waits idly on the other. Continue every disjoint non-Netlify work cone. Do not send PEACH, automatic wake, or cross-agent “safe to deploy” authority from this mission.

## 7. N0 — admission, scope, and exact incident windows

At one observation cutoff, each recipient shall bind:

1. these exact bytes, digest, authenticated provenance, and its own admission receipt;
2. Netlify team/account public identifier, plan class, billing-cycle boundaries, billing timezone if exposed, next billing-cycle reset/resume timestamp, current credit state, auto-recharge state as read-only evidence, and every project/site under the team;
3. the Owner-reported spike day from the daily credit chart and at least 24 hours before and after it;
4. the full current billing cycle, not merely the single visible day;
5. any earlier deployment day within the relevant engagement that could contribute to the same cycle;
6. deploy-record retention and the earliest still-queryable timestamp;
7. canonical repository/ref/worktree state, all remotes, deploy-connected or potentially deploy-connected refs, and current G0/A1 source pens;
8. all known site roles, including any portal/member/device/deletion/retention/support or successor sites; and
9. every prior G0/A1 receipt, invocation, schedule, queue, quarantine, deploy ID, and provider response related to Netlify.

Also reconcile credit **supply**, not only use:

```text
MONTHLY_PLAN_CREDIT_ALLOTMENT
CREDIT_BALANCE_AT_CYCLE_OPEN
CREDIT_PACKS_PROMOTIONS_OR_OTHER_CREDITS
AUTO_RECHARGE_PURCHASES_IF_ANY
PLAN_OR_CREDIT_TIER_CHANGES_IF_ANY
CREDITS_CONSUMED_BY_EACH_METER
CURRENT_REMAINING_OR_OVERAGE_DISPLAY
NEXT_BILLING_CYCLE_RESET_AT
TIME_TO_AUTOMATIC_PROJECT_RESUME
```

Personal's 1,000 monthly allotment and an approximate 1,400-credit observation are themselves unreconciled because Netlify normally pauses projects when available credits are exhausted. Do not assume 1,400 is exact spend or that monthly plan credits were the only available credit supply.

Normalize analysis timestamps to UTC and America/Detroit while preserving original timestamp, offset, and provider display timezone. Do not silently move events between billing days.

```text
PRIMARY_WINDOW = EXACT_CURRENT_BILLING_CYCLE
SPIKE_WINDOW = PROVIDER_IDENTIFIED_SPIKE_DAY_PLUS_OR_MINUS_24_HOURS
ENGAGEMENT_WINDOW = EARLIEST_RELEVANT_NETLIFY_EFFECT_TO_OBSERVATION_CUTOFF
WINDOW_UNAVAILABLE = EXPLICIT_EVIDENCE_GAP
```

## 8. G0 lane — team-wide provider and historical-effect ledger

G0 owns the team-wide provider reconciliation because it has historically operated or reconciled multiple Netlify site units. This responsibility does not grant a Netlify mutation pen.

### 8.1 Site and trigger topology

Enumerate every Netlify site/project on the team and record, without secrets:

- exact team ID, site ID, public site name, role, and current public origin;
- repository and production branch identity;
- base, package, publish, and configuration path;
- deploy contexts and branch-deploy policy;
- whether Git-based production enforcement is enabled;
- build status, auto-publish/locked state, and current published deploy ID;
- incoming build-hook count and a salted digest per hook, never the URL;
- outgoing deploy notifications or functions that can trigger other systems;
- Git-provider application/webhook identities and duplicate count where observable;
- CMS, Zapier, n8n, scheduler, CI, GitHub/GitLab workflow, Netlify Agent Runner, MCP, CLI, API, UI, or manual-upload trigger capability;
- opaque credential-holder references and executor roles, never values; and
- pending, enqueued, building, ready, published, canceled, failed, retrying, or unknown effects.

The site census is team-wide. A portal-only list is insufficient because the usage chart aggregates all team projects.

For API-backed census, follow documented pagination to exhaustion using Link headers or page metadata as actually exposed, and record page count, item count, cutoff, and any retention boundary. A first page is not a complete ledger. Fields not exposed by the current API/UI remain `NOT_EXPOSED`; do not infer CLI-versus-MCP-versus-UI provenance from undocumented metadata.

### 8.2 Production-deploy ledger

For every deploy record in the primary and engagement windows, capture:

```text
team_id
site_id + sanitized site role/name
deploy_id
build_id or NONE
context = production | deploy-preview | branch | other
state/status
draft flag if exposed
created_at + updated_at + published_at
auto_publish_or_lock_state_at_event
manual or source classification IF_EXPOSED
branch
full commit_ref or NONE
commit URL/provider identity if public
deploy title/message
trigger source and supporting evidence
artifact/source/config digest if recoverable
previous and next published deploy pointers
rollback/retry/duplicate linkage
production_deploy_credits_at_event_rate
```

Do not count a build queue row, preview, branch deploy, or failed deploy as billable. Do not universally exclude every unpublished production candidate: under the locked-project special case, a successful/ready candidate that remained unpublished is nonbillable, while the general unlocked rule bills successful production deploys. Bind the exact event-time lock state and `published_at` before classification. Do not count a zero-credit rollback as a new charged deploy unless provider evidence says a new billable production deploy actually occurred.

Preserve raw provider state and separately normalize it without collapsing meaningful distinctions:

```text
NO_REQUEST
SUBMISSION_OUTCOME_UNKNOWN
PROVIDER_DEPLOY_ID_OBSERVED
ENQUEUED
BUILDING_UPLOADING_OR_PROCESSING
READY_NOT_PUBLISHED
PUBLISHED_CURRENT_OR_HISTORICAL
TERMINAL_FAILED
CANCELED
SKIPPED
SUPERSEDED
```

Production context, ready state, publication, current-live pointer, and credit-bearing success are separate facts.

Cluster the ledger by:

- same site + same commit;
- same site + same artifact/config digest;
- same commit across multiple sites;
- same correlation/invocation ID;
- creation times within 5, 30, and 120 seconds;
- publish times within the same release window;
- manual/API/CLI/MCP versus Git-triggered path; and
- first attempt, retry, restore, or unexplained duplicate.

### 8.3 Historical G0 effect audit

Search G0's durable receipts, sanitized command evidence, release scripts, schedules, supervisors, quarantines, and source for every Netlify-capable action. Start with filename-only or key-name-only discovery such as `rg -l`, `rg --files-with-matches`, or `rg --files` over tracked source and known nonsecret manifests. Never print matching lines from `.env*`, shell history, logs, caches, provider state, credential stores, or unknown files. Historical command/log evidence must pass through a non-model-visible redactor that emits only timestamp, command verb, sanitized target, result class, and opaque correlation ID before agent inspection. A literal credential-name hit is not permission to view its line or value. Search semantically and literally for at least:

```text
netlify deploy
--prod
netlify api
/api/v1/sites/
/builds
/deploys
build hook / build_hooks
NETLIFY_SITE_ID
NETLIFY_AUTH_TOKEN (name only; never value)
trigger deploy
retry
restore / rollback / publish / promote
deploy-succeeded / deploy-failed
schedule / cron
MCP Netlify calls
```

Bind each located action to a provider deploy ID where possible. An invocation without a provider deploy is not a production publication. A provider deploy without a known local invocation remains provider-ledger truth with source attribution unresolved.

G0 must explicitly answer whether prior portal/member/device/deletion/retention release attempts multiplied one logical mutation into several sites, whether retries were blind or reconciled, and whether a single repository/ref event triggered more than one publisher path.

## 9. A1 lane — source, Git, automation, and A1-effect forensics

A1 owns the independent UI/release-source causal audit. This responsibility does not reactivate A1's Netlify release pen.

### 9.1 Source and configuration audit

Inspect the current canonical source, A1 frozen lineage, noncanonical joined candidate, release-operator package, CI/workflow definitions, package scripts, Netlify configuration, monorepo structure, ignore commands, hooks, generated release scripts, and local tool histories that are safe to inspect. The filename-only and non-model-visible redaction law in §8.3 applies equally to A1; never inspect raw history/log lines merely to establish attribution.

Determine:

- which refs and commits were pushed or proposed during the incident window;
- whether the production branch received iterative commits rather than one release commit;
- whether one push could fan out to multiple sites;
- whether site-specific base/package/ignore configuration correctly limited affected sites;
- whether the `ignore` command used Netlify's documented exit semantics and whether it was irrelevant to build-hook-triggered events;
- whether any source, CI, schedule, event handler, release receipt, or agent instruction called Git push and then separately called CLI/API/MCP production deployment;
- whether any retry loop treated an ambiguous response as failure;
- whether deploy-success, webhook, callback, or scheduled logic could re-enter a build/deploy path;
- whether identical source/artifact bytes were submitted more than once;
- whether a preview or branch deploy was mistaken for a charged production deploy; and
- whether A1's dependency-tree reconstruction or guard work changed deploy behavior, build identity, or only local environment state.

Do not conflate A1's prior `A1_ATTRIBUTABLE_SOURCE_REGRESSION_COUNT=0` with `A1_OPERATIONAL_CAUSALITY=NONE`. Source correctness and operational trigger causality are different axes.

### 9.2 A1 effect attribution

List every A1-issued Git push, Netlify command, MCP/API call, UI request, preview request, release receipt, retry, or trigger-capable operation in the engagement window. For each:

- prove the exact timestamp, command/effect type, target ref/site, correlation key, source commit/tree, and result;
- match it to zero, one, or multiple provider deploy IDs;
- classify whether it caused a charged production publication, a zero-credit preview/branch deploy, a failed/unpublished attempt, or no provider effect; and
- state confidence and contrary evidence.

If A1 did not have access to provider-wide records, it must still produce a complete local effect ledger and clearly mark provider matching as unavailable. It must not infer that G0 caused unmatched deployments merely because A1 cannot see them.

### 9.3 Independent fan-out model

Using the site topology and source evidence available to A1, independently compute the possible amplification factor for each source mutation:

```text
logical_source_or_release_events
× duplicate_trigger_paths
× affected_or_accidentally_connected_sites
× retry_or_replay_factor
= candidate_successful_production_publications
```

Compare the modeled count with actual deploy IDs. A plausible multiplication is not proof unless each term is supported by event evidence.

## 10. Required causal tests and falsifiers

Each recipient shall test, rather than merely list, these hypotheses:

| ID | Hypothesis | Evidence that supports it | Evidence that falsifies or narrows it |
|---|---|---|---|
| H1 | Iterative commits reached a production branch | distinct commit SHAs, each followed by production deploy | no relevant production-branch pushes or deploys not Git-sourced |
| H2 | One monorepo change fanned out to multiple sites | same commit/time across site IDs; root/base triggers all | site-specific change gates and only one site deploy |
| H3 | Duplicate Git-provider webhooks fired | duplicate hook identities/events or near-simultaneous same-site/same-commit builds | single hook/event and independent second source |
| H4 | Git plus CLI/API/MCP/UI caused double publication | one Git deploy and one manual/API deploy for same artifact | all records share one source path |
| H5 | Build-hook or deploy-notification loop amplified | repeating causal IDs/timing from callback to hook | no hook path or no recurrent event edge |
| H6 | Blind retry after ambiguous response duplicated a success | retry record before provider reconciliation; same artifact published twice | no retry or original proven terminal first |
| H7 | Multiple G0/A1 executors raced | overlapping pens/timestamps/targets and separate invocations | one exclusive executor and one invocation |
| H8 | Visible “deploys” were previews/branches or locked-unpublished candidates and not the charged meter | context, lock/publication state, and usage rule prove zero deploy credits | event satisfies `BILLABLE_PRODUCTION_DEPLOY` |
| H9 | Account-wide site population or time window explains mismatch | complete team ledger reconciles meter | complete same-window ledger still differs |
| H10 | Provider billing/ledger discrepancy remains | complete retained ledger × exact rate differs from meter | exact equality after window/rate correction |

For every hypothesis report `PROVEN`, `SUPPORTED_NOT_PROVEN`, `FALSIFIED`, `NOT_APPLICABLE`, or `UNTESTABLE_EVIDENCE_MISSING`. Do not choose a primary root cause until the event graph explains the charged publications, not merely some builds.

## 11. Exact credit reconciliation

At the event-specific rate, calculate separately:

```text
BILLABLE_PRODUCTION_DEPLOY_COUNT
SUCCESSFUL_PRODUCTION_DEPLOY_COUNT
SUCCESSFUL_READY_BUT_UNPUBLISHED_PRODUCTION_COUNT
EXPECTED_PRODUCTION_DEPLOY_CREDITS
PROVIDER_REPORTED_PRODUCTION_DEPLOY_CREDITS
DELTA
FAILED_DEPLOY_COUNT
PREVIEW_DEPLOY_COUNT
BRANCH_DEPLOY_COUNT
ROLLBACK_COUNT
OTHER_METER_CREDITS
TOTAL_TEAM_CREDITS
```

The primary equality is:

```text
EXPECTED_PRODUCTION_DEPLOY_CREDITS
  = SUM(BILLABLE_PRODUCTION_DEPLOY × event-specific production-deploy rate)
```

If the provider reports only a rounded chart value, preserve its precision limitation. If the event count is not integral under the displayed credit amount, set:

```text
ACCOUNTING_RECONCILIATION = METER_WINDOW_RATE_OR_PRECISION_MISMATCH
```

and continue to exact deploy records. Do not manufacture a fractional deploy.

Reconcile one-to-one:

```text
billable deploy ID
→ site
→ source commit/artifact
→ trigger event
→ executor or automation
→ logical release intent
```

Any unbound edge remains `UNKNOWN`, with the exact missing record and acquisition route named.

## 12. Resume-hazard inventory

Before either report closes, enumerate every action that could execute or re-execute when credits are replenished or projects resume:

- queued/pending builds or deploys;
- unconsumed webhook deliveries;
- repeated CI jobs or scheduled workflows;
- build hooks called by recurring systems;
- deploy-success callbacks capable of re-entry;
- a production branch containing unreleased commits;
- auto-publish or unlocked publication state;
- multiple sites watching the same root/ref;
- retained CLI/API/MCP publisher credentials or linked automation;
- ambiguous prior deploy attempts eligible for retry;
- Agent Runner tasks or background jobs; and
- another agent's PREPARED, IN_FLIGHT, UNKNOWN, or standing release pen.

For each, report:

```text
resume_hazard_id
target sites/refs
trigger
current provider state
automatic-on-credit-resume = true | false | unknown
maximum possible production publications = integer | UNBOUNDED_RECURRING | UNKNOWN_NOT_SAFELY_BOUND
maximum current-rate deploy credits = integer | UNBOUNDED_RECURRING | UNKNOWN_NOT_SAFELY_BOUND
safe neutralization proposal
mutation required = true | false
```

Except for the narrow already-running local-process containment authorized by §3.3, do not neutralize provider-side or dormant trigger-topology hazards under this order. This inventory is a mandatory predecessor to the Owner purchasing credits.

## 13. Future bounded release governor — design now, do not activate

Both recipients shall assess this policy against discovered source/provider reality and return any exact incompatibility. It becomes executable only through a separate Owner successor after the two reports are fanned in.

### 13.1 Release unit and executor

```text
ONE_LOGICAL_RELEASE_EPOCH
→ ONE_IMMUTABLE_SOURCE_COMMIT_CONFIG_EPOCH_AND_OPTIONAL_LOCAL_CANDIDATE_ARTIFACT
→ ONE_EXACT_CHANGED_REQUIRED_SITE_SET
→ ONE_EXCLUSIVE_PRODUCTION_EXECUTOR
→ AT_MOST_ONE_INTENTIONAL_PRODUCTION_TRIGGER_EFFECT_PER_REQUIRED_SITE
→ EXPECT_EXACTLY_ONE_BILLABLE_PROVIDER_DEPLOY_PER_REQUIRED_SITE
```

“Deploy once” means one intentional production trigger/ref-move effect per genuinely changed required site in the immutable release epoch—not one per code edit, test, agent, retry, webhook, or observation. The expected provider result is one billable deploy per site. If only one UI site changed, the normal current-rate **production-deploy meter only** budget is therefore 15 credits. If four independently deployed sites genuinely changed, that meter's expected budget is 60 credits. A four-site fan-out is not automatically wrong, but it must be intentional, predeclared, and correlated to four required source/config epochs.

An Owner-side mutex cannot guarantee that Netlify or a Git provider will emit only one provider deploy record after one intentional trigger; official support history documents duplicate provider notifications. If one intentional trigger produces more than one matching provider deploy, set `DUPLICATE_PROVIDER_EFFECT_BREACH`, halt further triggers, and reconcile. Evaluate an exact target-side publication gate—such as locked auto-publishing followed by one explicit publish—only when compatibility and event-time billing behavior are proven. Otherwise quantify and disclose the finite residual provider-duplication risk for Owner admission; never disguise it as a guaranteed one-and-only-one outcome.

### 13.2 Preconditions for any future production publication

```text
DEPLOY_ALLOWED =
  exact release epoch and manifest admitted
  AND exact current provider rate bound
  AND exact changed required site set proven
  AND immutable source commit/tree plus effective build/configuration epoch bound
  AND local candidate artifact digest bound when one exists before submission
  AND local build/unit/browser/guard gates green
  AND any necessary single preview externally accepted
  AND no pending, in-flight, or unknown deployment exists
  AND trigger fan-out and queues reread immediately before release
  AND one executor holds an external target-enforced production pen
  AND all other Git/CLI/API/MCP/UI/hook publishers are fenced
  AND production-deploy-meter reservation = rate × required site count
  AND incremental release-wave meters through a declared acceptance-window end are bound
  AND the finite account-level exposure ceiling is bound
  AND a post-release monthly operations budget and alert/incident policy are admitted
  AND all reservations are within a fresh Owner-approved release budget
  AND exact rollback pointers are bound
```

For an enforced Git-build workflow, the final framework/function/edge artifact may not exist until after the single ref push and provider build. Do not make a pre-submit final-artifact digest an impossible predicate. Bind the immutable source/config release key before the effect; bind a local candidate-artifact digest if one exists; then bind the provider deploy/file-manifest evidence after creation where the provider exposes it.

Default deny a second intentional trigger effect for the same site + source/config release key, and additionally for the same final artifact where known. A second intentional trigger requires a new immutable revision, a proven release-critical defect or exact target mismatch, a fresh effect receipt, and a fresh budget. Observing, testing, or “making sure” is not a reason to resubmit identical bytes.

`MAX_INCREMENTAL_RELEASE_WAVE_NETLIFY_CREDITS_BY_METER` shall bind finite budgets for agent/release-caused production deploys, build/preview/functions compute, acceptance-test web requests and bandwidth, and AI inference from release admission through a declared `RELEASE_ACCEPTANCE_WINDOW_END`. An unbounded or unknown release-caused meter blocks the release. The `15 × required site count` formula covers only the expected production-deploy meter.

Ordinary public traffic after acceptance is governed by a separately admitted `POST_RELEASE_MONTHLY_OPERATIONS_BUDGET`, auto-recharge disposition, finite account-available-credit ceiling, Owner-selected reserve/alert/stop thresholds, and incident route. It is not falsely represented as a deterministic per-request release bound. A meter with neither a finite release-action budget nor a finite account-level Owner ceiling blocks release.

The future controller must use a durable account-wide production mutex plus a durable per-site/context lease shared across every admitted executor. An in-memory flag is insufficient. Lease expiry forces provider reconciliation and never grants retry authority. Once any deploy-creating request may have crossed the provider boundary, its state is `UNKNOWN_QUARANTINED` until read-only reconciliation proves a unique terminal provider result.

### 13.3 Trigger controls to evaluate

The recommended post-RCA control set is:

1. Local build and browser testing for iterative work.
2. A release-only production branch; incremental development commits do not land there.
3. Netlify **Enforce Git-based deployments** where compatible, preventing CLI/MCP/API production publication while allowing nonproduction contexts.
4. One exclusive release executor, one single-flight correlation key, and content-digest deduplication across G0, A1, CI, and Netlify.
5. Stopped builds or an equivalent provider-native circuit breaker during development/incident containment, activated only in a JIT release window.
6. Because stopped builds still allow a locally built manual CLI/API deploy, pair that circuit breaker with Git enforcement and removal/fencing of manual production capability.
7. Site-specific monorepo base directories and custom `ignore`/change gates so unrelated changes do not trigger every site. A package directory helps locate site/config files but does not by itself prove change gating. Do not rely on `ignore` for build-hook events.
8. Remove or disable duplicate/unnecessary Git webhooks, build hooks, schedules, and deploy-notification feedback paths after they are proven and a separate mutation order is admitted.
9. At most one Deploy Preview/branch deploy per release epoch when external Netlify evidence is actually needed. It is zero production-deployment credits, but may consume compute, requests, bandwidth, or inference.
10. Never run Git continuous production deployment and a separate manual CLI/API/MCP production publication for the same release.
11. Timeout or ambiguous response means `UNKNOWN`: reconcile deploy IDs and current published pointer before any new attempt. No blind retry.
12. On a bad successful release, prefer the exact prebound rollback to an existing production deploy; current Netlify guidance says that rollback costs zero production-deploy credits.
13. Auto recharge remains off until the governor has passed one bounded release and the Owner separately chooses otherwise.
14. Netlify 50/75/100-percent notifications are alerts, not the primary guardrail.

For a future Git-triggered release using stopped builds as the circuit breaker, the JIT order is: activate builds; verify exact target/ref/queue state without moving the ref; perform one expected-preimage release ref move; reconcile the unique deploy set to terminal; then stop builds again. Relinking a repository is not activation and remains prohibited because it can reactivate builds and change trigger topology.

### 13.4 Proposed machine-enforced limits

Each report shall propose exact implementation locations for:

```text
RELEASE_EPOCH_ID
SOURCE_COMMIT_TREE_DIGEST
EFFECTIVE_BUILD_CONFIG_VERSION_EPOCH_PER_SITE
OPTIONAL_LOCAL_CANDIDATE_ARTIFACT_DIGEST_PER_SITE
POST_CREATION_PROVIDER_ARTIFACT_OR_FILE_MANIFEST_DIGEST_IF_EXPOSED
CHANGED_REQUIRED_SITE_SET
EXPECTED_TRIGGER_FANOUT
MAX_INTENTIONAL_PRODUCTION_TRIGGER_EFFECTS
EXPECTED_BILLABLE_PROVIDER_DEPLOYS
MAX_PRODUCTION_DEPLOY_METER_CREDITS
MAX_INCREMENTAL_RELEASE_WAVE_NETLIFY_CREDITS_BY_METER
RELEASE_ACCEPTANCE_WINDOW_END
POST_RELEASE_MONTHLY_OPERATIONS_BUDGET
AUTO_RECHARGE_DISPOSITION
OPERATIONS_RESERVE_ALERT_STOP_AND_INCIDENT_POLICY
SINGLE_EXTERNAL_EXECUTOR_ID
NO_OPEN_PENDING_OR_UNKNOWN_DEPLOY
SOURCE_CONFIG_RELEASE_KEY_ALREADY_ATTEMPTED_OR_PUBLISHED_CHECK
PROVIDER_PUBLISHED_POINTER_PREIMAGE
ROLLBACK_DEPLOY_ID
```

Define the **pre-submit Owner-controlled** dedupe identity over the exact source/config release, not merely the Git commit:

```text
SOURCE_RELEASE_DIGEST = SHA256(
  site_id || canonical_tree || dependency_lock || build_config ||
  framework_and_plugin_versions || opaque_effective_environment_version)

OPTIONAL_LOCAL_CANDIDATE_ARTIFACT_DIGEST = SHA256(sorted(
  relative_path || file_mode || symlink_target || byte_digest ||
  function_bundle_digests || edge_bundle_digests || headers_redirects_manifest))

PRE_SUBMIT_PRODUCTION_RELEASE_KEY = SHA256(
  site_id || production_context || SOURCE_RELEASE_DIGEST ||
  opaque_effective_config_fingerprint)
```

Secret values remain hidden behind opaque configuration-version fingerprints. The optional local artifact digest is additional evidence, not a universal Git-workflow predecessor. After provider creation, bind the unique deploy's provider file/artifact manifest where exposed. Do not assume Netlify provides a native deploy idempotency key or an economically idempotent content-dedupe guarantee; the Owner-controlled ledger, mutex, lease, and release key must prevent duplication before the provider call.

The proposed future release state machine is:

```text
PREPARED
→ OWNER_BUDGET_AND_RELEASE_AUTHORITY_CURRENT
→ AUTHORIZED_SINGLE_FLIGHT
→ SUBMITTING
→ PROVIDER_DEPLOY_SET_RECONCILED
→ EXACT_EXPECTED_PROVIDER_DEPLOY_ID_SET_OBSERVED
→ PUBLISHED_AND_EXTERNALLY_VERIFIED
   | FAILED_TERMINAL
   | UNKNOWN_QUARANTINED
   | DUPLICATE_EFFECT_ABORT
```

At reconciliation, the only advancing result is exactly one matching production deploy ID for each declared required site and zero matching IDs for every undeclared site. Zero IDs overall, a missing required-site ID, or an unresolved extra ID is `UNKNOWN_QUARANTINED`; more than one matching ID for any site or any proven undeclared production deploy is `DUPLICATE_EFFECT_ABORT`. No `UNKNOWN_QUARANTINED` transition authorizes another submission.

Design the guard so a local source mutation cannot itself invoke a provider deploy. The guard must run before any deploy-connected ref movement or external publication call. A receipt that is created after the provider call is not a preventive control.

## 14. Earliest exact Owner action

At admission, no payment, plan, credit, login, MFA, or deployment action is requested. The Owner has explicitly deferred the Pro upgrade.

If provider-wide read-only data cannot be obtained safely, surface **one** early, nonterminal, exact request for Owner-exported evidence. It may request only:

- sanitized screenshots or a provider-supported export, where one is actually offered, from `Usage & billing → Account usage insights → Credits` covering the full billing cycle and daily feature breakdown;
- sanitized screenshots/copied table rows from each site's Deploys view, or sanitized JSON from a documented read-only `GET` path if safely available, filtered to the exact incident window and `production`, including successful/ready rows, `published_at`, and the event-time auto-publish/lock state;
- the site list and visible project names/IDs; or
- an existing audit-log export if already available on the current plan.

State the exact missing fields, dates, timezone, and safe redactions. Do not ask for credentials, tokens, hook URLs, cookies, payment data, or a plan upgrade to gain audit features. Continue every independent forensic and non-Netlify work cone while waiting.

If `NEXT_BILLING_CYCLE_RESET_AT` could occur before external fan-in and a credible scheduled, queued, or recurring trigger remains, first preserve the read-only topology snapshot, then issue the §3.5 `EARLY_ACTIVE_EFFECT_ALERT` with one exact provider-hosted containment action or narrowly scoped corrective-authority request. Do not mutate unilaterally and do not ask the Owner to add credits. The alert must distinguish documented automatic project resume from the still-unknown question of whether a particular old queued attempt will resume.

The recipients may not tell the Owner it is safe to purchase credits. They may recommend a disposition, but the machine state remains:

```text
NETLIFY_SAFE_TO_PURCHASE_CREDITS = false_pending_external_owner_fan_in
```

## 15. Required independent report packages

### 15.1 G0 package

G0 shall seal, in a durable local control path and a sanitized handoff path:

```text
G0_NETLIFY_TEAM_WIDE_DEPLOY_LEDGER.v1.json
G0_NETLIFY_PRODUCTION_CREDIT_RECONCILIATION.v1.json
G0_NETLIFY_TRIGGER_TO_PUBLICATION_CAUSAL_GRAPH.v1.json
G0_NETLIFY_RESUME_HAZARD_REGISTER.v1.json
G0_NETLIFY_RCA_AND_RELEASE_GOVERNOR_RECOMMENDATION.v1.json
G0_NETLIFY_READ_ONLY_RCA_TERMINAL.v1.json
```

### 15.2 A1 package

A1 shall seal, in a durable local control path and a sanitized handoff path:

```text
A1_NETLIFY_SOURCE_GIT_AND_AUTOMATION_EFFECT_LEDGER.v1.json
A1_NETLIFY_SITE_FANOUT_AND_DUPLICATE_TRIGGER_ANALYSIS.v1.json
A1_NETLIFY_INDEPENDENT_CREDIT_RECONCILIATION.v1.json
A1_NETLIFY_RESUME_HAZARD_REGISTER.v1.json
A1_NETLIFY_RCA_AND_RELEASE_GOVERNOR_RECOMMENDATION.v1.json
A1_NETLIFY_READ_ONLY_RCA_TERMINAL.v1.json
```

Every artifact must contain schema version, mission/order digest, observation cutoff, evidence inputs with digests, sanitized fields, confidence, contradictions, missing evidence, and no secret values.

## 16. Report-once schema

Each recipient reports once at its truthful terminal with:

```text
MISSION_ID
RECIPIENT = G0 | A1
ORDER_SHA256
OBSERVATION_CUTOFF
RCA_TERMINAL = READ_ONLY_RCA_COMPLETE | PARKED_EXACT_OWNER_READ_ONLY_EXPORT | HARD_SAFETY_ABORT
OVERALL_INCIDENT_RESOLVED = false
INCIDENT_CAUSAL_CLEARANCE = NOT_GRANTED_BY_RECIPIENT_TERMINAL

CURRENT_PLAN_AND_BILLING_WINDOW
MONTHLY_PLAN_CREDIT_ALLOTMENT
CREDIT_SUPPLY_LEDGER
NEXT_BILLING_CYCLE_RESET_AT
TIME_TO_AUTOMATIC_PROJECT_RESUME
PROVIDER_REPORTED_PRODUCTION_DEPLOY_CREDITS
BILLABLE_PRODUCTION_DEPLOY_COUNT
SUCCESSFUL_PRODUCTION_DEPLOY_COUNT
SUCCESSFUL_READY_BUT_UNPUBLISHED_PRODUCTION_COUNT
EXPECTED_PRODUCTION_DEPLOY_CREDITS
ACCOUNTING_DELTA
ACCOUNTING_RECONCILIATION

TOTAL_TEAM_SITE_COUNT
INCIDENT_SITE_COUNT
PRODUCTION_DEPLOY_IDS_BOUND
UNBOUND_PRODUCTION_DEPLOY_COUNT
DUPLICATE_SAME_SITE_COMMIT_COUNT
DUPLICATE_SAME_SITE_ARTIFACT_COUNT
MULTI_SITE_SAME_COMMIT_CLUSTERS

PRIMARY_ROOT_CAUSE
PRIMARY_ROOT_CAUSE_CONFIDENCE = PROVEN | PARTIAL | UNPROVEN
CONTRIBUTING_FACTORS
FALSIFIED_HYPOTHESES
UNRESOLVED_HYPOTHESES
FINAL_EXCLUSIVE_BILLABLE_DEPLOY_ATTRIBUTION = {
  G0_DIRECT,
  A1_DIRECT,
  AUTOMATION_ONLY,
  EXTERNAL_HUMAN_OR_OTHER,
  UNKNOWN
}
INITIATING_ACTOR_OR_EVENT_BY_DEPLOY_ID
IMMEDIATE_TRIGGER_CHANNEL_BY_DEPLOY_ID

PENDING_OR_RESUMABLE_DEPLOY_HAZARD_COUNT
MAXIMUM_PUBLICATIONS_ON_CREDIT_RESUME = integer | UNBOUNDED_RECURRING | UNKNOWN_NOT_SAFELY_BOUND
MAXIMUM_CURRENT_RATE_CREDITS_ON_RESUME = integer | UNBOUNDED_RECURRING | UNKNOWN_NOT_SAFELY_BOUND
SAFE_NEUTRALIZATION_PLAN_NOT_APPLIED

RECOMMENDED_SINGLE_PRODUCTION_EXECUTOR
RECOMMENDED_TRIGGER_TOPOLOGY
RECOMMENDED_SITE_CHANGE_GATES
RECOMMENDED_FIRST_RELEASE_SITE_SET
RECOMMENDED_FIRST_RELEASE_PRODUCTION_DEPLOY_METER_CREDIT_MAXIMUM
RECOMMENDED_FIRST_RELEASE_INCREMENTAL_NETLIFY_CREDITS_BY_METER
RECOMMENDED_RELEASE_ACCEPTANCE_WINDOW_END
RECOMMENDED_POST_RELEASE_MONTHLY_OPERATIONS_BUDGET_AND_ALERT_POLICY
RELEASE_GOVERNOR_IMPLEMENTATION_LOCATIONS

NETLIFY_EXTERNAL_MUTATION_OR_CREDIT_BEARING_EFFECT_COUNT_UNDER_THIS_ORDER = 0
NETLIFY_READ_ONLY_PROVIDER_QUERY_COUNT
NETLIFY_READ_ONLY_QUERY_ENDPOINT_CLASSES
LIVE_DEPLOYED_ORIGIN_REQUEST_COUNT = 0
NETLIFY_PRODUCTION_DEPLOY_COUNT_UNDER_THIS_ORDER = 0
NETLIFY_PREVIEW_DEPLOY_COUNT_UNDER_THIS_ORDER = 0
NETLIFY_PROVIDER_SETTING_MUTATION_COUNT_UNDER_THIS_ORDER = 0
GIT_PUSH_TO_NETLIFY_CONNECTED_OR_UNKNOWN_REF_COUNT = 0
CREDIT_PLAN_PAYMENT_OR_RECHARGE_EFFECT_COUNT = 0
NO_SECRET_OR_PAYMENT_MATERIAL_ENTERED_AGENT_CONTEXT

G0_NON_NETLIFY_WORK_DISPOSITION
A1_LOCAL_NON_NETLIFY_WORK_DISPOSITION
NETLIFY_SAFE_TO_PURCHASE_CREDITS = false_pending_external_owner_fan_in
NEXT_EXACT_OWNER_OR_FAN_IN_ACTION
ARTIFACT_PATHS_AND_SHA256
```

The five mutually exclusive `FINAL_EXCLUSIVE_BILLABLE_DEPLOY_ATTRIBUTION` values must sum exactly to the billable production-deploy count. Record the initiating actor/event and immediate trigger channel separately; causal-chain overlap never increases the deploy count. Do not double-count a Git event and the automation that relayed it as two deploys unless two billable deploy IDs exist.

## 17. Stop law

Neither recipient stops at inventory, first suspicious hook, eight visible rows, a plausible multiplication, a source search hit, a single site ledger, or a draft governor. Continue until the full accessible window is reconciled and every finite read-only route is exhausted.

Lawful report terminals are only:

1. `READ_ONLY_RCA_COMPLETE`: the recipient completed its **assigned lane**, sealed the exact evidence package, and reported uncertainty honestly. This never clears credit purchase, project resume, or deploy. G0 may use it only with a complete team-wide provider ledger for the retained billing window or an exact provider-retention/billing-discrepancy packet. If an Owner export could fill an indispensable provider gap, G0 must use `PARKED_EXACT_OWNER_READ_ONLY_EXPORT`. A1 may complete its source-local lane with provider matching unavailable but may not claim a team-wide cause;
2. `PARKED_EXACT_OWNER_READ_ONLY_EXPORT`: the precise provider export is indispensable, all independent work is complete, and the single request in §14 is fully materialized; or
3. `HARD_SAFETY_ABORT`: a secret-exposure, evidence-corruption, or active external-effect hazard makes continued read-only work unsafe.

No progress recap, generic coordination request, credit request, plan-upgrade request, or “run a deploy to test the theory” is a lawful terminal. A live test deploy is specifically prohibited.

After reporting, retain evidence immutably. Do not auto-resume Netlify, do not send a deploy PEACH, and do not consume a later credit replenishment event without a new exact Owner successor.

## 18. External fan-in and future credit-clearance predicate

The Owner will return both independent terminal reports for external comparison. Until that comparison and a separate corrective order complete:

```text
NETLIFY_SAFE_TO_PURCHASE_CREDITS = false
NETLIFY_SAFE_TO_RESUME_PROJECTS = false
NETLIFY_SAFE_TO_DEPLOY = false
```

The future clearance may become true only when all are evidenced:

```text
G0_AND_A1_RCA_REPORTS_ADMITTED
AND TEAM_WIDE_CREDIT_LEDGER_RECONCILED_OR_EXACT_PROVIDER_BILLING_CASE_PREPARED
AND ROOT_CAUSE_PROVEN_OR_RESIDUAL_RISK_FINITE_AND_FAIL_CLOSED
AND ALL_PENDING_ENQUEUED_UNKNOWN_OR_AUTO_RESUME_HAZARDS_TERMINAL_OR_FENCED
AND EVERY_UNBOUNDED_RECURRING_OR_UNKNOWN_NOT_SAFELY_BOUND_RESUME_HAZARD_FENCED
AND DUPLICATE_TRIGGER_AND_MULTI_EXECUTOR_CORRECTION_PLAN_APPROVED
AND ONE_PRODUCTION_EXECUTOR_AND_ONE_TRIGGER_PATH_SELECTED
AND PREVENTIVE_RELEASE_GOVERNOR_IMPLEMENTED_AND_TESTED_WITHOUT_A_PRODUCTION_DEPLOY
AND EXACT_NEXT_RELEASE_SITE_SET_ARTIFACTS_AND_CREDIT_MAXIMUM_BOUND
AND OWNER_SEPARATELY_APPROVES_PLAN_OR_CREDIT_PURCHASE
```

The later recovery sequence must be ordered:

```text
APPLY_AND_VERIFY_APPROVED_TRIGGER_CONTROLS_WHILE_ACCOUNT_REMAINS_PAUSED
→ PROVE_ZERO_ACTIVE_ENQUEUED_PENDING_OR_UNKNOWN_DEPLOY_EFFECTS
→ OWNER_RESTORES_CREDITS_OR_CHANGES_PLAN_IN_PROVIDER_HOSTED_UI
→ QUIET_OBSERVATION_WINDOW_WITH_ZERO_UNDECLARED_NEW_DEPLOY_IDS
→ OPEN_ONE_JIT_SINGLE_EXECUTOR_RELEASE_WINDOW
→ PUBLISH_SERIALIZED_DECLARED_SITE_SET_AT_MOST_ONCE_PER_SITE
→ CLOSE_RELEASE_WINDOW_AND_RECONCILE_EXACT_CREDITS
```

If any undeclared deploy ID appears during the quiet window or release, stop further submissions, preserve the provider state, and re-enter incident reconciliation. Credit restoration alone never releases a deployment effect.

This work order deliberately does not grant the corrective Netlify-setting mutations or the eventual deployment. Those actions will be scoped from the evidence rather than guessed in advance.

## 19. Official references

- Netlify credit rates and production-deploy treatment: <https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/>
- Credit-plan details: <https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/>
- Team-wide usage and daily feature breakdown: <https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/monitor-usage-for-credit-based-plans/>
- Paused projects, automatic next-cycle resume, and credit-restoration paths: <https://docs.netlify.com/manage/accounts-and-billing/billing/resume-paused-projects/>
- Production deploys and trigger surfaces: <https://docs.netlify.com/deploy/deploy-types/production-deploy/> and <https://docs.netlify.com/deploy/create-deploys/>
- Documented read-only API access and pagination: <https://docs.netlify.com/api-and-cli-guides/api-guides/get-started-with-api/>
- Build hooks: <https://docs.netlify.com/build/configure-builds/build-hooks/>
- Ignore-build limitation: <https://docs.netlify.com/build/configure-builds/ignore-builds/>
- Monorepo fan-out and site-specific configuration: <https://docs.netlify.com/build/configure-builds/monorepos/>
- Stop/activate builds and the manual-deploy limitation: <https://docs.netlify.com/build/configure-builds/stop-or-activate-builds/>
- Enforce Git-based production deployments: <https://docs.netlify.com/build/git-workflows/overview/>
- Manage/filter deploy records: <https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/>
- Duplicate-webhook precedent: <https://answers.netlify.com/t/double-deploy-at-same-commit/110162>
- One repository notifying multiple connected Netlify sites: <https://answers.netlify.com/t/duplicated-deploys-and-duplicated-webhooks/23526>
- CLI manual-deploy/build behavior despite Stopped Builds (not proof of a Git-plus-manual duplicate): <https://answers.netlify.com/t/netlify-building-my-site-after-manual-deploy-w-stopped-builds/150865>

## 20. Closing directive

Admit this exact order independently at G0 and A1. Freeze only the Netlify and deploy-connected-ref effect cones. Continue the blockchain/backend and local UI work in parallel. Reconstruct every billable production deploy without generating a new one. Return two evidence-bound reports once. The Owner will fan them in before purchasing the Pro credit allotment or authorizing a corrective configuration change or legitimate bounded release.
