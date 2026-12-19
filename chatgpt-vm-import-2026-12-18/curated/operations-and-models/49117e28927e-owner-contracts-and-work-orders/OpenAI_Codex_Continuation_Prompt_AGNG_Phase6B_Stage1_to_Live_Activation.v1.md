# OpenAI Codex continuation task: unblock and complete AG:NG Phase 6B through live cloud activation

Prompt identity: `agng-phase6b-stage1-to-live-continuation-v1`

Task type: continuation and execution, not redesign

Target branch: `codex/phase6b-hybrid-portal`

Protected Phase 7 baseline: `331eefe2ceffa4b04fe3c7b1010160f3b28406b5`

Required outcome: real Netlify/Supabase cloud-member portal connected by an outbound-only bridge to the preserved Local Owner Station

You are OpenAI Codex operating inside the **same AG:NG Corpus Architect repository, branch, worktree, databases, local runtime, and prior Phase 6B task context** that produced the checkpoint reproduced below. Resume that work directly.

Do not restart Phase 6B, rerun the original six-phase build, redesign the hybrid architecture, create Phase 8, replace the local application, or discard/reconstruct the existing 58-file change set. This prompt supplies authorization and execution requirements for continuing from the precise blocked checkpoint through the remaining implementation, provisioning, pairing, live verification, production deployment, documentation, and commits.

The previous response ended at `STATUS: BLOCKED_INCOMPLETE` because the dependency/frozen-install gate and Stage 1 security/runtime work were incomplete. The owner now directs you to actively resolve those matters and continue. “No owner action now” is not an endpoint: perform all safe autonomous work first, then pause only at a genuinely unavoidable interactive provider/account checkpoint with exact instructions.

## 1. Binding checkpoint and protected facts

Treat the following as reported checkpoint facts, but revalidate them read-only against the actual repository/runtime before editing:

- Phase 7 is committed and recoverable at `331eefe2ceffa4b04fe3c7b1010160f3b28406b5`.
- Current branch is `codex/phase6b-hybrid-portal`.
- Phase 6B consists of an existing uncommitted 58-file additive worktree. Preserve it as user work.
- Local migration `0009` is applied.
- Cloud migration checksums were reported as:
  - `0001`: `99cfeb119a2c3bd57a1109f4db07cb5b21ad82bd96c1940b1ac34f4d27d7b8eb`
  - `0002`: `d53c0d36a2cef009ef09e84cf66140e45e0402ed0f468201636644ad9b74e2ec`
  - `0003`: `64035b2551ceeda2538fce5ed68e99fd66422aaccd2938440acb32c9fa539caf`
- Cloud protocol is `1.0.0`.
- The previous suite reported 58 files / 326 tests total and 18 files / 73 focused Phase 6B tests passing; these are a baseline, not a fixed target or proof of completion.
- Disposable cloud-PostgreSQL validation reported three migrations, 37 tables, 56 RLS policies, and 36 private routines.
- The owner application was healthy at `http://localhost:3000` with one identity-matched worker, local PostgreSQL, local Redis/BullMQ, nine local migrations, Dropbox/OpenAI configuration, and ontology verification.
- PostgreSQL and Redis remain loopback-only.
- Corpus-18, ontology, provider mappings, normalized storage, Dropbox boundaries, provenance, and owner authentication remain local and authoritative.
- The bridge is designed to be outbound-only and was disabled/unpaired.
- No Netlify site, Supabase project, bridge device, cloud user, cloud upload, cloud request, live Identity flow, or Phase 6B live provider workflow existed at the checkpoint.
- Existing protected recovery is located at:

  ```text
  ~/Library/Application Support/AGNG Corpus Architect/Backups/phase6b-20260716T154841Z
  ```

  Reported database dump SHA-256:

  ```text
  ddce5f5ab88f02ce3674506206a475da57fc4319c8a2137158e9ce03b148327d
  ```

Preserve that backup unchanged and create a new timestamped recovery point before materially changing the current uncommitted worktree or databases.

## 2. Non-negotiable architecture and authority boundary

Continue the already-selected hybrid Phase 6B architecture:

1. **Local Owner Station** — existing full application at localhost; local owner/admin UI; local PostgreSQL; local Redis/BullMQ; Corpus-18; ontology; parsing; regex; retrieval orchestration; provenance; OpenAI/Dropbox credentials and locally initiated provider calls; canonical member imports/results; new Cloud Control surface.
2. **Netlify Cloud Member Portal** — reduced globally reachable member UI; Netlify Identity; raw member/device gateway Functions; no general owner/admin interface; no local/provider credentials; no corpus synchronization or Dropbox approval capability.
3. **Supabase cloud control plane** — dedicated cloud PostgreSQL state and private ingress/result projection storage only; not a replacement for local PostgreSQL, Redis, BullMQ, normalized storage, or owner history.
4. **Outbound Local Bridge** — a separately supervised local relay that makes outbound signed HTTPS requests, claims bounded jobs, imports member data into isolated local tenants, invokes existing local services, and delivers safe projections. It is not a second BullMQ consumer and opens no inbound public path.

Do not add a tunnel, router forwarding, public localhost, public Redis/PostgreSQL, cloud BullMQ/Redis, hosted AI worker, or a wholesale deployment of the owner app. Do not move `OPENAI_API_KEY`, Dropbox credentials/tokens, `TOKEN_ENCRYPTION_KEY`, local `AUTH_SECRET`, local database/Redis credentials, Corpus-18 content, normalized bodies, or the bridge private key into Netlify, Supabase, Git, browser code, logs, or documentation.

Netlify Identity remains the cloud-member identity authority. Do not replace it with Supabase Auth or treat a Netlify JWT as a Supabase Auth JWT. Supabase is the control/storage plane behind server-side gateways. Preserve the choices, data boundaries, state machines, privacy promises, retention rules, and hard acceptance criteria already established in the original Phase 6B prompt and repository documentation unless this continuation makes an explicit stricter correction.

