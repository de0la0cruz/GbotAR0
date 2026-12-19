# OWNER → A1 UI Design Finish, Evidence Closure, and Source-Port Work Order v1

**Issued:** 2026-08-08  
**Direct recipient:** A1 autonomous UI-builder root, authenticated non-Cursor instance  
**Artifact class:** self-contained Owner source-only successor order  
**Operating mode:** `WRITE_FORWARD | PRESERVE_IMPLEMENTATION | REOPEN_A1_10_ONLY | FINISH_DESIGN_EVIDENCE | NONCANONICAL_SOURCE_PORT | NO_DEPLOY`

## 1. Controlling direct order

This is a direct authenticated Owner order for A1 to finish the complete UI design build from its reported clean implementation checkpoint. Preserve A1-01 through A1-09 and every verified commit. Reopen only the incomplete design/evidence/source-port portion of A1-10. Do not restart the UI program, redesign for activity's sake, wait for G0, request PEACH injection, or ask for the same general authorization again.

```text
MISSION_ID = AGNG_A1_UI_DESIGN_FINISH_2026_08_08_V1
CURRENT_MISSION_CUSTODIAN = AUTHENTICATED_A1_RECIPIENT
PRIMARY_CONE = OWNER_FACING_UI_SOURCE_AND_LOCAL_TEST_EVIDENCE

REPORTED_BASE = 1eb556ca
REPORTED_TIP = f53cab31
REPORTED_TREE = f6675c1c
REPORTED_WORKTREE = CLEAN
REPORTED_A1_AUTHORED_TESTS = 115_OF_115_PASS
REPORTED_WHOLE_SUITE = 672_PASS_23_FAIL
REPORTED_TYPED_EXTERNAL_GAPS = 15

A1_01_THROUGH_A1_09 = PRESERVE_PENDING_EXACT_RECONCILIATION
A1_10 = REOPEN_DESIGN_AND_EVIDENCE_CLOSURE_ONLY
A1_SOURCE_SUCCESS = PROVISIONAL_NOT_ADMITTED_UNTIL_THIS_ORDER_TERMINATES
A1_FULL_UI_LIVE = false
OWNER_USABLE_PORTAL = false
PRODUCT_6 = false

G0_ACKNOWLEDGEMENT_REQUIRED = false
PEACH_INJECTION_REQUIRED = false
G0_UI_SOURCE_PEN = NONE
A1_NETLIFY_PEN = NONE
A1_AEND_RUNTIME_RELAY_SIGNER_PEN = NONE

MISSION_CLOSE =
  ((A1_UI_SOURCE_PORT_HANDOFF_READY
    OR A1_TERMINAL_EXACT_SOURCE_OR_TOOL_BLOCKER)
   AND ALL_A1_SOURCE_INDEX_TEST_SERVER_AND_PACKAGE_PENS_RELEASED)
  OR AUTHENTICATED_OWNER_SUPERSESSION_OR_REVOCATION

AFTER_MISSION_CLOSE = NO_NEW_SOURCE_OR_EXTERNAL_EFFECT
```

The receiving A1 instance shall persist the exact authenticated Owner message, these exact bytes, locally available channel provenance, computed digest, and a non-bearer admission receipt. Lack of an exportable platform event identifier is not a blocker.

`G0_UI_SOURCE_PEN=NONE` is this order's scheduling allocation, not proof that no earlier G0 or integration source effect is active, pending, or unknown. Before A1's first write, bind the exact worktree, index, ref, opening tree, checkpoint-derived path set, and every overlapping current source-scope record. Do not preempt an overlapping effect. Continue disjoint UI work or emit the immutable package without writing the collision.

### 1.1 Why the prior terminal is provisional

Admit the reported commits, clean worktree, passing A1 suites, typecheck, and production build as genuine progress. Do not revert them.

The prior `A1_SOURCE_SUCCESS=true` terminal is not yet admitted because its controlling predicate was conjunctive, while the same report states:

```text
ACTUAL_COMPONENT_OR_DOM_RENDER = NOT_AVAILABLE_OR_NOT_RUN
AUTOMATED_WCAG_SCAN = NOT_AVAILABLE_OR_NOT_RUN
PRODUCTION_SERVER_E2E = NOT_COMPLETED_SERVERS_NOT_STARTED
REVIEWED_VISUAL_BASELINES = NOT_PROVEN
REAL_SCREEN_READER_RUN = NOT_AVAILABLE
GOLD_NORMAL_TEXT_CONTRAST = 3.18_TO_1_IF_USED_AS_BODY_TEXT
```

`REAL_SCREEN_READER_RUN=NOT_AVAILABLE_NOT_CLAIMED` is an honest nonblocking evidence limitation. The other missing design/browser evidence and any actual low-contrast text use are A1-owned closure work; they may not be relabeled as external gaps.

### 1.2 Execute, do not return another plan

A1 shall:

