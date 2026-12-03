# SOP-Parallelism

**Standing Standard Operating Procedure for GbotAR0, GbotQ1 Queue Manager, GbotS1 Status Monitor, the master sequencer, and every host lane across the Mac Studio, Mac Mini, MacBook Air, and Linux box.**

| Field | Value |
| --- | --- |
| Document | SOP-Parallelism |
| Effective date | 2026-12-02 (America/Detroit) |
| Authority | Standing operating instruction for GbotAR0 and all companion lanes named above |
| Companion SOP | SOP-Sequentialism (same effective date; apply both as one decision system) |
| Conflict rule | When instructions conflict, the newest dated entry wins |
| Operating mode | Write-forward only. No-undo. Maximum possible rigor. Zero deletions without explicit post-verification approval. A written reason is required at every handoff. |

This file is authoritative operating instruction, not mere reference. If a later dated entry in a standing memory or archive file amends this SOP, that newer dated entry wins. Until then, this document governs when work may run concurrently.

---

## 1. Purpose

This SOP defines when tasks **may** run concurrently, the hard concurrency cap, and the step-by-step decision procedure for choosing Parallel versus Sequential. It exists so agents do not invent parallelism, do not overload a host, and do not start a second writer against a path, parent directory, or exclusive lock that another job already holds.

Parallelism is a privilege earned by passing every check in the Decision Procedure. It is never the default when a check is inconclusive. Inconclusive means Sequential.

---

## 2. Standing operating mode (binds every parallel job)

These rules bind whether a job is running alone or in a parallel set:

1. **Write-forward only.** Create, copy, move-into-new-destination, archive, upload, and log forward. Do not "undo," roll back, restore-over, or rewrite history to clean up a mistake. If a step is wrong, halt, leave the work in place, log the reason, and wait for an explicit next instruction.
2. **No-undo.** There is no implicit reverse of a copy, move, zip, or upload. "Put it back" is a new, separately approved write-forward action, never an automatic rewind.
3. **Maximum possible rigor.** Every start, pause, handoff, and completion must have a written reason, a verification result, and a recorded target path and host.
4. **Zero deletions without explicit post-verification approval.** Parallel jobs must not delete sources, intermediates, or "leftovers" when they finish. Deletion is never concurrent with the work that produced the candidate for deletion. It is a later, gated, sequential decision under SOP-Sequentialism, and only after verification has passed and Edgar has approved the specific deletion.
5. **Observers may watch; they may not write.** Status pages, GbotS1 Status Monitor, and other read-only lanes may run continuously alongside writers. They must not create, move, zip, upload, or delete files on any host.

---

## 3. When tasks MAY run concurrently

A set of tasks may run at the same time only when **all** of the following are true:

### 3.1 Disjoint filesystem target paths

- Each writer’s destination path, and any path it will modify, is disjoint from every other writer’s destination and modify set.
- "Disjoint" means no shared file, no shared directory, and no shared parent directory that one job will rewrite, re-pack, rename, or move.
- A read of a source tree may proceed in parallel with another job only when that source tree is not being written, moved, or deleted by the other job. If one job is still splitting, moving, or otherwise mutating a tree, a second job must not start reading that same tree for archive or upload.
- Reads of *already-verified, stable* source trees may proceed in parallel when the writers’ *targets* are disjoint (for example: three Mini source folders, already verified stable, streaming into three different Studio destination folders).

### 3.2 Separate hosts, when the work is host-local and the paths stay disjoint

- Jobs whose file operations run on different hosts (Mac Studio, Mac Mini, MacBook Air, Linux box) may run concurrently, provided they do not write the same shared volume, the same network destination (for example the same Google Drive folder being mutated by two uploaders), or the same exclusive local resource.
- AI inference runs in the cloud for all lanes. Host separation refers to where shell commands and file operations execute, not to where the model runs.
- Heavier writers (large archives, staging, uploads) should be placed on the host with adequate free disk and memory (typically the Mac Studio). Lighter or read-only work may be placed on the Air or Linux box. The Mac Mini is a constrained host and must pass the disk-floor check before any additional writer is started there.

### 3.3 Read-only observers alongside a writer

