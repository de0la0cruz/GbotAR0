# SOP-Sequentialism

**Standing Standard Operating Procedure for GbotAR0, GbotQ1 Queue Manager, GbotS1 Status Monitor, the master sequencer, and every host lane across the Mac Studio, Mac Mini, MacBook Air, and Linux box.**

| Field | Value |
| --- | --- |
| Document | SOP-Sequentialism |
| Effective date | 2026-12-02 (America/Detroit) |
| Authority | Standing operating instruction for GbotAR0 and all companion lanes named above |
| Companion SOP | SOP-Parallelism (same effective date; apply both as one decision system) |
| Conflict rule | When instructions conflict, the newest dated entry wins |
| Operating mode | Write-forward only. No-undo. Maximum possible rigor. Zero deletions without explicit post-verification approval. A written reason is required at every handoff. |

This file is authoritative operating instruction, not mere reference. If a later dated entry in a standing memory or archive file amends this SOP, that newer dated entry wins. Until then, this document governs when work must run strictly in order, how verification gates close, and when everything must halt.

---

## 1. Purpose

This SOP defines when tasks **must** run strictly in order, the write-forward gating protocol, and the step-by-step decision procedure for choosing Sequential versus Parallel. It exists so no second writer starts on a path that is still changing, so no upload or archive begins before its upstream split is verified, and so no deletion is even proposed until the copy, archive, or upload that would justify it has been verified and explicitly approved.

Sequentialism is the default whenever a Parallel check in SOP-Parallelism fails or is inconclusive.

---

## 2. Standing operating mode (binds every sequential job)

These rules bind at every gate, not only at the start of a sequence:

1. **Write-forward only.** Advance by creating new destinations, verified copies, archives, uploads, and written logs. Do not unwind a prior step, restore-over a destination, or "put it back" as an implicit rollback. A corrective action, if required, is a new write-forward step with its own approval and verification.
2. **No-undo.** There is no automatic reverse of a move, split, zip, or upload. Halt leaves the tree as it stands.
3. **Maximum possible rigor.** Byte counts, checksums (when used), exit state, path lists, and a written handoff reason are part of the work, not optional commentary after the work.
4. **Zero deletions without explicit post-verification approval.** A deletion is never "the last step of the same job." It is a later, separately gated action. The sequencer must not infer approval from "once it's uploaded you can delete it." Approval must name the specific paths and must come after verification has already passed.
5. **One exclusive writer at a time on a contended path or lock.** Other work may continue only if SOP-Parallelism’s Decision Procedure independently allows it on disjoint paths and resources.

---

## 3. When tasks MUST run strictly in order

A set of tasks must run one after another, with a closed verification gate between them, when **any** of the following is true:

### 3.1 Writes, moves, or deletes on the same path or parent directory

- Two jobs would write, move, rename, split, or delete the same file, the same directory, or a parent directory that either job will mutate.
- A downstream job needs to read a tree that an upstream job is still splitting, moving, or verifying.
- Example shape: a publishing split that reorganizes a tree must finish and verify before any archive or upload reads that tree or its extras folder.

### 3.2 Verification gates between steps

- The downstream job is defined to start only after the upstream job has completed **and** passed verification (byte counts, checksums where applicable, exit state, manifest completeness).
- "The first job has started" or "the first job looks done" is not a closed gate. Only a recorded passing verification closes it.
- The master sequencer pauses at the gate, verifies, logs the reason for the handoff, and only then releases the next job.

### 3.3 Delete-after-upload (or delete-after-archive) dependencies

- Any plan that would remove Mini (or other host) originals after a copy, zip, staging, or Drive upload is strictly sequential:
  1. Produce the archive or upload.
  2. Verify it (bytes, checksums / manifest, destination presence, exit state).
  3. Log the verification and wait.
  4. Obtain explicit approval naming the paths to delete.
  5. Only then, as a separate job, perform the deletion.
- Steps 1–4 must never overlap with step 5. Steps 1–2 must never overlap with a second writer on the same source or destination.

### 3.4 Shared exclusive resource locks

- Two jobs need the same exclusive lock: the same write target, the same archive filename, the same Google Drive destination being mutated, the same interactive sign-in session, or the same host volume that cannot accept a second writer under the disk floor.
- Exclusive locks are released only after the holding job completes **and** verifies, or after a documented halt that leaves the lock clearly recorded so no successor starts in ignorance of the failure.

