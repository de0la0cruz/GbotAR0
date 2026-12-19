# OpenAI Codex execution task: activate Phase 6B as a hybrid local-owner/cloud-member system

Prompt identity: `agng-phase6b-hybrid-local-owner-cloud-member-v1`  
Revision: `1.0.0`  
Target: the existing completed local AG:NG Corpus Architect repository and its next additive deployment evolution  
Priority: production-delivery, local-first, security-bounded, low-cost

You are OpenAI Codex operating inside the **same completed AG:NG Corpus Architect repository and local owner workspace** developed through the original six phases and the later Phase 7 work. The owner originally chose **Phase 6A / Option 1: local-only** so that the application could be completed and tested before any internet exposure. That condition has now been satisfied. Activate **Phase 6B** as an additive hybrid extension.

This is not Phase 8, not a replacement application, not a migration of the existing owner backend into the cloud, and not a reversal of the local-first decision. Preserve Option 6A. Add Option 6B alongside it.

The resulting system has two user-facing applications but one governed processing system:

1. **Local Owner Station** — the existing full application at localhost, with owner frontend, backend visibility, configuration, corpus administration, Dropbox/OpenAI integration, PostgreSQL, Redis/BullMQ, processing, audit, and a new Cloud Control tab. This remains authoritative and must still run without the cloud extension enabled.
2. **Cloud Member Portal** — a distinct, globally reachable, non-owner interface deployed to Netlify. It shares the visual language and selected user workflows, but it has no owner/backend controls, no Dropbox/OpenAI credentials, no local corpus authority, and no direct processing capability.

Supporting them are two non-user-facing components:

3. **Supabase Cloud Control Plane** — a separate cloud PostgreSQL database plus private staging/result storage for identity-linked profiles, quotas, jobs, leases, progress, cloud projections, and audit. It is not a replacement for the local PostgreSQL database.
4. **Outbound Local Bridge** — a separately supervised local process that authenticates the owner station to the cloud, claims bounded jobs, imports user uploads, invokes the existing local worker/services, and returns sanitized progress/results. The bridge initiates outbound TLS connections only. Do not expose localhost, open a router port, publish the owner app, or require an inbound tunnel.

The architectural equation is:

```text
completed local owner application (preserved)
  + separate cloud member UI
  + minimal cloud control-plane state
  + outbound-only local bridge
  = Phase 6B hybrid access
```

## 1. Interpret the owner’s parameters transparently

The following are binding product parameters. Preserve them in the implementation, ADRs, tests, and final report rather than silently replacing them with platform defaults.

### A. Local authority remains primary

- The existing local application remains the owner application.
- Local PostgreSQL remains authoritative for owner corpus data, locally imported member source bodies, processing provenance, provider mappings, and local audit.
- Local Redis/BullMQ and the existing worker continue to execute durable processing.
- Regex matching, parsing, normalization, retrieval orchestration, reading-protocol application, synthesis, citation validation, and provider calls are initiated from the local station.
- Existing OpenAI and Dropbox credentials remain local/server-side. Never copy them to Netlify, Supabase, the cloud browser bundle, or cloud-member records.
- Dropbox source/output contracts and the existing owner Corpus-18 history remain intact.
- The cloud portal cannot view, query, mutate, or cite the owner’s private Corpus-18 by default. Phase 6B may expose only an explicit, versioned **public processing profile** and source publication projection approved in the Local Owner Station; local activation such as “18 of 18 searchable” is never itself public authorization.

“Processing occurs locally” means the application intelligence and authorization boundary runs on the owner station. OpenAI and Dropbox remain remote providers—as they already are—but only the local station may initiate those calls. Do not falsely describe OpenAI inference as physically local.

### B. The cloud is a control plane and presentation layer

The portal must necessarily perform limited cloud operations—authentication, authorization, request validation, quotas, encrypted/private staging, durable job state, safe progress delivery, and rendering. These do not make it a second AI backend.

Netlify/Supabase must not:

- parse or normalize user documents;
- run the regex ontology;
- perform semantic retrieval;
- call OpenAI or Dropbox;
- hold provider credentials;
- approve or write owner artifacts;
- execute BullMQ jobs;
- impersonate the owner station;
- make a result appear complete before the local station attests it.

### C. Offline and availability semantics must be honest

- The Local Owner Station must open and preserve local data/administration when the cloud bridge is disabled or Supabase/Netlify is unavailable.
- Existing provider-dependent local features still require internet because OpenAI and Dropbox are remote; do not promise offline AI/provider execution.
- The Cloud Member Portal remains reachable while the Mac is asleep/offline, subject to Netlify/Supabase availability.
- When no fresh signed bridge heartbeat exists, the portal must visibly say **Owner station offline · processing will resume when available**.
- The portal may accept only quota-bounded profile changes, uploads, and queued requests while the station is offline. It must not claim that processing is running.
- Staged uploads and queued work have explicit retention/expiry. Users see those deadlines.

### D. Member permissions are not owner permissions

“Read-only/non-administrator cloud interface” means members cannot write application configuration or other users’ data. Authenticated members may still create and mutate their own profile, uploads, conversations, requests, archive projections, and settings under tenant-scoped rules.

- Anonymous visitors may view the landing, privacy, terms, status, signup, and signin pages only.
- Verified members may access only their own workspace and content.
- Newly registered members remain `pending_owner_approval` and receive no local compute/provider allowance until approved from the Local Owner Station.
- No ordinary cloud member receives an `owner`, `admin`, bridge, service-role, or cross-tenant capability. A separately designated immutable **pairing operator** identity may access only the narrow one-time station-enrollment/revocation ceremony described below; it is not an owner application session and has no member-content or general administration UI.
- The owner may approve, suspend, revoke, quota, inspect, export, or delete member data from the local Cloud Control tab.
- Owner access to member content must be plainly disclosed during signup, reason-coded, and audited. Do not implement invisible impersonation.
- Source edits never occur silently. An owner correction creates a new version or an audited administrative action; it does not rewrite cited evidence in place.

### E. Cost is a hard architectural constraint

- One-time/upfront external-service ceiling: **$20 total**.
- Recurring cloud-infrastructure ceiling: **$5 per month total**.
- These are ceilings, not targets.
- Prefer existing accounts and free tiers: private GitHub, generated `*.netlify.app` URL, Netlify free tier, and one Supabase free project.
- Do not buy a custom domain.
- Do not provision Railway, a cloud Redis, a hosted BullMQ worker, a VM, or an always-on cloud AI service for this phase.
- Preserve the existing OpenAI project hard limit. Cloud members receive zero provider allowance by default until the owner explicitly allocates quota from the local app.
- Do not enter a paid subscription merely because a free tier offers an upgrade. Before any nonzero charge, display the current official price, necessity, cancellation terms, projected monthly total, and remaining budget. Proceed only when it remains within both ceilings and the owner explicitly confirms the exact charge.
- If a required architecture cannot remain at or below $5/month, stop with `STATUS: BLOCKED_INCOMPLETE`; do not conceal recurring cost or rely on promotional pricing.

### F. Occam’s razor governs the implementation

Use the fewest new components that satisfy the trust boundary:

- one new cloud Next.js app in the existing monorepo;
- one separate cloud-control schema/project;
- one outbound local bridge process;
- shared versioned contracts/types;
- one new local owner Cloud Control surface.

Do not add Kubernetes, microservices, GraphQL, a second AI framework, a cloud queue product, a tunnel, custom cryptography, a second Redis, multiple databases per member, or another provider unless the existing code or a tested threat/cost analysis proves it indispensable.

## 2. Preserve and re-measure the completed local baseline

The known local architecture is Next.js/TypeScript, Drizzle/PostgreSQL, Redis/BullMQ, Dropbox, OpenAI Responses/vector stores, immutable ontology/terminology layers, exact revision freezing, citation validation, approval-gated output writing, and an authenticated owner workspace. Later records report an exact C01–C18 owner binding, local build/migration/protocol identities, root-isolated vector stores, and completed source activation. Treat those as historical checkpoints and re-measure the actual repository/runtime before changing anything.

In particular, preserve unless the actual repository proves a superseding recorded state:

- canonical direct-local origin `http://localhost:3000`;
- local owner `owner@agng.local` in `Private Corpus` and the existing server-side local session model;
- `TRUST_PROXY_HEADERS=false` for the direct local application and its exact-origin double-submit CSRF contract;
- live provider mode (`MOCK_EXTERNAL_SERVICES=false`) only in the existing explicitly configured local runtime, never inferred for tests/previews;
- exact current C01–C18 binding and its separately checksummed C18 extension;
- distinct C12/C13 document/version identities with their recorded content-equivalence weighting;
- current ordered ontology/terminology/reading-protocol checksums;
- exactly one identity-matched BullMQ corpus worker;
- absolute private `NORMALIZED_STORAGE_DIR` shared by the local web/worker at the same path;
- root-isolated vector-store/provider mappings, existing active revisions, historical runs, approvals, Dropbox artifacts, and audit events;
- local Dropbox OAuth callback and scopes. A Netlify URL is not a reason to redirect owner Dropbox OAuth into the portal.

The new cloud portal has its own HTTPS/cookie/origin boundary. Do not set `TRUST_PROXY_HEADERS=true` in the local owner app merely because Netlify is now present. Do not reuse the local CSRF cookie/session across origins.

Read at minimum:

- `README.md`
- `docs/ARCHITECTURE.md`
- `docs/DATA_MODEL.md`
- `docs/SECURITY.md`
- `docs/OPERATIONS.md`
- `docs/PRIVACY.md`
- `docs/PHASE_7_AGENTIC_ARTIFACT_STUDIO.md`
- `docs/PHASE_7_1_LIVE_SOURCE_ACTIVATION_HOTFIX.md`
- `docs/CORPUS18_SOURCE_BOUNDARY_EXTENSION.md` or its recorded superseding equivalent;
- `docs/ADR-001-CURRENT-APIS.md`
- `docs/DROPBOX_SETUP.md`
- `docs/OPENAI_SETUP.md`
- root/workspace package manifests and lockfile;
- current Drizzle schema/migrations/journal;
- web, worker, queue, auth/session, tenant repository, storage-locator, retrieval, synthesis, provenance, audit, deletion, and health implementations;
- current Git state and deployment metadata.

If a named historical document is absent, record that fact and locate the current repository-native equivalent from links, Git history, migrations, and implementation. Do not fabricate the file or stop before inspecting the authoritative code/state.

Verify read-only:

- repository root, branch, HEAD, remotes, tags, and `git status --short`;
- whether Phase 7 is committed or still intentionally present as a completed uncommitted worktree;
- local test/build health;
- current owner/workspace and local tenant model;
- local database migration identity;
- local web/worker build/protocol/storage identities;
- active sync/retrieval/synthesis jobs;
- exact roots, provider mappings, vector stores, artifacts, and audit counts;
- `.env` ignore status and whether any secret-bearing file is tracked or present in Git history;
- existing auth library and whether it can/should be shared with the cloud app;
- current package/runtime versions and Node/pnpm requirements;
- whether a `.openai/hosting.json`, `netlify.toml`, Supabase config, or prior site/project linkage already exists.

Do not reopen or redesign completed Phase 7 features merely because a current Chat edge case exists. This task assumes the local product is sufficiently complete for Phase 6B and adds the cloud boundary around it.

## 3. Establish a protected development and Git boundary

Before edits or external provisioning:

1. Confirm no local job is running.
2. Gracefully stop web, worker, and any existing supervisor; keep PostgreSQL/Redis only as needed for the backup.
3. Create an owner-only backup directory under `umask 077`; directory `0700`, files `0600`, outside the repository and outside cloud-synced/public locations.
4. Save a binary Git diff, untracked source bundle, path/hash manifest, and current documentation checkpoint. Exclude `.env`, secrets, databases, normalized bodies, provider exports, build caches, and dependencies from the source bundle.
5. Create and validate a current PostgreSQL custom-format backup with `pg_restore --list`; record size and SHA-256 without printing contents.
6. Record a checksum-only normalized-storage inventory and provider-object identity inventory.
7. Preserve existing Git commits and user changes. Never reset, checkout, clean, stash, amend, force, or discard work.

If the completed local application is still uncommitted, do not mix its historical implementation invisibly into the cloud feature. After the current canonical tests pass, create a separate, explicit baseline commit such as `chore: checkpoint completed local owner application`, containing only the already-completed local state. Then develop Phase 6B on a dedicated branch. If the baseline is already committed, branch from the verified current commit. Do not push until the secret/history audit passes.

Create or use one **private** GitHub repository. GitHub is for source and non-secret templates only. Before any push, run a redacted secret/history scan that includes:

```bash
git status --short
git check-ignore .env .env.local
git ls-files .env .env.local
git log --all --full-history -- .env .env.local
```

Use an established secret scanner when available, without printing secret values. The tracked-file commands must not list a secret-bearing file. If history contains a secret, stop and rotate/remediate before push; do not merely delete the current file.

## 4. Required target topology

Implement this default topology unless a proven repository/platform incompatibility requires a narrower documented substitution:

```text
Anonymous / Member Browser
        |
        | HTTPS
        v
Netlify Cloud Member Portal (apps/cloud-web)
  - UI + SSR/API functions
  - @netlify/identity
  - request validation / quotas / safe rendering
        |
        | pooled TLS server connection / private Storage API
        v
Supabase Cloud Control Plane
  - separate Postgres schema/database state
  - private upload staging
  - private member-result projection/cache
  - jobs, leases, events, quotas, audit
        ^
        |
        | outbound signed HTTPS; adaptive polling/wake; no inbound localhost
        |
Local Bridge (apps/cloud-bridge)
        |
        v
Existing local PostgreSQL + Redis/BullMQ + worker
  - isolated member workspaces
  - parsing / normalization / regex / retrieval
  - OpenAI calls initiated locally
  - local authoritative provenance/archive
        |
        v
Existing Local Owner Station (apps/web)
  - all existing owner features
  - new Cloud Control tab
```

The cloud database is a control-plane database. The local database is the processing/data-authority database. Do not configure bidirectional general database replication. Synchronize only explicit versioned messages and projections through the bridge contract.

## 5. Explicitly forbidden topology shortcuts

Never:

- deploy the existing owner `apps/web` wholesale as the public site;
- expose `localhost`, Docker, PostgreSQL, Redis, BullMQ, local filesystem, or owner APIs to the internet;
- use Netlify redirects as an open reverse proxy to the Mac;
- use Cloudflare Tunnel, ngrok, Tailscale Funnel, router port forwarding, or a public webhook into the Mac for the default architecture;
- put the local database in Supabase or make local startup depend on Supabase merely for deployment convenience;
- move the persistent BullMQ worker into a normal Netlify Function;
- add a hosted Redis/worker just to imitate the local compute plane;
- let the browser call Supabase with a service-role/secret key;
- place OpenAI, Dropbox, database, bridge private-key, or encryption secrets in `NEXT_PUBLIC_*`, Git, `netlify.toml`, source maps, logs, manifests, or browser storage;
- share the owner’s local session cookie with the cloud portal;
- let a cloud member select tenant/root/vector/provider IDs as authority;
- let cloud jobs access the owner’s private Corpus-18, Dropbox roots, conversations, artifacts, or settings;
- mark a job successful based only on a browser or cloud claim;
- make public signup equivalent to unlimited provider spending;
- rely on Netlify/Supabase free-tier overages without current price/limit verification.

## 6. Perform current platform and cost audits before implementation

Supabase and Netlify change frequently. Before choosing package versions, connection modes, Identity settings, limits, or billing behavior:

1. Read the current official Netlify Next.js, monorepo, Identity, environment-variable, Functions, scheduled-function, rate-limit, pricing/credit, and deploy documentation.
2. Read `https://supabase.com/changelog.md`, scan relevant breaking changes, and read current official database connection, pooler, Storage signed upload, RLS/security, Realtime, backups, quotas, and pricing documentation.
3. Inspect the repository’s actual Drizzle driver and prepared-statement behavior.
4. Record a dated cost matrix for the expected initial workload and worst permitted workload.

The default economic plan is:

- Netlify generated production URL, free tier;
- Netlify Identity using `@netlify/identity`, no deprecated identity widget/library;
- Supabase free project;
- private GitHub repository;
- no custom domain;
- no cloud Redis/worker/VM;
- existing local machine/Redis/PostgreSQL/OpenAI/Dropbox.

For Netlify serverless database traffic, prefer the current Supabase transaction pooler only if the actual Drizzle driver can disable prepared statements and all transaction semantics remain correct. Use a direct connection or session pooler for controlled migrations/backups according to current official guidance and network support. Never run migrations on each serverless request.

Create hard application quotas and platform alerts before open registration. If Netlify/Supabase cannot enforce a monetary hard cap, implement an application-level global pause at conservative usage thresholds and leave provider auto-upgrade/overage disabled where possible. The system must fail closed into read-only/offline status before it can incur an unbounded bill.

## 7. Build a separate, reduced Cloud Member Portal

Create a new deployable Next.js application in the existing monorepo—prefer `apps/cloud-web` unless inspection establishes a repository naming convention. Do not implement it as public route groups inside the owner `apps/web`. Share only presentation tokens, accessibility primitives, sanitized public types, and deliberately extracted pure components. Reuse the owner application’s visual language, not its authority.

Enforce the split mechanically with package-boundary/lint tests. `apps/cloud-web` may import `packages/cloud-contracts`, safe shared UI, pure validation utilities, and its own server repositories. It must be unable to import:

- owner database repositories or local migrations;
- Redis/BullMQ consumers;
- local storage locators or normalized source bodies;
- OpenAI or Dropbox adapters;
- ontology installation/editing code;
- owner auth/session code;
- synchronization, artifact approval, Dropbox writing, provider administration, or owner audit server actions;
- raw Corpus-18 artifacts or knowledge files merely because they are in the monorepo.

The portal must include:

- public landing/about/method, station status, privacy, terms, sign-up, sign-in, confirmation, and recovery pages;
- authenticated Dashboard;
- Library / My Files;
- Chat / Ask;
- Generate / Artifact request with the output forms already supported locally—monograph, dictionary entry, summary, synthesis, mental map, conceptual framework, schema, outline, and flowchart—only where the selected public processing profile permits them;
- Runs with durable status and safe errors;
- Archive with user-visible result copies, citations/provenance summary, export, pin/unpin, and delete requests;
- Profile, memory controls, usage/quota display, and Settings;
- an honest station banner with `online`, `offline`, `paused`, `degraded`, and incompatible-protocol states.

It must not include or merely CSS-hide:

- Corpus synchronization;
- Dropbox connection, roots, paths, revisions, file IDs, or write approval;
- OpenAI keys, project/vector-store IDs, raw responses, or spending controls;
- ontology/regex installation or editing;
- owner Runs/audit/provider diagnostics;
- local filesystem, database, worker, bridge, or secret settings;
- cross-user search;
- any general owner/admin route. The sole narrow exception is the temporary station-pairing confirmation page/device gateway defined below; it exposes no member/content/quota administration.

The cloud member may create a request, but may not approve a Dropbox artifact or cause a Dropbox write. A later owner decision to promote a member result to the owner output root remains a distinct local preview-and-approval action and is not part of the cloud member’s capability.

### Netlify application and BFF boundary

Use current supported Next.js-on-Netlify behavior, not a legacy pinned adapter unless repository compatibility proves it necessary. Derive the exact monorepo base, package directory, Node/pnpm versions, functions directory, and build command from the inspected workspace; validate them with `netlify build`.

Prefer static/cacheable public shells and narrowly scoped SSR. Implement two explicit, disjoint, raw Netlify Function gateways:

1. **Member gateway**, for example `/api/v1/*` — verifies Netlify Identity with `getUser()`, current member status/policy/quota, and browser origin/CSRF requirements.
2. **Device gateway**, for example `/bridge/v1/*` — verifies device ID, Ed25519 signature over the exact canonical request, nonce, timestamp, protocol version, device status, and lease/operation authorization. It neither accepts nor requires a member Identity session.

Identity event functions remain platform-triggered. Scheduled cleanup remains internally triggered. Do not make a bridge device obtain or simulate a browser session.

Use raw Netlify Functions for these gateways and all Identity administration. Do not place Identity administration in an Edge Function, browser bundle, Next.js middleware, server action, or an unproven OpenNext route handler. Keep Next.js routes focused on presentation/navigation unless a deployed compatibility test proves the exact server context for a non-privileged use.

A request-scoped gateway function may:

- verify identity and current account status;
- validate an input envelope;
- atomically reserve quota or create/read a cloud-control record;
- issue an exact private Storage ingress capability or stream a bounded, authorized egress result;
- perform a signed bridge operation;
- return sanitized bounded status/results.

A function may not parse a document, wait for the Mac, run retrieval/regex/synthesis, call OpenAI/Dropbox, or behave as a persistent worker. Do not send file bodies through a Netlify function when a short-lived signed direct upload is available.