- A read-only observer (UI-status Page agent, GbotS1 Status Monitor, master sequencer coordination, logging that does not touch the job’s target paths) may run continuously while writers run.
- Observers must take **zero** write or delete locks on job paths. Status updates to a Grok Bot Library Page or a status chat are cloud-side and do not count as a filesystem write on a host.

### 3.4 Zero shared write/delete locks

- No two jobs may hold a write lock or a delete lock on the same path, the same parent tree, or the same exclusive resource (a single upload session to the same Drive destination, a single disk that is already under its floor, a single interactive browser sign-in that another job needs, or a single exclusive archive filename).
- A delete lock is always exclusive, and under this operating mode it is also postponed: no job in a parallel set may take a delete lock at all.

If any of 3.1–3.4 fails, the set is not eligible for parallelism. Apply SOP-Sequentialism.

---

## 4. Concurrency limits

| Limit | Rule |
| --- | --- |
| Real enforced cap | **4–6 concurrent active workstreams.** This is the hard practical ceiling in Grok Bot, set by app and coordination overhead, not by host GPU. Do not spawn past this cap. |
| Aspirational pool | **45** is the aspirational planning pool. It is not a permission to run 45 agents at once. GbotQ1 Queue Manager holds the overflow as a backed-up tail behind each active lane, so the next queued task can start the moment a workstream finishes and passes verification. |
| File-writer subcap | Inside the 4–6 cap, only jobs that have passed the Decision Procedure may be *writers*. Observers and the sequencer count toward the workstream cap if they are active, but they must never be used as an excuse to start a seventh writer. |
| Recommended host placement (lightweight / file jobs, not 1,000 cloud agents) | Mac Studio: heavier writers, typically up to 8–12 *host-local* lightweight OS jobs if ever used outside the Grok Bot workstream cap. Mac Mini: 3–4 only after the disk floor is restored. MacBook Air (8 GB): 1–2 light jobs. Linux box: 2–3. These host figures never raise the Grok Bot active-workstream cap above 4–6. |
| Queue behavior | When the cap is full, GbotQ1 appends work to the lane tail. Nothing starts from the tail until a running workstream completes, is verified, and the Decision Procedure is re-run. |

---

## 5. Decision Procedure — choosing Parallel vs Sequential

Run these checks **in order**. All five must pass for Parallel. The first failure selects Sequential. Record the pass/fail of each check and a written reason before any job in the set starts.

### Step A — Path-overlap check

1. List every path each candidate job will read, write, move, archive, upload from, or (later, and only with approval) delete.
2. Normalize to canonical absolute paths (resolve symlinks; include parent directories that will be rewritten).
3. If any write/move/delete set intersects another job’s read/write/move/delete set, or shares a parent directory that will be mutated, **FAIL → Sequential**.
4. If all write targets are disjoint and any shared reads are against verified-stable trees, **PASS**.

### Step B — Host-overlap check

1. Name the execution host for each job’s shell and file operations (Studio / Mini / Air / Linux box / cloud-only).
2. Same-host jobs may still be Parallel if Step A and Step C pass and the host has capacity under the disk-floor check. Same host alone is not a failure.
3. FAIL only when two jobs would contend for the same exclusive host resource: the same volume under its floor, the same exclusive upload client/session to the same destination, or a host that cannot accept another writer without starving a running job.
4. Cloud-only observers do not fail this check.

### Step C — Write/delete lock check

1. Enumerate write locks and delete locks already held, plus those the candidate jobs would take.
2. Any shared write lock → **FAIL → Sequential**.
3. Any delete lock in the candidate set → **FAIL → Sequential** (and the delete itself is forbidden until post-verification approval under SOP-Sequentialism).
4. If every writer’s lock set is exclusive and no delete locks are taken, **PASS**.

### Step D — Upstream verification-gate check

1. Identify every upstream gate the candidate jobs depend on (prior split, prior archive, prior upload, prior checksum, prior approval).
2. If any required gate is open, failed, or unverified, **FAIL → Sequential**. The downstream job stays queued until the gate closes with a passing verification and a written handoff reason.
3. If every upstream gate is closed and verified, **PASS**.

### Step E — Disk-floor check

