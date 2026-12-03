# Chaucer Master Task List Formulation — as copied into GbotAR0 (GAR-77)

Built 2026-12-03 (America/Detroit). Write-forward only. This document is **derived read-only from Chaucer's real files**; it describes the formulation and cites exact source paths, line ranges and SHA-256. Short verbatim excerpts (structure only, no personal task bodies) are in `chaucer-source-excerpt/`.

## 1. Provenance (inspected read-only on Mac Studio, 2026-12-03)

| Source | Path | Bytes / lines | SHA-256 |
|---|---|---|---|
| Canonical master list (primary .md edition) | Studio `~/Desktop/Chaucer/master-task-list.md` (identical copy in iCloud `Chaucer/Hourly Updates/master-task-list.md`) | 836,253 B / 4,958 lines (mtime Dec 3 01:07 ET) | `2a87e0b87c1d6eb477951b83ff82809f1fda383761a1b855ec4f106a65556f2b` |
| Companion roster | Studio `~/Desktop/Chaucer/agent-task-list.md` | 2,279 lines | `7bc5fe261df770b83f7498bc3ff79192ff1be771a9131bbbb1fbd9d78e8832ae` |
| Operating instructions | Studio `~/Desktop/Chaucer/INSTRUCTIONS.md` | 7,629 B | `9aef1fa9c76fef05698c5cb5897d7e79250c939f88fc0417ec1aa87b47882b05` |
| SOP bundle | Studio `~/Desktop/Chaucer/SOP-CONSOLIDATED.md` | 109,093 B | `f6f6e3fa65f6bf531095ce02c47837a358074d272d3c8e49483a92b142cb0328` |
| Playable app | Studio `~/Desktop/Chaucer/Apps/master-task-list/` (README, PLAYBOOK, REFERENCE sha `7cf1598b...c4535fab`, INSTRUCTIONS, TASKS.json, PLAY.html, execution-log.md) | - | - |
| Older iCloud editions | iCloud root `master task list.md` (820,452 B, Dec 1 21:31), `master-task-list.md` (550,982 B, Dec 1 00:10) and dozens of dated .txt editions | - | superseded; governed by the Dec 3 edition |

Not reachable: a Chaucer copy on the box beyond `/workspace/chaucer/{mcp-bridge,ollama-qwen-sync}` (lean sync only). `ListTrackedTasks` was not available to this executor.

## 2. The Chaucer formulation (what it is, observed)

Chaucer keeps **one plain-text register** (primary `.md` edition; a `.txt` twin mirrors it "in the same act") plus a companion roster, a living context file (`CONTEXT.txt`) and a day log. Recorded in `master-task-list.md`:

**2.1 Front matter (lines 1-16; verbatim in `chaucer-source-excerpt/master-task-list.md.lines-0001-0016.verbatim.txt`)**
1. `PRIMARY EDITION NOTE` — which file governs, which is the mirror.
2. Title + edition + renumber date.
3. `COUNTS` — total ever · PENDING · COMPLETED · PERCENT COMPLETE with the arithmetic shown (e.g. "51 ÷ 402 = 12.7%"), followed by a chain of dated `[Prior amendment ...]` notes so every earlier count stays traceable. Current Chaucer header: 402 entries ever · 351 pending · 51 completed (Dec 1 reconciliation pass).
4. `By category (pending)` line.
5. `HOW TO READ` — entry anatomy and the nothing-deleted rule.
6. `THE TEAM` — Chaucer = master chief; Overseer 1 chief (keeps queues full); Overseer 2 quality; numbered agents hold queues.
7. `THE PER-MESSAGE SWEEP` (standing) — every new message triggers a sweep: append new tasks with the next numbers, sort into category, assign to a queue, update apps through the back end. "The list only grows."
8. `HOURLY .TXT` — master + agent list delivered to Edgar once per hour.
9. `PRECEDENCE` — this edition governs over any older count.

**2.2 The register** (`THE REGISTER — every entry, numbered, by category`)
- Category sections with counts: Star One (applications) · Podcasts & Essays · Social Posting · Jobs & Interviews · Legal & Family · Daily Rhythm · Records & Archives · Money · then `COMPLETED (n)`.
- **Entry line:** `N. [Category] Title  [was: former reference] → Agent K, queue position P (second: Agent M) · Owner of record: Agent K (Name)`. Completed entries use `N. ☑ Title [was: completed]` and **keep the same continuous numbering** (225-274).
- **FULL TEXT section** after the register: for every entry a `=== / N — title [was] · Category · Agent K, queue position P · second: Agent M / ===` block followed by the original text verbatim. Nothing deleted, nothing re-worded.
- **ANNEXES:** original headers, standing notes and separators that are not tasks, verbatim.
- **Certification block** (lines 3602+; excerpt in `master-task-list.md.lines-3602-3625.verbatim.txt`): certified arithmetic (e.g. 255 = 226 open + 29 closed; +6; +9 = 270; completes 49; pending 221) and `NEAR-MISS RULINGS` listing items checked and **not** counted, with reasons.