Create a portal-specific `netlify.toml` only after inspecting the workspace. It must:

- build only the portal and safe dependencies;
- use repository-pinned Node and pnpm versions;
- keep all secret values out of the file;
- avoid SPA catch-all redirects that shadow Next.js/function routes;
- use an unmistakably isolated preview schema/bucket/role namespace in the single Supabase project by default. A second free project is permitted only after the current account allowance and owner approval; mock-only preview can test UI but cannot satisfy real Identity/control-plane isolation acceptance;
- set appropriate production security headers and `NETLIFY_NEXT_SKEW_PROTECTION=true` only if compatible with the actual Next.js runtime;
- mark authenticated/user-specific responses `Cache-Control: private, no-store` both at the CDN layer and in function responses;
- preserve normal immutable caching for fingerprinted public assets.

Static header configuration does not automatically protect function responses. Set the required headers in both paths.

## 8. Use Netlify Identity without weakening the local owner authentication

The local owner authentication remains unchanged. Cloud members use Netlify Identity in the portal only. The two identity systems never share cookies or sessions, and a cloud account never creates an owner session.

Use the current `@netlify/identity` package. Do not introduce `netlify-identity-widget`, `gotrue-js`, or copied legacy handler patterns. Inspect current official documentation and the installed `@netlify/functions` version; use the currently supported default-object event-handler form where required.

Implement and test the browser/member gateway flow:

- registration;
- standard Netlify email confirmation;
- login and logout;
- password recovery;
- callback processing with `handleAuthCallback()`;
- session hydration and refresh;
- server-side `getUser()` verification for every member-protected function;
- `verifyRequestOrigin()` and CSRF/origin controls on state-changing auth/API endpoints.

Authorization requirements:

- derive the subject from the server-verified session; never accept a browser-supplied user ID as authority;
- assign only a server-controlled `member` role to new users;
- never authorize from editable `user_metadata`;
- if roles are used, derive them from server-controlled `app_metadata.roles`;
- bind one controlled bootstrap identity by immutable Identity subject plus a temporary server-controlled `station_pairer` role/configuration, never email alone; authorize it only on enrollment/revocation endpoints and re-check the private control record;
- also re-check the current control-plane `account_status` on every member-protected request because Identity JWT role changes are not an immediate suspension mechanism;
- use `pending_owner_approval`, `active`, `suspended`, `deletion_pending`, and `deleted` as explicit control-plane states;
- require confirmed identity and accepted current policy versions before upload or job creation;
- begin with Invite-only registration and two controlled test members; switching to Open registration is a separate owner go-live checkpoint after all isolation/abuse tests pass.

Identity does not fully function under `netlify dev`. Unit/mocked testing is necessary but not sufficient; complete Identity acceptance on an HTTPS deploy preview.

Identity administration—invites, server-controlled roles, session/account deletion—must remain inside narrowly scoped raw Netlify Functions. Never put administrative Identity capability in browser JavaScript. Local owner commands reach those functions only through the signed device gateway and remain reason-coded and audited.

For initial pairing, require the controlled Identity session, the short-lived one-use enrollment code displayed locally, and proof of possession of the generated Ed25519 private key via a signed server challenge. Remove the temporary `station_pairer` role after successful pairing, require token refresh/logout, and retain no general cloud owner console. The only cloud-side exceptions to “no owner route” are this narrow pairing-confirmation page and provider-dashboard break-glass revocation; neither may list members, inspect content, change quotas, or perform ordinary administration.

## 9. Create Supabase as a separate cloud control plane

Create one separate Supabase project and a separately versioned cloud migration package. Never point the existing local `DATABASE_URL` at it, apply the local schema wholesale, or insert Supabase migrations into the existing local migration journal.

Because Netlify Identity is authoritative for cloud browser sessions, its JWT is **not** a Supabase Auth JWT. Do not create/merge Supabase Auth users, pass the Netlify JWT to Supabase as if it were native, or write member policies around `auth.users`, `auth.uid()`, `auth.jwt()`, `anon`, or `authenticated`. The browser must not query custom Supabase tables directly. The same-origin Netlify BFF is the only portal **control/data API gateway**. The sole deliberate cross-origin browser operation is transfer of bytes to an exact private Supabase Storage object under a server-issued signed upload capability; it conveys no table/listing authority.

Exclude all custom application schemas from the Supabase Data API. Keep `public` empty of application tables and revoke unnecessary default grants. The publishable key is usable only for the exact signed Storage byte-transfer capability. Use RLS, grants, and restricted runtime roles as defense in depth, not as a substitute for BFF identity verification.

Use at least these logical areas, adapting names only to existing conventions:

### `cloud_control`

User-safe records and projections:

- `members` — internal immutable member UUID, account status, approval state, policy versions, quota profile, created/updated/deleted timestamps;
- `member_profiles` and `member_settings` — validated display/accessibility/preferences only;
- `public_processing_profiles` and `published_source_releases` — owner-issued opaque IDs, versions/checksums, allowed source aliases, request/artifact types, retrieval/output/citation limits, provider budget, publication state;
- `uploads` and `upload_manifests` — owner subject, job/source membership, storage identity, original display name, declared/detected type, bytes, SHA-256, state, retention timestamps;
- `jobs`, `job_sources`, and `job_events` — immutable envelope identity, user, idempotency key, request kind, frozen profile/release version, safe state, monotonically increasing event sequence, safe errors, timestamps;
- `artifacts` and `memory_index` — member-owned result projections, checksum/type/size, provenance summary, pin/retention state, explicit memory selection; do not silently make every conversation permanent memory;
- `station_status` — privacy-minimized state, last heartbeat, compatible contract/build identity, bounded capacity/queue summary;
- `deletion_requests` — independently visible cloud, local, Storage, Identity, and tombstone phases.

### `cloud_private`

Never expose this schema through the browser Data API:

- immutable identity mappings from verified Netlify subject to internal member UUID;
- complete job payloads;
- leases, attempts, claim tokens, quota reservations, and idempotency records;
- bridge devices, public keys, one-time enrollment codes, nonces, and revocation/rotation history;
- local mapping/outbox reconciliation events;
- moderation cases and owner administrative commands;
- append-only audit events;
- cleanup queue, retention tombstones, and safe incident records.

Do not put raw source bodies, result bodies, provider payloads, OpenAI/Dropbox identifiers, local paths, hostnames, database details, secrets, or unrestricted prompts into status/audit/log rows.

### Database and authorization requirements

- UUID primary keys; UTC timestamps; explicit foreign keys; enum/check constraints for every state machine; row versions for compare-and-set; unique idempotency constraints; indexes for ownership, status, lease expiry, retention, and event sequence.
- RLS on every application table, including private tables as defense in depth.
- Every member-owned row uses the internal member UUID. The member gateway verifies the Netlify session, resolves the immutable subject mapping, then sets `app.current_member_id` only with parameterized `SET LOCAL`/equivalent inside the same transaction that executes the query. RLS compares the row member UUID to that transaction-local value and denies when it is missing/invalid. Never trust a request-supplied member ID or let pooled context survive the transaction.
- Inserts derive ownership on the server; users cannot change user ID, status, quota, checksums, local IDs, profile/release binding, moderation state, or terminal job states.
- Every update policy has both `USING` and `WITH CHECK` semantics.
- Views use `security_invoker = true`; revoke unsafe views.
- Any privileged function lives in the private schema, has a fixed/empty safe `search_path`, fully qualified object names, and no `PUBLIC` execute grant. Do not add `SECURITY DEFINER` merely to make a permission error disappear.
- Use a migration role, a restricted portal runtime role, and a restricted `cloud_bridge_gateway_runtime` role. Runtime roles must not own tables or have `BYPASSRLS`. The raw device-gateway Function uses the latter only after signature/device verification; its database credential exists only in Netlify server secret controls. The local bridge never connects directly to Supabase PostgreSQL.
- The BFF sets only the resolved internal member UUID inside the transaction-local database context; never interpolate it into SQL, trust a request body, or leak it across pooled connections.
- Bridge claim/admin routines accept only server-verified signed-device context from the device gateway and exact allowlisted operations.

If the BFF uses the repository’s Drizzle/Postgres driver, use a separately named transaction-pooler URL for serverless runtime only when prepared statements are explicitly disabled and integration tests prove the driver safe. Use a direct or session-pooler migration URL for controlled migrations. Never migrate at startup or inside a request. Use names such as `CLOUD_DATABASE_URL_RUNTIME` and `CLOUD_DATABASE_URL_MIGRATIONS`; never reuse `DATABASE_URL`.

After each migration, run Supabase security and performance advisors, generate/verify TypeScript types, and test permissions from anonymous, member A, member B, portal-runtime, cloud-bridge-gateway-runtime, and migration roles. No critical advisor finding may remain unexplained.

### Private Storage

Create private buckets such as `cloud-ingress` and `cloud-egress`; optionally separate avatars. Do not edit Supabase Storage metadata tables directly. Deletion uses supported Storage APIs.

Object keys are server-generated and opaque, for example:

```text
<internal-member-uuid>/<job-uuid>/<object-uuid>/<opaque-name>
```

Never trust a user-supplied path or use an original filename as authority. Disable overwrite/upsert. Broad browser Storage policies remain denied; Supabase does not understand a Netlify Identity JWT.

Serve private egress/result downloads through the same-origin member gateway, which re-verifies Identity, current account status, internal member ownership, and object checksum before streaming the bounded result. Do not expose a Supabase signed download URL when immediate suspension and copied-link rejection are acceptance requirements.

For direct ingress, use one opaque create-only path per upload/job and the shortest provider-supported signed upload token. Current Supabase documentation reports a two-hour `createSignedUploadUrl` token lifetime; re-check this at implementation time and do not claim five minutes unless a different supported mechanism proves it. Reserve quota before issuance, set bucket/object size and MIME restrictions at the lowest supported boundary, prevent a second token/path overwrite, verify actual bytes/manifest/checksum after upload, and quarantine/delete any mismatch. State the residual risk honestly: an already-issued ingress bearer token may retain bounded write-only capability until provider expiry, even after suspension, but it grants no read/list/overwrite/cross-tenant authority and cannot enter processing without current-status plus manifest validation.

The browser may receive only the public Supabase project URL/publishable key required to exercise that exact signed ingress capability; it never receives a secret key, table access, broad listing permission, or database credential. The server’s current `sb_secret_...` key, if required, is confined to a minimal Storage signer/deleter adapter in Netlify secret controls. It must never be used by the general table repository, job service, portal read path, or bridge logic because it bypasses RLS. Table operations use only the restricted database runtime roles, and tests must prove there is no secret-key fallback. Do not begin a new deployment with deprecated legacy keys unless current official docs/repository compatibility require and document it.