If none of 3.1–3.4 apply and SOP-Parallelism’s five checks all pass, the jobs may run concurrently under SOP-Parallelism.

---

## 4. Write-forward gating protocol

This protocol is mandatory at every handoff in a required sequence. It is also mandatory before any queued tail item from GbotQ1 is allowed to start on a path that had an upstream gate.

### Gate 0 — Pre-start hold

- Do not start job N+1 while job N is running, unverified, or failed, if this SOP requires order.
- Confirm the target host, the exact paths, the disk floor, and that the job will not delete anything.
- Log why the sequence is this order (one written reason).

### Gate 1 — Run only the current job to completion

- A single exclusive writer holds the contended path or lock.
- Observers (status Page, GbotS1, sequencer coordination) may watch and must not modify files.
- On unexpected error, go to the Halt rule immediately. Do not skip ahead. Do not start a cleanup delete.

### Gate 2 — Pause and verify

Pause. Do not start the successor. Verify at least:

1. **Exit state** — the job ended with a successful, expected exit condition (no partial copy presented as complete).
2. **Byte counts** — source and destination counts match the plan (file counts and byte totals as applicable). For a split, each resulting tree matches the manifest; nothing was dropped, and nothing was deleted.
3. **Checksums** — where files are copied or archived, compare sha256 (or an equivalent recorded digest) or a manifest of digests. A typo-level "looks the same size" is not enough when a digest can be computed.
4. **Path and retrieval record** — destinations exist at the logged paths; for quarantine or offload, the audit log lists every path and where it can be retrieved.
5. **No unapproved deletion** — confirm the job did not delete sources or intermediates.

### Gate 3 — Log the written reason for the handoff

The sequencer must write, and deliver to GbotS1:

- date and time in America/Detroit
- job that just closed, host, paths, byte counts, checksums or manifest reference, exit state
- the explicit reason the next job is now allowed (or why the sequence remains held)
- confirmation that deletions remain forbidden until a later approval

### Gate 4 — Release or hold

- If verification **passes**, release job N+1 (or re-run SOP-Parallelism if several successors now have closed gates and disjoint targets).
- If verification **fails**, apply the Halt rule. Do not release N+1.

### Gate 5 — Delete-after-* is a later gate, never this gate

Closing an archive or upload gate does **not** open a deletion gate. Deletion requires a passing verification **plus** a later explicit approval of named paths.

---

## 5. Halt rule

If any verification fails, or if a running sequential job errors in a way that leaves counts, checksums, or exit state untrustworthy:

1. **HALT EVERYTHING** that depends on the failed gate — the successor, any tail item behind it, and any parallel job whose path-overlap or upstream-gate check would now fail.
2. Jobs that are truly independent under SOP-Parallelism (disjoint paths, no shared lock, no dependency on the failed gate) may be paused for safety review; if they were already running and still pass a fresh Decision Procedure, they may be allowed to finish, but no *new* job starts until the failure is logged.
3. **Do not delete, rewind, or overwrite** to make the tree look clean.
4. Leave all files in place. Log the failed check, the paths, the expected versus actual counts or checksums, and the reason for the halt.
5. Wait for an explicit next instruction from Edgar. The sequencer does not invent a recovery rewrite.

When in doubt, halt.

---

## 6. Decision Procedure — choosing Sequential vs Parallel

Run these checks **in order**. The first yes selects Sequential. All answers no (and SOP-Parallelism Steps A–E also passing) is required to choose Parallel. Record the answer to each question and a written reason before starting.

### Step 1 — Same-path or same-parent write/move/delete?

Will any two candidate jobs write, move, split, rename, or delete the same path or a shared parent directory, or will a downstream job read a tree the upstream job is still mutating?

- **Yes → Sequential.** The upstream job must complete and verify first.
- **No → continue.**

### Step 2 — Is there an open verification gate between them?

Does the plan, an earlier SOP, or a sequencer order require job N to be complete and verified before job N+1 starts (split before archive, archive/upload before any deletion approval, quota/sign-in check before a large upload, and so on)?

- **Yes, and the gate is open, failed, or unverified → Sequential (hold).**
- **Yes, and the gate is already closed and verified → continue** (the dependency is satisfied; later checks still apply).
- **No such gate → continue.**

### Step 3 — Is there a delete-after-upload or delete-after-archive dependency?

Would any job remove originals or intermediates because another job copied, zipped, staged, or uploaded them?

- **Yes → Sequential**, and the delete remains blocked until verification **and** explicit approval. Never fold the delete into the uploader or zipper.
- **No → continue.**