The owner has authorized movement toward a real free-tier deployment, including legitimate dependency retrieval, commits, a private remote push, free Netlify/Supabase resource creation, migrations, preview/production deployments, live pairing, and narrowly bounded test traffic. This authorization does **not** authorize:

- public source control;
- a paid subscription, automatic recharge, custom domain, or charge;
- disclosure of credentials;
- destructive deletion of an existing remote resource;
- weakening a security/test gate;
- exposure of owner Corpus-18 or owner administrative capability;
- a cloud-member-triggered Dropbox write.

Any nonzero purchase still requires explicit approval showing the exact one-time and recurring charge. Infrastructure must remain at or below the established ceilings of `$20` one-time and `$5/month`, with free/open-source choices preferred. OpenAI test usage is separate but remains bounded by the existing project hard limit and a specific owner-approved test allowance.

## 3. Execution discipline and Git safety

Before edits:

1. Inspect repository root, branch, HEAD, remotes, `git status --short`, staged/unstaged/untracked files, worktree paths, package manifests, `pnpm-lock.yaml`, Node/pnpm/Corepack declarations, migration journals, Phase 6B ledger, test commands, and running jobs/processes.
2. Verify Phase 7 commit reachability and compare the actual current state with Section 1. Record discrepancies; do not overwrite actual evidence with this prompt.
3. Confirm no local sync/retrieval/synthesis/output job is running before backup or migration.
4. Create a new owner-only timestamped recovery package outside Git/cloud-synced/public directories containing:
   - binary diff and untracked source archive of the current Phase 6B work;
   - path/hash manifest;
   - current package/lockfile hashes;
   - valid PostgreSQL custom-format backup with `pg_restore --list` proof;
   - checksum-only normalized-storage/provider identity inventories;
   - no `.env`, credentials, provider content export, dependencies, or build caches.
5. Never use `git reset`, `git clean`, destructive checkout, rebase, force push, unreviewed stash replacement, lockfile fabrication, `docker compose down -v`, or any operation that discards/reconstructs the 58 files.
6. Never amend or rewrite the accepted Phase 7 commit.
7. Do not commit the Phase 6B change set until Gate G1 below is green. After it is green, commit intentionally and preserve logical history.

Do not print `.env`, `.env.local`, npm tokens, registry credentials, database URLs/passwords, Netlify/Supabase keys, JWTs, Keychain contents, Dropbox/OpenAI secrets, or private source bodies during diagnostics.

## 4. Gate G0 — Diagnose and repair the exact Netlify dependency/frozen-install blocker

The previous phrase “the two official pinned Netlify packages are unavailable from npm and absent from the lockfile” is a diagnosis to verify, not permission to invent packages or publish anything. Codex cannot and must not “make” third-party packages available on npm. It must identify the exact failure and produce a legitimate reproducible resolution.

### 4.1 Establish exact coordinates and failure class

From the actual manifests, imports, lockfile importers/snapshots, and reproduced error, record for each of the two dependencies:

- exact package name;
- exact requested version/range;
- declaring workspace/importer and dependency class;
- runtime/import usage;
- manifest presence;
- lockfile importer/package/snapshot presence;
- expected API/function;
- Node, Next.js, TypeScript, React, pnpm, peer, and engine compatibility.

Reproduce the repository’s canonical frozen install and retain the complete sanitized error. Distinguish precisely among:

- network/DNS/TLS/proxy/sandbox denial;
- scoped-registry or `.npmrc` misconfiguration;
- stale/incomplete lockfile;
- exact version not published or withdrawn;
- wrong/renamed/deprecated package;
- peer/engine/API incompatibility;
- corrupted local pnpm store;
- another concrete cause.

Inspect effective registry configuration narrowly without dumping all npm config or environment variables. Query each exact coordinate against the **official public npm registry** and current official Netlify documentation. Record publication status, final stable versions, deprecation/engine/peer metadata, and distribution integrity.

Do not call a package/version nonexistent until an authoritative registry request succeeds and returns not found. If sandbox/network policy blocks registry access, immediately request the narrow network permission available to Codex and retry the registry lookup/install. Public Netlify packages should not require a private npm credential. Do not send the owner away to troubleshoot until you have classified and retried the actual environmental failure.

### 4.2 Legitimate resolution rules

Use the exact package-manager version declared by the repository through Corepack.

If the pinned coordinates are published and compatible:

1. Preserve them.
2. Run pnpm to generate the missing importer/package/snapshot/peer/integrity records.
3. Reject unrelated lockfile churn.

If an exact pin is authoritatively nonexistent/incompatible:

1. Consult current official Netlify package/framework/Identity documentation.
2. Select the smallest stable, published, non-prerelease correction compatible with the actual repository.
3. Update only the declaring manifest, lockfile, integration code, and tests strictly required by the documented API.
4. Pin an exact supported version; do not commit `latest` or another floating tag.
5. Record why the old coordinate was impossible.

Continue using the current official Netlify Identity package required by the existing architecture. Do not substitute `netlify-identity-widget`, `gotrue-js`, a community lookalike, an unofficial fork, a CDN script, a local stub, copied legacy code, a hand-rolled JWT parser, or a vendored tarball.

Never:

- hand-edit/fabricate lockfile integrity records;
- use `--force`, `--legacy-peer-deps`, arbitrary overrides, ignored lifecycle scripts, disabled peer checks, or a different package manager merely to pass;
- weaken/remove `--frozen-lockfile` from the canonical gate;
- commit an npm token or user-specific registry credential;
- disable a test/type check to conceal an API mismatch.

Audit final packages for license, deprecation, advisories, lifecycle scripts, transitive changes, and browser-bundle inclusion.

### 4.3 G0 proof

G0 is green only when:

- both final exact coordinates resolve from the official registry;
- registry integrity corresponds to pnpm lockfile records;
- intended portal workspace/importers resolve them (`pnpm why` or repository equivalent);
- a root frozen installation passes;
- a second frozen installation passes in a fresh disposable source copy or genuinely clean dependency environment without relying on existing `node_modules`;
- portal strict TypeScript and optimized production build pass;
- no deprecated/unofficial substitute or security/test bypass was used;
- the manifest/lockfile/API diff is minimal and explained;
- `git diff --check` and a redacted secret scan pass.

Dependency repair alone does not activate the cloud and is not permission to stop. Continue immediately into G1.

## 5. Gate G1 — Complete all missing Stage 1 security/runtime work

The existing contracts, migrations, portal scaffold, signing primitives, local schema/UI, documentation, and fail-closed defaults are a foundation. They are not a completed production path. Finish every item explicitly reported incomplete:

- production pairing;
- persistent device/signature/nonce verification;
- portal database and private Storage composition;
- transactional quota/budget enforcement;
- strict safe-projection schemas;
- production adapters and configuration selection;
- relay/lease/outbox/result delivery;
- deletion/reconciliation flows;
- operational Cloud Control actions;
- missing portal/owner Playwright journeys and adversarial proofs.

### 5.1 Complete one-use production station pairing

Implement the actual state machine, not only cryptographic helpers. Persist equivalents of:

- bridge devices and key versions/status;
- short-lived pairing sessions;
- one-use enrollment-code/challenge hashes, attempt limits, expiry, and atomic consumption;
- persistent nonce/replay records;
- protocol/build compatibility;
- revocation/rotation/re-pair history;
- safe signed-command and heartbeat audit events.

Pair through all three proofs:

1. a currently authenticated, narrowly authorized pairing identity bound by immutable Identity subject, never email alone;
2. a short-lived, one-use enrollment code displayed locally and stored cloud-side only as a hash;
3. proof of possession of the locally generated Ed25519 private key by signing a fresh server challenge.

Generate the device key locally. Store the private key only in macOS Keychain or the repository’s existing approved protected local mechanism. Store cloud-side only the public key, fingerprint, opaque device ID, key version, status, protocol/build bindings, and rotation metadata. Remove the temporary pairing capability after success and require the intended session refresh/logout. Implement owner-confirmed revoke, unpair, rotate, re-pair, and provider-dashboard break-glass revocation without adding a general cloud owner console.

### 5.2 Persist and enforce exact signed-request replay defense

Use an unambiguous versioned canonical envelope containing at least:

- protocol version;
- opaque device ID and key version;
- uppercase method;
- canonical path and allowlisted query representation;
- SHA-256 of the exact raw request body bytes;
- timestamp;
- cryptographically random nonce of at least 128 bits.

The raw device gateway must:

- reject non-allowlisted routes/methods before side effects;
- bound body size/content type before parsing;
- reject unknown protocol major versions, incompatible builds, inactive/rotated/revoked devices, stale/future timestamps, wrong body/path/method, and invalid signature;
- verify exact raw canonical bytes rather than reserialized JSON;
- atomically persist a hash of `(device_id, nonce)` under a unique constraint before side effects;
- retain it beyond the full accepted skew/retry window;
- reject replay across concurrent Functions, deploys, process/database/bridge restarts;
- bind each mutation to the exact allowed operation, current lease, resource version, and idempotency key;
- return non-enumerating safe errors.

An in-memory nonce cache is never the production verifier. Cleanup occurs only after the complete replay window.

### 5.3 Make quotas and budgets transactional enforcement

Implement a reservation/settlement ledger for member files/bytes, upload issuance, jobs per period, concurrency, offline queue, global queue, result/archive projections, provider allowance, and global safety state.

- New members are `pending_owner_approval` with zero upload, compute, and OpenAI allowance.
- Reserve quota **before** issuing an upload capability or creating a job.
- Create reservation, immutable job envelope, first event, and member-scoped idempotency record atomically.
- Use constraints/locks so concurrent requests cannot oversubscribe.
- Settle against accepted bytes and actual local provider usage.
- Release/expire reservations idempotently after cancellation, validation failure, terminal failure, or timeout.
- Prevent negative/double counters and browser-controlled quota/ownership/status.
- Enforce per-member/global limits both at cloud admission and immediately before a local billable provider call.
- Before each billable call re-check active member, profile/release, current allocation, global provider switch, job reservation, cancellation/deletion state, and existing idempotent provider result.
- Never regenerate/rebill because delivery acknowledgement failed.
- Implement global intake/provider kill switches and conservative warning/stop thresholds.

### 5.4 Tighten all safe projections and control-plane privileges

Audit the actual reported tables/policies/routines. “Safe projection” means a typed, versioned, size-bounded allowlist with unknown fields rejected—not arbitrary JSON.

Member-facing responses must exclude owner Corpus-18 content/authorization, local paths/hosts/process/database IDs, provider paths/IDs/credentials, bridge/Identity/session secrets, other-member identifiers/usage, raw prompts/provider responses/logs/stacks, unrestricted excerpts, and arbitrary metadata.

Preserve the original control-plane model:

- Netlify Identity is verified in the raw member gateway.
- A verified immutable Identity subject resolves server-side to an internal member UUID.
- Custom Supabase schemas remain unexposed to the browser Data API.
- The BFF uses least-privilege database runtime roles and transaction-local member context that cannot leak across pooled connections.
- Do not use `auth.uid()`/Supabase Auth as if it represented Netlify Identity.
- Runtime roles do not own schemas/tables, bypass RLS, migrate, or execute arbitrary routines.
- Revoke default `PUBLIC` grants; use fixed safe `search_path`, exact routine grants, and security-invoker views where applicable.
- The browser publishable key, if needed for an exact signed ingress capability, cannot enumerate custom tables, routines, buckets, or objects.
- A Supabase secret key, if required for a minimal Storage signer/deleter adapter, stays in Netlify server secrets and is never used as the general table repository/RLS bypass.
- The bridge holds no Supabase database/password/secret key.
- Private Storage is non-public/non-listable, uses internal-member UUID plus opaque create-only keys, reserves quota before issuance, enforces the lowest supported provider size/type limit, and validates actual bytes/checksum/type after upload.