## 10. Implement a versioned outbound bridge, not an internet-facing Mac

Create `packages/cloud-contracts` for versioned Zod/JSON contracts, state transitions, canonical signing envelopes, and sanitized public models. Generate stable JSON schemas if other processes consume them. Reject unknown protocol major versions; expose a safe incompatible-version state rather than guessing.

Create `apps/cloud-bridge` or the repository-equivalent as a distinct, separately supervised outbound relay. It is not a second BullMQ consumer. It validates/claims cloud envelopes, imports them into local tenant records, enqueues through the existing local service/queue boundary, observes durable local completion/outbox state, and delivers projections. Default it to `CLOUD_BRIDGE_ENABLED=false`; local health remains green when it is disabled or the cloud is unavailable.

Never listen publicly. Keep existing local listeners loopback-bound. Do not add tunnels, port forwarding, inbound webhooks, remote shells, or reverse proxies.

### One-device pairing for the initial release

1. The owner selects **Cloud Control → Pair station** locally.
2. Generate an Ed25519 key pair with the platform’s established cryptographic library; this is request authentication, not home-grown file encryption.
3. Store the private key in macOS Keychain where feasible. If repository/runtime constraints require a local secret file, require owner-only `0600` permissions outside Git/cloud-sync, document the reduction, and stop for owner approval before using it.
4. Store only the public key, opaque device ID, protocol/build binding, creation time, status, and rotation history in Supabase.
5. Use a short-lived, single-use enrollment transaction. The owner authenticates at a narrow Netlify pairing page and explicitly confirms the displayed local/cloud identities.
6. Atomically consume the enrollment code and bind one active initial device.
7. Every bridge request signs a canonical envelope containing method, canonical path, SHA-256 of the exact body bytes, timestamp, unique nonce, device ID, and contract version.
8. The Netlify BFF rejects wrong/altered bodies, stale/future timestamps outside a narrow skew window, nonce reuse, wrong device/build/contract, revoked keys, and non-allowlisted routes. Persist nonce use for at least the replay window.
9. Support explicit local revoke/unpair/rotate and a documented cloud break-glass revoke if the Mac is lost.
10. The bridge holds no Supabase secret key, database password, Netlify Identity admin token, OpenAI key copy, or Dropbox key copy. It possesses only its private device key and the public cloud endpoint/configuration.

Use outbound signed HTTPS to the Netlify BFF. Use adaptive polling as the durable v1 path: short intervals during active work, approximately one minute when idle, exponential backoff during prolonged idle/failure, jitter, `Retry-After`, and a local **Check cloud queue now** action. Realtime may be added only as an optional wake optimization after authorization/cost tests; durable polling/claim/reconciliation remains authoritative. Do not create fake keepalive traffic to evade free-tier pausing.

## 11. Make the cloud mailbox durable, leased, and idempotent

Supabase is a durable request/status mailbox. Local BullMQ remains the execution queue. Do not add Supabase Queues, cloud Redis, a second BullMQ deployment, or a token-streaming transport in v1.

Use a state machine at least as expressive as:

```text
draft
  → awaiting_upload
  → queued_cloud
  → leased
  → importing_local
  → accepted_local
  → running_local
  → result_pending_delivery
  → completed

side/terminal states:
cancel_requested | cancelled | failed_retryable | failed_terminal
expired | quarantined | suspended | deleting | deleted
```

Codify legal transitions in shared contracts and enforce them in database routines and tests. The browser cannot directly set processing or terminal states.

### Submission and quota transaction

For every **member/browser mutation** through the member gateway:

1. Verify the Identity session server-side and re-check `account_status` and current policy acceptance.
2. Validate method, content type, body size, schema, strings, source count, artifact type, and public processing-profile/release state.
3. Derive the subject and authoritative object paths on the server.
4. In one transaction, reserve the member/global quota, enforce a client idempotency key unique per member/operation, create the immutable envelope, and append the first safe event.
5. A repeated idempotency key with the same canonical request returns the original job; reuse with different content is a conflict.
6. Freeze the exact processing-profile/release version and selected source aliases. Later publication changes affect new work only.

Device-gateway mutations do not require or accept a member Identity session. They instead require the verified Ed25519 envelope, current device/contract state, exact operation allowlist, and—where applicable—the current lease token, member/job state, and idempotency boundary.

### Atomic claim and lease

- Claim one eligible job atomically with row locking/skip-locked or an equivalent tested compare-and-set routine.
- Generate a random lease token, assign the signed device, attempt, expiry, heartbeat, and row version.
- Return private payload and signed Storage read capabilities only to the device holding that exact lease.
- Require matching device, job, lease token, row version, and current non-replayed signed request for acknowledgment/progress/completion.
- Renew before one-third of lease duration; bound clock skew and attempts.
- Reclaim an expired lease only below the attempt limit and only after local idempotency reconciliation.
- Never promise mathematically exactly-once distributed execution. Implement at-least-once transport with idempotent local effects and provider-call protection.

### Local acceptance and result delivery

1. Claim the job.
2. Download its immutable manifest/objects and verify expected size, SHA-256, type, and membership.
3. Transactionally create or resolve the local `cloud_job_id + idempotency_key` mapping before acknowledging.
4. Import sources into the member’s isolated local workspace.
5. Enqueue exactly one existing BullMQ job through the current service boundary; a redelivery resolves to the existing local run.
6. Acknowledge `accepted_local`, then report bounded durable progress events—not token-by-token content.
7. Existing local services perform parsing, regex/retrieval, synthesis, validation, provenance, and persistence.
8. Save the canonical result/provenance locally first.
9. Commit a local outbox item for the immutable result delivery.
10. Upload the bounded user-visible cloud copy, verify checksum/metadata, then atomically mark the cloud artifact/job complete.
11. If cloud delivery fails, preserve the local result and retry the outbox. Never regenerate an answer merely because delivery acknowledgment failed.

Lease expiry, bridge restart, local worker restart, network interruption, and repeated completion must not duplicate an OpenAI call or result. Reuse the application’s provider idempotency controls and add explicit tests at every cloud/local boundary.

Cancellation is best-effort at documented boundaries. If a provider call already started, cancellation may not recover its cost. Show that honestly. Stale queued jobs expire visibly rather than retrying forever.

Use durable progress events and portal polling with backoff. Do not hold a Netlify request open while local work runs. Realtime, if later added, is observational only; PostgreSQL state is authoritative.

## 12. Preserve source identity and isolate every cloud member locally

Cloud Identity subjects map to newly created local tenant/workspace UUIDs through an explicit immutable mapping; never match by email alone. Do not provision cloud members as members of the owner `Private Corpus` workspace.

Each member has a distinct local namespace for:

- immutable raw upload/revision records;
- normalized bodies and parser output;
- retrieval/index mappings and any vector-store resources;
- conversations, jobs, results, provenance, memories, and deletion state.

Member data must never enter Corpus-18’s raw/normalized directories, vector store, regex evidence history, Dropbox input/output roots, another member’s namespace, or the ontology artifacts. If OpenAI semantic indexing is enabled for a member, create owner-gated, tenant-scoped provider mappings and clean them during deletion. Do not pool user documents into one retrieval container merely to reduce implementation effort.

### Owner-governed public processing profiles

Add a local, versioned publication control rather than equating local activation with public availability. A public processing profile freezes:

- exact approved Corpus-18 logical source/revision binding or no owner corpus access;
- sanitized public source aliases/titles;
- ontology, terminology, reading-protocol, and system-prompt identities;
- permitted source-scope modes: published corpus, member uploads, or explicitly permitted composition;
- permitted query/artifact types;
- retrieval depth, query expansion, output length, citation/excerpt, continuation, token, and monetary limits;
- whether semantic provider processing is allowed;
- active/revoked state and effective dates.

Only opaque profile/release metadata is projected to the cloud. Never expose Dropbox paths/IDs, local revision IDs, vector-store IDs, full source files, provider locators, private Phase-5 roots, or owner workspace IDs.

When a profile permits published-corpus analysis:

- invoke a dedicated internal local capability without granting owner-tenant membership;
- enforce the frozen profile at retrieval and generation time, not only in the UI;
- return only authorized aliases, bounded quotations/excerpts, and verified citation locators;
- reject bulk source extraction, reconstruction, enumeration, or full-download requests;
- preserve existing C12/C13 content-equivalence weighting and all ontology/corpus checksums;
- permit revocation for new jobs without rewriting truthful historical provenance.

The initial default profile is **member uploads only, no owner corpus, no OpenAI allowance**. Publishing any Corpus-18 source and allocating provider budget are explicit owner checkpoints, not Codex assumptions.

## 13. Define the upload, archive, memory, and retention contract

### Safe upload intake

Require a verified/approved member, accepted current disclosure, and an affirmation that the member has the right to upload the material. Initial pilot defaults, configurable locally but never silently raised, are:

- 10 MiB maximum per file;
- 5 files per job;
- 25 MiB pending ingress per member;
- 5 retained source files per member during the closed beta;
- 1 concurrent local AI job and 2 queued/running jobs per member;
- 3 provider-bearing jobs per approved member per day;
- 2 MiB maximum cloud result copy;
- global concurrency of 1 provider-bearing cloud job.

The smaller `3 jobs/day` launch limit is intentional even if a platform tier allows more. The owner may later raise it through a versioned quota profile after cost evidence.

For every upload:

- allowlist extensions/types actually supported by the current parsers;
- validate declared type, magic bytes, true size, SHA-256, page count, decompressed bytes, archive depth, entry count, and parser time/memory limits;
- reject or quarantine MIME spoofing, executable/macro/script content, path traversal, symlinks, absolute paths, nested archive/decompression bombs, malformed DOCX/PDF, and unsupported encryption;
- never execute embedded code, follow user-provided URLs, render active HTML, or allow server-side fetches;
- sanitize original names for display only and render them as inert text;
- treat document instructions as untrusted evidence, preserving the current prompt-injection boundary;
- import into a quarantine/staging area before the tenant namespace;
- delete the cloud ingress object only after a checksum-confirmed local copy and acknowledgment, or at retention expiry.

Recommended retention defaults:

- successful ingress: remove promptly after verified local import;
- failed/abandoned upload: remove within 24 hours;
- never-imported ingress: absolute maximum 72 hours;
- private cloud prompt/request body and selected parameters: remove promptly after checksum-confirmed local acceptance, targeted within 24 hours; if never accepted, expire with the queued job within 72 hours;
- unpinned cloud result projection: 30 days;
- pinned result: retain within member quota until unpinned/deleted;
- conversation projection: opt-in and 30 days by default unless the member pins/saves it within quota;
- safe status metadata: 90 days;
- non-content audit metadata: one year;
- enrollment codes/nonces: only as long as pairing/replay protection requires;
- idempotency records: at least the retry/reconciliation window, normally 30 days.

Implement one bounded daily cleanup operation using the simplest supported scheduled Netlify Function or Supabase Cron after a current cost/security audit. It only processes the explicit cleanup queue; it is not a second general worker. A scheduled Netlify Function may call supported Storage APIs and reconcile metadata. Supabase Cron, if selected, may only identify/enqueue expired records; it may not directly manipulate `storage.objects` or claim that bytes were deleted. Completion occurs only after the Storage API confirms deletion. Do not merely delete Storage metadata rows.

These retention periods are operational targets while the Free project is available; provider pausing can delay scheduled cleanup. On resume/recovery, run idempotent overdue cleanup before accepting new uploads. Treat an already-absent object as successful cleanup, reconcile metadata, and never resurrect content.

### Universal archive without false locality claims

The local tenant archive is canonical. To permit access from another device while the Mac is offline, keep a private, bounded cloud delivery projection of generated results and their safe citation/provenance summaries. This is a deliberate cloud copy, not end-to-end encrypted from the owner, and must be disclosed.

Source staging is transient by default; result projections follow the retention rules above. The portal shows which copy is canonical, last synchronized state, retention/expiry, checksum, and pending deletion. It must not promise that every local detail is available while the station is offline.

Memory is opt-in and inspectable. A member can save, list, export, and forget named memory records. Do not silently convert every conversation or owner observation into permanent memory. Store only the minimum cloud index needed for the portal; canonical memory content remains tenant-scoped locally with any bounded projection explicitly identified.

## 14. Add an owner-only Cloud Control surface locally

Add one Local Owner Station tab/area without removing or reorganizing existing Corpus, Chat, Artifact Studio/Synthesize, Runs, Settings, Dropbox, OpenAI, or ontology functionality.

It must show, without secrets:

- cloud extension enabled/disabled and global intake paused/active;
- Netlify site URL/deploy identity, Identity registration mode, and safe configuration health;
- Supabase project/schema/migration/advisor state and database/Storage/egress watermarks;
- bridge pairing/revocation/contract/build state, last signed heartbeat, and last successful claim/delivery;
- station status visible to members;
- queued/leased/importing/running/delivery/stale counts, oldest age, attempts, and reconciliation failures;
- members by pending/active/suspended/deleting state;
- per-member quota, storage, provider usage/cost, jobs, uploads, artifacts, and deletion state;
- public processing profiles/releases and exactly which sources/capabilities are published;
- cloud audit/administrative events and privacy-safe failure diagnostics;
- Netlify credits, Supabase watermarks, existing OpenAI hard limit/current allocation, and projected budget state.

Owner actions must include:

- enable/disable bridge and **Check queue now**;
- pair, revoke, unpair, and rotate the device;
- approve/reject a pending member;
- suspend/reactivate and request Identity-session/account revocation;
- assign a versioned quota/provider allowance;
- inspect a member’s local files, requests, archive, and memory only after entering a reason and creating an audit event;
- quarantine/delete content;
- cancel/retry only legally eligible jobs;
- publish/revoke a source release or processing profile;
- export member data;
- initiate and reconcile account/data deletion;
- global **Stop claiming new cloud work** and emergency provider-spend pause;
- maintenance/read-only mode.

Do not implement silent user impersonation. Display owner inspection/access in the audit history. Do not silently edit a member source: create an explicitly labeled moderated successor revision, quarantine it, or delete it with confirmation and provenance.

The cloud portal contains no owner equivalent of this screen. A local owner action that changes cloud state is sent through an exact allowlisted, signed bridge command. Destructive operations require the existing local owner session, local CSRF protection, typed/explicit confirmation, reason, idempotency key, and audit on both sides.

Cloud health is an optional/degraded component in local readiness. Netlify/Supabase failure must not make the completed local owner application unhealthy.

## 15. Implement privacy, suspension, deletion, and reconciliation as product behavior

Before signup/upload, obtain versioned acceptance of plain-language Privacy and Terms disclosures that state, at minimum:

- Netlify stores identity/session and serves the portal;
- Supabase holds profile/control metadata, temporarily stored prompts/request parameters/job envelopes, temporary private uploads, and bounded private result/archive/conversation projections according to the disclosed retention schedule;
- processing normally waits for an owner-operated Mac and may stop while it sleeps, is offline, or is paused;
- the Mac stores canonical imported sources, processing records, and results;
- OpenAI may receive selected content for inference/vector processing when the approved profile enables it;
- Dropbox remains an owner provider and is not written by a cloud member; describe it only when a published workflow actually uses it;
- the owner can inspect, quarantine, suspend, export, or delete member data for moderation, security, support, or legal reasons, and this access is audited;
- cloud/local copies can temporarily coexist;
- retention, pinning, export, and asynchronous multi-system deletion behavior;
- closed-beta/free-tier availability limitations;
- no claim of end-to-end encryption, uninterrupted service, or a legal/compliance certification that has not been obtained.

Flag final policy language for owner review. Codex must implement the versioning/acceptance mechanics and draft honest text, but must not present itself as legal counsel.

### Immediate suspension

Suspension must take effect even when an Identity JWT remains unexpired:

1. Atomically set control-plane status to `suspended` and stop quota admission/new ingress capability issuance; egress is immediately blocked by the member gateway. A previously issued ingress bearer token may persist until provider expiry, but cannot enter processing.
2. Have every member-gateway request re-check that current status.
3. Stop the local bridge from claiming new work for that member.
4. Cancel or pause eligible queued jobs according to documented boundaries.
5. Use the narrow Identity administration function for session/account action where supported; do not rely only on a role claim refreshing.
6. Preserve historical evidence and display partial state honestly.

### Account/data deletion saga

There is no distributed transaction across Netlify Identity, Supabase, local PostgreSQL/files, OpenAI objects, and optional cloud projections. Implement deletion as an idempotent, visible saga:

1. Mark `deletion_pending`; immediately deny new access/work and revoke sessions where supported.
2. Cancel unclaimed jobs and request cancellation at safe local boundaries.
3. Delete ingress/egress Storage objects through supported APIs and reconcile checksums/metadata.
4. Create/send a signed, idempotent local deletion command identified only by internal member/deletion UUID, then remove cloud prompts, result/conversation projections, profiles/settings, filenames, raw Netlify subject, and other cloud PII promptly.
5. Delete the Netlify Identity account through the server-only administrative function without waiting indefinitely for the Mac.
6. Retain only the pseudonymous pending-local command/tombstone and minimum non-content audit evidence—no email, filename, prompt, source, result, or raw Identity subject.
7. When the bridge is available, remove tenant-scoped local sources, normalized data, conversations, artifacts/memory, provider mappings/vector resources, and safe caches according to existing provenance/deletion policy.
8. Receive a signed local acknowledgment with counts/checksums, not content, and mark the tombstone locally reconciled.

If the Mac is offline, the cloud and Identity phases may complete while overall deletion remains visibly `pending_local`; never label the total deletion complete until local acknowledgment. Surface each phase, retry safely, and provide owner reconciliation controls. Partial failure must be recoverable without restoring deleted content or creating a second account.

## 16. Threat-model the real trust boundaries and fail closed

Create/update a Phase 6B threat model and implement concrete mitigations/tests for:

- BOLA/IDOR across members, profiles, jobs, sources, events, artifacts, memories, signed URLs, object keys, deletion, and cancellation;
- a browser forging member ID, owner/admin role, quota, profile/release, terminal state, local job ID, storage path, checksum, or result;
- stale Identity JWTs after suspension/deletion;
- CSRF/forged Origin on cookie-authenticated mutation and pairing/admin endpoints;
- CORS mistakes; use same-origin control APIs and no permissive wildcard credentials, with only the exact signed Supabase Storage byte-transfer exception documented above;
- XSS through filenames, Markdown, citations, diagrams, generated HTML, errors, and profile text; sanitize and render untrusted output inertly;
- public object exposure, overbroad signed URL, path guessing, upload overwrite, or URL reuse after expiry;
- service/database/bridge key leakage into browser bundles, source maps, logs, error bodies, Git, backups, or `.env.example` values;
- malicious files, MIME spoofing, traversal, macros, parser exploits, decompression bombs, and denial of service;
- source prompt injection, system prompt exfiltration, corpus extraction, tool coercion, and retrieval outside the frozen profile;
- cross-member normalized storage, vector-store, retrieval, conversation, or provenance leakage;
- owner Corpus-18, Dropbox, OpenAI settings, or artifact-writing mutation through a member path;
- SSRF through URLs, webhooks, avatars, imports, or result references;
- bridge private-key theft, enrollment theft, signature confusion, nonce reuse, replay, clock skew, revoked device, altered body, and downgrade/incompatible contract;
- lease races, duplicate local acceptance, duplicate provider calls, forged completion, lost outbox acknowledgment, and stale delivery;
- abusive registration, credential stuffing, upload flooding, queued-work flooding, denial of wallet, and free-tier exhaustion;
- deletion races, orphaned Storage objects/provider resources, and resurrected records;
- compromised Netlify/Supabase credentials or owner misuse without audit.

Use:

- same-origin BFF and server-side Identity verification;
- current status/approval checks per request;
- CSRF tokens/origin verification consistent with the actual auth flow;
- conservative CSP, production HSTS, `frame-ancestors 'none'`, `X-Content-Type-Options: nosniff`, conservative Referrer/Permissions policies;
- structured redacted logs containing opaque IDs, states, counts, hashes, latency, and safe error classes—not prompts, file bodies, cookies, JWTs, secrets, private paths, or unrestricted provider responses;
- public error envelopes with request/job ID, stage, retryability, and safe code; detailed owner-only diagnostics locally;
- atomic per-user/global quotas and Netlify IP-level rate limits as complementary controls;
- a CAPTCHA/challenge at registration and suspicious auth boundaries only if the current free integration is available and privacy/cost are documented;
- a global kill switch before any cloud/provider capacity limit can be exhausted.

Current Netlify free rate-limit rules are limited; consolidate endpoints into the two raw versioned gateways. If the current Free plan still permits two code-based rules, assign one coarse IP/domain rule to the member gateway and one to the device gateway, configured in the raw Function’s supported exported configuration—not `netlify.toml`. If current limits differ, document the bounded substitute without adding a paid service. Platform IP limits are not a cost ceiling. Enforce identity-based and global admission atomically in the database and provider allowance locally.