**2.3 Companion roster (`agent-task-list.md`, lines 1-9 excerpt)**: one owner per task, **one host per entry** (VM, Mac mini, Mac Studio, MacBook Air, iPhone 12, iPhone 16) with a one-line reason, command layer (master chief / supervisor owns SOPs + master list / team overseer / chief integrates context and assigns), refill cron every 10 minutes, counts line (pending / ever / completed / assignment blocks), and the REAL-ASSIGNMENT RULE: the roster is the one assignment record; apps read and write it, so a change anywhere is a change everywhere.

**2.4 Standing rules that make it work**
- Numbers are never reused or renumbered; collisions are recorded as `N-bis` (322 / 322-bis precedent).
- Counts are reconciled by block count at every pass; a stale header is amended, not silently fixed.
- A task moves to COMPLETED only on verified evidence (read-back), full text intact.
- Double ledger: every message and act updates the list, the context file and the day log in the same act.
- Failure tags (RATE-LIMITED, CARD-NOT-APPROVED, WAITING-ON-EDGAR, LOGIN, ...), RCA-5 rule: nothing is FAIL until five RCAs across five lanes are documented.
- App filing rule: a new master entry is filed into its app folder in the same act (`Apps/master-task-list/PLAYBOOK.md`).

## 3. How GbotAR0 adopts it (`GbotAR0/master-task-list/`)

| Chaucer element | GbotAR0 carry-over |
|---|---|
| One continuous numbered register, nothing deleted | `GM-001...` continuous IDs; never reused; duplicates `GM-NNN-bis` |
| COUNTS with shown arithmetic and amendment chain | Header + `Annex A: Certified arithmetic` (total, done, open, % done, by origin, by class) |
| Category sections | Origin sections: Today (newest to oldest), Open register (priority order), Completed, Newly recovered |
| Entry line `[Category] Title [was:] → owner` | `GM-NNN. [origin] Title [was: refs] → owner · status · class (a/b/c) · priority · when` |
| Agent / queue position / host | `owner`, `priority` (rank among open items); host is carried in notes (GbotQ1 keeps the queue tail) |
| COMPLETED keeps continuous numbering | `Section 3` lists done items with their original GM number |
| FULL TEXT verbatim | `master-task-list.json` holds every field; ledger holds verbatim prompt text |
| Near-miss rulings | `Annex C: Honest limits` and the ledger "Reviewed and not counted" |
| Per-message sweep | SOP-AppCreationModusOperandi §5 Discerner Protocol: classify (a)/(b)/(c), file, recount, commit by path |
| `.md` primary + `.txt` twin | `MASTER-TASK-LIST.md` primary; JSON twin is the machine source |

**Status vocabulary** (GbotAR0 apps/master-task-list v1.1.0 plus one addition): `queued`, `in-progress`, `done`, `for-review`, `awaiting-approval`, `blocked`, `held`, and `handed-off` (task transferred to another lane, e.g. Voice Memo Bot Stream C). "Open" = every status except `done`.

**Discerner class** (SOP-AppCreationModusOperandi §5): `(a)` task, `(b)` SOP or modus-operandi update, `(c)` reference schema / reference list / hold-skip.

**Priority:** integer rank, 1 = first, defined only for open items. Rule: today's in-flight directives and time-boxed items; then gates awaiting Edgar; then Mini disk floor; then Voice Memo Bot handoffs; then recovery housekeeping; then carried tasks by lane (P0-a ... P3) and number.

**Schema:** `schema/master-task-list.schema.json` (draft-07) describes `master-task-list.json`.

**SOP linkage:** SOP-AppCreationModusOperandi (Discerner, 5-minute auto-commit hook), SOP-GitArchitecture (write-forward git, no force, secret scan, Mini 1 GiB halt), SOP-OllamaDefault (Discerner runs on local Ollama), SOP-Parallelism / SOP-Sequentialism / SOP-WorkStealing (queue behavior), apps/master-task-list/modus-operandi.md and sops.md (carried).

## 4. Differences kept on purpose
- Chaucer's category set (job applications, posting, legal) is Edgar-life work; GbotAR0's categories are system/ops origins, so the Chaucer category column maps to `origin` and `lane`.
- Chaucer stores full original text per entry; GbotAR0 keeps long private text out of the repo (rooms isolation rule), so verbatim lives in the ledger only for prompts, with short excerpts.
- Chaucer assigns every entry a named numbered agent; GbotAR0 uses `owner` (GbotAR0, Voice Memo Bot, Chaucer, Edgar, GAR executor).

## 5. Update protocol (write-forward)
1. Every new prompt/message/action is classified (a)/(b)/(c) by the Discerner.
2. (a): append a new GM item (next number); (b): append the SOP/MO change and cite it; (c): file the reference or hold-skip with a rationale.
3. Recompute counts; amend the header; keep the previous count in an amendment note.
4. Regenerate `MASTER-TASK-LIST.md` and `SHA256SUMS`; commit by explicit path (the five-minute hook pushes to the auto-sync branch; never force).
