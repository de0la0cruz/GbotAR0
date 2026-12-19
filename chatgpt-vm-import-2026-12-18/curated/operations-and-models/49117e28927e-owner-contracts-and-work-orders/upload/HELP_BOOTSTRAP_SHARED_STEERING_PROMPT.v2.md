# Owner-Issued Shared Steering Prompt — Help Bootstrap, Dual-Agent Handshake, Live Activation, Audit, and AGNG Return v2.0

## Status and use

Paste this exact document into the existing AGNG Claude Code session and the existing AGNG OpenAI Codex session. Both agents must read the entire document. Each agent acts only within its labeled role and the common constitution.

This document is a critically corrected replacement for `HELP_bootstrap_steering_prompt.md` v1.0. It does not layer another competing protocol on top of that draft. Where they differ, this document controls the Help bootstrap and return sequence. Existing AGNG owner decisions, repository instructions, privacy rules, safety gates, and recovery rules remain controlling unless this document explicitly narrows them for this one bootstrap run.

This is a bounded, in-flight operation:

1. preserve the current AGNG work at a recoverable checkpoint;
2. extract only the proven, generic coordination architecture into a new and independent Help application;
3. verify the Claude–Codex handshake;
4. build and activate the smallest safe Help application;
5. audit the live result;
6. return only the finalized generic Architect Mode protocol to AGNG through a reviewed one-time import; and
7. resume the original AGNG work from its recorded checkpoint.

Do not abandon, overwrite, reset, or silently replan AGNG. Do not duplicate either application. Do not treat this prompt as authorization for a financial transaction, medical disclosure, production deployment, credential change, or other consequential external action.

---

## 1. Governing objective

Create **Help**, an owner-only personal operations application using an abstracted form of the already-proven AGNG architecture:

- a universally reachable but narrow cloud presentation and control plane;
- a local Mac owner station that remains the computational, data, and action authority;
- a local encrypted action journal plus a separate blockchain commitment component;
- Claude Code as active architect and goal/critical-path custodian;
- OpenAI Codex as executor and implementation authority;
- a deterministic local policy broker as the only component that may validate and dispatch adapters for actions already authorized by owner policy; and
- the owner as final constitutional authority and the sole authority for phase migration and consequential approval.

The delivery ethos is the shortest safe path to live. A release is blocked by confirmed or reasonably credible **critical** defects, not by noncritical polish. Noncritical defects are recorded with evidence and deferred. No feature may be represented as working when it is disabled, unproven, or dependent on an unmet owner prerequisite.

The conjunction of Claude and Codex is retained only while it measurably accelerates delivery, reduces goal drift, or discovers critical risk earlier than either agent working alone. Avoid ceremonial dialogue, duplicate repository reading, duplicate tests, and repeated summaries.

---

## 2. Terms that must not be blurred

### 2.1 AGNG source

The current original application and worktree from which this operation begins. It may be dirty and in progress. It remains a separate application and resumes after the Help bootstrap is complete.

### 2.2 Help target

A new application with its own repository, project identity, Git history, worktrees, secrets, ports, databases, queues, cloud projects, chain identity, keys, backups, audit namespace, and release history.

### 2.3 Abstracted clone

An extraction of allowlisted, generic patterns only: role contracts, broker protocol, typed work orders, receipts, recovery, criticality and throttle rules, owner gates, cloud/local separation, action-state machinery, deployment controls, and audit-commitment interfaces.

It is **not** a filesystem copy of AGNG and must not include:

- Regular Exchange or corpus content;
- user, health, financial, legal, family, message, or journal data;
- secrets, `.env` values, cookies, Keychain material, MFA, recovery codes, or browser profiles;
- databases, dumps, migrations, object stores, queues, jobs, vector stores, blockchain state, wallets, genesis files, validator keys, or cloud resources;
- AGNG ports, identifiers, deployment targets, provider accounts, logs, traces, backups, or domain history; or
- unfinished experimental consensus, tokenomics, marketplace, or other domain code merely because it exists in AGNG.

### 2.4 No runtime bridge

Help and AGNG have no ongoing read, write, queue, database, contract, wallet, cloud, authentication, or runtime bridge. The later 🟧/🟦 operation is one owner-authorized, schema-limited, content-scanned import of a generic Architect Mode policy artifact into AGNG. It is not a continuing bridge.

### 2.5 Receipt versus emoji

A receipt is machine-verifiable evidence. An emoji is only a human-visible mirror of an already validated receipt. A standalone emoji, a chat statement, a folder name, or one model claiming it saw the other model never advances state.

---

## 3. Authority and one-writer rules

### 3.1 Owner

The owner alone may:

- change constitutional privacy or authorization rules;
- approve phase migrations;
- enable a new consequential capability;
- approve production activation of an exact release digest;
- authorize an A3 external action at the point of risk;
- change secrets, retention, recovery, or key policy; or
- accept a critical risk.

Silence, a prior similar action, a recurring cadence, a standing chat instruction, a milestone emoji, or model agreement is not owner approval.

### 3.2 Claude Code — Architect

Claude is the active within-phase architect, goal custodian, criticality reviewer, scope governor, and velocity auditor. Claude may write only architect-owned documents and typed receipts in its assigned Help worktree/outbox. Before Help exists, Claude is read-only in AGNG.

Claude does not directly edit application source, execute external side effects, change its own authority, grant permissions, or merge into the integration branch. Every directive must state the goal, authority basis, smallest deliverable, critical risk addressed, evidence required, time/test budget, and stop condition.

### 3.3 OpenAI Codex — Executor

Codex is the implementation authority. Codex creates the recoverable checkpoint, creates the Help repository and worktrees, implements reviewed work orders, runs bounded verification, integrates accepted deltas, and performs deployments only after the exact owner gate.

Codex may challenge a Claude directive with source- and evidence-backed reasoning. Codex must refuse any directive that conflicts with repository instructions, deterministic policy, owner gates, provider rules, or this constitution.

### 3.4 Deterministic broker/integrator

The broker, not either model, owns canonical workflow state. It:

- issues nonces and leases;
- validates schemas, paths, hashes, sequence, expiry, permissions, and idempotency;
- maintains append-only coordination state outside Git;
- projects work orders and sealed receipts between role-specific inboxes/outboxes;
- permits only allowlisted typed actions;
- performs or invokes deterministic adapters only after validating authority that originates in owner policy or an exact owner receipt; and
- emits the canonical milestone receipt that the agents mirror visually.

Neither model may edit `state.json`, its own role contract, approval policy, audit policy, kill switch, or capability grants.

### 3.5 Worktree ownership

Use one canonical Help repository with at least:

- an integration worktree controlled by the designated integrator;
- a Claude architect worktree for architect-owned documents only; and
- a Codex executor worktree for application code, tests, configuration, and scripts.

Neither model writes into the other model's worktree. Only reviewed, digest-bound deltas enter the integration worktree. Existing user files and unrelated dirty changes must not be staged, committed, moved, or rewritten.

### 3.6 Four session identities and lease transfer

Do not retarget one chat and pretend its context moved safely. This bootstrap uses four explicit session identities:

1. `AGNG_CLAUDE_BOOTSTRAP` — the current Claude session, read-only reviewer of the AGNG checkpoint and later AGNG return;
2. `AGNG_CODEX_BOOTSTRAP_RESUME` — the current Codex session, creator of the checkpoint/scaffold and later executor of the AGNG return;
3. `HELP_CLAUDE_ARCHITECT` — a new Claude chat attached only to the Claude Help worktree; and
4. `HELP_CODEX_EXECUTOR` — a new Codex chat attached only to the Codex Help worktree.

The original AGNG sessions perform the un-emojied bootstrap-channel preflight plus 🎯 and 🔮. After 🔮, the broker creates immutable, role-specific Help handoff packets. The owner creates/attaches the two new Help chats if the applications cannot do so through a tested interface. The new Help sessions load their packets and perform 🟰 through 🦋. The original AGNG sessions remain dormant but recoverable during that interval.

After 🦋, Help produces a sealed, sanitized return packet. Only the original AGNG sessions perform 🟧 through 🟩. A Help session never writes into AGNG. If a tested broker/CLI callback cannot wake an original session, surface one exact owner action: `Resume AGNG from return packet <path> <sha256>`. Do not claim automatic wake-up merely because a file changed.

### 3.7 Engineering plane versus Help runtime plane

Claude Code and Codex are engineering-plane principals. They receive source, synthetic fixtures, content-free receipts, and redacted operational evidence; they never receive live Help health, legal, financial, family, message, journal, or production action payloads.

Any Claude/OpenAI models used by the running Help product are separate runtime principals with separate API projects, credentials, contexts, capability identities, budgets, and audit identities. Runtime agents have no repository, worktree, shell, deployment, broker-policy, or source-control access. The deterministic Help broker mediates every allowed runtime field. Never route production data through the coding chats because the same model family is used in both places.

When runtime AI is enabled, preserve the conceptual split as `HELP_CLAUDE_RUNTIME_PLANNER` and `HELP_OPENAI_RUNTIME_OPERATOR`. They produce schema-constrained plans/proposals; neither performs side effects. The broker validates and dispatches only authorized deterministic adapters.

---

## 4. Truthful coordination channel

Do not assume Claude can watch the Codex chat, Codex can read the Claude UI, either app can create a chat in the other app, or an emoji visible in one app is visible or authentic in the other.

Before 🎯, complete one un-emojied state: `HANDOFF_BOOTSTRAP_CHANNEL_READY`. Use the existing validated AGNG bridge if available. Otherwise `AGNG_CODEX_BOOTSTRAP_RESUME` creates a minimal temporary handoff coordinator outside both repositories and `AGNG_CLAUDE_BOOTSTRAP` verifies it read-only. This temporary coordinator is distinct from the Help product broker scaffold created at 🔮.

The handoff channel is equivalent to:

```text
~/Library/Application Support/AGNG-Help-Handoff/<bootstrap-run-id>/
  state.json                 # broker-owned only
  challenges/
  claude-inbox/
  claude-outbox/
  codex-inbox/
  codex-outbox/
  receipts/
  events/
  locks/
```

Requirements:

- one cryptographically random run ID, nonce, lease/fencing token, and expiry;
- canonical realpaths and repository identities;
- protocol, owner-policy, goal, role-contract, and applicable `AGENTS.md` hashes;
- append-only previous-event hashing;
- atomic writes followed by schema validation and broker sealing;
- separate least-privilege inbox/outbox access;
- duplicate messages handled idempotently; and
- wrong run ID, nonce, sequence, path, digest, lease, or expiry fails closed.

The broker publishes one canonical protocol artifact as UTF-8 with LF line endings, plus byte length and SHA-256. Prefer this exact owner-supplied file. If the instruction arrived only as pasted text, Codex writes the canonical artifact once and Claude hashes those exact stored bytes. Neither role hashes transcript-rendered Markdown, and the document never embeds a self-referential expected hash.

Prefer a broker daemon that holds canonical state behind a narrow Unix socket or local API with role-scoped tokens so the agents cannot directly modify it. If both agents run under one macOS user and filesystem permissions cannot provide adversarial isolation, label inbox/worktree separation truthfully as cooperative collision control, not as protection from a compromised same-user process.

The handshake proves transport liveness and agreement on artifacts. It does not prove a metaphysical identity or that a particular model secretly authored a file.

If no tested coordination channel can be established, stop at:

```text
COORDINATION_CHANNEL_UNAVAILABLE
```

Do not simulate a handshake with chat text or Desktop scanning.

After 🟩, seal the bootstrap run, revoke role leases/tokens/nonces, stop temporary watchers or polling loops, destroy unneeded challenge material, purge transient inbox/outbox payloads, and retain only a read-only nonsecret receipt archive. Verify that no bootstrap channel remains an active Help↔AGNG bridge.

---

## 5. Privacy and data constitution

### 5.1 Local health enclave

No medical, psychiatric, therapeutic, medication, sleep, mental-health, or journal record is stored in the cloud. **Local-only** means the raw material and every revealing derivative remain inside Help's non-iCloud, encrypted local health enclave, including:

- text, files, filenames, attachments, audio, transcription, OCR, previews, thumbnails, clipboard content, temporary files, and exports;
- summaries, embeddings, search indexes, tags, classifications, and model prompts/responses;
- screenshots, screen recordings, browser storage, analytics, logs, traces, crash reports, fixtures, caches, Spotlight indexes, and telemetry; and
- backups, unless the owner separately approves a specifically encrypted offline/local backup policy.

This content must not enter Netlify, Supabase, iCloud Drive, Claude, OpenAI, model tracing, remote browser sessions, or any blockchain. While sensitive material is unlocked, model computer-use capture and remote screen capture are disabled.

The cloud UI may show only category-neutral states such as `LOCAL_PRIVATE_MODULE_LOCKED`, `LOCAL_PRIVATE_MODULE_AVAILABLE`, or `OWNER_STATION_OFFLINE`. It must not reveal that a Care record exists, how many records exist, when one changed, or what category it belongs to. Sensitive remote entry/viewing is OFF in the first live release. Any future remote health flow requires a separate ADR, threat review, exact disclosure, owner phase decision, and per-export consent.

### 5.2 Encryption

