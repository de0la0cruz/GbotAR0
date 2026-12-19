# G0 → A1 Frozen-UI Lineage, pnpm 11.20, Node 24, Dependency-Materialization, and Resume Work Order v1

**Owner authority event:** Owner directive dated 2026-08-07 supplying A1's blocker report and ordering a work order that resolves it  
**Work-order ID:** `AGNG-WO-G0-A1-FROZEN-UI-RECOVERY-2026-08-07-V1`  
**Artifact class:** `L4_BOUNDED_RECOVERY_AND_L5_RELEASE_ENVELOPE`  
**Recovery custodian:** `G0`  
**Affected lane:** `A1.UI_BUILDER`  
**C0 state:** `NOT_ACTIVATED_NO_GENUINE_PARALLEL_FORK`  
**A1 synchronization class:** `ONE_EXACT_RECOVERY_HANDOFF_THEN_ASYNC_RESUME`  
**Objective:** preserve the uncommitted main-worktree edit, select the real future A1 integration lineage, port only the exact pnpm 11.20 semantic change into a clean descendant of that lineage, activate exact Node 24.18.0 and Corepack-mediated pnpm 11.20.0, materialize the frozen dependencies needed by A1, prove `@types/node` and typecheck, and resume the first incomplete A1 order without replaying completed work

---

## 0. Execute the recovery; do not merely repeat the diagnosis

G0: admit this recovery envelope at the next safe control-plane boundary. Do not tell A1 to wait for the main worktree, and do not ask A1 to retry the unchanged typecheck. A1's diagnosis is correct: an uncommitted edit in one Git worktree cannot reach another worktree, a non-ancestor branch cannot receive it by waiting, and a package-manager pin cannot substitute for dependency materialization.

This envelope releases no freehand write. Before each tracked-source mutation, local branch/ref update, local toolchain acquisition, registry fetch, dependency materialization, or custody transition, G0 must materialize one complete L5 atomic work order with exact target, worktree, baseline, resource scope, concurrency key, authority, claim, lease, fence, operation digest, allowed writes, verification, terminal, and rollback/containment route.

Every Git write in this recovery is local-only. No `push`, remote-ref update, tag publication, pull-request mutation, or other remote Git write is authorized.

The recovery succeeds only when A1 receives and durably accepts an exact successor baseline and resume order whose environment actually passes the blocked verification. A pin visible only in main, a pnpm version printed outside the project, or a populated cache with no project install is not success.

---

## 1. Bind the controlling contracts and reported state

### 1.1 Parent bytes

Bind these exact artifacts or a canonically admitted compatible successor:

1. `G0_A1_Claude_UI_Builder_Lane_and_Standing_Exclusive_UI_Pen_Activation.v1.md`  
   SHA-256: `d954a407194c2ac37b2faa77cd79586866c8319c2ec7f6089c386c88bc04a372`
2. `G0_A1_C0_Asynchronous_Custodian_PEACH_and_Live_Completion_Work_Order.v1.md`  
   SHA-256: `15b36f8484243d121141df101e55ba5ac226a9688d7642400490b50437e22c6e`

This work order is an additive recovery successor. It supersedes the parent only where the newly observed non-ancestor lineage makes the old A1 handoff or join baseline impossible. It does not weaken A1's UI-only scope, one-writer custody, secret boundary, deployment prohibition, mock/live distinction, or later current-cut integration gates.

### 1.2 Owner-supplied blocker report pending machine admission

Treat these as reported facts until G0 reads them back:

```text
MAIN_HEAD_REPORTED                         = 1deeafa7e961bf5233a19356ced62e22ecd16101
MAIN_PACKAGE_MANAGER_AT_HEAD              = pnpm@11.13.0
MAIN_PACKAGE_MANAGER_WORKING_BYTES        = pnpm@11.20.0
MAIN_PACKAGE_JSON_STATE                   = MODIFIED_UNCOMMITTED

OLD_A1_SNAPSHOT_COMMIT                    = 1eb556ca30e63002d7db8e5dc48f67589ff382a9
OLD_A1_WORKTREE_LABEL                     = a1-ui-frozen-1eb556c
OLD_A1_PACKAGE_MANAGER                    = pnpm@11.13.0

RELEASE_CHECKOUT_REPORTED                 = /private/tmp/agng-netlify-release
RELEASE_CHECKOUT_PACKAGE_MANAGER          = pnpm@11.13.0

OLD_A1_BASE_IS_ANCESTOR_OF_MAIN_HEAD      = false
AMBIENT_NODE_VERSION                      = v26.7.0
REQUIRED_NODE_VERSION                     = v24.18.0
INTENDED_PNPM_VERSION                     = 11.20.0
OLD_A1_ROOT_NODE_MODULES_ENTRIES           = 0
OLD_A1_CLOUD_WEB_NODE_MODULES_ENTRIES      = 0
CURRENT_BLOCKED_EFFECT                    = A1-02
TYPECHECK_MISSING_MATERIAL                 = @types/node or exact source-reconciled equivalent
```

Do not infer lineage equivalence from a shared commit subject, repository name, or similar tree. Do not infer dependency installation from the existence of a Corepack or pnpm cache.

---

## 2. Parties, pens, and synchronization

Announce:

```text
G0
  role                  = RECOVERY_CUSTODIAN_AND_CANONICAL_DISPATCHER
  active scopes         = exact lineage decision, repin candidate, toolchain,
                          dependency materialization, successor handoff

A1.UI_BUILDER
  state                 = BLOCKED_NO_ACTIVE_UI_SOURCE_PEN_PENDING_RECOVERY
  old worktree          = READ_ONLY_UNTIL_RECONCILED
  synchronization       = ONE_RECOVERY_ACCEPTANCE_HANDOFF
  resume                = ASYNC_AFTER_EXACT SUCCESSOR_WORK_ORDER_ACCEPTED

C0
  state                 = DORMANT
  reason                = this is one sequential custody/lineage recovery;
                          no independent effect justifies a PEACH fork

A0
  state                 = PASSIVE_ACCOUNTABILITY_METADATA_ONLY

CUR0 / CUR1 / G3
  state                 = NO_ROUTINE_INVOCATION;NO_ACKNOWLEDGMENT_BARRIER
```

A1 holds no pen while waiting. Before any overlapping new A1 pen is released, reconcile the old A1 worktree's HEAD, index, dirty/untracked state, last executor receipt, lease, and fence. Silence and lease expiry are not proof of no write.

The one G0→A1 recovery handoff is a justified synchronization point because the source/toolchain contract changed and the prior delivery failed. Ordinary G0/A1 wave synchronization remains prohibited after acceptance.

---

## 3. Authority and prohibitions

### 3.1 Owner-authorized recovery effects

Subject to complete L5 orders, the Owner authorizes G0 to:

- read and digest the relevant Git common directory, refs, worktree registry, main worktree, old A1 worktree, and reported release checkout;
- preserve an immutable recovery copy and receipt for the dirty main `package.json` bytes and exact semantic diff;
- determine the canonical future A1 integration lineage from existing contracts, refs, release receipts, and source truth;
- create exactly one clean recovery worktree/branch from the admitted target tip;
- change only the canonical root manifest's package-manager semantic from exact pnpm 11.13.0 to exact pnpm 11.20.0 under the existing serialization convention;
- commit that one-field change on the target-derived recovery branch;
- promote one exact locally verified candidate branch/worktree as the A1 successor when the declared route permits it;
- acquire or activate exact Node.js 24.18.0 in an isolated owner-controlled toolchain location from the official Node distribution after signed-checksum verification, if it is not already admitted locally;
- use an attested Corepack launcher to obtain and invoke exact pnpm 11.20.0 in a private cache without global shims or shell-profile changes;
- fetch exact lockfile-bound public packages and materialize ignored dependency artifacts in the exact recovery-candidate worktree that may later be promoted as the A1 successor;
- run source-inspected, provider-free typecheck and focused UI verification;
- if the exact resumed UI verification contract requires it, run one separately fenced, time-bounded loopback-only ephemeral preview process under its own L5 order, with no external bind and mandatory teardown;
- freeze and deliver the successor snapshot, recovery receipt, and next A1 L5 order;
- and separately disposition the dirty main edit through its current main-line custodian without blocking A1 when safe.