1. bind the exact checkpoint and full 15-row gap register;
2. classify every gap by actual ownership and close every A1-owned design gap;
3. run the built application on isolated loopback test servers and complete real browser, accessibility, responsive, visual, and provider-free Owner-journey evidence;
4. make the minimum accessibility and design corrections those observations require;
5. perform one bounded disposition of the Netlify artifact-guard environment failure without modifying forbidden paths;
6. construct a digest-bound source-port package and, when a current canonical snapshot is locally exact, one noncanonical joined candidate;
7. rerun only the affected evidence plus one final source cut after actual changes;
8. seal the corrected rejoin/source-port package; and
9. release every pen and return the exact terminal projection in §11.

## 2. Pen, authority, and effect boundary

### 2.1 A1 owns now

A1 has the exclusive pen for the exact UI source, UI tests, synthetic test adapters, accessibility tests, visual baselines, design tokens, UI copy, and source-port package needed by this order. A1 may:

- inspect current local source, manifests, prior A1 receipts, and nonsecret canonical release/AEND interface metadata;
- edit A1-owned UI source and tests;
- start and stop isolated loopback-only nonproduction test servers using synthetic/nonsecret configuration;
- use existing installed browser tooling and add the smallest pinned dev-only accessibility test support when actually required, provided it is proven absent from production bundles;
- create deterministic `SYNTHETIC_NOT_LIVE` fixtures and screenshots outside production runtime paths;
- create a local, noncanonical, non-deploy-connected source-port branch or target from one frozen current source snapshot;
- commit coherent A1-only effects by exact path; and
- delegate noncolliding source inspection, accessibility review, screenshot review, and test analysis to bounded sub-agents while A1 remains sole branch/index/package integrator.

No sub-agent receives production secrets, provider credentials, wallet capabilities, Netlify capability, or an alternate integration route.

```text
A1_SOURCE_TARGETS =
  EXACT_CHECKPOINT_DERIVED_UI_AND_EVIDENCE_PATH_MANIFEST
  PLUS NEW_UNIQUELY_NAMED_A1_RECEIPT_AND_PACKAGE_PATHS
```

That pen does not include a canonical integration ref, G0/AEND interface implementation, root dependency manifest, lockfile, package-manager field, or checkpoint-forbidden path unless a fresh exact noncolliding path pen is separately proven. Adding persistent accessibility dependencies is allowed only with exclusive custody of every affected manifest and lockfile; otherwise use already-installed or isolated tooling without source dependency mutation.

### 2.2 A1 does not own

This order does not authorize:

- a remote Git ref update, pull-request merge, canonical integration-ref mutation, or deployment-connected branch update;
- Netlify build, preview, hook, deploy, rollback, environment, billing, credit, site, domain, or target mutation;
- G0's canonical integration, AEND source/runtime/service/relay/signer/submission, Supabase, provider, archive, wallet, or economic pens;
- a real wallet signature, MFA action, provider request, cost reservation, database/archive write, AEN transaction, or principal transfer;
- access to secret values, private keys, seeds, mnemonics, raw signatures, signed transaction bytes, tokens, cookies, passwords, MFA material, or payment data;
- modification of the checkpoint's forbidden Netlify/release paths merely to make the whole suite green;
- production exposure of synthetic fixtures, mock transports, test state controls, debug routes, or development origins; or
- claiming that UI coverage, a screenshot, an HTTP response, CheckTx, a transaction hash, or the G0 content-free canary proves `PRODUCT_6`.

G0 silence, a stable public URL, an apparently idle process, or A1's prior statement that it holds no pens does not transfer an external or canonical target.

## 3. Bind and preserve the checkpoint

Before editing, bind exact current evidence rather than trusting prefixes:

- full base, ordered commit list, tip, tree, ref, clean/dirty digest, and changed-path manifest;
- full bytes/digest of `.context/a1-lane/receipts/A1_UI_SOURCE_REJOIN_PACKAGE.v1.json` and its 15-row gap register;
- A1-01 through A1-10 source/test manifests and the exact 115/115 result;
- typecheck, 27-route production-build, secret/dev-host, forbidden-path, and whole-suite receipts;
- the three exact failing `netlify-*` test files, 23 normalized failure fingerprints, and the earlier-pass/current-fail environment evidence; and
- the current local canonical release snapshot and any current exact AEND/product interface contract, if present.

Set an observation cutoff. Truncated hashes and filenames are evidence leads, not admission. A mismatch quarantines only its dependency cone; it does not erase independently verified A1 commits.

Create one immutable create-only reference under `refs/a1/recovery/AGNG_A1_UI_DESIGN_FINISH_2026_08_08_V1/<full-tip>` using expected-absent compare-and-swap. Do not move an existing ref or update any canonical, remote-tracking, production, deploy-connected, G0, or AEND ref. If a unique local ref cannot be created safely, use a content-addressed bundle/package instead. Do not force-push, rewrite, squash, or discard the checkpoint.

## 4. Dispose the 15 gaps by ownership, not convenience

Create `A1_TYPED_GAP_DISPOSITION.v2` from the exact existing register. Every row receives exactly one class:

```text
DESIGN_SOURCE_GAP
EXTERNAL_INTERFACE_GAP
RUNTIME_EVIDENCE_GAP
OBSOLETE_OR_SUPERSEDED_CONTRACT_GAP
CONFLICTED_REQUIRES_EXACT_SOURCE_DECISION
```