### 5.5 Finish production adapters and fail-closed composition

Implement and wire genuine production equivalents for:

- Netlify Identity browser/member authentication and account-status checks;
- raw Netlify member gateway;
- raw signed device gateway;
- restricted Supabase repositories/routines;
- private Storage ingress, bounded authenticated egress, and cleanup;
- outbound local bridge client;
- local isolated cloud-member tenant import/mapping;
- cloud job/event/result/outbox repositories;
- narrow Identity suspension/deletion administration.

Select adapters through explicit validated configuration. Production startup/build must fail closed when a required adapter/configuration is absent. Fake/in-memory adapters are test-only, conspicuously named, not exported through production composition, and must throw if selected under production. Health exposes only safe adapter/readiness identity.

### 5.6 Complete relay, lease, outbox, result, and offline behavior

Implement the versioned durable state machine already specified by Phase 6B, including queued, leased, importing/accepted/running local, delivery, success, retryable/terminal failure, cancellation, expiry, quarantine, and deletion states.

- Member submission uses a member-scoped idempotency key.
- One database operation atomically claims one eligible job, device, opaque lease token, expiry, attempt, and row version.
- Concurrent claims yield one active lease.
- Only the leasing device may heartbeat/renew/progress/complete.
- Expired-lease recovery reconciles local acceptance first and cannot duplicate queue/provider execution.
- Local PostgreSQL has a unique cloud-job/idempotency mapping before cloud acknowledgment.
- Import and queue handoff use existing authoritative local services/BullMQ; the bridge is not a second worker.
- Progress projections are bounded, monotonic, sanitized, and idempotent.
- The canonical result/provenance is saved/checksummed locally first.
- Local completion creates a durable outbox item.
- Cloud delivery validates device, lease, state/version, projection schema, ownership, idempotency, and result checksum.
- Lost acknowledgment retries from the canonical local artifact; it never regenerates or calls OpenAI again.
- Bridge/worker crash, Mac sleep, network/cloud outage, cancellation races, retries, and stale leases have explicit recoverable results.
- Portal offline status is truthful. Bounded work may queue; it never claims local progress while the station is unavailable.
- Temporary ingress is deleted only after checksum-confirmed local import/acknowledgment or explicit expiry/quarantine.

### 5.7 Finish deletion as a multi-system saga

Implement immediate access blocking plus separately visible cloud/local/Identity/provider phases:

1. set `deletion_pending`, deny access/new work/provider calls, revoke sessions where supported;
2. cancel eligible work and delete/quarantine private cloud objects through supported Storage APIs;
3. create a signed idempotent local deletion command keyed only by pseudonymous internal IDs;
4. promptly remove cloud prompts, projections, profiles/settings, filenames, raw Identity subject, and other PII according to the established retention contract;
5. delete the Netlify Identity account in the documented safe order without waiting indefinitely for an offline Mac;
6. retain only the minimum non-PII pending-local command/tombstone/audit;
7. when available, delete tenant-scoped local raw/normalized data, conversations, artifacts/memory, mappings/vector resources, and caches;
8. mark complete only after signed local acknowledgment.

Expose `pending_cloud`, `pending_local`, partial/retryable failure, and complete. Retries cannot resurrect content or bind a recreated identity to an old tenant.

### 5.8 Make the Local Owner Station Cloud Control surface operational

Wire owner-authenticated, local-CSRF-protected, version-checked, reason-coded, idempotent, audited actions for:

- pair/rotate/revoke/unpair/re-pair station;
- approve/reject pending member;
- suspend/reactivate/revoke member access;
- assign versioned file/storage/job/provider quotas;
- publish/revoke a processing profile or exact public source release;
- explicit reason-required content inspection;
- quarantine/release/delete upload;
- cancel eligible work;
- pause/resume intake and billable provider calls;
- inspect bridge/device/build/protocol/heartbeat, queue age/leases/outbox/storage/allocations/budget;
- retry/reconcile delivery, cleanup, and deletion;
- export allowed member/audit data;
- initiate account/data deletion.

Every mutation records owner actor, exact action/idempotency key, expected version, reason where required, timestamp, safe before/after states, and signed device authorization when it crosses the cloud boundary. Do not add a general cloud owner/admin UI.

### 5.9 Finish missing automated journeys

Add/complete provider-free owner and portal Playwright/integration journeys for:

- pending member denied, owner approval/quota assignment;
- pairing expiry/single-use/private-key proof;
- persistent replay rejection across restart;
- tampered method/path/body/version/time/device;
- concurrent quota reservation;
- private upload and validation/quarantine;
- offline queue → later single claim/import/job/result/outbox delivery;
- lost acknowledgment without regeneration;
- cross-tenant/BOLA/storage isolation;
- suspension with stale Identity session;
- Cloud Control CSRF/auth/audit;
- partial deletion and retry;
- production build rejecting test adapters;
- cloud-disabled local owner regression.

### 5.10 G1 canonical gate, backup, and commit

Run from the legitimately repaired frozen lockfile:

- formatting and lint;
- strict TypeScript for every package/app;
- optimized builds for owner web, worker, member portal, and bridge;
- complete test suite and focused Phase 6B suite;
- ontology/knowledge verification;
- local and cloud migrations from empty state plus idempotent reapply/current-journal proof;
- RLS/permission matrix from anonymous, member A/B, portal-runtime, device-gateway-runtime, and migrator perspectives;
- signing/quota/lease/outbox/deletion adversarial tests;
- provider-free Playwright flows;
- local production health with bridge disabled;
- tracked/untracked/history/browser-build secret scans;
- `git diff --check`.