Use established, maintained cryptographic libraries; do not invent cryptography. Use authenticated encryption with random per-record or per-segment data-encryption keys, wrapped under an owner-controlled key-encryption key protected by local user presence and a memory-hard passphrase derivation. Never store the raw password. Minimize plaintext lifetime, re-lock on sleep and timeout, rotate keys, and test owner recovery. FileVault is defense in depth, not the sole application encryption layer.

“Decryptable only by the owner” means the trusted local broker may decrypt on the owner's behalf only after local owner authentication. Claude, Codex, cloud services, and blockchain services never receive the key or plaintext.

All runtime state lives outside every Git repository and worktree, under a root equivalent to `~/Library/Application Support/Help/` with class-separated directories, mode `0700` directories and `0600` files where supported. Repositories contain code, schemas, synthetic fixtures, and documentation only. Runtime databases, indexes, journals, receipts, caches, backups, audit manifests, and chain keys are excluded from Git, iCloud, Spotlight, Quick Look, and any unapproved Time Machine scope. Add canonical-path containment and `git ls-files` negative gates.

Use distinct, non-reused key domains for health/archive encryption, owner-approval signing, broker-state/receipt authentication, connector mutual authentication, audit-journal authentication, and chain signing. After local owner reauthentication, the broker authenticates each approval envelope with a device-bound approval key. Execution verifies the authenticator, nonce, expiry, payload digest, policy version, and lease. Key rotation, revocation, restore, and cross-domain-reuse tests are mandatory.

### 5.3 Credentials and sessions

Passwords, security answers, MFA, recovery codes, private keys, session cookies, browser-profile data, and full account numbers:

- remain within Apple Keychain, provider controls, or narrowly scoped local key services;
- never enter model context, cloud queues, prompts, logs, traces, tests, screenshots, blockchain records, or source control; and
- are never read, exported, copied, or persisted by Claude or Codex.

Keychain existence proves neither authorization nor safe automation. AutoFill remains an owner-presence facility.

### 5.4 Cloud control plane

The cloud is an owner-only presentation and bounded control plane, not a second computational authority. It may store owner authentication, feature flags, non-sensitive status, bounded typed intent metadata, and opaque short-lived request IDs. It must not store health content, credentials, browser state, arbitrary shell commands, scripts, selectors, unrestricted URLs, or filesystem paths.

The Mac connector is outbound-only, mutually authenticated, replay-protected, schema-allowlisted, idempotent, revocable, and rate-limited. No internet request connects directly to localhost. When the Mac is unavailable, show `OWNER_STATION_OFFLINE`; do not pretend local work occurred.

---

## 6. Action authority and financial boundary

### 6.1 Authorization classes

Use these classes in schemas, code, UI, tests, and audit policy:

- **A0 — Read/classify/calculate:** autonomous inside allowed local data boundaries.
- **A1 — Reversible local/native write:** autonomous only within an explicit allowlist, such as creating a draft, reminder, or calendar event in a dedicated Help container.
- **A2 — Bounded external communication:** prepare autonomously; send only after the required owner review or a separately approved narrow template/recipient rule.
- **A3 — Consequential external action:** fresh per-occurrence owner approval at the point of risk. Includes payment, transfer, trade, card lock, account change, booking/cancellation with consequence, and health/legal disclosure.
- **A4 — Constitutional/system action:** owner decision card. Includes production activation, phase migration, secrets, capability grants, policy, retention, recovery, and audit-rule changes.

Monthly describes cadence, not standing consent. The only recurring exception is a mandate the owner configures directly in a provider's native recurring facility. Help may monitor and reconcile it, but may not silently recreate or vary it. A changed amount, date, destination, account, or instrument is a new A3 action.

### 6.2 Independent action envelopes

Every consequential action uses a separate typed envelope and monotonic state machine:

```text
PROPOSED
  → PREPARED
  → APPROVAL_REQUIRED
  → APPROVED
  → SUBMITTED
  → CONFIRMED | FAILED | OUTCOME_UNKNOWN
  → RECONCILED
```

Fresh owner approval occurs only after a normalized final preview and local reauthentication. It binds the exact provider, operation, source/destination aliases, amount, currency, fees/total, execution date, payload or page-state digest, release/policy version, one-use nonce, idempotency key, short expiry, and whether the action is reversible. Any material change, redirect, stale session, expired lease, or mismatched digest invalidates approval.

`OUTCOME_UNKNOWN` is never automatically retried. Reconcile provider-side state before another submission.

### 6.3 Safari, Keychain, and provider execution

Prefer provider-native recurring facilities and documented APIs. A real transaction may be submitted only by:

1. a supported provider-native API; or
2. a provider-specific deterministic local adapter with an exact-domain allowlist, verified page-state schema, redirect and prompt-injection defenses, documented compatibility with provider rules, and broker enforcement of the approved action envelope.

Engineering-plane Claude Code and Codex never receive Keychain data, production action envelopes, bank DOM/page content, or live financial payloads, and never control an unrestricted live banking/trading session. They design and test with synthetic fixtures and content-free/redacted evidence only. A separately identified runtime planner may propose only the minimum schema fields policy permits. The final point-of-risk step is performed by the deterministic adapter after broker validation, or by the owner using AutoFill/MFA/final click when the provider lacks a verified adapter.

Do not grant a model blanket Accessibility, Screen Recording, Full Disk Access, browser-profile, cookie, or Keychain permission.

Financial and legal payloads remain local by default. A runtime model may receive only the minimum sanitized fields the owner expressly approves for that operation, with the provider and retention behavior disclosed and sensitive tracing disabled. Never transmit provider confirmation IDs, balances, full account numbers, bank DOM/screenshots, tax documents, or full transaction history to a model. Scan every model request against the applicable data-class schema before dispatch.

A real A3 provider adapter remains disabled until a broker receipt exists:

```text
A3_ADAPTER_ACCEPTED(provider, adapter_version, exact_domains, release_digest)
```

That receipt requires current provider-rule review; exact origin/redirect/TLS checks; owner-presence AutoFill/MFA; a final preview generated from normalized adapter/provider state rather than model prose; authenticated approval verification; unexpected-page, prompt-injection, CAPTCHA, timeout, crash, restart, idempotency, duplicate, and `OUTCOME_UNKNOWN` tests; nonpersistent raw-page handling; redacted encrypted local receipts; kill switch; an owner-authorized minimum canary; and provider-side reconciliation. Until it passes, the owner performs the final submit click.

Even a deterministic adapter may inspect only allowlisted normalized fields in process. It must not persist or export raw DOM, accessibility trees, HTML, network bodies, cookies, screenshots, or page text. Full account numbers and MFA never appear in a captured receipt, encrypted or otherwise.