### Step 4 — Is there a shared exclusive resource lock?

Do the jobs contend for the same destination folder, archive name, Drive destination, sign-in session, or a host volume that cannot accept another writer under its floor (Mac Mini floor: **5 GB free**)?

- **Yes → Sequential** (or re-place one job onto a host and path that removes the contention, then re-run both SOPs from the top).
- **No → continue.**

### Step 5 — Cross-check SOP-Parallelism

Run SOP-Parallelism Steps A–E (path-overlap, host-overlap, write/delete lock, upstream verification-gate, disk-floor).

- **Any FAIL or inconclusive → Sequential.**
- **All PASS, and Steps 1–4 above were no (or gates already closed) → Parallel is allowed**, under the 4–6 active workstream cap, with zero deletions, and with a written reason logged to GbotS1.

Re-run this procedure at every gate and before releasing any GbotQ1 tail item. Do not reuse an earlier "we already decided these can be parallel" once a path, host, lock, or gate has changed.

---

## 7. Explicit examples

### 7.1 Publishing split must complete and verify before Gallery archive/upload

**Required order:**

1. **Step 1 — Publishing split** on the Mac Mini: produce the runnable publishing folder (~130 MB, full Aphorism Reel app, scripts, docs, and ledgers) and the `aphorisms real extras` tree (~44 GB media and extra folders), with a full move manifest. Zero deletions.
2. **Gate — pause and verify** byte for byte (counts, manifest completeness, exit state). Log the handoff reason. If verification fails, halt everything that depends on this split.
3. **Only after that gate closes**, the Gallery job may export `aphorisms real extras` from the Mini, staging on the Mac Studio and uploading to Google Drive, while the 130 MB publishing folder remains untouched on the Mini.
4. Originals on the Mini stay in place until a later, separate deletion approval, which itself requires a verified upload.

**Why sequential at the first handoff:** the Gallery job reads a tree that the split writes and reorganizes. Starting both at once would be a same-path / open-gate violation.

### 7.2 Archive or upload must verify before any deletion approval

**Required order:**

1. Stage and upload (or archive) to the approved destination (Studio staging, then Google Drive, or a Studio archive path).
2. Verify destination presence, byte counts, checksums or manifest, and exit state. Do not delete anything at this step.
3. Log the verification. Hold at the deletion gate.
4. If and only if Edgar explicitly approves named paths after that verification, run a separate deletion job.
5. If verification fails, halt. No deletion is requested or performed.

**Why sequential:** delete-after-upload is a hard dependency. Parallelism does not apply to the delete, and the delete is forbidden without post-verification approval.

### 7.3 After the split gate is closed, disjoint successors may become parallel

Once example 7.1’s gate is closed, Job A (Gallery / `aphorisms real extras` → Studio / Drive), Job B (`04 Workbench` zip on the Studio), and Job C (AGNG2 / `ag-ng-2` quarantine archive on the Studio, with an audit log) may be reconsidered under SOP-Parallelism, because their *targets* are disjoint and the upstream split gate is closed. That permission is granted by SOP-Parallelism, not by skipping this SOP. Each of those jobs still ends at a verification gate, and none of them includes deletion.

### 7.4 Same-parent or same-archive contention stays sequential

Two zips writing into the same Studio folder under the same filename, or two uploads mutating the same Drive folder, remain sequential even after unrelated gates have closed. Exclusive lock first, verify, then the next writer.

---

## 8. Required log at every sequential gate

The sequencer must write, and deliver to GbotS1 Status Monitor:

- date and time in America/Detroit
- current position in the enforced sequence (completed, at-gate, running, queued, paused, halted)
- paths, hosts, byte counts, checksums or manifest reference, exit state
- the written reason the handoff is released, held, or halted
- confirmation that no unapproved deletions occurred or were started
- GbotQ1 tail items that remain blocked on this gate

Do not start the next file-moving, zipping, uploading, or deleting task until this log exists and verification has passed.

---

## 9. Relationship to the workstream cap and queue

Sequential order and the 4–6 active workstream cap are separate controls. A required sequence uses one writer on the contended path even if spare workstream slots exist. GbotQ1 may hold many tail items (the aspirational pool of 45 is planning capacity, not a run cap), but it must not release a tail item that is still behind an open or failed gate.

---

*End of SOP-Sequentialism. Effective 2026-12-02. Companion: SOP-Parallelism.*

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