### 3.2 Not authorized by this recovery

This work order does not authorize:

- overwriting, resetting, restoring, stashing, cleaning, formatting, staging, or silently discarding the dirty main worktree;
- copying the entire main `package.json` into A1;
- merging, rebasing, or cherry-picking main into the old A1 branch merely to transport the pin;
- force-updating a branch, sharing a Git index, writing another worktree without exact custody, or performing any remote Git write;
- changing dependencies, scripts, engines, workspace settings, `.npmrc`, patches, overrides, catalogs, lockfile content, UI source, backend, or generated product source as part of the one-field repin;
- `corepack use`, package-manager auto-pin, global `corepack enable`, global activation, `npm install -g`, `pnpm add`, `pnpm update`, `--force`, `--fix-lockfile`, `--update-checksums`, `--no-frozen-lockfile`, lockfile deletion/regeneration, manual symlinks, or copied `node_modules`;
- unrestricted lifecycle scripts, interactive build-script approval, Git-hook installation, provider calls, database migration/seed, service start other than the exact loopback-only ephemeral preview exception, browser download, production E2E, deploy, wallet, node, archive, relay, or chain effects;
- loading `.env` files or exposing registry, Netlify, Supabase, provider, wallet, or other credentials;
- or claiming integrated, deployed, LIVE, PRODUCT_6, or VALUE_6 from this local recovery.

---

## 4. Phase R0 — freeze the opening evidence and dirty-main custody

Before any write, emit `A1_RECOVERY_OPENING_BASELINE_RECEIPT` containing:

```text
canonical_repository_realpath_and_common_directory_digest
worktree_registry_digest
each_relevant_worktree_realpath_ref_HEAD_tree_index_dirty_and_untracked_digest
remote_tracking_ref_state_and_freshness_class_per_relevant_branch
merge_base_or_NO_COMMON_ANCESTOR_for_main_old_A1_and_release_candidates
commit_parent_graph_for_1deeafa_and_1eb556c
root_package_manifest_path_bytes_and_digest_per_lineage
packageManager_json_pointer_and_exact_value_per_lineage
engines_node_engines_pnpm_devEngines_and_other_runtime_declarations
node_version_files_Volta_mise_asdf_nvm_Netlify_Docker_and_CI_runtime_refs
pnpm_lock_workspace_config_npmrc_metadata_pnpmfile_patch_override_catalog_digests
source_confirmed_workspace_root_UI_package_selectors_and_verification_commands
node_modules_virtual_store_and_pnpm_store_inventory_per_worktree
old_A1_last_effect_receipt_lease_fence_and_checkpoint
observation_cutoff_utc
```

For the dirty main file, emit:

```text
MAIN_DIRTY_PACKAGE_JSON_CUSTODY_RECEIPT {
  worktree_realpath,
  ref_HEAD_tree_and_dirty_digest,
  path = package.json,
  HEAD_blob_digest,
  working_bytes_digest,
  exact_diff_digest,
  semantic_hunks = exact JSON pointers + before/after values and digests,
  unrelated_hunks_or_NONE,
  current_custodian_or_UNKNOWN,
  immutable_recovery_copy_ref_and_digest,
  recovery_access = READ_AND_DIGEST_ONLY,
  reconciliation_trigger
}
```

Treat the physical dirty main file as occupied until its own custodian resolves it. Do not run pnpm, Corepack, installers, formatters, generators, or validation scripts in that main worktree. At the recovery terminal, prove its bytes and dirty digest are unchanged unless a separate main-custodian L5 order independently committed the exact edit.

Independently emit `OLD_A1_WORKTREE_CUSTODY_RECEIPT` with the old worktree realpath, branch/HEAD/tree, index digest, and every staged, unstaged, and untracked path/mode/content digest, classified as source-affine, generated, or secret/private-candidate. Before the old route can be retired or its physical worktree removed, satisfy exactly one preservation branch for every noncommitted source-affine byte:

```text
IMMUTABLE_RECOVERY_COPY
  = a content-addressed, owner-only recovery copy with path, mode, byte digest,
    aggregate manifest digest, no-secret scan, and exact later disposition route

PHYSICAL_WORKTREE_QUARANTINE
  = keep the exact physical worktree and bytes immutable, prohibit cleanup,
    reuse, branch update, or removal, and hold a read-only quarantine fence until
    every byte is ported, explicitly rejected, or otherwise receipted
```

Generated artifacts need only a digested inventory when they are reproducible and not source authority. Never copy secret/private-candidate content into a receipt or agent-visible artifact; quarantine its physical location and record only path class, presence, and digest through the nonobserving broker. A commit/ref or delta manifest cannot stand in for uncommitted bytes.

Before any `git worktree`, checkout, index, commit, or ref command, admit `RECOVERY_GIT_EXECUTION_PROFILE`. Run every recovery Git command in a command-scoped clean environment and OS-enforced filesystem/network sandbox. At minimum:

- use an empty/private global config boundary; disable system/global config inheritance unless each admitted key is frozen;
- bind an empty reviewed `core.hooksPath`; disable commit/tag signing, credential helpers, fsmonitor, submodule recursion, shell aliases, and pager/editor invocation;
- inventory `.gitattributes`, smudge/clean/process filters, Git LFS, submodules, and any external checkout helper before worktree creation or checkout;
- prohibit external filters by default; any required filter gets its own sandboxed L5 with exact binary/digest, input/output, paths, egress, and terminal;
- permit writes only to the exact candidate worktree/index/ref/object/worktree-registry paths required by that command; keep main and every other worktree read-only/inaccessible;
- deny network and credential access for all local Git effects; and
- bind command bytes, clean environment, config projection, expected Git-common-directory writes, actual writes, and negative probes.

Do not inherit a GPG/SSH signer, askpass route, credential helper, filter process, or shell startup file. If this profile cannot be enforced, terminal `BLOCKED_GIT_EXECUTION_SANDBOX_UNAVAILABLE` before candidate creation.

Classify remote evidence separately:

```text
REMOTE_FRESHNESS = LOCAL_TRACKING_ONLY_UNVERIFIED
                 | READ_ONLY_LS_REMOTE_VERIFIED
```

Cached remote-tracking refs cannot prove current remote equality. Canonical-lineage selection may use them only as explicitly stale evidence and may not depend on current remote truth. If fresh remote truth is essential, release one exact read-only `ls-remote`-class L5: no checkout, fetch, local-ref update, object download, unbound credential-helper side effect, or remote write; bind endpoint class, exact requested refs, authenticated/nonauthenticated or nonobserving credential-broker route, access-log side effect, and sanitized result. Remote Git writes remain prohibited.

---

## 5. Phase R1 — select the canonical A1 target lineage

Do not assume that a branch named `main` is the integration target. Determine:

```text
T0 = exact canonical future A1 integration/release target tip
U0 = exact current old-A1 tip
B0 = exact old A1 snapshot base
M0 = exact current main tip
```

The selection receipt must bind the canonical plan/release registry, prior release commit receipt, remote refs with `REMOTE_FRESHNESS`, expected future integrator, source/interface coverage, and which lineage actually contains the current admitted UI/product baseline. If the decision requires current remote truth, `LOCAL_TRACKING_ONLY_UNVERIFIED` cannot terminally select `T0`.

Classify exactly one:

```text
PRESERVE_EXISTING_A1_LINE
  = T0 is an ancestor of U0
    AND old A1 worktree is clean/reconciled
    AND old A1 commits remain source/interface-compatible

CREATE_SUCCESSOR_A1_LINE
  = old A1 cannot safely descend from or rejoin T0
    OR its interface/source evidence is stale

AMBIGUOUS_CANONICAL_TARGET
  = contracts/receipts/refs do not select one target without changing product meaning
```