### 6.4 Minimal local retention

“No permanent banking credentials” does not mean “no action evidence.” Duplicate prevention, idempotency, reconciliation, owner records, and tax support require minimal encrypted local metadata. Persist only what is necessary under an owner-approved retention policy, such as:

- action ID and action class;
- nonsecret account and recipient aliases, never credentials or full numbers;
- amount, currency, provider, and date;
- approval digest, expiry, nonce, and idempotency key;
- state transitions;
- provider confirmation/reference ID; and
- reconciliation result.

None of this is stored in the cloud or placed individually on-chain. Sensitive receipts and screenshots remain locally encrypted.

---

## 7. Audit and blockchain component

The authoritative operational audit is a local encrypted, append-only, hash-linked journal. Every state-changing Help action in A1 through A4 receives a content-minimized event, including local writes, adapter runs, policy/configuration/deployment changes, approvals, submissions, outcomes, reconciliation, and failures. Passive reads need not become events. Do not audit raw prompts, note content, keystrokes, browser pages, credentials, or unnecessary reads.

The blockchain component documents that batches of audit events existed and that status changed. It never authorizes an action and never stores:

- health, therapy, journal, legal, message, or financial content;
- plaintext or ciphertext records;
- direct or deterministic content hashes;
- per-record commitments, semantic tags, exact timestamps, account/recipient/amount data, or decryption material; or
- one transaction per sensitive action.

Only randomized, domain-separated Merkle batch roots over opaque encrypted local audit manifests may be committed, with coarse epoch, schema/policy version, item-count bucket, and signer attestation. A versioned batching policy must define a minimum real-event cohort or padded anonymity bucket, maximum coarse epoch, randomized submission window, and a prohibition on immediate one-action anchoring. Public or independently operated anchoring is a later A4 phase and fails closed until its correlation/privacy review passes.

Chain unavailability queues a commitment through an idempotent outbox; it never blocks or retries an external action. A single local node must be labeled truthfully:

```text
LOCAL_SINGLE_NODE_AUDIT_DEVNET — NO INDEPENDENT FINALITY
```

It is not decentralized, Byzantine fault tolerant, or proof that an underlying event is true, medically valid, or authorized. Do not import experimental Proof of Resonance, tokenomics, DEX, NFT, or bridge complexity into this bootstrap unless a later owner phase explicitly authorizes it.

The local journal and commitment pipeline are core Help capabilities, not optional decoration. Before 🐞, a synthetic audit batch must be sealed locally, queued idempotently, committed to the isolated local ledger adapter or single-node audit devnet, and verified by inclusion evidence. If the ledger is temporarily unavailable after activation, Help may remain operational only because the authoritative local journal and durable outbox preserve the pending batch; the UI must show the degraded anchoring state truthfully.

---

## 8. Help product boundary for this bootstrap

### 8.1 Owner-facing navigation

Use a nonredundant initial information architecture:

1. **Today** — current itinerary and immediate action cards;
2. **Plan** — day, week, month, year, appointments, Calendar, Reminders, and tasks;
3. **Communicate** — message drafts, scheduled prompts, templates, and approval queue;
4. **Care** — local-only therapy, psychiatry, medication, sleep, and journal records;
5. **People** — relationship-centered notes, including the owner's son, with local privacy controls;
6. **Money** — read-only summaries first; bills, purchases, investments, taxes, and approved provider workflows;
7. **Records** — local documents, receipts, wardrobe/inventory, and exports;
8. **Automations** — enabled schedules, adapters, health, last run, and kill controls;
9. **Approvals & Audit** — pending decision cards, local action history, reconciliation, and ledger inclusion status; and
10. **Settings & Privacy** — local/cloud boundaries, permissions, retention, keys, budgets, backups, and feature flags.

Use one global AI composer that routes typed proposals through the broker. Do not create an unconstrained model endpoint in every tab. Disabled functions are visibly labeled and cannot imply execution authority.

The composer is data-class aware. In Care and any other sensitive local-only view, it defaults to local structured capture and deterministic local functions; it must not send the text to Claude, OpenAI, or the cloud. A request that would cross that boundary is blocked with an exact explanation. No hidden “AI enhancement,” embedding, tagging, or summarization may bypass the enclave rule.

### 8.2 Apple integration

Prefer narrow native integrations:

- EventKit for a dedicated Help calendar;
- dedicated Reminders lists for tasks and grocery/checklist use;
- Notes only as an optional human-readable mirror, not the canonical database;
- Shortcuts through narrow named inputs/outputs where useful; and
- Messages as draft/preview first, with sending gated by A2/A3 policy and supported platform behavior.

The local encrypted store is canonical. iCloud is not the live database or the only backup. Health-enclave data never enters iCloud.

No health-revealing title, notes, provider name, medication, diagnosis, location, attachment, or recurrence enters an iCloud-synchronized Calendar or Reminder. Use a verified local-only calendar/list where the platform supports it; otherwise synchronize only a generic label such as `Private appointment` plus the minimum time needed for the reminder. The detailed record and mapping from the generic event to the local record remain encrypted locally. Test this negative boundary before enabling any Care-linked Apple adapter.

### 8.3 Visual direction

The 🐉 prototype should use the owner's requested visual language while retaining readable contrast and accessibility:

- predominant lavender field;
- desaturated-neon magenta and light blue;
- restrained green and red status accents;
- small touches of yellow;
- black outlines and minimal sharp white highlights; and
- clear semantic states that do not rely on color or emoji alone.

---

## 9. Adaptive velocity rules

- Default to roughly 80% delivery and 20% verification/documentation.
- Temporarily allocate more bandwidth to the fastest falsifying test of a credible potentially critical defect.
- Reassess a testing surge every five minutes; ordinarily cap it at fifteen minutes before narrowing, deferring, or escalating.
- Reuse valid evidence. Do not rerun expensive tests because an agent restarted or restated the task unless inputs, code, environment, or assumptions changed.
- Prefer maintained components, existing project patterns, synthesis, replacement, and deletion of proven redundancy over new bespoke code.
- Net-new code is justified only when no smaller configuration, adapter, replacement, or consolidation satisfies the deliverable.
- Do not make code minimization itself a blocker. Reduce only with behavioral equivalence, tests, rollback, and a smaller total maintenance/risk surface.
- At most one locally intensive build/browser/blockchain workflow runs at a time on the M1 Mac unless resource evidence supports more.
- Preserve restart packets, task/race state, evidence fingerprints, and next actions so an unexpected halt invokes the existing recovery antibody instead of a full rediscovery.

---

## 10. Canonical milestone protocol

### 10.1 Owner-visible order

The sole ordered phase sequence is:

**🎯 → 🔮 → 🟰 → 🐉 → 🐞 → 🦋 → 🟧 → 🟦 → 🟩**

Including the sequence in this document does not emit or complete any milestone.

Every canonical milestone line uses:

```text
MILESTONE <emoji> <STATE> run=<uuid> seq=<n> receipt=<sha256>
```

Before the broker receipt exists, agents may write only typed proposals/acknowledgments to their outboxes:

```text
PROPOSE <emoji> <STATE> run=<uuid> seq=<n> nonce=<nonce> lease=<token> expires=<time> subject_digest=<sha256> message_digest=<sha256> actor=<role>
ACK <emoji> <STATE> run=<uuid> seq=<n> nonce=<nonce> lease=<token> expires=<time> subject_digest=<sha256> message_digest=<sha256> actor=<role>
```

An agent mirrors an actual milestone emoji in chat only after the broker seals the corresponding canonical receipt. Each role mirrors it once.

There are exactly two active mirrors per phase: the original AGNG pair mirrors 🎯 and 🔮; the new Help pair mirrors 🟰 through 🦋; and the reawakened original AGNG pair mirrors 🟧 through 🟩. Inactive sessions do not duplicate milestones.

Owner decisions are machine-verifiable A4 receipts, not prose or emoji:

```text
OWNER_DECISION {
  run_id,
  decision_type: PROTOTYPE_APPROVAL | RELEASE_ACTIVATION_APPROVAL | REJECT,
  subject_digest,
  deployment_target,
  capability_manifest_digest,
  rollback_target,
  owner_reauthentication_event,
  nonce,
  expiry,
  result,
  approval_authenticator
}
```

The 🐉 gate requires `PROTOTYPE_APPROVAL` bound to the exact prototype digest. The 🐞 gate requires `RELEASE_ACTIVATION_APPROVAL` bound to the exact release, target, enabled capabilities, and rollback/containment evidence.

### 10.2 State table

| Seq. | Emoji and state | Required evidence | Authority and effect |
|---:|---|---|---|
| P | `HANDOFF_BOOTSTRAP_CHANNEL_READY` — no emoji | Existing bridge validated or temporary external coordinator created; canonical protocol bytes, byte length, SHA-256, run ID, broker version/process identity, and role channels verified. | Allows protocol loading and checkpoint coordination. It is not the Help product broker. |
| 0 | `PROTOCOL_LOADED` — no emoji | Both original AGNG roles acknowledge the exact canonical protocol file/hash, role, actual repository/worktree, and current state. | Broker opens the bounded bootstrap run. No milestone claim. |
| 1 | 🎯 `AGNG_CHECKPOINT_FROZEN` (`AGNG_CHECKPOINT_SAVED`) | Codex completes the current safe atomic boundary and creates a non-destructive, restorable checkpoint. Claude verifies it read-only. Receipt includes canonical path, branch/HEAD, staged/unstaged diff hashes, safe untracked manifest/archive, applicable instruction hashes, migrations/database state, deployments, processes, locks, agents/tasks/races, test baseline, active failures, next action, and restore proof. Secrets are excluded. | Broker emits 🎯 and freezes new AGNG source/task/agent writes for this bootstrap. Separately listed owner services may remain running; their databases/chains may advance and must later be reconciled, never rolled backward to the checkpoint. |
| 2 | 🔮 `HELP_BOOTSTRAP_SCAFFOLD_VERIFIED` (`HELP_ROOT_CREATED`) | Original AGNG Codex creates the isolated Help repository, initial commit, integration/Claude/Codex worktrees, Help broker namespace, extraction manifest, disabled cloud/local/blockchain scaffolds, role handoff packets, and a Desktop alias named `Help`. Original AGNG Claude resolves the alias to the canonical non-iCloud root, validates the manifest/source checkpoint, and confirms a forbidden-content scan found no copied AGNG data/secrets/state. | Broker emits canonical 🔮 after Codex proposal and Claude acknowledgment. This means scaffolded, not deployed or operational. It releases the 💬 owner attachment gate. |
| 3 | 🟰 `DUAL_AGENT_HANDSHAKE_VERIFIED` | The new Help Claude and Codex sessions independently acknowledge the same nonce, expiry, 🎯/🔮 receipt hashes, Help integration commit, role/worktree realpaths, and goal/policy/authorization/schema/protocol hashes. | Help broker emits one canonical 🟰. It authorizes prototype work only. |
| 4 | 🐉 `UI_PROTOTYPE_READY_FOR_OWNER_REVIEW` | Help Codex produces the interactive design artifact and owner-login flow using synthetic data. Help Claude verifies the same prototype digest against scope, privacy, critical path, and visual requirements. | Help broker emits 🐉. The owner must explicitly accept the exact prototype digest before live-candidate implementation proceeds. No real credentials/actions. |
| 5 | 🐞 `HELP_LIVE_CANDIDATE_READY_FOR_OWNER_ACTIVATION` | Help Codex builds an owner-authenticated candidate and gated staging preview. Help Claude audits the exact release digest. Evidence includes capability manifest, satisfied prerequisites for enabled functions, auth/MFA, local broker, critical gates, rollback where possible, irreversible-action handling, kill switch, restart recovery, secrets/privacy scans, and deploy target. | Help broker emits 🐞 immediately before the owner activation gate. Owner logs out, reauthenticates, reviews the exact digest, and explicitly selects `Deploy/Activate <release digest>`. The emoji and login do not deploy. |
| 5a | `HELP_CANARY_DEPLOYED` — no emoji | Provider deployment receipt, target/site identity, exact release digest, health result, enabled-capability list, and rollback target verify. | Only confirmed deployment starts the post-deploy audit. An ambiguous deployment is reconciled and never blindly repeated. |
| 6 | 🦋 `HELP_POST_DEPLOY_AUDIT_ACCEPTED` | The Help Claude and Codex sessions accept the same release, deploy receipt, post-deploy evidence, risk register, local/cloud/ledger scans, and enabled/disabled capability manifest. All critical enabled-scope defects are resolved or contained, and the mandatory local blockchain commitment round trip is verified. | Broker emits 🦋. Help is live for explicitly enabled capabilities. Help seals a sanitized return packet and this unlocks the bounded AGNG compatibility/import stage; it does not yet resume AGNG work. |
| 7 | 🟧 `AGNG_ARCHITECT_MODE_PORT_STARTED` | Help seals the sanitized export; original AGNG Claude reviews the compatibility analysis, and original AGNG Codex proves the 🎯 source state has not drifted or reconciles it in a separate integration worktree. Scans show no Help data, secrets, absolute paths, audit records, health/financial content, cloud IDs, chain state, or unrelated application code. | Handoff coordinator emits 🟧 immediately before original AGNG Codex applies the reviewed, digest-bound minimal document/configuration delta. |
| 8 | 🟦 `AGNG_ARCHITECT_MODE_PORT_VERIFIED` | Original AGNG Codex completes the bounded import and minimal validation. Original AGNG Claude verifies AGNG-specific parameterization and absence of Help-specific leakage or a continuing bridge. | Handoff coordinator emits 🟦. The generic operating protocol is available to AGNG; Help remains independent and live. |
| 9 | 🟩 `AGNG_WORKTREE_REHYDRATED_AND_RESUMED` | Original AGNG Codex restores the exact 🎯 task/race/process context, reconciles external drift, runs the minimal smoke gate, and resumes the recorded next action. Original AGNG Claude verifies goal and milestone continuity. | Handoff coordinator emits 🟩, seals the bootstrap channel, and returns control to AGNG's pre-existing sequence. |