Each row must bind:

```text
gap_id
exact missing predicate
current source and production rendering
affected routes/states/components/tests
responsible cone
why A1 can or cannot close it
clearance event
negative proof that no unavailable effect opens
fixture or test identity
terminal disposition
```

Rules:

- A missing screen, copy treatment, responsive behavior, semantic state, disabled rendering, recovery affordance, design token, focus behavior, component test, or visual baseline is `DESIGN_SOURCE_GAP`; A1 closes it now.
- A missing operation ID, authenticated route, wire schema, server receipt, archive ownership proof, AEN destination, signer/relay contract, or other backend capability is `EXTERNAL_INTERFACE_GAP`; A1 must not invent it.
- A source-supported state lacking real wallet/session/provider/archive/chain/deployed-origin evidence is `RUNTIME_EVIDENCE_GAP`; the production green state remains unreachable until that exact receipt exists.
- A stale interface contradicted by current source is not kept alive cosmetically. Retire or map it only with exact source proof and regression tests.
- The count may change only from row-level evidence. Do not preserve `15` ceremonially and do not reduce it with mocks, client booleans, assumed G0 state, or fabricated receipts.

Source absence or the currently narrower `PRODUCT_1` implementation does not itself supersede an Owner-required wallet, intent, S2, archive, or AEN capability. `OBSOLETE_OR_SUPERSEDED_CONTRACT_GAP` requires an exact later controlling authority or contract revision that expressly retires the requirement and names its replacement or no-change disposition. Otherwise the row remains `EXTERNAL_INTERFACE_GAP`. No design terminal may pass while any `CONFLICTED_REQUIRES_EXACT_SOURCE_DECISION` row remains unresolved.

Terminal gap arithmetic is conserved:

```text
FINAL_GAP_ROW_COUNT =
  DESIGN_SOURCE_GAP_COUNT
  + EXTERNAL_INTERFACE_GAP_COUNT
  + RUNTIME_EVIDENCE_GAP_COUNT
  + OBSOLETE_OR_SUPERSEDED_CONTRACT_GAP_COUNT
  + CONFLICTED_REQUIRES_EXACT_SOURCE_DECISION_COUNT

TYPED_EXTERNAL_GAP_COUNT =
  EXTERNAL_INTERFACE_GAP_COUNT
  + RUNTIME_EVIDENCE_GAP_COUNT
```

No original or newly discovered row may disappear from this equation. An obsolete/superseded row remains counted in its named class until its exact retirement or successor mapping is terminally proven.

### 4.1 Truthful unsupported-state design

A1 may render every semantic state in isolated stories/tests through deterministic provider-free view models marked `SYNTHETIC_NOT_LIVE`. Those controls and adapters must be unreachable in the production build.

In production:

- unsupported actions are absent or disabled with a precise reason and safe next action;
- no unavailable capability is presented as decorative working UI;
- only `ARCHIVE_STORED_READBACK_VERIFIED` may render “Archived,” and that state remains unreachable until the exact immutable-create and readback receipt exists;
- CheckTx or a transaction hash never renders “Committed”;
- wallet connection never renders “Authenticated” or “Authorized”; and
- a committed application-committer action is not labeled end-user wallet authorization without the exact committed wallet-intent binding.

The reported current `PRODUCT_1` contract must be source-reconciled. If it still implements device pairing/private object storage while rejecting wallet sign-in and providing no on-chain destination, preserve that truthful product path. Do not invent CAIP-122, AEN, archive, receipt, transaction, or route interfaces merely to make the future design clickable.

G0's `MsgRecordCanaryEffect` content-free canary is a blockchain capability proof, not the product commitment interface. Bind a later `AEND_TO_FUNCTIONAL_PRODUCT_JOIN_READY` contract only after its exact digest and source interface exist. Until then the relevant adapter state is `ABSENT_FAIL_CLOSED`, not mock-live. Arrival of that contract is a material event for one focused adapter successor; it does not reopen the visual system.

## 5. Finish the visual design, minimally and decisively

Review the actual rendered interface rather than source alone. Preserve the Owner palette and established product vocabulary while closing only observed design defects.

### 5.1 Required design qualities

The principal Owner journey and all critical truth/error states must have:

- clear route identity, page heading, task hierarchy, primary/secondary/destructive action hierarchy, and obvious safe exit;
- calm, coherent visual rhythm; legible typography; consistent spacing, radius, border, icon, and elevation roles; and no coercive urgency or manipulative consent;
- copy that distinguishes unavailable, pending, ambiguous, rejected, committed, and readback-failed states in words, not color alone;
- responsive layouts that preserve the operation digest, wallet/address, fee, receipt, error, and recovery information without clipping or horizontal loss;
- stable loading/error layouts without unexpected content jumps;
- visible and consistent hover, focus, active, disabled, selected, pending, success, warning, and destructive states;
- explicit privacy/provider/fee consequences at the decision where they matter;
- safe cancellation and reversal before any hypothetical effect boundary; and
- no medical diagnosis, efficacy promise, clinical coercion, or visual polish that disguises an unavailable capability.