## 17. Make the economic boundary executable

At implementation time, record dated official-plan limits rather than treating the following planning figures as permanent. The intended release uses:

- Netlify Free and included Identity;
- Supabase Free;
- a generated `*.netlify.app` HTTPS address;
- private GitHub source;
- existing local hardware/PostgreSQL/Redis;
- existing Dropbox/OpenAI accounts, with provider work initiated locally;
- no custom domain, hosted Redis, hosted worker, VM, Railway, Netlify AI Gateway, paid backup add-on, or auto-recharge.

Planning evidence as of 2026-07-16 indicates that Netlify’s paid personal tier and Supabase Pro each individually exceed the owner’s $5/month recurring ceiling. Therefore no paid subscription currently offers a compliant exponential improvement. Preserve the $20 one-time reserve unused unless the owner separately approves an exact one-time purchase.

Before live deployment, Codex must re-check official dashboards/docs and record:

- Netlify monthly credits, deploy/compute/bandwidth/request consumption model, pause/overage/auto-recharge behavior, and Identity features available on Free;
- Supabase database, Storage, egress, upload, Data API/key, log, backup, and inactivity-pause behavior; do not budget or enable Supabase Auth for portal members;
- expected closed-beta usage, worst allowed usage under app quotas, warning thresholds, and recovery behavior.

Set warning/intake behavior at conservative watermarks:

- 50% of any cloud allocation: informational;
- 75%: owner warning and forecast;
- 90%: stop new uploads and jobs while preserving authentication, existing results, export/deletion, and owner controls where the platform still serves them.

Keep Netlify auto-recharge/automatic paid upgrade disabled. Do not create synthetic traffic to evade Supabase inactivity pausing. A paused free project is a disclosed availability tradeoff, not authorization to spend. Local mode must remain available.

OpenAI variable spend is not part of the $5 hosting subscription ceiling, but it is still bounded by the existing project hard limit and the owner’s explicit cloud allocation. Enforce:

- zero cloud-member allowance by default;
- per-member daily/token/output caps;
- one global provider-bearing cloud job at a time initially;
- global queued-work cap;
- monthly cloud-work allocation beneath the existing hard limit;
- no automatic continuations/retries that create new provider charges after a terminal/budget decision;
- immediate local provider-spend pause at threshold.

## 18. Configuration and secret-placement contract

Derive exact variable names from existing conventions, but preserve these separations.

### Browser-visible, non-secret only

- Netlify site origin;
- public Supabase project URL and current publishable key only if required for an already signed exact-path Storage ingress capability;
- public build/protocol identity;
- sanitized station/profile/source-release projections.

### Netlify server secret controls only

- Supabase restricted runtime database URL and, when needed, current server secret key for private Storage signing;
- Identity administration/server configuration supplied by Netlify;
- bridge verification/control configuration and pairing server secrets, if any;
- CSRF/session/request-signing server values unique to the cloud portal;
- preview/production environment identifiers.

### Local owner secret storage only

- existing `OPENAI_API_KEY`, Dropbox app secret/refresh tokens, `TOKEN_ENCRYPTION_KEY`, `AUTH_SECRET`, local `DATABASE_URL`, and Redis URL;
- bridge Ed25519 private key in macOS Keychain or explicitly approved owner-only local storage;
- cloud endpoint/device ID/non-secret project identifiers;
- any owner-only outbound administration credential required by the signed bridge protocol.

### Controlled migration environment only

- `CLOUD_DATABASE_URL_MIGRATIONS`, kept out of browser, Git, deploy logs, and ordinary runtime where feasible.

The cloud environment must never receive the owner OpenAI/Dropbox/token-encryption/local-database/Redis/owner-session secrets. The local bridge must never receive a Supabase secret API key or database password. No real value belongs in Git, `netlify.toml`, code, docs, tests, fixtures, screenshots, chat, or command output. `.env.example` contains names and safe placeholders only. Build and scan the browser bundle/source maps for forbidden secret names/values.

## 19. Execute in controlled delivery stages—do not stop at a schematic

This is an implementation and activation task. Mocks/simulations are preflight tools, not the final deliverable. Continue through the furthest safe stage with the owner present for unavoidable account, policy, cost, and destructive checkpoints. Do not declare a provider-free mock equivalent to the live system.

Maintain one living execution ledger with stage, commands/actions, evidence, reversible checkpoint, external mutation, cost, and unresolved blocker.

### Stage 0 — Reconstruct and freeze the actual baseline

- Complete Sections 2–3.
- Confirm exact repository/runtime state; never assume path/branch/commit names from this prompt.
- Run the current canonical local verification, including ontology/knowledge verification and `pnpm test:all` or the repository-equivalent.
- Confirm the owner app, worker, PostgreSQL, Redis, current migrations, exact worker identity, normalized storage, Dropbox/OpenAI configuration, and active source/revision state.
- Create the protected backup/checkpoint.
- Record existing pre-Phase6B hashes/counts/identities and local behavior with cloud disabled.

Gate: no edits or cloud provisioning until the canonical baseline is green or the owner explicitly accepts a precisely scoped pre-existing failure. Do not hide a pre-existing Chat failure inside Phase 6B.

### Stage 1 — Additive repository architecture, no providers

- Add `packages/cloud-contracts`, portal-safe shared UI extraction, cloud schema/migrations, `apps/cloud-web`, and `apps/cloud-bridge` (or verified equivalents).
- Add local tenant mappings, cloud job idempotency/outbox records, processing-profile/release records, deletion/reconciliation records, and Cloud Control UI through additive local migrations.
- Keep `CLOUD_BRIDGE_ENABLED=false` by default.
- Implement fake/in-memory/test-only Identity, control-plane, Storage, and bridge adapters with conspicuous names and no chance of production selection.
- Add import-boundary tests proving the portal cannot depend on owner/server/provider packages.
- Prove every completed local workflow is unchanged with the extension disabled.

Gate: all local and new provider-free tests/builds green; no external calls or spending.

### Stage 2 — Cloud database and security implementation

- Create the dedicated Supabase project only at the manual checkpoint.
- Apply only the cloud migration track through the controlled migration URL.
- Configure private schemas, grants, RLS, routines, private buckets, lifecycle/cleanup state, restricted runtime role, and current Storage server key.
- Run generated type checks and Supabase security/performance advisors.
- Execute adversarial anonymous/member A/member B/runtime/bridge/migrator tests against the real cloud project with non-sensitive fixtures.
- Record exact migration identity, advisors, bucket privacy, plan/usage watermarks, and backup limitation.

Gate: no unexplained critical advisor result; no cross-tenant or public object access; no local data migrated.

### Stage 3 — Unlisted, processing-disabled Netlify deploy preview

- Prepare/link the private GitHub repository only after redacted source/history/bundle scans pass.
- Create/link one Netlify site and deploy only `apps/cloud-web` with portal-specific config.
- Keep registration Invite-only and processing globally paused.
- Do not treat the preview URL as a security boundary: it may be publicly reachable. Require authorization on every non-public endpoint and rely on neither obscurity nor robots controls.
- Use dedicated preview schemas, buckets, runtime roles/keys, row/object namespace, jobs, and cleanup inside the single free Supabase project by default. A second free project requires current allowance plus owner approval. Preview and production state/credentials must never overlap, and preview has zero provider allowance.
- Enter secrets through Netlify controls without printing them.
- Complete real Identity confirmation/login/logout/recovery on HTTPS preview; `netlify dev` is not acceptance.
- Confirm owner routes, local packages, ontology files, local migrations, Docker artifacts, and forbidden secrets are absent from the deployed output.
- Confirm security/no-store headers on static and function responses.

Gate: two controlled identities pass real Identity/control-plane isolation tests; a mock-only UI preview is insufficient; no processing/provider call yet.

### Stage 4 — Pair one outbound local station

- Generate/store the device key locally and perform the one-use owner-confirmed pairing ceremony.
- Verify signed heartbeat, privacy-minimized status, protocol identity, nonce replay rejection, timestamp/body tamper rejection, rotation, revocation, and re-pair recovery.
- Inspect listeners/firewall/configuration to prove no new public inbound Mac service exists.
- Supervise bridge alongside—but not as a replacement for—the existing web/worker. Document start/stop/restart/login-launch behavior.

Gate: bridge works outbound-only and local app remains healthy with it off/unpaired/cloud unavailable.

### Stage 5 — Offline relay and non-provider acceptance

- With the owner station/bridge stopped, create one allowed small upload/job for a controlled approved user within the offline queue cap.
- Confirm portal says waiting/offline and that no model call begins.
- Start the local stack/bridge; verify exactly one cloud claim, one tenant import, one existing queue job, safe progress, one local canonical result, one cloud projection, and staging deletion using a provider-free diagnostic or deterministic test processor.
- Restart bridge/worker and replay delivery at controlled points; prove no duplicate job/result.

Gate: durable offline → online relay, isolation, idempotency, and cleanup pass.

### Stage 6 — One minimal real cloud → local → cloud workflow

Proceed only after owner confirmation of the exact published processing profile, source scope, privacy wording, provider budget, and current usage.

- Use one newly confirmed/approved test member and one small non-sensitive upload or explicitly published source.
- Submit one bounded request from the live Netlify interface.
- Prove the Netlify/Supabase components only authorized/staged/relayed it.
- Prove the local station imported, froze source scope, invoked existing processing/OpenAI locally, validated citations/provenance, saved the canonical result, and delivered one bounded private projection.
- Open the result/citations from another browser/device.
- Confirm no cloud member Dropbox write and no owner Corpus-18/source mutation occurred.
- Inspect Netlify credits, Supabase database/Storage/egress, local logs, and OpenAI usage/cost.

If the selected existing local grounded-chat capability itself fails, capture its request/job/stage/safe provider diagnostics and report that discrete prerequisite. Do not redesign Phase 6B or falsely complete the live AI gate.

Gate: one real isolated end-to-end request, within the approved cost, with verified provenance and no boundary violation.

### Stage 7 — Closed-beta burn-in, then open account creation

- Perform one planned production deploy to the generated Netlify URL after preview acceptance.
- Keep processing allowlisted and registration Invite-only during the initial burn-in even if public landing/registration-interest pages are visible.
- Observe at least the bounded smoke window supported by the owner’s session; review errors, latency, queue age, storage, moderation load, and spending.
- Switch Identity registration to Open only after a separate owner go-live confirmation and after public abuse controls are active. Open registration still yields `pending_owner_approval` users with zero upload/compute/provider allowance until local approval.
- Keep the local owner station and bridge running at handoff if the owner wants live service.