The report suggests—but does not by itself admit—that `1eb556c...` is the release-line candidate because it is the reported release commit and release checkout base. If proven, the fact that `1eb556c...` is not an ancestor of current main does not invalidate A1 relative to that release target; it proves only that current main is a different lineage. Conversely, if current main is now the canonical target, do not preserve the old A1 branch merely because it already exists.

`AMBIGUOUS_CANONICAL_TARGET` blocks only the successor-baseline cone and returns one falsifiable target-selection predicate. It does not authorize a merge.

---

## 6. Phase R2 — create the exact pnpm semantic-port commit

### 6.1 Target-derived candidate

Create exactly one clean recovery worktree and branch from:

- `U0` for `PRESERVE_EXISTING_A1_LINE`; or
- `T0` for `CREATE_SUCCESSOR_A1_LINE`.

Never base this recovery worktree on the dirty main working tree. Never copy the whole donor file.

### 6.2 Sole tracked mutation

Under one source/package-metadata L5 order, change only the canonical root manifest pointer:

```text
/packageManager:
  before semantic version = pnpm 11.13.0
  after semantic version  = pnpm 11.20.0
```

If the admitted manifest convention is the simple legacy field reported by A1, the exact resulting value is `pnpm@11.20.0`. Preserve an integrity suffix only when the existing admitted serialization uses one and its exact pnpm 11.20.0 successor is independently verified. Do not use `latest`, a range, a truncated digest, or `corepack use`.

The Owner's exact requested pnpm 11.20.0 value is the authority; the dirty main edit is evidence and a semantic donor, not canonical history.

Require:

```text
CHANGED_TRACKED_PATHS                  = package.json only
CHANGED_JSON_POINTERS                 = /packageManager only
DEPENDENCY_COORDINATE_DELTA_COUNT     = 0
SCRIPT_OR_ENGINE_DELTA_COUNT          = 0
PNPM_LOCKFILE_BYTE_EQUAL              = true
WORKSPACE_CONFIG_BYTE_EQUAL           = true
NPMRC_AND_PNPMFILE_BYTE_EQUAL         = true
PATCH_OVERRIDE_CATALOG_BYTE_EQUAL     = true
```

Commit the change as one atomic commit `P1` under `RECOVERY_GIT_EXECUTION_PROFILE`. No hook, signer, filter, credential helper, or network route may execute merely to create this metadata commit; prove the Git common-directory hook/config digest and every forbidden path unchanged. Bind `P1` parent, tree, patch ID, semantic hunk digest, changed paths, and clean recovery worktree. pnpm v11's legacy `packageManager` field normally does not write its resolution into the lockfile; byte equality, not that expectation, controls this terminal.

### 6.3 Keep the change in a candidate namespace until verification

`P1` remains on the recovery-candidate branch/worktree through R3-R6. It must not advance, replace, fast-forward, or become the canonical A1 ref before one exact R7 promotion predicate passes: either full unblock green or the narrowly defined materialized-next-source-diagnostic branch. A failed pin, acquisition, install, or unrelated validation therefore leaves the canonical A1 ref unchanged and requires no reset or force update.

For `PRESERVE_EXISTING_A1_LINE`, the candidate descends from `U0`. Retain the old checked-out A1 branch/ref and worktree unchanged while the candidate is verified. Do not attempt to update a branch checked out in another worktree from the recovery worktree.

For `CREATE_SUCCESSOR_A1_LINE`, retain the complete old A1 branch/ref and immutable tip `U0` as source evidence; a delta manifest alone is not preservation. Before releasing A1 on the successor, classify every previously completed A1 effect:

```text
EQUIVALENT_ON_CANDIDATE
PORTED_BY_EXACT_BOUNDED_COMMIT
NOT_PRESENT_RESUME_AT_THIS_EFFECT
INDETERMINATE_QUARANTINE_AFFECTED_SCOPE
```

`PORTED_BY_EXACT_BOUNDED_COMMIT` is admissible here only when that port already has a valid source-affine receipt on the candidate. This recovery does not give G0 a UI-source pen and may not create such a port itself. Otherwise preserve the old source ref, freeze `A1_COMPLETED_EFFECT_PORT_MANIFEST` as read-only evidence for a later A1-authored bounded order, and set `A1_RESUME_EFFECT_ID` to the earliest missing effect, possibly `A1-01`. Do not merge, rebase, cherry-pick, apply a raw whole-tree patch, or silently credit an old-line receipt.

Define `CANDIDATE_TIP = P1` plus any separately receipted completed-effect preservation commits. R3-R6 bind this exact tip and tree. Do not update `/private/tmp/agng-netlify-release`, a production/release ref, or any remote ref from this A1 recovery. Adoption by the canonical release checkout remains a separate G0 release effect.

Prepare, but do not yet admit, `A1_TOOLCHAIN_SNAPSHOT_SUCCESSOR_CANDIDATE` with predecessor snapshot, target-lineage receipt, candidate commits, source/interface/route/schema/lock/test digests, exact candidate branch/worktree, superseded fields, allowed/forbidden paths, and future integration target. The old snapshot remains historical; never edit its receipt in place.

---

## 7. Phase R3 — activate exact Node 24.18.0 and pnpm 11.20.0

### 7.0 Clean process environment

Launch every Git, acquisition, Node, Corepack, pnpm, lifecycle, typecheck, and validation process from `env -i` or an OS-equivalent empty environment plus one command-specific allowlist. Freeze the exact names and values needed for platform operation, such as the admitted `PATH`, private `HOME`/`TMPDIR`, locale, `CI`, explicit Corepack controls, and an empty reviewed npm user-config path. Add CA/proxy/registry variables only to the exact acquisition command that needs them and bind their nonsecret destination semantics without logging credentials.

Unless individually admitted with exact bytes and purpose, require absence of `NODE_OPTIONS`, `NODE_PATH`, `LD_PRELOAD`, every `DYLD_*`, `NPM_CONFIG_*`/`npm_config_*`, `PNPM_*`, `COREPACK_*`, `GIT_*`, proxy/registry/CA overrides, shell startup variables, package-runner injection, and test/build preload variables. The explicitly listed Corepack variables below are the only default Corepack exceptions. Bind the effective child environment by names plus value digests and prove no denied execution-control variable reached any subprocess.

### 7.1 Node

Source-resolve an existing exact Node 24.18.0 installation first. Bind absolute binary realpath, platform/architecture, SHA-256, source receipt, and output `v24.18.0`.

Before any executable archive/package payload download or first execution, freeze `A1_TOOLCHAIN_SUPPLY_CHAIN_ADMISSION_MANIFEST`. Read-only acquisition of signed release metadata may precede the manifest. For Node it binds the exact platform archive name, expected SHA-256 derived from the verified signed release manifest, a pre-admitted Node release-key keyring and exact accepted fingerprints, signature algorithm, distribution origin, extraction target, and rejection route. A signing key fetched and trusted from the same unverified archive channel is not an admitted trust root.

If Node is absent, release a separate local-toolchain L5 order to obtain the exact official Node 24.18.0 archive and detached signed `SHASUMS256` material for the host architecture. Verify the detached signature against the pre-admitted keyring, then the archive digest, before extraction. Extract atomically into a new mode-0700 owner-controlled directory outside every Git worktree; reject absolute paths, traversal, symlinks or hardlinks that escape the target, unexpected ownership/mode, and any pre-existing conflicting destination. Do not use Homebrew, mutate a system installation, edit a shell profile, or select a floating Node 24 release.

Ambient Node 26.7.0 remains installed but inadmissible for this A1 effect.

### 7.2 Corepack and pnpm