A1 has authority to make ordinary spacing, typography, hierarchy, token-role, responsive, and microcopy decisions within the existing Owner language. Do not stop for aesthetic approval unless a genuinely irreducible brand/product choice would materially change identity or meaning.

### 5.2 Correct the gold contrast finding

The measured `--gold` pairing at `3.18:1` may not be used for normal body text under the WCAG 2.2 AA target. Preserve the Owner palette by either:

- restricting that exact gold to decorative, qualifying large-text, or nontext uses that satisfy their applicable contrast rule; or
- adding/mapping a semantic accessible gold-text derivative whose actual foreground/background pair reaches at least `4.5:1` for normal text.

Test every actual semantic text/background pairing, not token values in isolation. Large text requires `3:1`. Author-styled visual indicators required to identify a component or its focused/selected state require `3:1` against adjacent colors; focus must remain visible. Unmodified browser-default focus indicators retain the WCAG user-agent exception. Do not darken the whole palette blindly or falsely count a decorative swatch as a body-text pass.

## 6. Real local production-mode evidence

The prior report identified the exact missing action: the E2E harness expected loopback servers and A1 did not start them. This order explicitly authorizes those isolated nonproduction lifecycle effects.

### 6.1 Start the built UI safely

After the current source-declared production build passes:

1. bind the exact build output and sanitized test environment;
2. prove no production secrets, provider credentials, wallet capability, production database target, native RPC write route, or deploy hook is present;
3. start only the source-declared built application and required synthetic/local companion on loopback, using the harness's expected ports (reported `:3000` and `:3100`) or the exact current source configuration;
4. prove no non-loopback listener and no external mutation route;
5. run the tests below against the production build, not `next dev`; and
6. stop both servers, receipt exit, and prove no stale listener or worker remains.

If the harness cannot start without a real external mutation or secret, isolate that exact dependency and substitute only a source-supported deterministic test adapter. Prefer browser route interception or an out-of-production-bundle component/story harness. Prove that the production artifact contains no fixture transport, test-state selector, or synthetic route. Do not point a browser test at production merely to obtain evidence.

### 6.2 Browser and component evidence

Require at minimum one real installed Chromium run covering:

- actual DOM/component rendering of every principal route and critical state;
- against the exact production build, one complete provider-free primary Owner journey plus a deterministic route/state matrix covering every other currently reachable route and each truthful `ABSENT_FAIL_CLOSED` or disabled external-capability state; no synthetic state control, fixture route, or mock transport may be present in that build;
- in a separately built or interpreted component/story test harness excluded from production output, the complete deterministic `SYNTHETIC_NOT_LIVE` state matrix for pending, ambiguous, rejection, reconciliation, committed-success, and readback presentation states already represented by the A1 view model; this harness tests presentation only and may not invent a wire schema, operation ID, public route, or production adapter;
- navigation, reload restoration, back/forward behavior, cancellation, duplicate-click/second-tab behavior, and offline/recovery states;
- keyboard-only traversal, logical focus order, visible focus, dialog containment/escape/restoration, disabled-control enforcement, and live-region/status/alert semantics;
- 200% text resize, required text-spacing overrides, 320-CSS-pixel reflow, representative mobile/tablet/desktop layouts, touch targets, and long digest/address wrapping;
- reduced-motion project behavior; and
- network negatives proving no production-bundle route, reference, or outbound request reaches a mock/fixture control, development origin, unintended loopback/native-RPC target, provider-admin surface, arbitrary-transaction relay, or unlisted endpoint. The loopback origin deliberately hosting the isolated test application is not itself a failure.

Run Firefox and WebKit behavioral projects when they are already installed or the existing harness can install them without source, system, or production mutation. `NOT_AVAILABLE_NOT_CLAIMED` is permitted for a missing browser; do not install an entire browser fleet merely for ceremony. Chromium remains required because the report says it is available.

### 6.3 Accessibility evidence

Run automated accessibility scans across settled critical states using the existing harness. When the project lacks a scanner, A1 may use the smallest pinned dev-only `@axe-core/playwright`-class tool in an isolated test layer, provided its exact version is receipted, no silent rule exclusions are used, and it is proven absent from the production bundle.

Require:

```text
AXE_OR_EQUIVALENT_CRITICAL_STATE_MATRIX = ZERO_UNWAIVED_A_OR_AA_VIOLATIONS
KEYBOARD_FOCUS_DIALOG_STATUS_SEMANTICS = PASS
ARIA_ROLE_NAME_STATE_AND_REVIEWED_TREE_SNAPSHOTS = PASS
REFLOW_RESIZE_TEXT_SPACING = PASS
TARGET_SIZE_AND_NON_COLOR_MEANING = PASS
CONTRAST = PASS
REDUCED_MOTION_PROJECT_GATE = PASS
```

Automation does not prove complete accessibility. If no actual screen-reader harness is installed, record:

```text
REAL_SCREEN_READER_RUN = NOT_AVAILABLE_NOT_CLAIMED
ACCESSIBILITY_CLAIM = SOURCE_LEVEL_WCAG_2_2_AA_EVIDENCE_ONLY
```