The two previously accepted Phase 7 baseline exceptions may remain only if unchanged and named exactly in the existing evidence. No new exception is allowed.

G1 is green only when the full provider-free deployable implementation passes. Create a fresh recovery point, review every changed/untracked file, then commit the intended Phase 6B Stage 1 implementation on the current branch. Include manifests/lockfile, code, migrations, tests, deployment configuration, and docs; exclude all secrets/machine state. Do not push until the private-remote gate below.

Record commit SHA, exact commands/counts, dependency coordinates/integrities, lockfile checksum, migrations, secret scan, backup location/checksum, and remaining external checkpoints. Then continue directly to G2.

## 6. Gate G2 — Establish and push to a verified private source remote

After G1 passes:

1. Inspect remotes and authenticated GitHub state.
2. Repeat redacted tracked/untracked/diff/history secret scans; prove `.env`/`.env.local` ignored, untracked, and absent from history.
3. Use an existing appropriate private repository if present.
4. If none exists and authenticated tools permit creation, propose a repository name derived from the existing project and create it **private** under the owner-approved account. If account/organization/name authorization is genuinely required, pause once with the exact browser/CLI action and resume immediately afterward.
5. Push `codex/phase6b-hybrid-portal` without force or history rewrite.
6. Verify remote visibility as private from the provider, local/remote commit equality, and branch protection/deploy access as appropriate.

Do not create a public repository, publish a package, expose corpus/normalized/provider data, or push secrets. If private Git integration is unavailable within the economic boundary, use an owner-approved manual Netlify deployment path while keeping the repository private; document the tradeoff rather than making source public.

G2 evidence: private remote identity, visibility proof, pushed branch/commit, no-force result, secret/history scan, and local/remote equality.

## 7. Gate G3 — Provision the real Supabase control plane

Provisioning is now authorized on the free tier once G1/G2 are green. Do not stop merely because the former report said “do not provision yet”; that instruction was conditional on red Stage 1.

Immediately before provisioning, read the current official Supabase changelog and relevant connection, Data API/RLS, Storage, key, advisor, limits, pricing, and pause/backup documentation. Record dated findings. Do not rely on old assumed limits.

### 7.1 Consolidated owner checkpoint if required

If authenticated Supabase access is already safely available, continue. Otherwise ask once for only the unavoidable actions:

- sign in/authorize the existing Supabase account;
- choose/confirm organization and nearest suitable region;
- confirm the Free plan and `$0` charge;
- save the generated project/database credential privately;
- enter secrets through secure controls when prompted.

Never ask the owner to paste any password, access token, database URL, publishable/secret key, or recovery value into Codex/chat. Give exact click-by-click steps, state what screen/result should appear, then resume and verify.

If a paid plan/card/charge is required, stop before purchase with exact necessity, one-time/monthly cost, cancellation terms, and budget impact. Do not upgrade automatically.

### 7.2 Real project activation

1. Create one dedicated Phase 6B Supabase project on Free in the confirmed region.
2. Do not point the existing local `DATABASE_URL` at Supabase or migrate local owner tables/history.
3. Maintain the repository’s single authoritative cloud migration track; do not create competing history.
4. Use a direct/session-pooler migration connection and a separately named serverless runtime connection appropriate to the actual Drizzle driver. If transaction pooling is selected, explicitly disable prepared statements where required and test alternating member contexts over reused connections.
5. Create least-privilege migrator, member-gateway runtime, and device-gateway runtime roles. Runtime roles are not `postgres`, do not own schemas, and do not bypass RLS.
6. Keep custom schemas unexposed to the Data API and keep `public` empty/revoked of application objects. Netlify Identity subjects map privately to internal member UUIDs; do not enable/merge Supabase Auth for portal members.
7. Apply the cloud migrations once, verify the recorded versions/hashes, and execute the documented idempotency/current-state proof without incorrectly replaying non-idempotent DDL.
8. Create only private ingress/egress/optional avatar buckets. Use internal-member UUID plus opaque object paths, create-only semantics, provider-enforced limits, checksums, no broad listing, and the established signed-ingress/authenticated-egress boundary.
9. Confine any current Supabase secret key to the minimal Netlify Storage signer/deleter adapter. Table operations use restricted database roles; browser/bridge receive no secret key/database credential.
10. Run real permission tests using unauthenticated context, member A, member B, portal runtime, device gateway, and migrator. Prove cross-tenant denial, missing transaction-local member context denial, and no pooled-context leakage.
11. Run Supabase security and performance advisors. Resolve every critical finding and every unexplained warning relevant to the design.
12. Configure/verify cleanup catch-up, retention state, usage watermarks, and safe failure behavior if a Free project pauses. Do not generate fake keepalive traffic.

G3 evidence:

- safe project reference, region, plan, and actual cost;
- cloud migration identities/hashes and counts;
- role/grant/RLS/routine/index/table counts;
- private bucket proof;
- permission/cross-tenant/context-pooling results;
- advisor findings/dispositions;
- secret **names and storage locations only**, never values;
- proof that no local owner database/corpus/provider state moved.

## 8. Gate G4 — Provision an unlisted processing-disabled Netlify preview

Revalidate current official Netlify Next.js, monorepo, Functions, Identity, environment, rate-limit, deploy, and pricing behavior. Use current published APIs/packages established in G0.

### 8.1 Consolidated owner checkpoint if required

If authenticated Netlify access is safely available, continue. Otherwise ask once for the exact sign-in/account/site authorization. Never request an auth token in chat.

Confirm:

- Free plan and no auto-recharge/paid upgrade;
- generated `*.netlify.app` address; no domain purchase;
- private-repository access or approved manual deployment;
- Identity initially Invite-only with email confirmation;
- preview processing/provider allocation globally paused.