### 10.3 Correct interpretation of the two deployments

Avoid the ambiguous phrase “second deploy.” Use these explicit boundaries:

1. After owner approval of 🐉, deploy an access-restricted staging/live-candidate preview solely to validate owner authentication and the candidate.
2. At 🐞, the owner logs out, reauthenticates, reviews the exact production release digest, and explicitly activates that digest.
3. The confirmed production activation—not the ladybug itself—starts the post-deploy audit.

---

## 11. Owner prerequisite badges

These badges are capability-gate receipts, not a second serial emoji sequence and not authorization for an action. Emit a badge only after the owner action is verified where verifiable.

| Badge | Verified owner milestone | Required before |
|---|---|---|
| 💬 | New Help Claude and Codex chats are created, attached to the broker-assigned worktrees, and each has loaded and acknowledged its sealed role-specific handoff packet. Agents cannot claim to create chats they cannot create. | 🟰 |
| 📁 | Canonical root realpath is local and outside Desktop/Documents/iCloud sync; Desktop `Help` is only a verified alias/symlink. | 🟰 |
| 🔐 | Narrow macOS Calendar, Reminders, Notifications, and per-adapter Automation permissions are granted; no blanket model permissions. | Enabling the corresponding Apple adapter |
| ☁️ | Separate Help Netlify and Supabase projects are created and linked; no AGNG project reuse. | Cloud staging |
| 🗝️ | Owner-only authentication and MFA are configured and tested. | Any remote owner session and 🐞 |
| 💳 | Separate model API projects/keys and capped budgets are configured. Consumer Claude Max or ChatGPT/Codex subscriptions are not treated as embedded-app API capacity. | Runtime model calls |
| 🏦 | Provider-native recurring facilities are configured directly by the owner where desired. | Enabling monitoring/reconciliation for those mandates; not required for unrelated Help capabilities |
| 🏷️ | Nonsecret account and recipient aliases are approved. | Corresponding A2/A3 action preparation |
| ✉️ | Communication templates, recipients, and allowlists are approved. | Corresponding message sending |
| 🗄️ | Retention, encrypted local backup/recovery, key policy, sensitive local-processing, and explicit-export choices are recorded and tested. This badge does not permit raw health data to reach an external model. | Ingesting real sensitive records; required before 🐞 if Care/Records is enabled |

A badge may be deferred only when its dependent capability is visibly disabled in the candidate manifest. No agent may simulate or bypass an owner prerequisite.

---

## 12. Stage deliverables

### 12.1 🎯 — recoverable AGNG checkpoint

Codex must:

1. inspect current repository instructions and all active writers;
2. let each writer finish only its current atomic, safe write;
3. prevent new scope from starting;
4. acquire a bootstrap/checkpoint lock;
5. record Git and runtime identity;
6. preserve the dirty state without destructive reset, clean, checkout, rebase, or indiscriminate `git add`;
7. create a checkpoint commit only if current repository rules and task ownership make it safe; otherwise create a content-addressed external recovery snapshot, binary-safe patch/archive, and untracked manifest;
8. capture migrations, database/chain state, processes, active agents, tasks, races, commands, last evidence, known failures, pending owner gates, exact next actions, and acceptance conditions;
9. test restoration of the checkpoint metadata; and
10. issue the 🎯 proposal.

A commit hash alone is insufficient to represent a dirty checkpoint. Do not stash shared work or stage unrelated user changes.

### 12.2 🔮 — independent Help scaffold

Codex must use this exact canonical path unless the owner issues a separate path decision:

```text
~/Developer/Help
```

Before creation, verify the destination does not already contain owner work. Verify with canonical realpath that it is outside iCloud synchronization. Create a Finder alias or symlink named `Help` on the Desktop for visibility; the alias is not the repository authority. If Desktop itself remains iCloud-synchronized, the alias may synchronize but must contain no application data or secret and must resolve only to the verified local root.

Create:

- independent repository identity and initial commit;
- integration, Claude, and Codex worktrees;
- local broker/control schemas;
- local encrypted-store and action-journal interfaces;
- owner-only cloud UI/control-plane scaffold behind disabled flags;
- outbound local-connector interface;
- isolated ledger/commitment adapter and clearly labeled local single-node devnet scaffold behind disabled flags;
- recovery/runbook skeleton;
- extraction allowlist and forbidden-content scan; and
- a `HelpBootstrapManifest` binding every source and target digest.

Also create two immutable role handoff packets:

- `HELP_CLAUDE_SESSION_HANDOFF` — canonical protocol path/hash/byte length, run/challenge identity, Claude worktree realpath, architect contract, permitted paths, 🎯/🔮 receipts, and first review work order; and
- `HELP_CODEX_SESSION_HANDOFF` — the same common identity data plus Codex worktree realpath, executor contract, permitted paths, and first implementation work order.

Each packet has a one-use nonce, expiry, lease, previous-event hash, and broker authenticator. The new Help session must load and acknowledge its exact packet before 💬 can be considered complete.

Original `AGNG_CLAUDE_BOOTSTRAP` verifies the manifest, resolves the Desktop alias, and confirms the extraction is generic and isolated. Desktop discovery alone is never the proof.

### 12.3 🟰 — dual-agent bootstrap

The broker issues one challenge. Claude and Codex independently acknowledge the exact same:

- bootstrap run and challenge nonce;
- 🎯 and 🔮 receipt hashes;
- Help integration commit;
- worktree realpaths and ownership policy;
- goal, constitution, authorization, data-class, action-schema, receipt-schema, and protocol hashes;
- applicable instruction-file hashes; and
- next approved work order: UI prototype only.