Resolve the Corepack launcher associated with or explicitly admitted for the Node 24 toolchain. Invoke it by exact absolute path; do not install global shims. Before first execution of any newly acquired Corepack or pnpm bytes, the supply-chain manifest must bind the exact package name/version, registry origin, expected npm `dist.integrity`, tarball SHA-256, executable-file digest set, and signature/provenance metadata available for that exact release. Acquisition and admission are separate: bytes observed after download cannot define their own expected integrity.

If that launcher is absent or cannot verify exact pnpm 11.20.0, release a separate cache-local Corepack acquisition L5 order bound to the pre-frozen official npm coordinate and integrity; invoke it through Node 24 without `npx`, global installation, shim creation, or profile mutation. Extract or materialize into a new owner-only cache using atomic rename and the same path, symlink, ownership, and escape checks as Node. Use a mode-0700 work-order-specific `HOME` and `COREPACK_HOME` outside Git, with at least:

```text
PATH                         = admitted Node 24 directory first; minimal remaining path
COREPACK_DEFAULT_TO_LATEST   = 0
COREPACK_ENABLE_AUTO_PIN     = 0
COREPACK_ENABLE_DOWNLOAD_PROMPT = 0
CI                           = 1
```

Do not disable project package-manager enforcement. Invoke pnpm through the exact Corepack route supported by the admitted binary, not an ambient `pnpm` command. Corepack may fetch exact pnpm 11.20.0 into its private cache; bind the registry coordinate, integrity, bytes, access-log side effect, and resulting executable identity.

Reconcile every root and A1-consumer `packageManager`, `engines.node`, `engines.pnpm`, `devEngines`, version-file, CI, Netlify, Docker, Volta, mise/asdf/nvm, lockfile-version, and Corepack declaration. Exact Node 24.18.0 and pnpm 11.20.0 must fall inside every applicable root and actual consumer constraint. An incompatible declaration is `BLOCKED_PROJECT_TOOLCHAIN_CONSTRAINT_INCOMPATIBLE`, not a warning.

Classify pnpm-managed runtime behavior before any fetch/install:

```text
PNPM_MANAGED_RUNTIME_STATE = NONE
                           | EXACT_NODE_24_18_0_SOURCE_AND_INTEGRITY_ADMITTED
                           | CONFLICT_OR_UNADMITTED
```

When the externally attested Node binary is the selected runtime, pnpm may not resolve, download, or bin-link another runtime. Use the exact source-supported `--no-runtime` command option or equivalent verified pnpm 11.20 configuration for every fetch/materialization command that can manage a runtime. If a fetch form cannot enforce that semantic, do not use that fetch form. Prove every lifecycle command, package script, typecheck, and focused test executes with the admitted Node `process.execPath` and `v24.18.0`.

`CONFLICT_OR_UNADMITTED` terminals as `BLOCKED_PNPM_MANAGED_RUNTIME_CONFLICT`; do not install.

Pre-install predicates:

```text
NODE_VERSION                              = v24.18.0
PROCESS_EXECPATH                          = exact admitted Node binary
PROJECT_PACKAGE_MANAGER                   = pnpm@11.20.0 under admitted serialization
COREPACK_MEDIATED_PNPM_VERSION             = 11.20.0
PNPM_CHILD_NODE_VERSION                    = v24.18.0
AMBIENT_NODE_26_USED                       = false
AMBIENT_OR_GLOBAL_PNPM_USED                = false
GLOBAL_SHIM_OR_PROFILE_MUTATION_COUNT      = 0
PROJECT_AND_CONSUMER_TOOLCHAIN_CONSTRAINTS = COMPATIBLE
PNPM_MANAGED_RUNTIME_STATE                 = NONE | EXACT_NODE_24_18_0_SOURCE_AND_INTEGRITY_ADMITTED
UNADMITTED_RUNTIME_DOWNLOAD_COUNT          = 0
```

If any predicate fails, do not install.

---

## 8. Phase R4 — prove the dependency and lockfile are sufficient

From exact workspace metadata, resolve the package(s) whose typecheck consumes Node types. Classify:

```text
AT_TYPES_NODE_STATE = DECLARED_AND_LOCKED
                    | NOT_DECLARED
                    | DECLARED_NOT_LOCKED
                    | LOCKED_NOT_REACHABLE_BY_CONSUMER
```

Only `DECLARED_AND_LOCKED` proceeds. Do not use `NODE_PATH`, manual symlinks, copied modules, another worktree's install, or `pnpm add`. A missing declaration/importer/lock entry is a separate dependency-source successor, not permission to mutate the lockfile here.

Inspect before execution:

- all root/workspace `preinstall`, `install`, `postinstall`, and `prepare` scripts;
- pnpm hooks and patch files;
- dependency build-script policy such as exact allow/ignore lists;
- native builds or packages that download binaries;
- source-confirmed typecheck/lint/test command expansion;
- and every command's expected paths, network, subprocess, and external effects.

A script name is not evidence that it is safe.

Before constructing a validation command set, compute `A1_PROVISIONAL_RESUME_EFFECT_ID` from the current candidate tree and the completed-effect equivalence matrix. Build `A1_PROVISIONAL_NEXT_ORDER_COMMAND_CLOSURE` only from that exact effect's source-declared commands and inputs. For `CREATE_SUCCESSOR_A1_LINE`, this may be `A1-01`; do not default to A1-02.

---

## 9. Phase R5 — fetch and materialize dependencies

### 9.1 Sanitized environment and store

Use an A1-recovery-specific pnpm store/cache and the source-declared virtual-store layout. Do not share another worktree's `node_modules`; do not use another lane's generated modules as terminal evidence. Keep all application/provider/database/deploy/wallet/node credentials absent. Read effective registry/proxy configuration only through a values-redacted projection.

Before running pnpm, any `.pnpmfile*`, lifecycle code, typecheck, lint, unit test, component test, build, or preview command, prove an OS-enforced sandbox. Post-hoc hashing is not containment. The sandbox must:

- make the Git common directory and every noncandidate worktree read-only or inaccessible;
- permit writes only to the exact candidate's declared generated dependency/test paths, its private mode-0700 cache/store/HOME, and one bounded temporary directory;
- make all other filesystem targets read-only or inaccessible, including user configuration and secret locations;
- start with no inherited provider, database, deploy, wallet, registry-token, application, or signing credentials;
- deny all network during offline materialization and validation;
- and, only during separately receipted acquisition/hydration, allow exact HTTPS egress to the frozen Node distribution or package-registry artifact origins and coordinates.

The sandbox profile, mount/path policy, egress rules, process tree, time/resource limits, and negative escape probes must be digested. If the host cannot enforce this boundary, stop at `BLOCKED_EXECUTION_SANDBOX_UNAVAILABLE`; do not run project or package-manager code.

If the successor A1 worktree unexpectedly contains dependency artifacts, inventory their realpaths, symlink targets, `.modules.yaml`, generating pnpm version, and partial state. Do not delete them blindly. Reconcile or quarantine them under a generated-artifact cleanup L5 order before a new install.

### 9.2 Bounded fetch

Select exactly one source-compatible strategy from the exact pnpm 11.20 help output:

```text
FETCH_THEN_OFFLINE
  = hydrate every exact frozen-lockfile coordinate into the dedicated store,
    then materialize with network denied and offline semantics

SINGLE_BOUNDED_ONLINE_FROZEN_INSTALL
  = permitted only when exact pnpm 11.20 lacks a viable fetch form that can
    suppress managed runtimes and preserve the required workspace semantics;
    run one frozen, scripts-disabled, no-runtime installation under the same
    exact registry-coordinate egress allowlist
```

For `FETCH_THEN_OFFLINE`, cache hydration is a mandatory predecessor. Bind the exact fetch command, pnpm/config digest, store directory, virtual-store policy, platform, architecture, libc/ABI, runtime-suppression semantics, package coordinates, and completion inventory. The offline materialization must use those identical values and prove the complete store before it begins. It may not start from a merely partial or ambient cache.

