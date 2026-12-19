# Owner Setup: Claude Max 20x Architect + OpenAI Codex Executor

## What this setup does

This setup does not make two agents co-edit one checkout. It gives both systems genuine local writing authority in separate worktrees and separates their responsibilities:

- Claude Code writes architecture, goal, roadmap, ADR, milestone, acceptance, and architecture-review artifacts.
- Codex writes application code, tests, implementation configuration, migrations, runbooks, and implementation evidence authorized by the current work order.
- A local broker validates both sets of changes and is the only process that integrates them into a canonical staging branch.
- You retain phase, production, spending, secrets, live migration, blockchain key/consensus, canonical Regular Exchange, destructive-action, and release authority.

Claude Desktop is optional owner visibility. Claude Code CLI is the architect automation surface. Do not automate the Desktop GUI.

## Important capacity fact

Claude Max 20x does not expose a fixed number of tokens that can be divided with Codex. It provides higher session capacity plus weekly limits that apply across Claude surfaces, and those limits can vary. OpenAI Codex has a separate allowance. The broker therefore cannot truthfully promise “Claude receives N tokens and Codex receives M tokens.”

It instead records provider-reported usage when available, normalized model-work units when exact tokens are unavailable, explicit effort/model/turn/time settings, and the percentage allocations in the implementation prompt. This makes allocation auditable without inventing equivalence between unlike products.

At the time of this package, Anthropic's announced change separating `claude -p`/Agent SDK usage from subscriptions was paused. Treat noninteractive `claude -p` work as drawing from the Max subscription unless current official account status says otherwise. Codex must reverify this before activation.

## Step 1 — Keep the current work recoverable

1. Do not move, rebase, merge, delete, or restart the application merely for this bridge.
2. Paste `CODEX_IMPLEMENTATION_PROMPT.md` into the existing primary Codex thread.
3. Tell Codex to begin with its read-only Phase 0 and to respect the currently active agents and worktrees.
4. Approve a checkpoint only after Codex shows what will be preserved.
5. Do not approve live deployment during bridge construction or its initial canary.

The prompt tells Codex to compare the current repository's applicable `AGENTS.md` with the uploaded copy whose SHA-256 is:

`37a7de59df7484e4419e2b426b4415803284e24822f6eedfe18542b84dbcc05f`

A mismatch is a review item, not permission to overwrite the repository version.

## Step 2 — Verify Claude Desktop and Claude Code

1. Confirm that the Max 20x subscription is active in Claude Settings → Usage.
2. Install or update Claude Desktop from Anthropic's official macOS distribution.
3. Install or update Claude Code using Anthropic's official installer.
4. In Terminal, run `claude update`.
5. Run `claude auth status` and confirm that it reports the intended subscription account.
6. If necessary, run `claude auth logout`, then `claude auth login`, and sign in with the same Max 20x account.
7. In an interactive Claude Code session, use `/status` to confirm plan usage and reset information.
8. In Claude's privacy settings, disable use of new chats and coding sessions for model improvement if that is your chosen privacy posture.

Do not paste a Claude credential into the repository or this conversation.

### Prevent unintended API billing

Claude Code uses an `ANTHROPIC_API_KEY` environment variable in preference to the subscription login. The broker's Claude subprocess must start with that variable removed unless you later and explicitly choose separately billed API use.

Do not enable additional usage credits or API auto-reload merely to complete setup. If Max capacity is exhausted, the broker must pause new architecture decisions, let Codex finish only already-approved work, and wait for capacity or an owner spending decision.

## Step 3 — Verify Codex

1. Keep the existing authenticated Codex installation that is already building the application.
2. Let Codex inspect its actual app/CLI/SDK/app-server capabilities and versions.
3. Do not create or paste a new OpenAI API key unless the installed supported bridge path demonstrably requires one and Codex presents a credential checkpoint.
4. Preserve the existing Codex session and worktree until the broker can reconstruct its state from durable commits and receipts.

## Step 4 — Approve the role map

Codex will first map the repository's real paths. Approve the resulting ownership manifest only if it has these semantics:

```yaml
owner_only:
  - AGENTS.md
  - CLAUDE.md
  - .agng/policy/**
  - .env*
  - secret, credential, production-release, and canonical-core paths

claude_architect:
  - the repository's existing canonical goal and architecture documents
  - docs/architecture/**
  - docs/adr/**
  - roadmap, milestone, decision, acceptance, and architect-review records

codex_executor:
  - apps/**
  - packages/**
  - tests/**
  - scripts/**
  - implementation documentation and runbooks
  - additional paths explicitly named in one work order

broker_only:
  - runtime state
  - locks and leases
  - typed envelopes
  - audit/event chain
  - checkpoints and integration receipts
  - immutable release candidates
```

The actual manifest must use discovered repository paths, not blindly copy this example.

## Step 5 — Understand how both systems communicate

The same-Mac communication path is:

1. The broker freezes the current integration Git digest and creates a compact sanitized context package.
2. It invokes Claude Code from the isolated architect worktree with the architect system contract, current Opus-class model, explicit effort, bounded turns, strict JSON Schema, and a tool allowlist restricted to architecture work.
3. Claude may edit and commit only its owned documents. It emits a hash-bound architect commit receipt and one work order.
4. The broker validates the schema, policy, paths, commit ancestry, symlinks, diff, and hashes.
5. It stages the validated architecture commit and creates a Codex executor worktree from that exact baseline.
6. Codex implements the bounded work order and returns a commit plus a typed implementation receipt.
7. The broker validates scope, runs repository-native tests in a stripped environment, and produces a verification receipt.
8. Claude reviews the frozen implementation diff and evidence and writes its review record in the architect worktree.
9. The broker accepts, requests one bounded revision, or creates an owner decision card.
10. Only an owner-approved immutable release digest can be deployed.

Claude and Codex never exchange raw free-form chat as authority. They never edit the same file concurrently. Neither model's conversation is the durable system memory.

## Step 6 — Capacity settings

Use these initial settings. Codex may tune them only from measured evidence without weakening owner gates.

### Cross-model work share

| Work mode | Claude | Codex |
|---|---:|---:|
| Implementation sprint | 20% | 80% |
| Ordinary milestone | 30% | 70% |
| Architecture/security/consensus inflection | 45% | 55% |
| Release-candidate review | 50% | 50% |

### Claude's internal 100%

| Use | Share |
|---|---:|
| Architecture synthesis and work orders | 35% |
| Adversarial and threat review | 15% |
| Milestone and release acceptance | 20% |
| Provisional N+1 dependency/risk preparation | 10% |
| Recovery, RCA, and architecture reconciliation | 10% |
| Elastic reserve | 5% |
| Hard critical/release reserve | 5% |

### Codex's internal 100%

| Use | Share |
|---|---:|
| Primary implementation | 50% |
| Focused tests, repair, and verification | 20% |
| Integration, release, and operations | 10% |
| Continuity and typed receipts | 5% |
| Elastic reserve | 5% |
| Hard critical/recovery reserve | 10% |

Claude should normally run the strongest current Opus-class model at `xhigh` effort. Use `max` for one bounded pass at phase architecture, an unresolved critical boundary, or final release review. Do not make every call `max`; Anthropic warns that it can overthink and show diminishing returns.

Codex should use its strongest current coding model and high reasoning for the primary executor, raising effort for critical security, consensus, migration, and release work. Use a faster supported coding model for independent read-heavy scans. Start with one root executor plus up to three provably independent support lanes; scale toward the installed concurrency limit only while path sets are disjoint and the Mac's tests, memory, swap, thermal state, and foreground services remain healthy.

Treat provider availability separately. Above 50% remaining, use full bounded concurrency. At 30–50%, do not add broad specialists. At 20–30%, reserve calls for critical execution and reviews. At or below 20%, checkpoint and use only the hard reserve until reset or an explicit paid-usage decision. These bands apply to the most restrictive live session/weekly gauge rather than a guessed token count.

## Step 7 — Activate in evidence-bearing stages

Approve these states in order:

1. `AUDIT` — read-only repository, process, instructions, authentication-mode, and capacity audit.
2. `MOCK` — schemas, ownership, locks, redaction, failure handling, and recovery with no provider write.
3. `CANARY` — one real Claude architecture-document write, one bounded Codex implementation, tests, and one Claude review, all isolated.
4. `PILOT` — two or three representative milestones compared with the prior Codex-only baseline.
5. `ACTIVE` — only if the bridge improves throughput or materially improves critical-risk detection without unacceptable latency, cost, churn, or owner intervention.

This is a real implementation path, not a permanent simulation. The staged checks exist to prevent the new bridge from destabilizing the already-running application.

## Step 8 — Owner gates

Expect a concise decision card for:

- first bridge activation;
- changes to roles, path ownership, constitutional policy, or provider data exposure;
- package installation or new external services;
- spending beyond the approved ceiling;
- secret creation, rotation, or privilege expansion;
- live or irreversible data/database/blockchain migration;
- public or production deployment;
- validator, wallet, consensus, cryptographic key, or chain-governance changes;
- canonical Regular Exchange core changes;
- destructive rollback or deletion;
- acceptance of unresolved critical risk.

The decision card must identify an immutable candidate digest, exact action, blast radius, rollback, evidence, and expiry. Never approve “whatever is current.”

## What maximum capacity means in practice

The bridge should consume all *useful* available capacity when there is validated backlog, including pipelining one provisional milestone ahead, deep model effort at real boundaries, bounded independent Codex lanes, compact cached context, and evidence reuse after restarts.

It must not consume capacity through duplicate reviews, unbounded agents, repeated full-history prompts, speculative implementation beyond one milestone, endless rewrites, or tests whose valid fingerprint has not changed. A usage counter reaching zero is not a success metric. Accepted milestones per unit of elapsed time, rework, escaped critical defects, owner intervention, and provider usage are.