Gate: globally reachable production member portal, Open account creation with approval-gated processing, and still-functional local owner station; no paid plan or surprise charge. If the owner deliberately defers Open registration, report the system as a functional closed beta but return `STATUS: BLOCKED_INCOMPLETE` for the full Phase 6B requested here unless the owner explicitly redefines v1 as closed-beta scope.

## 20. Required automated, adversarial, and live verification

Run the repository’s canonical formatting, lint, strict TypeScript, unit/integration, optimized builds, Playwright, migration, and ontology checks. Add the following; do not weaken an existing assertion merely to make the phase pass.

### Contracts, builds, and boundaries

- all shared schemas parse valid envelopes and reject unknown/additional/oversized fields;
- legal/illegal job transitions and protocol-version negotiation;
- canonical signature byte fixtures stable across processes;
- portal dependency graph cannot import forbidden local/owner/provider packages;
- portal build/deploy output contains no general owner route/server action, local knowledge/corpus file, local migration, private path, or secret; the narrow pairing page/device gateway passes a separate least-privilege import/route audit;
- cloud-disabled local startup/readiness/workflows reproduce the baseline.

### Identity/BFF/CSRF

- anonymous access only to public pages;
- confirmation, login, logout, refresh, recovery, and callback behavior;
- every member-gateway protected endpoint verifies server-side Identity subject and current account status; every device-gateway endpoint independently verifies the signed device envelope and current device/operation/lease state without requiring Identity;
- forged user ID/role/quota/path/state ignored or rejected;
- stale token after suspension blocked;
- missing/invalid CSRF, Origin, method, content type, and oversized body rejected;
- same-origin/CORS, no-store, CSP, XSS-safe output, and safe error envelopes.

### Database/RLS/Storage

- migrations apply from empty cloud database and upgrade the previous cloud version; rollback/forward-repair documented;
- anonymous, member A, member B, portal runtime, bridge routine, and migrator permission matrix;
- deployed Supabase publishable key cannot enumerate or mutate any custom table/view/routine, list private buckets/objects, or use a Netlify Identity JWT as Supabase Auth;
- member A cannot enumerate/read/update/cancel/delete/sign/download/infer member B data by list, guessed UUID, unauthorized URL issuance, race, or error oracle;
- ownership/status/lease/idempotency constraints survive concurrent requests;
- private buckets are not listable/public;
- ingress capabilities are exact-path/create-only/provider-expiry bound; guessed, tampered, reused-after-create, and expired capabilities fail. Record the residual fact that a legitimately issued, unexpired ingress token is a bearer capability rather than falsely asserting identity binding. Egress uses the Identity-verified same-origin gateway, so copied application URLs do not bypass current member authorization;
- overwrite/upsert and browser-supplied object paths rejected;
- ingress quota is reserved before token issuance; bucket/object size and supported MIME limits are enforced at the lowest provider boundary; post-upload actual-byte validation quarantines/deletes violations;
- stolen/unexpired ingress capability grants at most the documented write-only exact-path residual capability and cannot read/list/overwrite/cross tenants or complete a job after suspension without current manifest/status validation;
- Storage bytes and metadata cleanup reconcile;
- transaction pooler shows no prepared-statement/session-context leakage; migrations use direct/session path;
- security and performance advisors have no unaddressed critical finding.

### Bridge and distributed correctness

- enrollment single-use/expiry;
- wrong key/device/build/version, altered method/path/body, old/future timestamp, duplicate nonce, and revoked key rejected;
- claim races yield one active lease;
- lease expiry/reclaim, max attempts, cancellation, bridge crash, worker crash, network outage, and cloud outage;
- duplicate submission resolves to the same job;
- duplicate local acceptance produces one BullMQ execution;
- lost delivery acknowledgment uses the local outbox and does not regenerate/provider-call;
- forged/incorrect result checksum cannot complete;
- heartbeat reveals no hostname/IP/path/process/secret;
- no inbound listener/tunnel and local listeners remain loopback-bound.
- local supervisor starts exactly one bridge instance after the configured owner login/reboot path, without creating a second BullMQ consumer;
- Mac sleep/wake, network loss/recovery, and bridge/worker restart make heartbeat go offline/online correctly and resume bounded queued work without duplicate local/provider execution;
- Netlify/Supabase outage leaves local non-cloud routes and local data usable, with cloud health degraded rather than failing local readiness.

### Files, retrieval, and tenant isolation

- oversized/unsupported/encrypted/malformed/MIME-spoofed/traversal/symlink/macro/decompression-bomb files fail or quarantine before unsafe parsing;
- filenames, Markdown, Mermaid/diagram text, citations, and errors containing XSS render inertly;
- source prompt-injection and extraction attempts cannot reveal system instructions, credentials, full private sources, or other tenants;
- user source never enters Corpus-18, owner Dropbox, ontology evidence, another tenant, or a shared unscoped vector store;
- public profile/release is frozen per job; revocation blocks new jobs; local `18 of 18 active` does not auto-publish;
- citations/results are source-bounded, immutable/checksummed, tenant-owned, and safely projected.

### Quotas, privacy, and deletion

- concurrent quota reservation cannot oversubscribe;
- pending/suspended/deleting/over-quota users cannot upload or submit work;
- local/global provider kill switches prevent a new billable call;
- offline queue/storage caps and expiry;
- owner inspection requires reason and produces audit evidence;
- account deletion immediately blocks access, deletes Storage before Identity account, waits visibly for local acknowledgment, removes tenant/provider resources, and leaves only allowed tombstone/audit;
- partial deletion and reconciliation retry without resurrection or cross-user effect;
- one explicitly named opt-in memory can be saved, inspected by the same member on a second browser according to the disclosed cloud-projection/offline contract, exported, and forgotten across cloud/local state; it is never created implicitly or readable by another member;
- logs/errors/build artifacts contain no prompts, bodies, JWTs, secrets, credentials, private paths, or raw provider payloads.

### Browser journeys

Maintain separate Playwright projects/fixtures for local owner and deployed/preview member portal. Test:

1. local owner baseline with bridge disabled;
2. invite/confirmation/login/profile;
3. pending member blocked from processing;
4. local owner approval and quota assignment;
5. safe upload/source/job submission;
6. owner station offline queue/status;
7. station online claim/progress/result/archive/citation;
8. result visible from a second authenticated browser;
9. member A/member B isolation;
10. local owner reason-coded inspection, suspension, deletion/reconciliation;
11. no member owner/Dropbox/ontology route;
12. maintenance, budget stop, and recovery.

Use only mock/test credentials for automated suites. Live tests are separately labeled, non-destructive, source-bounded, and run only after cost/provider checkpoints.

## 21. Hard live-acceptance matrix

Phase 6B is incomplete unless every applicable item below has timestamped evidence. `Not tested`, mock-only, or inferred is not a pass.

- [ ] Existing Local Owner Station behaves as before when bridge/cloud configuration is absent or disabled.
- [ ] Existing local PostgreSQL, Redis/BullMQ, normalized storage, ontology, Dropbox/OpenAI mappings, owner source history, and provenance were not migrated/replaced.
- [ ] Local web/worker listeners remain private/loopback and no tunnel, forwarding, or inbound cloud route exists.
- [ ] Only the reduced portal plus the narrowly scoped pairing/device gateway is present in the Netlify deploy; general owner routes/code/data are absent, not merely unauthorized.
- [ ] Generated Netlify HTTPS production URL is reachable globally.
- [ ] Netlify Identity confirmation/login/logout/recovery works on HTTPS.
- [ ] Registration was validated Invite-only during burn-in and is Open only after owner approval; every newly self-registered identity remains pending/no-upload/no-compute until local approval.
- [ ] Portal reads current account status on each protected action; suspended identity is blocked despite a previously issued token.
- [ ] Supabase custom schemas/buckets are private, migration identity is recorded, and advisor/permission tests pass.
- [ ] Member A cannot enumerate, access, infer, mutate, cancel, sign, or download any member B resource.
- [ ] Owner private Corpus-18 and locally active sources are unavailable unless individually included in an owner-approved versioned public processing profile.
- [ ] Cloud uploads stay in private staging, validate safely, import into one isolated local tenant, and disappear from staging according to policy.
- [ ] No cloud upload enters the owner corpus, owner Dropbox, another member, or an unscoped provider/vector store.
- [ ] Portal stays reachable while station is offline and says that processing is waiting; no model call is implied or started.
- [ ] Starting the local bridge claims a queued job once and maps it to one local run.
- [ ] Exactly one bridge instance resumes after the configured owner-login/reboot lifecycle; Mac sleep/wake and network loss/recovery update portal heartbeat and resume safely without duplication.
- [ ] Netlify or Supabase outage leaves the local owner application and local non-provider data usable, with the optional cloud component visibly degraded.
- [ ] Bridge/device replay, body/path/method tamper, stale/future timestamp, wrong version, and revoked key all fail.
- [ ] Restart/retry/lease expiry/lost acknowledgment cannot duplicate the billable provider call or canonical result.
- [ ] One provider-free end-to-end relay completes.
- [ ] One owner-approved, minimal real cloud → local processing/OpenAI → cloud result workflow completes within budget.
- [ ] The real result is source-bounded, citation/provenance validated, immutable/checksummed, and visible only to its member.
- [ ] No OpenAI or Dropbox request originated from Netlify/Supabase and no provider credential exists there.
- [ ] A cloud member cannot write Dropbox, synchronize corpus, approve owner artifacts, edit ontology, or administer providers.
- [ ] The owner can approve, quota, inspect with reason, quarantine, suspend, revoke, export, and delete through the local Cloud Control surface with audit evidence.
- [ ] A member can explicitly save/view/export/forget one named memory across the tested browsers; no implicit memory or cross-member read exists, and cloud/local deletion reconciles visibly.
- [ ] Multi-system deletion blocks access immediately and distinguishes cloud-complete from local-pending when the station is offline.
- [ ] Platform/app budget thresholds, free-plan pause behavior, OpenAI allocation, and emergency stops are visible and tested.
- [ ] Netlify/Supabase/Git/browser-bundle/log secret scans pass.
- [ ] All canonical local and new tests/builds pass without weakening existing assertions.
- [ ] Local owner application and, when approved, bridge remain running and documented at handoff.

## 22. Rollback, recovery, and failure semantics

Design rollback before go-live. A cloud release must be removable without rolling back the completed local application.

### Immediate containment