For `SINGLE_BOUNDED_ONLINE_FROZEN_INSTALL`, the exact command must preserve `--frozen-lockfile`, `--ignore-scripts`, and `--no-runtime` semantics. Network remains limited to the already admitted lockfile coordinates and integrities; package-on-demand, browser, provider, telemetry, Git, arbitrary binary-host, and fallback-registry traffic is denied.

Record requested package/version/integrity, registry origin class, bytes, result, and unavoidable access-log side effects. Do not switch registries, lower TLS or integrity checks, use mutable Git refs, or accept a tarball that disagrees with the lockfile. An ambiguous fetch is reconciled before retry. If an admitted lockfile coordinate is private and cannot be fetched without a credential, stop at one exact nonobserving secret-handoff prerequisite; never inherit a user-level token or print `.npmrc` values.

### 9.3 First materialization mode

At the source-resolved workspace root, use the exact pnpm 11.20 equivalent of one admitted strategy:

```text
FETCH_THEN_OFFLINE:
  pnpm install --offline --frozen-lockfile --ignore-scripts --no-runtime

SINGLE_BOUNDED_ONLINE_FROZEN_INSTALL:
  pnpm install --frozen-lockfile --ignore-scripts --no-runtime
```

The literal commands and option placement must be confirmed against the admitted pnpm `--help`; the semantics are mandatory. If the exact CLI expresses runtime suppression differently, bind that exact equivalent and its negative runtime-download proof. `--ignore-scripts` is the initial containment profile, not a claim that all dependency build semantics are complete.

Allowed writes are only pnpm-generated ignored dependency artifacts in the exact successor worktree and the declared private stores/caches. The install may not change any tracked file or create a nonignored untracked file.

`A1_PROVISIONAL_NEXT_ORDER_COMMAND_CLOSURE` contains every non-service command the provisionally resumed A1 order will actually require, including a build only when that exact order uses it. Preview/server commands are excluded from the ordinary recovery sandbox because they open a listener and conflict with the no-service/network boundary. If the next A1 effect cannot begin safely without preview, release the separately authorized local-ephemeral-listener L5 with exact loopback address/port, no external bind, lifetime, process receipt, teardown, and negative external probe; a skipped preview cannot support pass.

```text
EXACT_LOCAL_PREVIEW_PASS
  → prove listener teardown and negative external reachability, bind the receipt,
    and re-enter R6 with that receipt satisfying only the exact preview predicate

EXACT_LOCAL_PREVIEW_FAIL
  → terminal BLOCKED_NEXT_ORDER_REQUIRES_LOCAL_PREVIEW_EFFECT with fingerprint

EXACT_LOCAL_PREVIEW_OUTCOME_UNKNOWN
  → contain the process/port, quarantine the affected scope, prohibit another
    listener, and terminal OUTCOME_UNKNOWN_LOCAL_PREVIEW_EFFECT
```

Do not execute the closure during R5; R6 executes each exact command at most once for a fixed candidate tree/environment. If typecheck or any required next-order command proves that one exact generated/native artifact is missing because a lifecycle script was suppressed, stop the ordinary path at `BLOCKED_EXACT_INSTALL_SCRIPT_REQUIRED` and release one separate script-specific L5 order binding package/version/integrity, exact script digest, cwd, expected outputs, allowed subprocesses/domains, resource/time limits, rollback, and source/Git-common-directory negative writes. Never rerun all scripts unrestricted, and never release an A1 order whose required command closure has not passed or reached the exact source-diagnostic disposition.

The script-specific order has exactly these results:

```text
EXACT_INSTALL_SCRIPT_PASS
  → verify expected artifact bytes/provenance, sandbox and tracked/forbidden-write
    negatives; rerun only the originally failing command and the not-yet-run
    remainder of the same command closure; then re-enter R6

EXACT_INSTALL_SCRIPT_FAIL
  → rollback or quarantine the script outputs, bind the failure fingerprint,
    and terminal BLOCKED_EXACT_INSTALL_SCRIPT_REQUIRED

EXACT_INSTALL_SCRIPT_OUTCOME_UNKNOWN
  → quarantine the candidate generated paths and store, prohibit retry or A1
    release, and terminal OUTCOME_UNKNOWN_EXACT_INSTALL_SCRIPT
```

An exact command receipt may be reused only when command bytes, cwd, candidate tree, dependency/store digest, sandbox profile, environment, and evidence window are identical. Never rerun an already-passing command merely to reconstruct a wave.

Do not make a second fresh installation a prerequisite for A1's immediate resume unless the bound A1 verification profile already requires it. Reproducibility reinstallation remains due at the later A1/integration terminal; this recovery optimizes for the minimum proven unblock.

---

## 10. Phase R6 — verify the actual unblock

Immediately after materialization:

1. rehash `package.json`, lockfile, workspace config, `.npmrc`, pnpm hooks, patches, overrides, catalogs, and every tracked toolchain declaration;
2. require staged/unstaged tracked delta empty and nonignored-untracked delta empty;
3. verify the candidate worktree/index/ref, frozen `T0`/`U0`/`B0` objects, hooks/config, worktree-registration controls, and candidate dependency/toolchain inputs are unchanged except the separately receipted candidate-branch creation, `P1`, and any already-admitted candidate preservation commits. Separately receipted, nonoverlapping writes to other refs/worktrees/objects are asynchronous deltas, not an A1 barrier. Reclassify only when such a delta changes the selected target, ancestry, interface, or other frozen candidate assumption;
4. re-run exact Node/Corepack/pnpm activation predicates;
5. prove `@types/node` resolves from each exact consuming workspace/package execution context and record only package name, version, importer/lock reference, and test result—not an assumed filesystem layout;
6. run the exact manifest-bound typecheck command from its declared cwd through the admitted Node/Corepack/pnpm path;
7. if typecheck passes, run the complete `A1_PROVISIONAL_NEXT_ORDER_COMMAND_CLOSURE`, limited to the source-inspected lint/unit/component/build commands actually required by `A1_PROVISIONAL_RESUME_EFFECT_ID`; exclude preview/server commands;
8. deny network during validation except an exact separately admitted read; prohibit remote fonts, telemetry, provider calls, real auth/wallet, service fallback, migrations, browser downloads, and production E2E;
9. scan source, generated test output, logs, console, DOM/URL artifacts, and receipts for secrets/private content;
10. bind dependency-store integrity, lockfile integrity, peer/engine results, ignored build-script warnings, and every generated artifact disposition;
11. require every applicable root/consumer Node and pnpm constraint to admit the exact toolchain; individually disposition every dependency peer/engine exception, with no unresolved incompatible constraint on a pass terminal; and
12. repeat sandbox escape, forbidden-network, other-worktree, Git-common-directory, and secret-path negative probes after the command closure.

`node_modules` entry counts are observational only. The decisive proof is package-manager-mediated consumer resolution plus the exact typecheck result under Node 24.18.0/pnpm 11.20.0.

If the missing-Node-types diagnostic disappears but typecheck exposes a new exact source diagnostic, classify `A1_TOOLCHAIN_MATERIALIZED_NEXT_SOURCE_DIAGNOSTIC`. This closes the toolchain unblock without falsely passing A1-02; preserve the install and route the minimum source correction. Do not reinstall against unchanged inputs.

---

## 11. Phase R7 — deliver and resume A1

### 11.1 Compute the exact successor and resume effect

After R6, revalidate `A1_PROVISIONAL_RESUME_EFFECT_ID` from a receipt-to-candidate-tree validation and freeze final `A1_RESUME_EFFECT_ID`; never take it from the old narrative label `A1-02`. For every completed A1 effect and substep, prove its exact output paths, byte/content digests, semantic/interface bindings, and required test evidence are present and current on `CANDIDATE_TIP`. The resume ID is the earliest effect whose proof fails.