### 8.2 Preview activation

1. Create/link a Netlify site to the verified private source or approved manual build.
2. Use the reviewed portal-specific `netlify.toml`, exact monorepo base/package/build/functions settings, pinned Node/pnpm versions, and current supported Next.js adapter behavior.
3. Deploy only the reduced portal and raw gateways—never the local owner app, worker, ontology/corpus files, local migrations, Docker state, or normalized storage.
4. Use separate preview schema/buckets/runtime roles/keys/row-object namespace within the free Supabase project by default. Preview and production data, jobs, credentials, cleanup, and provider allowance do not overlap.
5. Set environment variables through Netlify server secret controls. Do not put real values in Git, `netlify.toml`, logs, screenshots, browser variables, or docs. Do not place OpenAI/Dropbox/local DB/Redis/owner auth/token-encryption/bridge-private secrets on Netlify.
6. Enable the official Netlify Identity implementation. Test actual confirmation, login, logout, callback, recovery, session refresh, and pending account state on the HTTPS deploy; `netlify dev` is not Identity proof.
7. Keep the preview URL unlisted but do not treat obscurity as authorization. Protect every non-public route.
8. Validate member/device gateway separation, CSRF/origin/session handling, security headers/CSP/no-store, error redaction, and the currently available rate-limit configuration plus database quotas.
9. Scan the deployed bundle, source maps, functions, and headers for secrets, local paths, owner modules/routes, corpus/ontology artifacts, private configuration, and unsafe client variables.
10. Test anonymous, pending, approved, suspended, and cross-tenant routes against the real preview/control plane while processing remains paused.

G4 evidence: preview URL, site/deploy/build/commit identifiers, Identity configuration, real browser auth results, route matrix, headers/rate limits, deployed bundle/source-map secret scan, and actual cost.

## 9. Gate G5 — Pair and supervise the real outbound local bridge

Pair only after the cloud verifier and local runtime are complete.

1. Generate a dedicated Ed25519 key pair locally and place its private key in macOS Keychain or the approved protected local mechanism.
2. Create the short-lived one-use pairing transaction and complete Identity + local enrollment code + signed server challenge proof.
3. Store only public key/fingerprint/device/protocol/build/status metadata in Supabase.
4. Remove the temporary pairing role/capability and refresh/logout as designed.
5. Test live:
   - valid signed operation;
   - altered body, method, path, query, version, device, and key;
   - duplicate nonce concurrently and after Function/bridge restart;
   - stale/future timestamp;
   - expired/consumed pairing code;
   - revoked/rotated device;
   - re-pair and break-glass revoke.
6. Start the bridge as a separately supervised outbound-only process without adding a second BullMQ consumer.
7. Verify privacy-minimized heartbeat and correct online/offline/paused/incompatible states.
8. Verify exactly one bridge instance after the configured owner login/reboot lifecycle, plus Mac sleep/wake and network/cloud loss/recovery.
9. Prove atomic claim, lease renewal/expiry/reconciliation, outbox retry, and idempotent completion without duplicate local/provider execution.
10. Inspect local listeners/network configuration to prove no public/inbound Mac route exists.

G5 evidence: safe device ID/public-key fingerprint/protocol, pairing/revocation timestamps, replay/tamper/restart results, supervisor/heartbeat/sleep-wake evidence, claim/lease/outbox evidence, and no-inbound proof.

## 10. Gate G6 — Execute real cloud → local → cloud acceptance

Mocks remain useful lower-level evidence but cannot satisfy G6. Use controlled disposable identities, a small benign source, the preview deployment, real Supabase records/Storage, the paired bridge, existing local processing services, and one explicitly budgeted OpenAI call initiated locally.

### 10.1 Verify the local prerequisite first

Re-run the exact local service capability that the portal will invoke. The previously accepted Phase 7 `chat_citation_validation_failed` outcome is a baseline exception—not a Phase 6B pass.

If that failure blocks the selected cloud Chat/Generate route:

1. trace the exact local retrieval/citation-validation/job stage;
2. inspect safe provider/request diagnostics and frozen source/profile identities;
3. make the narrowest evidence-backed correction without weakening citation/source validation or redesigning Phase 7;
4. re-run local and cloud tests;
5. do not count a failed/fabricated/unvalidated answer.

At minimum, the production portal’s promised Chat/Ask and one structured Generate form such as monograph must each have a passing bounded journey before final completion. Do not evade a broken Chat route by relabeling another path as Chat.

### 10.2 Real preview journey

1. Create/sign up one controlled cloud member through the real Netlify preview and complete actual email confirmation.
2. Prove the member begins pending with zero upload, compute, and provider allowance.
3. Approve it from the Local Owner Station Cloud Control surface and assign a narrow test quota:
   - one small supported source file;
   - one queued/running job;
   - one Chat request and one small monograph/Generate request within a single low provider-spend envelope;
   - explicit output/token/provider ceilings.