If any value differs, enter `HANDSHAKE_RECONCILIATION`. During reconciliation, permit only evidence inspection and handshake repair—no prototype implementation, deployment, AGNG source change, or new phase work. Permit one evidence-only reconciliation round. If disagreement persists or the lease expires, emit `HANDSHAKE_FAILED`, revoke the lease, preserve the evidence, and require an owner decision. Never pretend the handshake passed.

### 12.4 🐉 — design prototype

Build an interactive prototype using synthetic data only. It must demonstrate:

- owner login flow;
- the navigation and visual system in §8;
- Today/Plan itinerary views;
- the global composer producing typed proposals rather than direct side effects;
- approvals and audit UI;
- owner-station online/offline truth;
- local-only Care/Records boundaries;
- enabled/disabled feature disclosure;
- a deploy/activation decision card bound to a placeholder digest; and
- responsive and accessible behavior.

It contains no production secret, real bank/health data, live action, live chain record, or public endpoint. 🐉 means ready for owner review, not accepted.

### 12.5 🐞 — live candidate

After exact prototype approval, implement the smallest safe candidate. At minimum it includes:

- owner-only authentication and MFA;
- public signup disabled, single-owner identity allowlisted, recovery/session revocation tested, and default-deny authorization on every cloud table, view, function, and bucket;
- local broker and typed authorization classes;
- local encrypted data boundary and automatic lock;
- local append-only action journal;
- Approvals & Audit and kill-switch UI;
- restart/recovery packet generation;
- cloud status/control plane with outbound-only connector;
- operational blockchain commitment outbox plus a verified synthetic batch commitment/inclusion round trip on the isolated ledger adapter or clearly labeled local single-node audit devnet;
- Calendar/Reminders or other A1 integrations only where permissions/tests pass;
- draft-only external communication unless its gate passes;
- read-only finance preparation/reconciliation before any real A3 capability;
- exact capability manifest and honest disabled states;
- staging deployment, rollback target, and production release digest; and
- the owner reauthentication plus explicit `Deploy/Activate <digest>` control.

Service-role credentials remain server-only and absent from browser bundles/source maps. Before 🐞, verify CSRF/origin/CSP/rate-limit/session controls and scan the deployed bundle/source maps for secrets. Help uses separate Netlify/Supabase credentials and no public storage bucket.

No enabled irreversible action needs a fictional rollback. It requires an irreversible warning, point-of-risk confirmation, provider receipt, reconciliation, and documented compensation/escalation path.

### 12.6 🦋 — post-deploy audit

After confirmed activation, test the deployed digest rather than a local approximation. At minimum verify:

- owner authentication, MFA, session expiry, CSRF, authorization, and owner isolation;
- cloud/local separation and `OWNER_STATION_OFFLINE` behavior;
- no health content or derivative in cloud storage, logs, traces, model context, browser cache, build bundles, or chain data;
- no secret or credential in source, build output, logs, receipts, or deployment configuration;
- schema allowlists, replay rejection, idempotency, stale-approval rejection, and `OUTCOME_UNKNOWN` reconciliation;
- no direct public route to the Mac or public chain RPC;
- audit-journal integrity and batched commitment behavior;
- an end-to-end synthetic-only ledger proof: local audit segment → encrypted opaque manifest → randomized batch root → running isolated Help single-node audit devnet/adapter → transaction receipt → restart → inclusion verification, plus queued/replay/idempotency and content-negative tests;
- rollback/containment, kill switch, restart recovery, and backup/decryption test;
- deployment target, release digest, migrations, health endpoints, and critical user journeys; and
- the finalized, versioned Help Architect Mode document and its generic-export eligibility digest; and
- enabled versus disabled capability truthfulness.

Claude and Codex must independently assess the same evidence. A noncritical defect enters the post-live ledger with owner impact, evidence, and later trigger. A critical defect must be fixed, disabled, or contained before 🦋.

### 12.7 🟧/🟦/🟩 — one-time AGNG return

After 🦋:

1. Claude prepares one canonical generic Architect Mode export from Help, plus an AGNG-specific adaptation plan.
2. The export excludes Help data, aliases, health/financial policy choices, audit events, user content, secrets, runtime paths, cloud/chain IDs, and application-specific UI/code.
3. The Help sessions seal that export into a return packet; they do not write AGNG. Wake the original AGNG sessions through a tested callback or the single bounded owner relay described in §3.6.
4. Original AGNG Codex compares the exact target worktree with the 🎯 receipt, takes a fresh pre-apply snapshot, performs path-overlap and drift analysis, and verifies unrelated dirty files remain byte-identical. If the 🎯 checkpoint was an external snapshot or AGNG drifted, use a separate AGNG integration worktree and a three-way or file-scoped application; never blindly replace the Architect Mode document or roll a live database/chain backward.
5. Original AGNG Claude and Codex review the exact diff, target paths, compatibility analysis, and rollback digest. A conflict creates `AGNG_RETURN_RECONCILIATION_REQUIRED` without modifying the target.
6. The broker emits 🟧 immediately before original AGNG Codex applies the bounded delta.
7. Codex runs the smallest relevant AGNG validation. Original AGNG Claude verifies parameterization, isolation, rollback, and byte-identity of unrelated dirty paths.
8. The broker emits 🟦 only after validation.
9. Codex reconstructs the 🎯 task/race/process state, starts only what remains relevant, reconciles continuing runtime state without rollback, runs a minimal smoke gate, and resumes from the recorded next action.
10. The broker emits 🟩, seals/closes the temporary handoff channel, and returns control to AGNG's own prior milestone system.

Do not rely on model memory surviving the pause. Rehydrate from the checkpoint ledger and evidence.

---

## 13. Critical blockers and fail-closed states

The sequence stops at the affected boundary and produces a concise owner decision card when any of the following is confirmed or remains credibly unresolved:

- health/sensitive content or derivatives reach a cloud provider/model, iCloud, trace, cache, screenshot, fixture, backup outside policy, or blockchain;
- plaintext, ciphertext, a direct health/content hash, or identifying metadata is placed on-chain;
- a model receives credentials, MFA, cookies, bank DOM/screenshots, private keys, or unrestricted final-submit control;
- an engineering-plane Claude/Codex session receives a live production action envelope or private Help user content;
- an approval envelope is unsigned/unauthenticated, its authenticator fails, or cryptographic key material is reused across approval, archive, connector, audit, broker, or chain domains;
- health-revealing Calendar/Reminder data enters an iCloud-synchronized container;
- runtime data, keys, journals, or receipts enter a Git worktree, Spotlight/Quick Look, iCloud, or an unapproved backup scope;
- an A3 action lacks fresh point-of-risk approval, local reauthentication, exact binding, nonce, idempotency, or outcome reconciliation;
- an approved A3 action changes provider, domain, account, recipient, amount, fee, date, payload, or page state before submission;
- an unallowlisted redirect, prompt-injection signal, provider-rule uncertainty, or unexpected page state occurs during a consequential flow;
- an action with `OUTCOME_UNKNOWN` is automatically retried;
- the cloud can send arbitrary commands, scripts, selectors, URLs, or paths to the Mac;
- the Mac, local database, local broker, or chain RPC is publicly reachable;
- an AI can modify approval policy, audit rules, kill switch, phase gates, capability grants, or its own authority;
- Help and AGNG share secrets, data, identity, migrations, queues, chain state, cloud resources, or a runtime write path;
- a deployment target or outcome is ambiguous and a second deployment would risk duplication;
- owner authentication, rollback/containment, kill switch, decryption/recovery, or restart reconciliation fails;
- repository instructions, active writers, or dirty-state ownership cannot be reconciled safely; or
- the implementation makes a privacy, autonomy, decentralization, or capability claim stronger than evidence supports.