1. Measure free disk on every host that will receive writes.
2. Apply host floors. The **Mac Mini floor is 5 GB free**. Do not start a new writer on the Mini if free space is at or below 5 GB, and do not stage large archives or Drive-for-Desktop caches on the Mini in any case.
3. Confirm the destination host has enough free space for the planned write plus a safety margin (do not fill a volume to the floor).
4. If the floor or safety margin would be breached, **FAIL → Sequential or re-place** the writer onto a host that passes (typically the Mac Studio). Do not proceed in parallel on the failing host.
5. If every destination host stays above its floor, **PASS**.

### Decision

- **All five PASS:** the set may run in Parallel, under the 4–6 workstream cap, with observers allowed, with zero deletions, and with a written start reason logged by the sequencer and queued to GbotS1.
- **Any FAIL, or any inconclusive check:** run Sequential under SOP-Sequentialism. Do not start the blocked job. Log the failed check and the reason.

Re-run this entire procedure before releasing a queued tail item, not only at the original planning time.

---

## 6. Explicit examples

### 6.1 Eligible for Parallel (disjoint targets onto the Studio)

After the Publishing split has **completed and been verified**, the following three jobs may run concurrently because their *target* paths are disjoint, their source trees are then stable, they take no delete locks, and they write onto the Mac Studio (which has adequate free disk), not onto the Mac Mini:

| Job | Source (read, Mini, stable after the split gate) | Target (write, Studio, disjoint) |
| --- | --- | --- |
| Job A — Gallery staging / Drive upload | `aphorisms real extras` (the verified ~44 GB extras tree). The 130 MB minimal publishing folder on the Mini stays untouched. | A distinct Studio staging directory, then Google Drive. No Mini delete. |
| Job B — Workbench zip | `04 Workbench` (~36.17 GB) | A distinct Studio archive path, not inside the Gallery staging directory and not inside the AGNG2 archive directory. |
| Job C — AGNG2 quarantine archive | Verified stale `ag-ng-2` (or equivalent AGNG2) folders | A distinct Studio quarantine archive plus a written audit log of every quarantined path and retrieval location. |

These three share no write/delete lock. The status Page and GbotS1 may observe throughout. Originals on the Mini are **not** deleted when the parallel set finishes.

### 6.2 Not eligible for Parallel (must be Sequential)

- Starting the Gallery archive/upload of `aphorisms real extras` **while** the Publishing split is still moving or verifying that tree, or its parent. The upstream verification gate is open, and the paths overlap. SOP-Sequentialism applies: the split must complete and verify first.
- Two writers targeting the same Studio folder, the same zip name, or the same Drive destination directory.
- A delete-after-upload of Mini originals running at the same time as the upload, or at the same time as any other job that still needs those originals. Deletion waits for verified upload **and** explicit approval.
- A new large writer on the Mac Mini when free disk is at or below the 5 GB floor (the Mini has been in this condition; staging and zipping belong on the Studio).

### 6.3 Observers are always eligible alongside writers

The master sequencer, the UI-status Page agent, and GbotS1 Status Monitor may run continuously during the example in 6.1. They update cloud-side status only and never modify host files.

---

## 7. Required log at every parallel start or handoff

Before a parallel set starts, and at every later handoff, the sequencer must write:

- date and time in America/Detroit
- the jobs in the set, their hosts, and their target paths
- the pass result of Steps A–E and a one-sentence reason for allowing (or refusing) parallelism
- confirmation that no deletions are included
- the current count of active workstreams versus the 4–6 cap
- the GbotQ1 tail items waiting behind each lane

Deliver that record to GbotS1 Status Monitor. Do not use status logging as a reason to spam the main chat.

---

## 8. Halt rule

If any running job in a parallel set fails verification, **halt the failed job immediately**, do not start its tail item, and re-evaluate whether the remaining jobs still pass Steps A–E (a failed writer may have left a tree unstable). Do not delete anything to "clean up." Leave all files in place, log the failure, and wait for instruction. If the failure means an upstream gate has reopened, halt dependents as well under SOP-Sequentialism.

---

*End of SOP-Parallelism. Effective 2026-12-02. Companion: SOP-Sequentialism.*

---

