# Claude parallel lanes — 2026-12-05 (America/Detroit)

Set up under `SOP-Parallelism` (cap, Decision Procedure A–E), `SOP-Sequentialism`, `SOP-WorkStealing` and the
Standing Git-Tree Update Rule. Coordinator: Claude Code session on the Mac Studio (lane L0). Every lane start,
handoff, steal and completion is recorded on Cosmos (`claude-bridge-ledger-1`) with `claude_bridge.py log`
(task `lane/<id>`), and each sub-agent's tool calls go through the bridge hooks.

## Host limits measured (Mac Studio, 21:27 ET)

| Resource | Measured | Effect |
|---|---|---|
| CPU | 30 cores (10P + 20E), load ~5 | not a limit for cloud-inference agents |
| Memory | 96 GB, 36% free (shared Ollama holds a 53 GB model) | no local model work in lanes |
| Disk | 47 GB free (98% used) | lanes write only small reports |
| Ollama | one model at a time, held by another workflow | exclusive resource: no lane uses it |
| Google Drive via rclone | shared client throttled (403 rateLimitExceeded) | exclusive resource: no lane touches Drive |
| SOP cap | 4–6 active workstreams | **6 active = L0 + 5 agents**; the rest wait in the tail |

## Active lanes (6 of 6)

| Lane | Role | Writes (only) | Reads |
|---|---|---|---|
| L0 coordinator | sequencer, steering, Cosmos logging, **sole git writer** for GbotAR0 | `.git` (via a clean worktree), this folder | lane reports |
| L1 bridge-review | review commit 5f90690c (`claude-backend-bridge`) for correctness and safety | `L1-bridge-review/REPORT.md` | branch `claude/cosmos-task-events` |
| L2 cosmos-chain-audit | verify every Cosmos chain (registry chains, sub-app chains, bridge ledger) | `L2-cosmos-chain-audit/REPORT.md` | ledgers (append-only, read-only here) |
| L3 pointer-feed-audit | check 50 `claude-backend.json` pointers, feed↔ledger consistency, task registry | `L3-pointer-feed-audit/REPORT.md` | pointers, feed, ledger, state |
| L4 git-hygiene-audit | classify GbotAR0's uncommitted/untracked files by owner lane and risk; secret-pattern scan (paths and counts only) | `L4-git-hygiene-audit/REPORT.md` | GbotAR0 working tree |
| L5 research-runbooks | own Google OAuth client for rclone (runbook), Drive API quota behavior, Claude Code sub-agent concurrency limits | `L5-research-runbooks/REPORT.md` | web, local docs |

## Tail (GbotQ1-style; started by work stealing when a lane frees up, after re-running A–E)

| Tail item | Writes (only) | Note |
|---|---|---|
| T1 dedup-integrity re-verify (sample re-hash of quarantined files vs manifest) | outside the repo (personal file names) | read-only on the quarantine |
| T2 semantic-decision dry run on the judgments so far | scratch only | read-only on the dedup state |
| T3 git: merge reviewed bridge commit + lane reports to `main` | GbotAR0 `.git` | L0 only, after L1 passes |

## Decision Procedure A–E (L1–L5), 21:30 ET

- **A path overlap: PASS** — each lane writes only its own report folder; shared reads are of append-only or stable files.
- **B host overlap: PASS** — all on the Studio; no lane takes an exclusive resource (no Drive upload, no Ollama, no browser sign-in).
- **C write/delete locks: PASS** — no shared write lock; no delete lock in the set.
- **D upstream gates: PASS** — L1's input (pushed branch) exists; L2–L5 have no open gate.
- **E disk floor: PASS** — reports are kilobytes; 47 GB free.
- **Decision: Parallel**, 6 of 6 active, zero deletions, no lane writes outside its folder, no nested sub-agents (they would exceed the cap).

Public repo: reports carry no personal data, no secrets, no token fingerprints; dedup lanes with personal file names write outside the repo.