Named fail-closed states include:

```text
CHECKPOINT_UNSAFE
COORDINATION_CHANNEL_UNAVAILABLE
HANDSHAKE_RECONCILIATION
HANDSHAKE_FAILED
OWNER_PREREQUISITE_REQUIRED
OWNER_DESIGN_APPROVAL_REQUIRED
OWNER_ACTIVATION_REQUIRED
DEPLOYMENT_OUTCOME_UNKNOWN
CRITICAL_PRIVACY_BOUNDARY_FAILED
CRITICAL_ACTION_BOUNDARY_FAILED
AGNG_RETURN_RECONCILIATION_REQUIRED
```

Noncritical polish, extra reports, advanced categorization, wardrobe enhancements, optional Pages export, advanced drive-time logic, and disabled future adapters do not block first live.

---

## 14. Agent-specific directives

### 14.1 Claude Code — act here if your role is Architect

If this is the current original session, assume identity `AGNG_CLAUDE_BOOTSTRAP`:

1. Acknowledge receipt of this directive without emitting any milestone emoji.
2. Verify the temporary handoff coordinator and canonical protocol artifact read-only.
3. Inspect AGNG read-only, identify the next safe atomic checkpoint boundary, and review Codex's 🎯 package.
4. Validate 🔮 isolation, Desktop alias resolution, extraction manifest, and Help role handoff packets.
5. After 🔮, become dormant while retaining the AGNG checkpoint/return lease; do not attach this session to Help.
6. At 🦋, accept only a sealed sanitized return packet through the tested callback or explicit owner relay.
7. Review 🟧/🟦 and continuity at 🟩 in the original AGNG context.

If this is the new Help session, load identity `HELP_CLAUDE_ARCHITECT` only from `HELP_CLAUDE_SESSION_HANDOFF`:

1. Verify the packet, protocol bytes/hash, worktree realpath, receipts, lease, and permitted paths; then satisfy 💬.
2. Complete 🟰 through the Help broker.
3. Write the Help Architect Mode document and smallest prototype architecture only in the assigned Claude worktree.
4. Issue bounded, time-aware work orders to Help Codex; actively detect scope drift, redundant testing, unnecessary code, weak deferral, and missed criticality.
5. Review 🐉, 🐞, and 🦋 against exact evidence.
6. Prepare the generic, sanitized Help→AGNG Architect Mode export and return packet, but never write AGNG.

All Claude instances: never claim to have seen another chat or milestone without a validated broker projection.

### 14.2 OpenAI Codex — act here if your role is Executor

If this is the current original session, assume identity `AGNG_CODEX_BOOTSTRAP_RESUME`:

1. Acknowledge receipt of this directive without emitting any milestone emoji.
2. Validate or create the temporary handoff coordinator and canonical protocol artifact outside the repositories.
3. Inspect the actual AGNG repository, active work, applicable instructions, and current agent/process state.
4. Finish only the current safe atomic operation, then create and validate the 🎯 recovery checkpoint.
5. Create the isolated Help repository/worktrees/Help broker namespace, sanitized scaffold, and role handoff packets; propose 🔮.
6. After 🔮, become dormant while retaining the AGNG recovery/return lease; do not use this session to implement Help.
7. At 🦋, accept only the sealed return packet, perform 🟧/🟦 in the original AGNG context, rehydrate/resume at 🟩, and close the temporary handoff channel.

If this is the new Help session, load identity `HELP_CODEX_EXECUTOR` only from `HELP_CODEX_SESSION_HANDOFF`:

1. Verify the packet, protocol bytes/hash, worktree realpath, receipts, lease, and permitted paths; then satisfy 💬.
2. Complete 🟰 through the Help broker.
3. Implement reviewed Help work orders in the Codex worktree, integrate only accepted deltas, and preserve evidence.
4. Build the 🐉 prototype; after exact owner acceptance, build the 🐞 candidate.
5. Never deploy merely because an emoji appeared. Require the authenticated, digest-bound owner activation receipt.
6. Run and record the 🦋 post-deploy audit and help seal the sanitized return packet.
7. Never write into AGNG.

---

## 15. Initial response and owner-facing reporting

The first response to this prompt must not print any milestone emoji or claim a protocol hash before canonical bytes exist. It must be exactly structured as:

```text
BOOTSTRAP_DIRECTIVE_RECEIVED
role=<AGNG_CLAUDE_BOOTSTRAP|AGNG_CODEX_BOOTSTRAP_RESUME>
current_repository=<canonical realpath>
current_worktree=<canonical realpath>
current_state=<observed state>
next_safe_action=<one sentence>
next_expected_state=HANDOFF_BOOTSTRAP_CHANNEL_READY
```

After the temporary coordinator and canonical protocol artifact exist, each original role emits:

```text
PROTOCOL_LOADED
role=<AGNG_CLAUDE_BOOTSTRAP|AGNG_CODEX_BOOTSTRAP_RESUME>
protocol_path=<canonical path>
protocol_bytes=<integer>
protocol_sha256=<sha256>
run=<uuid>
next_expected_receipt=AGNG_CHECKPOINT_FROZEN
```

At a real milestone, report one concise block:

```text
MILESTONE <emoji> <STATE>
run=<uuid>
seq=<n>
receipt=<sha256>
evidence=<local receipt path or owner-safe evidence reference>
enabled_scope=<short list>
critical_blockers=<none or short list>
owner_action=<none or exact bounded action>
next=<one sentence>
```

Do not emit future emojis as decoration. Do not bury an owner action inside narrative. Do not claim a phase is complete merely because files exist, tests ran, an agent agreed, or a deploy command returned.

Begin now with the un-emojied handoff-channel preflight and actual-state inspection. Load the canonical protocol only after that channel exists, then proceed immediately toward 🎯 at the next safe atomic boundary.