That limitation does not block the source design terminal after the real DOM accessibility-tree, semantic, keyboard, and live-region/status/alert markup-and-mutation assertions pass. Never claim assistive-technology or inclusive-user validation that did not occur.

```text
REAL_SCREEN_READER_RUN = PASS | FAIL | NOT_AVAILABLE_NOT_CLAIMED
```

`PASS` requires an exact screen-reader/browser/version, scripted route/state matrix, and result receipt; it proves only that bounded run, not inclusive-user validation. An attempted `FAIL` blocks the source terminal until the observed defect is corrected and rerun.

### 6.4 Reviewed visual baselines

Generate and review a bounded screenshot matrix for principal routes and truth-bearing states, including disconnected/authorized-denied, intent review, S2 approval/rejection, provider ambiguity, archive unavailable/reconciliation, CheckTx-not-committed, committed success/rejection presentation, and major recovery dialogs.

Synthetic success/rejection screenshots come only from the isolated `SYNTHETIC_NOT_LIVE` component/story harness. Production-build screenshots cover only actually reachable and truthful fail-closed states. Never enable a test-state selector in the production build to obtain a baseline.

Use:

- one representative mobile viewport;
- one tablet viewport when the layout materially changes;
- one desktop viewport; and
- the 320-CSS-pixel reflow cut for materially affected routes.

Pin browser/Playwright version, host environment, fonts, viewport, DPR, locale, timezone, color scheme, reduced-motion preference, test data, and clock. Generate and compare baselines in the same environment. Review each changed image against semantic truth and the Owner palette. Never broadly update snapshots, mask status/actions/errors, or raise tolerances merely to obtain green.

One pinned Chromium visual suite is sufficient. Cross-browser behavioral evidence is separate and need not multiply every screenshot.

## 7. One bounded Netlify artifact-guard disposition

The 23 failures in three `netlify-*` files block a claim that the whole repository is green, but the current evidence does not make them A1 source regressions. They passed earlier and began after generated dependency state was reconstructed; removing A1 library files and rebuilding/omitting `.next` did not change the fingerprint.

Bind the exact checkpoint-declared forbidden paths as `FORBIDDEN_PATH_SET`. Separately bind the three complete failing test paths and every path they inspect as `NETLIFY_GUARD_READ_SET`. Membership in `NETLIFY_GUARD_READ_SET` does not itself make a path forbidden; an A1-owned path in that read set remains eligible for the one targeted correction authorized below. The reported `apps/cloud-web/netl…` prefix is an evidence lead, not an executable wildcard or a substitute for the exact checkpoint forbidden-path manifest.

```text
NETLIFY_ARTIFACT_GUARD =
  UNASSESSED
  | PASS_IN_EXACT_JOINED_ENVIRONMENT
  | BLOCKED_NON_A1_OWNER_CONE
  | UNKNOWN_BOUNDED

NETLIFY_ARTIFACT_GUARD != PASS_IN_EXACT_JOINED_ENVIRONMENT
  -> CANONICAL_RELEASE_ADMISSION = false
  -> DEPLOY_ADMISSION = false

NETLIFY_ARTIFACT_GUARD_DISPOSITION_TERMINAL =
  NETLIFY_ARTIFACT_GUARD IN {
    PASS_IN_EXACT_JOINED_ENVIRONMENT,
    BLOCKED_NON_A1_OWNER_CONE,
    UNKNOWN_BOUNDED
  }
```

A1 shall perform at most one provider-free, no-source-pen environment RCA:

- bind exact Node/pnpm binaries, lockfile, package-manager field, canonical install command, `--ignore-scripts` state, filesystem/umask, file modes, symlink targets/layout, pnpm virtual store, generated-state producer scripts, and every path read by the three guards;
- compare the earlier passing environment with the current environment when exact evidence exists;
- use one disposable A1-owned test target derived from the same source, with the canonical source-declared install—not another assumed `--ignore-scripts` install—only after proving lifecycle scripts are local, deterministic, nonsecret, and incapable of external or forbidden-path effects;
- run only the three failing files first; and
- classify exactly one result:

```text
A1_SOURCE_REGRESSION
INSTALL_MODE_EXPECTATION_MISMATCH
REQUIRED_GENERATED_STATE_MISSING
SYMLINK_MODE_OR_LAYOUT_DRIFT
PREEXISTING_RELEASE_INFRASTRUCTURE_FAILURE
FORBIDDEN_PATH_OWNER_CORRECTION_REQUIRED
UNKNOWN_BOUNDED
```

If and only if the defect is in A1-owned source/generated state, make one targeted correction and one targeted rerun. If it belongs to forbidden Netlify/release paths, emit an immutable defect package for the next authenticated canonical-integration or Netlify-artifact-guard custodian and make no edit. Delivery is asynchronous, grants no pen, requires no acknowledgement, and does not reopen A1's completed design cone. If unknown, name one material clearance event.

Prohibited:

- weakening, bypassing, skipping, snapshot-updating, or rewriting the artifact guard;
- touching any exact path in the checkpoint-bound `FORBIDDEN_PATH_SET` or any other checkpoint-forbidden path;
- changing dependencies, scripts, lockfiles, or `packageManager` without exact causal proof;
- repeating `rm -rf node_modules` or installation loops against the same evidence; and
- rerunning all 695 tests merely to reproduce the same 23 failures.

```text
MAX_ENVIRONMENT_RCA_PER_UNCHANGED_FINGERPRINT = 1
MAX_A1_OWNED_TARGETED_CORRECTIONS = 1
MAX_TARGETED_POST_CORRECTION_RERUNS = 1
FULL_SUITE_RERUN = ONLY_AFTER_ACTUAL_SOURCE_OR_ENVIRONMENT_CORRECTION
```

An exact non-A1 guard disposition may leave `REPOSITORY_GLOBAL_GREEN=false` without blocking `A1_UI_DESIGN_BUILD_FINISHED`.

## 8. Construct the source-port successor without integrating or deploying

`SOURCE_PORT_REQUIRED` is a join state, not authority to merge, push, or deploy.

### 8.1 Freeze the semantic port package

Create one `A1_UI_SOURCE_PORT_PACKAGE.v1` containing:

- original base, ordered commits, final tip/tree, exact changed paths, and per-file preimage/result digests;
- binary-safe patches or complete changed blobs;
- A1-01 through A1-10 semantic map;
- design tokens, state/view-model contracts, test/fixture identities, visual/accessibility baseline identities, and production exclusion proofs;
- corrected typed-gap register with responsible cones and clearance events;
- exact assumptions about current APIs, schemas, operations, receipts, and capability gating;
- package/toolchain/build/test evidence; and
- `FORBIDDEN_PATH_DELTA=EMPTY`.

Classify each delta:

```text
CLEAN_APPLY
MANUAL_SOURCE_RECONCILIATION_REQUIRED
CANONICAL_SOURCE_ALREADY_EQUIVALENT
EXTERNAL_INTERFACE_DRIFT
FORBIDDEN_OR_OTHER_OWNER_PATH
```

### 8.2 Build one noncanonical joined candidate when possible

Read-only bind one exact current canonical source snapshot. If no UI-file collision or active competing UI pen exists, create an A1-owned local branch/target not connected to a deploy hook or production ref and source-port the semantic delta there.

Prefer the existing clean A1 worktree and local branch mechanics; no additional worktree is required. Do not blindly cherry-pick all commits: deduplicate already-integrated P1/palette changes, preserve canonical non-A1 edits, and apply only the semantic UI delta by exact path. Never use `git add -A`.

On the joined candidate, rerun:

- typecheck and source-declared lint;
- every A1-authored suite;
- the affected whole-suite files and one final whole suite only after real changes;
- the exact source-declared production build;
- production-server Owner-journey E2E;
- accessibility, responsive, safe-render, network-negative, and visual checks; and
- secret/mock/dev-host/source-map/forbidden-endpoint scans.

If the canonical snapshot is moving, cannot be uniquely identified, overlaps an active source pen, or requires a forbidden path, finish the immutable package and set:

```text
A1_SOURCE_PORT = PACKAGE_READY_WAITING_CURRENT_INTEGRATION_BASELINE
```

Release all pens and do not hold a model watcher. Only an executor with exact canonical integration custody may apply the package. A1 may verify a returned frozen joined tree later under a new noncolliding verification scope.

```text
SOURCE_PORT_PACKAGE_READY != SOURCE_PORT_INTEGRATED
SOURCE_PORT_INTEGRATED != DEPLOYED
DEPLOYED != PRODUCT_6
```

## 9. Anti-loop and self-critical correction law

Do not reopen A1-01 through A1-09 except where a concrete rendered/accessibility/source-port defect reaches their exact dependency cone. Do not repeat a passing test or visual review against unchanged bytes merely to produce activity.

For each fresh design/test failure, record one normalized fingerprint and permit one bounded correction. If the same fingerprint recurs after that correction, delegate one read-only self-critical sub-agent RCA that classifies:

```text
A1_SOURCE_DEFECT
TEST_HARNESS_DEFECT
GENERATED_ENVIRONMENT_DEFECT
EXTERNAL_INTERFACE_ABSENCE
RUNTIME_EVIDENCE_ABSENCE
NONBLOCKING_OTHER_CONE
```

Then choose exactly one:

```text
CORRECT_MINIMALLY
REPLACE_WITH_EQUIVALENT_TEST_MECHANISM
TYPE_AND_DISABLE_EXTERNAL_GAP
EMIT_SOURCE_PORT_CONFLICT
PARK_NONBLOCKING_CONE
```

The RCA holds no source or external pen and does not become a barrier to unaffected work. No retry against an unchanged fingerprint, no repeated Owner prompt, and no idle watcher.

## 10. Exact completion predicates