4. Stop/disable the bridge while keeping the portal/control plane available.
5. Reserve quota and upload the benign file through the real portal to exact private Supabase ingress using the provider-supported create-only capability.
6. Verify immutable internal-member/object identity, actual size/type/checksum, private/non-listable state, job/idempotency record, and no direct custom-table browser access.
7. Confirm the portal truthfully says the Owner Station is offline/waiting, that bounded work is queued, and that no local job/OpenAI call starts.
8. Start the bridge and verify one signed claim/lease.
9. Verify exact object download, checksum/type/path/quarantine validation, and import into the correct isolated local cloud-member workspace—never owner Corpus-18, owner Dropbox input, ontology history, another tenant, or a shared unscoped vector store.
10. Verify one local job handoff through the existing BullMQ/service boundary and exactly one local acceptance mapping.
11. Run local regex/retrieval/source authorization under the exact member/profile/source scope.
12. Submit the bounded Chat and monograph requests from the portal. The Local Owner Station—not Netlify/Supabase—initiates the OpenAI API call(s) under the reserved budget.
13. Capture safe OpenAI request identifiers, model, tokens, actual cost, source binding, and validated citation/provenance result; never expose key/provider body.
14. Save canonical results/provenance locally, create the durable outbox, and deliver one private bounded cloud projection per result.
15. Verify the member can read its result/citations from a second authenticated browser while the Mac/bridge is temporarily offline, according to the established projection/retention contract.
16. Force one lost delivery acknowledgment/retry and prove the canonical result is redelivered without a new model call.
17. Test member A/member B isolation across profiles, uploads, jobs, messages, events, results, memories, object capabilities, citations, cancellation, and error oracles.
18. Test pending/suspended/deleting/over-quota/global-pause behavior; duplicate submission; quota race; replay; traversal; MIME spoof; malformed/oversized file; XSS; CSRF; prompt injection/source extraction; lease expiry; bridge revoke.
19. Save/view/export/forget one explicitly named opt-in memory across two browsers; prove no implicit or cross-member memory.
20. Exercise one disposable member’s multi-system deletion and verify cloud PII/Identity removal, pseudonymous pending-local state when offline, local/provider cleanup acknowledgment, and no resurrection.

### 10.3 Separate owner-only Dropbox output validation

The cloud member must never receive Dropbox credentials or a Dropbox-write capability. A Dropbox write is not how the cloud transport is authorized. However, because the owner has requested confirmation that the completed system can produce a durable output, run one **separate Local Owner Station approval flow** after inspecting a validated Phase 6B result:

1. Present the exact draft/result and provenance locally.
2. Require the existing visible owner approval action; do not synthesize or bypass approval.
3. Use only the existing contained, create-only Dropbox writer to a dedicated Phase 6B acceptance subfolder beneath the configured output root.
4. Write the artifact plus adjacent provenance manifest, read both immutable revisions back, and verify hashes.
5. Prove no source was overwritten and the portal/member never possessed general Dropbox access.

If this owner-only promotion is not present in the approved implementation, report the exact mismatch before expanding scope. Do not create a member-triggered Dropbox route merely to satisfy the test.

G6 evidence:

- controlled member/internal tenant IDs;
- upload/object checksum and private state;
- job/idempotency/lease/local-run/outbox/result identities;
- offline queue and later single-claim evidence;
- real Identity/Supabase/bridge/local processing results;
- OpenAI request/model/tokens/cost and proof of local initiation;
- source/citation/provenance validation;
- second-browser archive/memory evidence;
- cross-tenant/adversarial/quota/replay/deletion results;
- owner-only Dropbox artifact/manifest paths, revisions, and hashes if approved;
- proof that owner Corpus-18/credentials/administration remained inaccessible.

G6 is red if any live portion is simulated, if a citation validation failure is accepted, if a duplicate provider call occurs, or if cloud/member code gains owner-provider authority.

## 11. Gate G7 — Deploy and activate the production member portal

After G6 is fully green:

1. Re-run canonical tests/builds and deploy the same verified commit/configuration to the production Netlify context.
2. Use the generated `*.netlify.app` URL; no custom domain is required.
3. Use the production Supabase schema/buckets/roles/keys distinct from preview state; apply the reviewed migration track through the controlled migration connection.
4. Keep owner administration exclusively local and keep bridge outbound-only.
5. Enable global intake/provider pause, per-member quotas, suspension/revocation/deletion, bridge revoke, cleanup, usage watermarks, and budget stops before public registration.
6. Begin production with processing allowlisted. After a production smoke window, request the owner’s explicit go-live confirmation to switch registration from Invite-only to Open.
7. When Open, every self-registered user still requires email confirmation and begins `pending_owner_approval` with zero upload/compute/provider allowance.
8. Run production auth/route/secret/header/permission/heartbeat checks and a provider-free relay smoke test. Do not duplicate the paid synthesis merely to create evidence.
9. Confirm local app remains fully usable when the bridge/cloud extension is disabled or Supabase/Netlify is unavailable.
10. Configure bounded logs, cleanup, warnings, and health monitoring without logging prompts, source/result bodies, cookies/JWTs, keys, private paths, or provider payloads.
11. Confirm actual Netlify/Supabase plan state, auto-recharge/overage state, cloud usage, one-time cost, projected monthly cost, OpenAI acceptance cost, and remaining budget.

If the owner deliberately defers Open registration, report a functional closed beta but do not call the fully requested public-account Phase 6B complete unless the owner explicitly accepts closed beta as the v1 completion scope.

G7 evidence: production URL/deploy/commit, production migration/control-plane identity, Identity registration/approval state, bridge/local/cloud health, smoke results, plan/cost/usage/budget, and no local regression.

## 12. Gate G8 — Commit, push, document, back up, and prove recovery

1. Commit final non-secret deployment configuration, migrations/types, tests, operations evidence, and documentation in logical commits on the current branch.
2. Repeat secret/history/bundle scans and push without force.
3. Prove local/remote commit equality and a clean worktree or explain every intentional remaining path.
4. Update at minimum:
   - Phase 6B activation ledger;
   - architecture/authority/data-flow decision;
   - threat model and residual risks;
   - dependency/lockfile resolution record;
   - Supabase migrations/security/advisors/operations;
   - Netlify deploy/Identity/gateway operations;
   - bridge pairing/rotation/revocation/supervision/recovery;
   - Cloud Control owner guide;
   - member privacy/retention/memory/deletion guide;
   - live test evidence;
   - cost ledger;
   - cloud-disable/disaster-recovery runbook.
