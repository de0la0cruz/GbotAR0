# AGNG Claude Architect–Codex Executor Bridge

## Use this package alone

This package completely replaces every earlier companion-model bridge module. It is not an addendum. Give `CODEX_IMPLEMENTATION_PROMPT.md` to the existing primary OpenAI Codex thread and use `CLAUDE_ARCHITECT_SYSTEM_PROMPT.md` as the architect contract installed by that implementation.

The replacement has four deliberate properties:

1. Claude is the architect, goal maintainer, and architecture reviewer.
2. OpenAI Codex is the executor, tester, and implementation evidence producer.
3. Both can write locally, but never to the same live checkout or the same ownership class.
4. A deterministic local broker validates messages, enforces scopes, integrates commits, runs tests, preserves restart state, and routes owner gates.

## Files

- `CODEX_IMPLEMENTATION_PROMPT.md` — the complete mid-flight implementation instruction for Codex.
- `OPENAI_CODEX_STEERING_ADDENDUM_CLAUDE_ACTIVE_ARCHITECT_BOOTSTRAP_AND_OVERSIGHT.v1.md` — submit immediately after the primary prompt to add the two proof exchanges, complete calibration, active executive oversight, and velocity custody.
- `OPENAI_CODEX_THIRD_STEERING_ADDENDUM_MIDFLIGHT_PHASE_HANDOFF.v1.md` — submit last when introducing Claude during an already-running phase migration; it performs a digest-bound handoff at the next durable boundary without interrupting Codex.
- `CLAUDE_ARCHITECT_SYSTEM_PROMPT.md` — the durable Claude Code architect contract.
- `OWNER_SETUP.md` — the small set of physical setup and activation steps for the owner.
- `README.md` — this package map.

## Write ownership

Claude writes only architecture/executive artifacts in an isolated architect worktree. Codex writes only implementation artifacts in isolated executor worktrees. Neither writes to the canonical integration checkout.

The broker owns the canonical integration checkout, coordination state, locks, audit records, release manifests, and approval state. Protected files and live operations remain owner-gated.

The implementation must discover and reuse the repository's existing canonical documents. It must not create duplicate `GOAL`, `ARCHITECTURE`, or roadmap files when authoritative equivalents already exist.

## Capacity rule

There is no single transferable token pool shared by Claude and Codex. Each provider has its own subscription, limits, reset periods, model controls, and usage telemetry. The bridge therefore applies two auditable layers:

- a cross-model work share appropriate to the current phase; and
- a 100% internal allocation of each provider's available useful capacity.

The default cross-model share is 30% Claude and 70% Codex for an ordinary milestone. It changes to 20/80 during implementation-heavy sprints, 45/55 at architecture or security inflections, and 50/50 for release-candidate review. These are measured model-work units, not a claim that unlike providers expose equivalent tokens.

Within Claude's available capacity, the default allocation is 35% architecture/work orders, 15% adversarial/threat review, 20% milestone/release acceptance, 10% one-milestone-ahead preparation, 10% recovery/RCA, 5% elastic reserve, and 5% hard critical reserve. Within Codex's available capacity, it is 50% implementation, 20% tests and repair, 10% integration/release operations, 5% continuity/receipts, 5% elastic reserve, and 10% hard critical reserve.

“Maximum capacity” means maximum validated throughput: use the strongest appropriate models, deep reasoning at material boundaries, useful concurrency, prompt caching/compact context, and the full available allowance when real backlog exists. It never means manufacturing calls, duplicating work, or consuming tokens after marginal value reaches zero.

## Same-desktop topology

Claude Desktop is the owner's optional visibility and discussion surface. Claude Code CLI is the automated architect process. Codex uses its installed app, CLI, SDK, or app-server interface as verified from the actual environment.

Claude and Codex do not converse by editing a shared file or by scraping either desktop UI. The broker passes strict JSON envelopes bound to Git and policy digests:

`OwnerPhaseCharter → ArchitectCommitReceipt + ArchitectureWorkOrder → ImplementationReceipt → VerificationReceipt → ArchitectureReview → OwnerDecisionCard`

The model conversations are not system memory. Durable broker state and Git commits are.

## Activation boundary

The bridge starts disabled. Codex must audit the in-flight repository, preserve a recoverable checkpoint, compare the uploaded `AGENTS.md` SHA-256 (`37a7de59df7484e4419e2b426b4415803284e24822f6eedfe18542b84dbcc05f`) to the actual applicable file, and resolve any mismatch by content and scope rather than overwriting it automatically.

Activation proceeds through `AUDIT → MOCK → CANARY → PILOT → ACTIVE`. Production deployment, public exposure, destructive actions, live migrations, secret or permission changes, material spending, consensus/key changes, canonical Regular Exchange changes, and acceptance of unresolved critical risk remain owner-gated.