```text
PRESERVE_EXISTING_A1_LINE
  → A1-02 is permitted only when every A1-01 output and every claimed
    completed A1-02 substep revalidates on CANDIDATE_TIP

CREATE_SUCCESSOR_A1_LINE
  → resume at the earliest EQUIVALENT/PORTED proof gap, including A1-01
    when its artifacts are absent or stale
```

Never replay a step whose current candidate-bound receipt remains valid, and never credit a receipt bound only to a retired lineage. If final and provisional resume IDs match, bind the already executed closure. If they differ without a new source diagnostic, compute the final effect's exact command closure, reuse only still-valid identical command receipts, execute each remaining command once, and return through R6 before promotion. If the toolchain is green but a new source diagnostic exists, the exact correction effect for that fingerprint becomes the resume effect and the failed diagnostic is its explicit command-closure disposition; its post-correction verification runs inside that A1 order, not prematurely in recovery.

Classify the candidate before promotion:

```text
FULL_UNBLOCK_CANDIDATE
  = exact toolchain, frozen install, consumer resolution, every applicable R6
    predicate, and the final next-order command closure all PASS

CORRECTION_ENVIRONMENT_CANDIDATE
  = exact toolchain, frozen install, and consumer resolution PASS
    AND the original missing-Node-types/toolchain fingerprint is eliminated
    AND exactly one new source-diagnostic fingerprint is bound
    AND no lock/integrity/sandbox/engine/lifecycle/external-effect predicate fails
    AND the successor is labeled correction-only with no claim that post-fix
        typecheck or command closure passed

NO_PROMOTION
  = every other state
```

Only the first two classes may enter §11.2. A command-closure failure that is neither the exact admitted new-source diagnostic nor the exact lifecycle branch terminals `BLOCKED_NEXT_ORDER_COMMAND_CLOSURE` and leaves the canonical A1 ref unchanged.

### 11.2 Close G0 recovery custody before A1 custody

Freeze the recovery result and its durable outbox object before releasing G0's candidate-worktree pen:

```text
A1_TOOLCHAIN_RECOVERY_RESULT_ENVELOPE {
  parent_contract_digests,
  opening_baseline_receipt,
  dirty_main_custody_receipt,
  target_lineage_selection_receipt,
  P1_commit_tree_and_semantic_port_receipt,
  successor_snapshot_candidate_path_and_digest,
  candidate_A1_worktree_branch_HEAD_tree_dirty_digest,
  Node_Corepack_pnpm_attestations,
  dependency_fetch_and_materialization_receipts,
  at_types_node_consumer_proof,
  typecheck_and_next_order_command_closure_results,
  recovery_materialization_state,
  A1_RESUME_EFFECT_ID,
  correlation_id,
  semantic_idempotency_key
}
```

Before release, emit `A1_RECOVERY_INPUT_SEAL`: content-address and rehash the candidate tracked tree, generated dependency tree, exact pnpm store entries, Node/Corepack/pnpm binaries, config, and every command-closure input. Atomically place reusable toolchain/store inputs behind an OS-enforced read-only seal or retain them inside the exact fenced custody set; mode 0700 alone is insufficient against another same-user process. Record every still-mutable generated path explicitly.

G0 durably persists that exact result envelope and its outbox reference, then emits `G0_RECOVERY_WORKTREE_PEN_RELEASE_RECEIPT` binding the input seal, candidate branch/HEAD/tree, index, tracked/ignored/nonignored state, generated dependency-artifact inventory, running processes, leases, fence lineage, and the immutable result/outbox references. Release or terminate every G0 process able to mutate that physical worktree or sealed inputs. No A1 claim may be created before this receipt passes.

After `OLD_A1_WORKTREE_CUSTODY_RECEIPT` proves every uncommitted source-affine byte is durably copied or physically quarantined, G0 uses a separate successor-registry transition pen to promote the already verified candidate branch/worktree as the canonical A1 successor. Promotion is a registry/CAS designation of the existing candidate bytes; it does not update the old checked-out A1 branch from another worktree. The old branch/ref and any quarantined physical bytes remain immutable historical source evidence. G0 then admits `A1_TOOLCHAIN_SNAPSHOT_SUCCESSOR_RECEIPT` and releases the promotion pen.

### 11.3 Two-stage delivery; the offer is not mutation authority

First durably deliver an immutable `A1_RESUME_WORK_ORDER_OFFER`. It binds the successor snapshot, proposed scope, baseline, resume effect, operation digest, terminal routes, correlation ID, and semantic idempotency key, but carries no mutation authority, active claim, lease, or fence. A1 may emit `A1_RESUME_WORK_ORDER_OFFER_ACCEPTED` after digest-verifying durable receipt. This event is readiness only and is not PEACH, custody, or execution.

If offer delivery remains pending, terminal as `PARKED_A1_RESUME_OFFER_DELIVERY_PENDING`: preserve the durable outbox/idempotency entry, hold zero A1 or G0 worktree pens, and retry only delivery of the same immutable offer bytes when the receiver event occurs.

Only after offer acceptance:

```text
G0 performs exact A1 resource-scope claim/custody CAS over the physical
  worktree, generated dependency tree, mutable store/cache inputs, and toolchain seal
→ G0 creates the bounded lease, write_start_by, expiry, and current fence
→ G0 finalizes one exact A1 L5 work order binding those exact values
→ G0 durably enqueues the exact final work-order bytes and digest
→ A1 verifies and durably accepts those exact bytes
```

Only A1's digest-verifying receiver may then emit:

```text
🍑.G0_A1_FINAL_RESUME_WORK_ORDER_ACCEPTED
```

PEACH means acceptance of the final immutable L5 bytes only; it does not mean lease, execution, or success. A prior offer acceptance cannot cover a later claim/lease/fence revision.

After final acceptance:

```text
→ A1 accepts lease
→ A1 rehashes the successor baseline and every recovery-input seal member
→ A1 resumes A1_RESUME_EFFECT_ID
```

Any drift before the first A1 write blocks as `BLOCKED_SUCCESSOR_BASELINE_OR_INPUT_SEAL_DRIFT_NO_EFFECT`, releases the claim only after authoritative no-effect proof, and emits no resumed-effect success. Indeterminate drift/write state uses `OUTCOME_UNKNOWN_A1_LEASE_OR_WRITE` and retains the quarantine fence.

If final L5 delivery or acceptance remains pending after the claim, hold it only until the exact `write_start_by`/delivery deadline while querying the durable outbox, receiver inbox and session epoch, A1 lease state, process/worktree baseline, and effect ledger. Release the claim/lease/fence and mark the final L5 revision `SUPERSEDED_NO_EFFECT` only when that complete evidence proves both `NO_RECEIVER_ACCEPTANCE` and `NO_EFFECT`. Then terminal as `PARKED_A1_FINAL_WORK_ORDER_DELIVERY_PENDING_NO_EFFECT`; a later attempt requires a new CAS and final L5 revision. Silence, timeout, an expired lease, or missing evidence is not that proof. Any indeterminate acceptance or effect state quarantines only the overlapping A1 scope as `OUTCOME_UNKNOWN_A1_FINAL_WORK_ORDER_DELIVERY`; do not rotate the fence or assign a replacement writer until reconciled.

If A1 accepts the final work-order bytes but does not accept its lease by `write_start_by`, reconcile the durable lease ledger, executor/process state, worktree baseline, and effect ledger. Only authoritative `NO_LEASE_ACCEPTANCE_AND_NO_EFFECT` proof releases the claim/lease/fence and terminals as `PARKED_A1_LEASE_ACCEPTANCE_PENDING_NO_EFFECT`; any indeterminate write state terminals as `OUTCOME_UNKNOWN_A1_LEASE_OR_WRITE` and quarantines the overlap. `A1_TOOLCHAIN_UNBLOCK_PASS` requires the final PEACH, A1 lease-acceptance receipt, successor-baseline verification, and the first fresh evidence for the exact resumed effect.

After this one final-work-order acceptance, G0 and A1 return to their asynchronous snapshot-then-join topology.

---