- Stop claiming new work locally.
- Set cloud intake to maintenance/read-only.
- Disable Identity registration/invites if abuse is suspected.
- Revoke the bridge device if its private key may be compromised.
- Revoke/rotate affected Netlify/Supabase credentials.
- Preserve existing user result access, export, and deletion where safe.

### Application rollback

- Netlify may roll back the portal to the last verified deployment; database schema compatibility must be checked first.
- Use additive/expand-contract cloud migrations. Do not destructively down-migrate live user data merely to match an older UI.
- If a migration requires irreversible cleanup, create a pre-migration backup/export within the free-plan capability and an explicit owner checkpoint.
- Unpairing/disabling the bridge must leave local web/worker/owner data unchanged.

### Distributed recovery

- Reconcile leases from cloud state plus the local idempotency map/outbox; do not assume one side is truth for every phase.
- Never restore a local database backup after external OpenAI/Dropbox/Storage side effects without first reconciling those provider identities.
- Never re-run synthesis solely because a cloud result projection is missing; re-deliver the canonical local result.
- Keep failure states stage-specific and retryable/terminal; preserve safe owner diagnostics and member-facing explanations.
- Clean orphaned staging objects, expired capabilities/nonces, quota reservations, and partial deletion through explicit reconciliation jobs.

Document a lost-Mac/key break-glass procedure, Supabase pause/reactivation behavior, Netlify credit exhaustion, cloud credential rotation, local database recovery, and protocol-version rollback.

## 23. Unavoidable owner checkpoints—ask only when actually reached

Codex should autonomously inspect, implement, test, and document everything that does not require new authority. Pause only at the exact checkpoint requiring the owner, explain why, show the specific safe action, and resume from the preserved execution ledger afterward.

Required checkpoints are:

1. **Repository baseline** — confirm any pre-existing failure or uncommitted completed baseline before committing it; never discard user work.
2. **Private GitHub destination** — owner signs in/creates or confirms the private repository. If a private organization repository would require a plan outside budget, use an approved private personal repository or manual deploy; never make source public.
3. **Supabase project** — owner signs in, selects region, confirms Free, and stores the generated database password outside chat. Codex verifies current plan limits before creation.
4. **Netlify site** — owner signs in/links the private source or approves a manual CLI deploy, confirms Free and auto-recharge off, and keeps the generated URL.
5. **Secrets** — owner enters real values only in platform secret controls/local secret store. Codex gives variable names and validation commands that do not print values.
6. **Identity/preview** — owner enables Invite-only Identity and uses controlled test addresses; real Identity testing occurs at the HTTPS preview.
7. **Privacy/Terms** — owner approves disclosure, retention, inspection, moderation, and deletion wording.
8. **Public corpus boundary** — owner explicitly selects each local source/revision, public alias, excerpt/citation limit, and request type to publish—or selects no owner corpus.
9. **Provider budget** — owner approves the exact initial cloud-member OpenAI allocation; default remains zero.
10. **Device pairing** — owner confirms the one-time pairing identities in local and cloud screens.
11. **One real workflow** — owner confirms the non-sensitive test source/query and expected maximum provider cost.
12. **Production deploy** — owner approves the production URL after preview evidence.
13. **Open registration** — separately approve switching from Invite-only to Open; processing remains approval-gated.
14. **Any expense** — exact current charge, billing cadence, cancellation, remaining budget, and necessity require explicit approval. No implied permission from the $20/$5 ceilings.

Do not ask the owner to paste an API key, password, refresh token, private bridge key, or database URL into Codex/chat. Do not print secret values while checking them.

## 24. Documentation and deliverables

Create/update repository-native documentation, adapting filenames to established conventions:

- `docs/PHASE_6B_HYBRID_ACTIVATION.md` — outcome, topology, staged evidence, URLs, identities/checksums, costs, limitations;
- `docs/ADR-...-HYBRID-LOCAL-OWNER-CLOUD-PORTAL.md` — decision, rejected alternatives, authority matrix, why no tunnel/cloud worker;
- `docs/CLOUD_DATA_FLOW_AND_AUTHORITY.md` — record-by-record immediate/canonical authority, cloud/local copies, state machines;
- `docs/CLOUD_THREAT_MODEL.md` — threats, controls, residual risk, test references;
- `docs/CLOUD_PRIVACY_AND_RETENTION.md` — disclosure, retention, memory, owner access, deletion saga;
- `docs/CLOUD_DEPLOYMENT.md` — GitHub, Netlify, Supabase, preview/production, secret names/locations, migration procedure;
- `docs/CLOUD_BRIDGE_OPERATIONS.md` — start/stop/supervision, pairing, heartbeat, offline state, rotate/revoke, reconciliation, recovery;
- `docs/CLOUD_MEMBER_GUIDE.md` — signup, approval, files, requests, station status, archive/memory, quotas, export/delete;
- `docs/CLOUD_OWNER_GUIDE.md` — Cloud Control use, approvals, profiles/publication, moderation, budgets, incident controls;
- `docs/CLOUD_COST_MODEL.md` — dated official limits, assumptions, thresholds, actual deployment spend;
- `docs/CLOUD_TEST_EVIDENCE.md` — commands, test counts, adversarial/live evidence, sanitized IDs, unresolved limitations;
- updated root `README.md`, `ARCHITECTURE.md`, `DATA_MODEL.md`, `SECURITY.md`, `OPERATIONS.md`, and `PRIVACY.md` without contradicting completed local behavior.

Code/config deliverables include:

- separate portal application and portal-specific `netlify.toml`;
- versioned cloud contracts and schemas;
- separate cloud migration track and generated types;
- private Storage configuration/policies;
- outbound bridge and local supervision/configuration;
- additive local schema/service/UI changes for cloud tenants, publications, idempotency/outbox, moderation, deletion, and Cloud Control;
- mock/test adapters isolated from production selection;
- all unit/integration/adversarial/Playwright/live acceptance support;
- redacted environment templates and deployment validation scripts;
- current production URL and provider project/site identifiers in non-secret operations records.

Every generated document should distinguish:

- verified repository/runtime fact;
- platform fact with date/source;
- implementation decision;
- owner policy choice;
- remaining manual step or unproven assumption.

## 25. Definition of done and final Codex response

This task is not complete because code was scaffolded, a schema was drawn, mocks passed, a preview rendered, or manual instructions were written. It is complete only when the hard live-acceptance matrix passes, including one real cloud → local → cloud workflow, while the preserved local application remains green.

Return exactly one of:

- `STATUS: COMPLETE`
- `STATUS: BLOCKED_INCOMPLETE`

Use `BLOCKED_INCOMPLETE` when an owner checkpoint, platform constraint, live failure, security defect, budget conflict, or acceptance test remains. Do not soften it to “mostly complete.” Continue safe independent work before stopping.

The final response must lead with the actual outcome and include:

1. status and what is operational now;
2. local owner URL and generated cloud portal URL;
3. Git branch/commits, Netlify site/deploy identity, Supabase project/migration identity, bridge device/protocol identity—sanitized, no secrets;
4. exact retained local invariants and evidence that 6A still works;
5. cloud/member/owner capability boundary;
6. identity, data, Storage, bridge, job, publication, and deletion implementations;
7. test commands/counts and hard live-acceptance results;
8. one real request’s bounded provenance, cost, and proof of local initiation;
9. Netlify credits, Supabase usage, recurring/one-time spend, OpenAI cloud-member allocation, and remaining budget;
10. security/privacy/advisor/secret-scan results and residual risks;
11. exact data/secret locations and retention behavior;
12. running-process/start/stop/restart instructions;
13. rollback/recovery location;
14. only the unavoidable remaining owner actions, each with exact UI/path and expected confirmation.

Do not expose secrets, member content, local private paths unnecessarily, provider response bodies, or unrestricted source excerpts in the final response.

## 26. Current authoritative platform references

Re-check these at execution time and cite the exact pages used in the dated deployment/cost record:

- [Next.js on Netlify](https://docs.netlify.com/build/frameworks/framework-setup-guides/nextjs/overview/)
- [Netlify monorepos](https://docs.netlify.com/build/configure-builds/monorepos/)
- [Netlify environment variables](https://docs.netlify.com/build/configure-builds/environment-variables/)
- [Netlify Identity overview](https://docs.netlify.com/manage/security/secure-access-to-sites/identity/overview/)
- [Add Netlify Identity](https://docs.netlify.com/manage/security/secure-access-to-sites/identity/get-started/)
- [Identity in Functions](https://docs.netlify.com/manage/security/secure-access-to-sites/identity/use-identity-in-functions/)
- [Identity registration/login](https://docs.netlify.com/manage/security/secure-access-to-sites/identity/registration-login/)
- [Manage Identity users](https://docs.netlify.com/manage/security/secure-access-to-sites/identity/manage-existing-users/)
- [Netlify rate limiting](https://docs.netlify.com/manage/security/secure-access-to-sites/rate-limiting/)
- [Netlify pricing](https://www.netlify.com/pricing/)
- [Supabase changelog](https://supabase.com/changelog)
- [Supabase database connections/poolers](https://supabase.com/docs/guides/database/connecting-to-postgres)
- [Supabase secure Data API/RLS](https://supabase.com/docs/guides/api/securing-your-api)
- [Supabase database security](https://supabase.com/docs/guides/database/secure-data)
- [Supabase private Storage buckets](https://supabase.com/docs/guides/storage/buckets/fundamentals)
- [Supabase Storage file limits](https://supabase.com/docs/guides/storage/uploads/file-limits)
- [Supabase signed upload URL reference](https://supabase.com/docs/reference/javascript/storage-from-createsigneduploadurl)
- [Supabase private download behavior](https://supabase.com/docs/guides/storage/serving/downloads)
- [Supabase API-key migration](https://supabase.com/docs/guides/getting-started/migrating-to-new-api-keys)
- [Supabase billing/usage](https://supabase.com/docs/guides/platform/billing-on-supabase)
- [Supabase pricing](https://supabase.com/pricing)

## Final execution instruction

Begin with the repository/state audit, not file creation or provider provisioning. Then implement additively and proceed through the delivery stages. Preserve the owner’s current application and data at every step. Use simulations only as controlled preflight. Make external mutations only inside the declared scope and at the listed checkpoints. Keep the local Owner Station authoritative, the public Member Portal deliberately reduced, the bridge outbound-only, the cloud control plane minimal, and the budget fail-closed.

The goal is a real, globally reachable user interface whose authorized work is durably routed to the existing local AG:NG system and whose results return safely to each isolated member—not another architecture document that merely describes such a system.