```text
A1_UI_DESIGN_CORE_GREEN =
  EXACT_GAP_REGISTER_BOUND_AND_EVERY_ROW_CLASSIFIED
  AND DESIGN_SOURCE_GAP_COUNT = 0
  AND CONFLICTED_REQUIRES_EXACT_SOURCE_DECISION_COUNT = 0
  AND EVERY_OBSOLETE_OR_SUPERSEDED_GAP_TERMINALLY_PROVEN_AND_MAPPED
  AND EVERY_EXTERNAL_OR_RUNTIME_GAP_TYPED_DISABLED_TESTED_FAIL_CLOSED
  AND ACTUAL_COMPONENT_DOM_RENDER_PASS
  AND ISOLATED_SYNTHETIC_NOT_LIVE_STATE_MATRIX_PASS
  AND PRODUCTION_BUILD_REACHABLE_OWNER_JOURNEY_E2E_PASS
  AND AXE_OR_EQUIVALENT_CRITICAL_STATE_MATRIX_ZERO_UNWAIVED_A_OR_AA_VIOLATIONS
  AND ARIA_ROLE_NAME_STATE_AND_REVIEWED_TREE_SNAPSHOTS_PASS
  AND KEYBOARD_FOCUS_DIALOG_STATUS_SEMANTICS_PASS
  AND REFLOW_RESIZE_TEXT_SPACING_TARGET_SIZE_CONTRAST_PASS
  AND REDUCED_MOTION_PROJECT_GATE_PASS
  AND REVIEWED_CHROMIUM_MOBILE_DESKTOP_AND_MATERIAL_TABLET_VISUAL_BASELINES_PASS
  AND SAFE_RENDER_XSS_AND_NETWORK_NEGATIVES_PASS
  AND MOCK_FIXTURE_SECRET_DEV_HOST_SOURCE_MAP_LIVE_PATH = false
  AND NETLIFY_ARTIFACT_GUARD_DISPOSITION_TERMINAL
  AND REAL_SCREEN_READER_RUN IN {PASS, NOT_AVAILABLE_NOT_CLAIMED}

A1_UI_DESIGN_BUILD_FINISHED =
  A1_UI_DESIGN_CORE_GREEN
  AND TYPECHECK_PASS
  AND LINT_PASS_OR_NO_SOURCE_DECLARED_LINT
  AND PRODUCTION_BUILD_PASS
  AND EVERY_A1_AUTHORED_TEST_PASS
  AND A1_ATTRIBUTABLE_REGRESSION_COUNT = 0
  AND CLEAN_COMMITTED_TIP
  AND CORRECTED_IMMUTABLE_REJOIN_PACKAGE_SEALED

A1_UI_SOURCE_PORT_HANDOFF_READY =
  A1_UI_DESIGN_BUILD_FINISHED
  AND A1_SOURCE_PORT IN {
    NONCANONICAL_PORT_CANDIDATE_VERIFIED,
    PACKAGE_READY_WAITING_CURRENT_INTEGRATION_BASELINE
  }
  AND SOURCE_PORT_PACKAGE_DIGEST_BOUND

A1_UI_RELEASE_CANDIDATE_READY =
  A1_UI_SOURCE_PORT_HANDOFF_READY
  AND A1_SOURCE_PORT = NONCANONICAL_PORT_CANDIDATE_VERIFIED
  AND CURRENT_CANONICAL_SNAPSHOT_DIGEST_BOUND
  AND NETLIFY_ARTIFACT_GUARD = PASS_IN_EXACT_JOINED_ENVIRONMENT
  AND NO_ACTIVE_PENDING_OR_UNKNOWN_OVERLAPPING_SOURCE_EFFECT
```

`A1_UI_SOURCE_PORT_HANDOFF_READY` means the immutable UI delta is ready for the rightful canonical integrator. `A1_UI_RELEASE_CANDIDATE_READY` additionally means A1 verified one noncanonical joined candidate against the current canonical snapshot with the exact Netlify artifact guard passing and no overlapping source effect. Neither means canonical integration, deployment, external usability, or `PRODUCT_6`.

On pass, set:

```text
A1_SOURCE =
  FULL_UI_SOURCE_GREEN                         if TYPED_EXTERNAL_GAP_COUNT = 0
  | FULL_UI_SOURCE_GREEN_WITH_TYPED_EXTERNAL_GAPS if TYPED_EXTERNAL_GAP_COUNT > 0
A1_SOURCE_SUCCESS = true
A1_UI_SCOPE_COMPLETE = true
A1_UI_DESIGN_BUILD_FINISHED = true
A1_UI_SOURCE_PORT_HANDOFF_READY = true
A1_UI_RELEASE_CANDIDATE_READY = true only if A1_SOURCE_PORT = NONCANONICAL_PORT_CANDIDATE_VERIFIED and every stricter release-candidate predicate above passes; otherwise false
A1_FULL_UI_SOURCE_GREEN = true only if TYPED_EXTERNAL_GAP_COUNT = 0
A1_FULL_UI_LIVE = false
OWNER_USABLE_PORTAL = false
PRODUCT_6 = false
CANONICAL_INTEGRATION_COMPLETE = false
REPOSITORY_GLOBAL_GREEN = preserve_independent_truth
```

If design evidence cannot pass, do not reuse the prior success flag. Preserve the completed commits and return `A1_UI_DESIGN_BUILD_FINISHED=false` with one exact A1-owned defect or irreducible external tool limitation. A missing real screen reader or unavailable secondary browser alone is not such a blocker under §6.