## 12. Main dirty-edit disposition is independent and nonblocking

The A1 recovery neither erases nor canonizes the dirty main edit.

After the immutable dirty-file receipt exists, the current main-line custodian may, under a separate L5 order, commit the exact one-field main repin if and only if:

- main has no conflicting or unknown active writer;
- the dirty diff contains no unrelated hunk;
- its root toolchain conventions independently admit pnpm 11.20.0;
- lockfile and dependency bytes remain unchanged;
- and the commit is current-main-affine.

Otherwise preserve it uncommitted for its current custodian and report one reconciliation trigger. A1's successful successor does not wait for this main disposition when its admitted integration target is a different proven lineage. Record semantic equivalence between divergent repin commits so later integration deduplicates the hunk instead of applying it twice.

---

## 13. Exact terminal states and fail-closed branches

Emit exactly one recovery terminal:

```text
A1_TOOLCHAIN_UNBLOCK_PASS
A1_TOOLCHAIN_MATERIALIZED_NEXT_SOURCE_DIAGNOSTIC
PARKED_A1_RESUME_OFFER_DELIVERY_PENDING
PARKED_A1_FINAL_WORK_ORDER_DELIVERY_PENDING_NO_EFFECT
OUTCOME_UNKNOWN_A1_FINAL_WORK_ORDER_DELIVERY
PARKED_A1_LEASE_ACCEPTANCE_PENDING_NO_EFFECT
OUTCOME_UNKNOWN_A1_LEASE_OR_WRITE
BLOCKED_CANONICAL_A1_TARGET_AMBIGUOUS
BLOCKED_OLD_A1_CUSTODY_OR_OUTCOME_UNKNOWN
BLOCKED_PACKAGE_MANAGER_SOURCE_MANIFEST_MISMATCH
BLOCKED_SEMANTIC_PORT_CONFLICT
BLOCKED_GIT_EXECUTION_SANDBOX_UNAVAILABLE
BLOCKED_EXACT_NODE_24_18_0_MISSING_OR_UNVERIFIED
BLOCKED_COREPACK_OR_PNPM_11_20_0_MISSING_OR_UNVERIFIED
BLOCKED_TOOLCHAIN_SUPPLY_CHAIN_ADMISSION
BLOCKED_PROJECT_TOOLCHAIN_CONSTRAINT_INCOMPATIBLE
BLOCKED_PNPM_MANAGED_RUNTIME_CONFLICT
BLOCKED_EXECUTION_SANDBOX_UNAVAILABLE
BLOCKED_DEPENDENCY_DECLARATION_OR_LOCK_ENTRY_MISSING
BLOCKED_PRIVATE_REGISTRY_CREDENTIAL_HANDOFF_REQUIRED
BLOCKED_FROZEN_INSTALL_LOCK_OR_INTEGRITY_FAILURE
BLOCKED_EXACT_INSTALL_SCRIPT_REQUIRED
BLOCKED_NEXT_ORDER_COMMAND_CLOSURE
BLOCKED_NEXT_ORDER_REQUIRES_LOCAL_PREVIEW_EFFECT
BLOCKED_SUCCESSOR_BASELINE_OR_INPUT_SEAL_DRIFT_NO_EFFECT
OUTCOME_UNKNOWN_EXACT_INSTALL_SCRIPT
OUTCOME_UNKNOWN_LOCAL_PREVIEW_EFFECT
OUTCOME_UNKNOWN_PARTIAL_FETCH_OR_INSTALL
```

Rules:

- A missing Node binary releases the separate verified official-toolchain acquisition effect automatically; it is not a reason to fall back to Node 26.
- A lock/manifest mismatch never releases a non-frozen install.
- An integrity mismatch never releases checksum update or registry switching.
- A partial/unknown install is inventoried and reconciled before any reinstall.
- A new source diagnostic does not invalidate a successful dependency install.
- `A1_TOOLCHAIN_UNBLOCK_PASS` requires final A1 work-order PEACH acceptance, lease acceptance, baseline verification, and fresh resumed-effect evidence. `A1_TOOLCHAIN_MATERIALIZED_NEXT_SOURCE_DIAGNOSTIC` requires the corresponding exact correction order to reach the same activation boundary. A pending delivery or lease uses its exact parked/unknown terminal instead.
- Offer-pending and every proven-no-effect terminal hold zero affected worktree pens. Every `OUTCOME_UNKNOWN_*` terminal and `BLOCKED_OLD_A1_CUSTODY_OR_OUTCOME_UNKNOWN` retains or quarantines only the overlapping fence until reconciled; it never releases that scope merely because time elapsed.
- A failure parks only this toolchain/A1 verification cone; G0's disjoint live lane continues.
- Every other wait or block releases all pens held by the affected cone and names one terminating event; no idle watcher.

---

## 14. Required terminal report

Return one compact report containing:

For any field whose phase was not reached, report `NOT_REACHED_DUE_TO_<EXACT_RECOVERY_TERMINAL>`; never fabricate a receipt merely to populate the schema.