## Standing Git-Tree Update Rule (Effective 2026-12-02)

**Authority.** This is a standing rule from Edgar de la Cruz, given 2026-12-02. It applies equally under SOP-Parallelism and SOP-Sequentialism. Where an older entry conflicts with it, this newer dated entry wins.

**The rule.** Every prompt or significant action must update the git tree inside `~/Desktop/GbotAR0` on the Mac Mini (`/Users/edgardelacruz/Desktop/GbotAR0`), **including any sub-apps nested underneath it**. The change must be **committed with a clear message summarizing what changed** and **pushed to GitHub through the existing GitHub connection** (the `gh` login on the Mini for `de0la0cruz`, remote `origin` = `https://github.com/de0la0cruz/GbotAR0.git`).

### Non-negotiable constraints

1. **Zero deletions.** Committing never justifies removing, moving, or overwriting a file. Do not run `git clean`, `git reset --hard`, `git checkout -- <path>`, `git rm`, or `git stash drop`. Do not delete the existing 5.09 GiB `.git/objects/pack/tmp_pack_*` leftover; report it and wait for Edgar's instruction.
2. **Never force-push.** No `--force`, `--force-with-lease`, or `+refspec` pushes, and no history rewrites (`rebase` of pushed commits, `commit --amend` of pushed commits, `filter-branch`). A rejected push is a halt condition, not a puzzle: fetch, integrate with a normal merge or a fast-forward, or stop and report.
3. **Write-forward only.** History only grows. A correction is a new commit.
4. **No secrets, no bulk media.** Never commit tokens, bearer files, `.env`, or credentials. Never copy media into the repo. The 44 GB `aphorisms real extras` set and other media, caches, zips and backups stay out of git and out of `~/Desktop/GbotAR0`. The repo holds only the skeleton: runnable app, scripts, docs, ledgers, instructions, SOPs, and the chat archive `.md`.
5. **Disk floor.** The Mac Mini has about 1.8 GiB free, below the 5 GB floor. Before any git operation that writes objects, check `df -h ~`. If free space is under 1 GiB, halt and report. Do not stage or archive large files on the Mini.
6. **Publishing skeleton is referenced, not copied.** The 130 MB runnable skeleton lives at `~/Desktop/07 Gallery/Publishing/publishing`. The repo carries only a pointer document, `PUBLISHING-SKELETON-POINTER.md`.

### What counts as "every prompt or significant action"

- Any new instruction from Edgar that changes a rule, SOP, plan, lane, or the chat archive.
- Any lane start, gate pass, handoff, completion, or failure that changes files under `~/Desktop/GbotAR0` or its sub-apps.
- Any new or edited SOP, ledger, script, runbook, or instruction file.
- Read-only observer updates (status Pages, GbotS1 posts) do not change files, so they do not need a commit. They must still be named in the next commit message if they reflect a decision.

### Procedure (every time)

1. **Inspect first (read-only):** `git status --short`, `git remote -v`, `git log --oneline -3`, `df -h ~`.
2. **Fetch:** `git fetch origin`. Compare `HEAD` with `origin/main`.
3. **Stage by explicit path.** Do not use `git add -A` in a tree that has unrelated local modifications or is behind `origin/main`. Name the files that belong to this prompt or action. Sub-app directories under `~/Desktop/GbotAR0` are part of the tree and are staged by path like any other.
4. **Commit** with a message of this form:
   `<type>: <what changed> (<YYYY-MM-DD HH:MM America/Detroit>, <prompt or lane id>)`
   Example: `docs: add Standing Git-Tree Update Rule to both SOPs (2026-12-02 09:30 ET, GbotAR0 SOP job)`.
5. **Integrate without force.** If `origin/main` is ahead, integrate by a normal merge or a fast-forward. If the working tree has unrelated local modifications that overlap the incoming change, do not stash-drop or discard them. Build the commit on top of `origin/main` in a separate `git worktree` outside `~/Desktop/GbotAR0` (for example `~/.gbotar0-worktrees/push`), then push that commit.
6. **Push** with a plain `git push origin <branch>:main`. Never add a force flag.
7. **Verify:** compare `git rev-parse HEAD` with `git ls-remote origin refs/heads/main`. Record the commit hash, the remote URL, and the push result in the GbotS1 Status Monitor log.