## 11. Required compact terminal report

Return one report containing:

1. admitted order path/digest and local authenticated admission receipt;
2. exact preserved opening checkpoint and final base/tip/tree/ref/dirty state;
3. ordered successor commits and exact changed paths;
4. all 15 original gap rows and their final classifications/dispositions, plus final count;
5. before/after palette-role and contrast evidence, including every use of the reported 3.18:1 gold pairing;
6. production-server lifecycle receipt and exact loopback listeners;
7. component/DOM, Owner-journey E2E, browser/project, keyboard/focus/dialog, accessibility scan/tree, reflow/resize/text-spacing/target-size, reduced-motion, and visual-baseline evidence;
8. `REAL_SCREEN_READER_RUN` and exact claim limitation;
9. typecheck, lint, A1 suites, affected/global suite, production build, safe-render, network-negative, secret/mock/dev-host/source-map scans;
10. the Netlify artifact-guard RCA fingerprint, truth-axis value, one bounded disposition, and immutable defect package for the next authenticated canonical-integration or Netlify-artifact-guard custodian if non-A1;
11. corrected rejoin package path/digest;
12. source-port package path/digest and `PACKAGE_READY_WAITING_CURRENT_INTEGRATION_BASELINE | NONCANONICAL_PORT_CANDIDATE_VERIFIED`;
13. exact external interface events that may release later focused adapters; and
14. one next material integration event or `NONE`.

End with:

```text
A1_UI_DESIGN_BUILD_FINISHED = true | false
A1_UI_SOURCE_PORT_HANDOFF_READY = true | false
A1_UI_RELEASE_CANDIDATE_READY = true | false
A1_SOURCE_SUCCESS = true | false
A1_SOURCE_PORT = PACKAGE_READY_WAITING_CURRENT_INTEGRATION_BASELINE | NONCANONICAL_PORT_CANDIDATE_VERIFIED | BLOCKED
TYPED_EXTERNAL_GAP_COUNT = exact integer
DESIGN_SOURCE_GAP_COUNT = exact integer
EXTERNAL_INTERFACE_GAP_COUNT = exact integer
RUNTIME_EVIDENCE_GAP_COUNT = exact integer
OBSOLETE_OR_SUPERSEDED_CONTRACT_GAP_COUNT = exact integer
CONFLICTED_REQUIRES_EXACT_SOURCE_DECISION_COUNT = exact integer
FINAL_GAP_ROW_COUNT = exact integer
A1_ATTRIBUTABLE_REGRESSION_COUNT = exact integer
REPOSITORY_GLOBAL_GREEN = true | false
NETLIFY_ARTIFACT_GUARD = PASS_IN_EXACT_JOINED_ENVIRONMENT | BLOCKED_NON_A1_OWNER_CONE | UNKNOWN_BOUNDED
CANONICAL_RELEASE_ADMISSION = true | false
DEPLOY_ADMISSION = true | false
REAL_SCREEN_READER_RUN = PASS | FAIL | NOT_AVAILABLE_NOT_CLAIMED
A1_FULL_UI_LIVE = false
OWNER_USABLE_PORTAL = false
CANONICAL_INTEGRATION_COMPLETE = false
PRODUCT_6 = false
A1_DEPLOY_EFFECTS = 0
NETLIFY_EFFECTS = 0
AEND_EFFECTS = 0
SUPABASE_PROVIDER_ARCHIVE_WALLET_EFFECTS = 0
NO_SECRET_PRIVATE_KEY_SEED_MFA_TOKEN_RAW_SIGNATURE_OR_SIGNED_BYTES_ENTERED_AGENT_CONTEXT = true
```

## 12. Primary technical basis

- WCAG 2.2 AA requires, among other things, sufficient text/nontext contrast, visible and unobscured focus, reflow, and minimum target sizing: <https://www.w3.org/TR/WCAG22/>
- Playwright documents state-specific axe integration while cautioning that automated checks detect only part of accessibility: <https://playwright.dev/docs/accessibility-testing>
- Playwright ARIA snapshots can bind reviewed accessibility-tree roles, names, and structure: <https://playwright.dev/docs/aria-snapshots>
- Playwright screenshot comparisons require a pinned, consistent rendering environment: <https://playwright.dev/docs/test-snapshots>
- Next.js recommends building and starting production code before Playwright E2E rather than relying only on development mode: <https://nextjs.org/docs/app/guides/testing/playwright>

## 13. Final command

Admit these exact bytes from the direct authenticated Owner channel, reacquire only the A1 UI source pen, and continue from the preserved checkpoint. Finish the rendered design and its evidence; produce the noncanonical source-port successor; do not deploy.

Return only at `A1_UI_SOURCE_PORT_HANDOFF_READY`, one exact A1-owned irreducible defect, or a source-port package parked at one named current-integration event. Do not label `PACKAGE_READY_WAITING_CURRENT_INTEGRATION_BASELINE` as a verified release candidate. Do not wait for G0 or external backend capability to close a truthful design terminal, and do not fabricate that capability to make the terminal green.