```text
PARENT_DIGESTS_VERIFIED
OPENING_BASELINE_RECEIPT
MAIN_HEAD_TREE_AND_DIRTY_DIGEST
MAIN_DIRTY_PACKAGE_JSON_CUSTODY_RECEIPT
MAIN_DIRTY_PACKAGE_JSON_PRESERVED_UNCHANGED
MAIN_REPIN_DISPOSITION = COMMITTED_SEPARATE_L5 | PRESERVED_UNCOMMITTED
OLD_A1_WORKTREE_CUSTODY_RECEIPT
OLD_A1_UNCOMMITTED_SOURCE_PRESERVATION_OR_QUARANTINE_RECEIPT

B0_M0_U0_T0_COMMITS_AND_ANCESTRY
REMOTE_FRESHNESS
READ_ONLY_REMOTE_VERIFICATION_RECEIPT_OR_NOT_USED
CANONICAL_A1_TARGET_LINEAGE
LINEAGE_ROUTE = PRESERVE_EXISTING_A1_LINE | CREATE_SUCCESSOR_A1_LINE | NOT_SELECTED_BLOCKED
OLD_A1_PEN = RELEASED | QUARANTINED_OUTCOME_UNKNOWN
OLD_A1_JOIN_ROUTE = RETAINED | RETIRED

PNPM_SEMANTIC_PORT_COMMIT_P1
P1_PARENT_TREE_PATCH_AND_HUNK_DIGESTS
CANDIDATE_TIP_COMMITS_AND_TREE
COMPLETED_A1_EFFECT_EQUIVALENCE_PORT_OR_RESUME_MATRIX
CANDIDATE_PROMOTION_CLASS = FULL_UNBLOCK_CANDIDATE | CORRECTION_ENVIRONMENT_CANDIDATE | NO_PROMOTION
PACKAGE_MANAGER_VALUE = pnpm@11.20.0 or exact admitted integrity-suffixed equivalent
PACKAGE_JSON_ONLY_TRACKED_CHANGE = true
PNPM_LOCKFILE_UNCHANGED = true
DEPENDENCY_COORDINATE_DELTA_COUNT = 0
A1_TOOLCHAIN_SNAPSHOT_SUCCESSOR_RECEIPT

A1_TOOLCHAIN_SUPPLY_CHAIN_ADMISSION_MANIFEST
RECOVERY_GIT_EXECUTION_PROFILE_AND_NEGATIVE_PROBES
CLEAN_PROCESS_ENVIRONMENT_ALLOWLIST_AND_NEGATIVE_PROOF
NODE_24_18_0_ATTESTED
NODE_BINARY_REALPATH_ARCH_AND_SHA256
NODE_SHASUMS_SIGNATURE_KEY_FINGERPRINT_AND_RECEIPT
COREPACK_ATTESTED
PNPM_11_20_0_ATTESTED
COREPACK_AND_PNPM_EXPECTED_INTEGRITY_AND_BYTES_DIGESTS
AMBIENT_NODE_26_USED = false
GLOBAL_TOOLCHAIN_MUTATION_COUNT = 0
PROJECT_AND_CONSUMER_TOOLCHAIN_CONSTRAINTS = COMPATIBLE
PNPM_MANAGED_RUNTIME_STATE
UNADMITTED_RUNTIME_DOWNLOAD_COUNT = 0

AT_TYPES_NODE_STATE
A1_EXECUTION_SANDBOX_PROFILE_AND_NEGATIVE_PROBE_RECEIPT
A1_DEPENDENCY_STRATEGY = FETCH_THEN_OFFLINE | SINGLE_BOUNDED_ONLINE_FROZEN_INSTALL
A1_DEPENDENCY_FETCH_RECEIPT
A1_STORE_CONFIG_PLATFORM_ARCH_AND_ABI_BINDING
A1_FROZEN_INSTALL_RESULT
INSTALL_SCRIPT_MODE
LIFECYCLE_SCRIPT_POLICY_RESULT
TRACKED_INSTALL_SIDE_EFFECT_COUNT = 0
NONIGNORED_UNTRACKED_SIDE_EFFECT_COUNT = 0
LOCKFILE_AND_STORE_INTEGRITY_RESULT
NETWORK_EFFECTS = EXACT_NODE_DISTRIBUTION_PACKAGE_MANAGER_REGISTRY_AND_READ_ONLY_GIT_REMOTE_READS | EXACT_NODE_DISTRIBUTION_AND_PACKAGE_MANAGER_OR_REGISTRY_READS_ONLY | EXACT_PACKAGE_MANAGER_OR_REGISTRY_READS_ONLY | READ_ONLY_GIT_REMOTE_READS_ONLY | NONE

AT_TYPES_NODE_CONSUMER_RESOLUTION = PASS | FAIL
A1_TYPECHECK_RESULT
A1_PROVISIONAL_RESUME_EFFECT_ID
A1_PROVISIONAL_NEXT_ORDER_COMMAND_CLOSURE
A1_NEXT_ORDER_COMMAND_CLOSURE
A1_NEXT_ORDER_COMMAND_CLOSURE_RESULT
LOCAL_EPHEMERAL_PREVIEW_RESULT = NOT_REQUIRED | PASS | FAIL | OUTCOME_UNKNOWN
RECOVERY_TERMINAL
A1_UI_WORK_MAY_RESUME = true | false
A1_RESUME_EFFECT_ID

RECOVERY_RESULT_ENVELOPE_PATH_AND_DIGEST
A1_RESUME_WORK_ORDER_OFFER_PATH_DIGEST_AND_DELIVERY_STATE
A1_RESUME_WORK_ORDER_OFFER_ACCEPTANCE_OR_PENDING
G0_RECOVERY_WORKTREE_PEN_RELEASE_RECEIPT
A1_RECOVERY_INPUT_SEAL
SUCCESSOR_REGISTRY_PROMOTION_RECEIPT
A1_FINAL_WORK_ORDER_PATH_DIGEST_AND_DELIVERY_STATE
FINAL_A1_RECEIVER_ACCEPTANCE_PEACH_OR_PENDING
A1_LEASE_ACCEPTANCE_AND_FRESH_RESUMED_EFFECT_EVIDENCE_OR_PENDING
NEW_A1_WORK_ORDER_ID_DIGEST_CLAIM_LEASE_AND_FENCE_OR_NOT_RELEASED

MAIN_WORKTREE_TOUCHED_BY_A1_RECOVERY = false
NO_A1_MERGE_REBASE_FORCE_UPDATE_OR_MAIN_CHERRYPICK = true
REMOTE_GIT_WRITE_COUNT = 0
NODE_MODULES_COPIED_FROM_ANOTHER_WORKTREE = false
NODE_MODULES_COMMITTED = false
EXTERNAL_PROVIDER_DATABASE_DEPLOY_WALLET_AEN_NODE_PRIVATE_ARCHIVE_OR_CHAIN_EFFECT = false
CANONICAL_INTEGRATION = NOT_RELEASED
NEXT_MACHINE_ACTION
NEXT_OWNER_ACTION = NONE | one exact owner-controlled target, credential, trust-root, or secure-input action with clearance predicate
```

---

## 15. Anti-substitutions

None of these solves the blocker:

- waiting for an uncommitted main edit to appear in A1;
- committing main and assuming a non-descendant A1 branch received it;
- printing pnpm 11.20 outside a project still declaring 11.13;
- changing the pin without installing dependencies;
- populating only the pnpm/Corepack store;
- copying `node_modules` from main or the release checkout;
- running typecheck under Node 26;
- manually linking `@types/node`;
- regenerating the lockfile to silence a frozen-install failure;
- running unrestricted lifecycle scripts;
- or calling A1 resumed before its receiver durably accepted the successor baseline and exact work order.

---

## 16. Primary research basis

1. Node.js, **v24.18.0 download archive**  
   https://nodejs.org/en/download/archive/v24.18.0  
   The exact LTS release provides platform-specific binaries and signed checksums; the recovery binds the selected artifact rather than accepting ambient Node 26.
2. Node.js, **verifying binaries**  
   https://github.com/nodejs/node#verifying-binaries  
   Official release verification uses signed checksum material; this order requires a pre-admitted release-key trust root before accepting executable bytes.
3. Node.js Corepack project/documentation  
   https://github.com/nodejs/corepack  
   Corepack mediates the project-declared package-manager version; this work order uses its exact launcher without global activation or auto-pinning.
4. pnpm, **package.json**  
   https://pnpm.io/package_json  
   pnpm v11 recognizes runtime/package-manager declarations, and a legacy v11 `packageManager` pin does not normally write its resolution into `pnpm-lock.yaml`; the recovery nevertheless requires byte equality.
5. pnpm, **pnpm install**  
   https://pnpm.io/cli/install  
   Workspace installation materializes all workspace dependencies; `--frozen-lockfile` prohibits lockfile updates and fails on manifest drift; pnpm v11 also documents suppressing managed runtime installation when an external runtime is used. Integrity mismatch is a hard failure unless explicitly bypassed, which this order forbids.
6. pnpm, **pnpm fetch**  
   https://pnpm.io/cli/fetch  
   Lockfile-driven fetching supports separating bounded registry reads from offline dependency materialization.
7. Git, **git-worktree** and **git-merge-base**  
   https://git-scm.com/docs/git-worktree  
   https://git-scm.com/docs/git-merge-base  
   Linked worktrees have independent working trees while sharing repository metadata; ancestry, not a matching subject line, determines whether a change can flow by fast-forward.
8. Git, **githooks** and **gitattributes**  
   https://git-scm.com/docs/githooks  
   https://git-scm.com/docs/gitattributes  
   Checkout and commit paths may invoke hooks and content filters; the recovery therefore disables them by default and separately admits any required external filter.

---

## 17. Terminal law

```text
PRESERVE THE DIRTY MAIN EDIT; DO NOT MAKE A1 WAIT FOR IT.
SELECT THE REAL INTEGRATION LINEAGE BEFORE CREATING THE SUCCESSOR.
PORT ONE SEMANTIC FIELD; DO NOT COPY A BRANCH OR WHOLE FILE.
PINNING PNPM DOES NOT INSTALL DEPENDENCIES.
USE NODE 24.18.0 AND COREPACK-MEDIATED PNPM 11.20.0 OR DO NOT INSTALL.
FROZEN LOCKFILE, EXACT INTEGRITY, MINIMUM SCRIPTS, NO EXTERNAL PRODUCT EFFECT.
PROVE @TYPES/NODE IN THE REAL CONSUMER AND RUN THE REAL TYPECHECK.
DELIVER THE SUCCESSOR BY DIGEST; PEACH ONLY AFTER A1 DURABLY ACCEPTS IT.
RESUME THE FIRST INCOMPLETE A1 STEP; DO NOT REPLAY COMPLETED WORK.
```