### Parallelism and sequencing implications

- **Under SOP-Parallelism:** git writes to `~/Desktop/GbotAR0/.git` are a single shared target path. Only one git writer may run at a time. Other lanes may run in parallel with it only if they do not touch `~/Desktop/GbotAR0` or its `.git`. Lane work on the Studio, the Air, the Linux box, and Google Drive is disjoint from it.
- **Under SOP-Sequentialism:** the commit and push run **after** the action's own verification gate passes and **before** the next dependent step starts. A failed verification means no commit of the result as complete. Commit a failure note instead, if the failure itself needs a record. A delete-after-upload step still needs its upload verification first. The commit never replaces that verification.
- **Queue tail:** GbotQ1 Queue Manager keeps "git commit and push for this prompt" as a standing tail item behind every lane that changes files under `~/Desktop/GbotAR0`.

### Failure handling

If the commit, fetch, merge, or push fails: stop, change nothing else, leave every file in place, log the exact error to GbotS1 Status Monitor, and wait for Edgar. Do not retry through a different route or with a force flag.

*End of Standing Git-Tree Update Rule. Effective 2026-12-02.*

---

## SOP-WorkStealing (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02. It companions SOP-Parallelism and SOP-Sequentialism. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, zero deletions, maximum rigor.

### Rule

When an agent has a long task tail and another agent is idle or free, agents are permitted to **steal work from each other** so that all agents stay continuously busy with no idle time. Stealing never overrides the **4–6 active workstream cap** (45 remains the aspirational pool only) and never overrides **single-writer sequencing for file-moving jobs**. GbotQ1 · Queue Manager never invents a job to keep an agent busy. It only moves a task that already exists in a tail.

### Verification gate (before taking a stolen task)

The stealing agent must verify that the stolen task's **target path does not conflict with its own current work**. That means:

1. List the stealing agent's current target paths (reads and writes) and host.
2. List the stolen task's target paths and host.
3. Refuse the steal if the stolen task writes to a path the stealing agent is reading or writing, if any path is an ancestor or descendant of another, or if it would put a second writer on any path. That includes `~/Desktop/GbotAR0/.git`, which has one writer at a time under the Standing Git-Tree Update Rule.
4. Refuse the steal if the task sits behind an unpassed verification gate (SOP-Sequentialism), or if it is a delete-after-upload step whose upload has not been verified.
5. Refuse the steal if it would make the active count exceed the cap, or if it needs a host condition that is not met (for example a new large writer on the Mac Mini while free disk is at or below the 5 GB floor).
6. Read-only tasks may be stolen freely if they pass steps 3 and 5. A task is stolen only if it is unstarted. Never take a task from the middle of a run.

If any check fails, the steal does not happen. Leave the task where it is, record the refusal and its reason, and try the next tail item.

### Logging gate (every steal)

Every steal must be logged in **GbotQ1 · Queue Manager** before the stolen task starts. Each entry carries:

- task name
- source agent
- destination agent
- date and time in America/Detroit
- target paths and host
- the result of the verification gate, and the active workstream count against the 4–6 cap

A steal with no log entry is void. Stop the task, log it, and then restart under the SOP. Deliver a copy of each entry to GbotS1 Status Monitor, not to the main chat. Refused steals are logged the same way, with the reason.

### Interaction with the other SOPs

- **SOP-Parallelism:** a stolen task is a new job joining a parallel set, so Steps A–E are run again with the stealing agent's current work included.
- **SOP-Sequentialism:** a stolen task keeps its place in the order. Stealing moves who does the task, never the order or its gates. File-moving jobs keep one writer per target path.
- **Standing Git-Tree Update Rule:** each steal that changes files under `~/Desktop/GbotAR0` is a significant action and is committed and pushed by explicit path, with no force.
- **Halt rule:** if a stolen task fails verification, halt it, do not start its dependents, delete nothing, log it in GbotQ1 and GbotS1, and wait for instruction.

*End of SOP-WorkStealing. Effective 2026-12-02. Standalone copy: SOP-WorkStealing.md.*