5. Create a final protected source/database/inventory backup with hashes; preserve prior backups.
6. Prove rollback non-destructively:
   - stop new intake/provider calls;
   - disable registration/maintenance mode;
   - revoke/unpair/stop bridge;
   - restore the last known-good Netlify deploy if needed;
   - leave the local Owner Station/Phase 7 data intact;
   - reconcile in-flight Supabase/OpenAI/Dropbox state before any destructive cleanup.

Do not automatically delete a Netlify site, Supabase project/bucket, GitHub repository, user data, or provider artifact as “rollback.” Remote destructive cleanup requires explicit owner confirmation.

G8 evidence: final commits/push/worktree, documents, backup locations/checksums, rollback proof, running process state, and exact restart instructions.

## 13. Owner checkpoints: batch and request only when unavoidable

Do not repeatedly stop for matters Codex can safely inspect or implement. Pause only at an actual boundary requiring human authentication, immutable policy choice, confidential entry, charge, email click, visible artifact approval, or destructive external action.

Potential checkpoints:

1. narrow npm network approval if sandbox access is denied;
2. GitHub sign-in/private repository owner/name authorization;
3. Supabase sign-in, organization/region selection, and secure credential storage/entry;
4. Netlify sign-in/site access, Identity enablement, and secure environment entry;
5. controlled Identity email-confirmation/recovery clicks;
6. pairing screen confirmation and Keychain permission;
7. approval of Privacy/Terms/retention/owner-inspection wording;
8. explicit public processing profile/source release—default remains member uploads only and no owner Corpus-18 publication;
9. exact OpenAI acceptance budget—default remains zero;
10. visible Local Owner Station approval for the isolated Dropbox output test;
11. production/Open-registration go-live;
12. any nonzero purchase or destructive remote deletion.

At each checkpoint provide:

- last completed green gate;
- the exact blocked screen/command/choice;
- one short numbered click-by-click procedure;
- what secret must remain off-chat;
- expected confirmation;
- what Codex will verify immediately afterward.

Do not say “no owner action” while blocked on authentication, region/plan selection, email confirmation, secret entry, pairing, privacy/source/budget approval, production go-live, or payment.

## 14. Hard stop conditions

Stop before provisioning/production at the corresponding gate if:

- frozen install or an official dependency remains unresolved;
- a manifest/lockfile record was fabricated or a deprecated/unofficial substitute is required;
- portal/bridge/owner/worker build or canonical test fails;
- a new unexplained failure exists;
- production can select fake adapters;
- repository/deployment source is public or secrets appear in source/history/logs/bundle/browser;
- persistent pairing/replay, quotas, relay/lease/outbox, deletion, or Cloud Control is incomplete;
- Supabase has an unresolved critical advisor/security/cross-tenant/context-leak finding;
- Identity, gateways, or private Storage cannot be proven live;
- bridge needs inbound Mac exposure;
- cloud code can access owner Corpus-18, Dropbox/OpenAI credentials, local DB/Redis, or owner administration;
- local Owner Station regresses;
- charge exceeds approval/economic bounds;
- a supposed live pass is mock/scaffold/static-only;
- citations/provenance fail validation;
- provider retry/delivery can duplicate spend.

When blocked, preserve all state and report the exact last green gate, command/provider checkpoint, sanitized error/evidence, actions already attempted, and one next resumable action. Continue all other independent safe work first.

## 15. Required final Codex response

Return exactly one:

- `STATUS: COMPLETE`
- `STATUS: BLOCKED_INCOMPLETE`

`COMPLETE` requires G0–G8, including real provisioning, HTTPS Identity, live Supabase operations/advisors, real pairing/persistent replay proof, provider-free relay, one minimal locally initiated OpenAI-backed cloud workflow, production URL, preserved local application, and all cost/security gates. Dependency repair or a deploy preview alone is not completion.

Report:

1. G0–G8 status and evidence;
2. root cause and exact old/final coordinates for both Netlify dependencies, registry source/integrity, lockfile checksum, and frozen-install proof;
3. branch, Phase 7 baseline, all Phase 6B commits, private remote/push/worktree state;
4. exact test/build/migration/advisor counts and disposition of the pre-existing Phase 7 exceptions;
5. local owner URL, Netlify preview/production URLs, safe Supabase project/region/migration identity;
6. Identity/account/approval configuration and real auth results;
7. tables/RLS/routines/roles/buckets/advisor/cross-tenant results;
8. bridge safe device ID/public fingerprint/protocol/pairing/replay/heartbeat/lease/revocation evidence;
9. the real upload → queued-offline → local claim/import → local Chat/Generate/OpenAI → cloud result/archive flow with safe IDs, provenance, request usage, and cost;
10. separate owner-only Dropbox write evidence, if approved, and proof that no member/provider credential boundary changed;
11. Cloud Control, quota/budget, outbox, memory, suspension/deletion, and adversarial results;
12. actual one-time/monthly infrastructure spend, OpenAI test cost, plan/usage state, and remaining budget;
13. secret-location matrix listing variable/key **names and secure locations only**;
14. proof Corpus-18/local provider credentials/local PostgreSQL/Redis/owner administration remained private and authoritative;
15. backups, hashes, rollback/restart instructions, and current running processes;
16. every owner action completed and any remaining exact action.

Do not expose secret values, private source/member content, raw provider responses, or unnecessary local paths.

## Immediate execution instruction

Begin now at the read-only checkpoint revalidation and protected backup, then repair G0 using legitimate npm registry evidence. Do not stop after the lockfile passes. Complete G1, commit it, and proceed through private push, Supabase, Netlify, pairing, live preview, real cloud-to-local workflow, production activation, and closeout. Pause only at the precise owner checkpoints above and resume immediately after each is satisfied.

The outcome sought is not another schematic or a report that the cloud remains unprovisioned. It is the completed Phase 6B hybrid system: the existing local AG:NG Owner Station preserved as authority, and a real globally reachable member portal securely relaying bounded work to it.
