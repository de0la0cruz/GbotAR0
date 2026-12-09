# SOP: launching a Grok TUI terminal (all bots) — per Edgar, 2026-12-04 18:05 ET

Every Grok TUI must start by (A) RESUMING the session for its working folder, or (B) in a NEW WORKTREE of the repo it works on — and only then receive its prompt. Uncommitted; written by GbotAR0.


## Why the 2:23 PM / 3:30 PM / 5:41 PM windows failed
1. `exec grok --cwd <lane folder> ... "<prompt>"` into a folder that was never trusted -> TUI stops at
   "Do you trust the contents of this directory?" and the prompt is never delivered (37 of 40 windows).
2. `--add-dir <dir>` -> "Session creation failed: additionalDirectories is not supported: a session works only
   in its cwd" (apply 10-grants, inbox 10 once their folder had been trusted). The TUI then offers only
   "Resume session (ctrl+r) / New worktree (ctrl+w)" — i.e. the two correct ways to start.
3. Lane folders (~/Desktop/grok-*-2026-12-04/lanes/*) are not in any git repo, so no worktree was possible.

## The correct way (pick ONE of A/B, then give the prompt)
A. RESUME the session tied to the work (keeps history):
   cd <repo or worktree>; ~/.grok/bin/grok --cwd <same> --resume <SESSION_ID> [--fork-session] "<follow-up prompt>"
   - `grok sessions list` (this folder) / `grok sessions list --all` to find IDs; `-c` = most recent in cwd.
   - Use `--fork-session` when the old window is still open on that session, so two TUIs never share one ID.
B. NEW WORKTREE of the repo the task belongs to (never work in main):
   cd ~/Desktop/<Repo>; ~/.grok/bin/grok -w <name> --worktree-ref main --permission-mode <mode> "<prompt>"
   or, to control the branch name:  grok worktree create <name> --ref main   (-> ~/.grok/worktrees/desktop-<repo>/<name>)
                                    git -C <that path> switch -c <name>
                                    grok --cwd <that path> --permission-mode <mode> "<prompt>"
   (grok worktrees are standalone forks; main in ~/Desktop/<Repo> is never touched.)
Rules for both:
- Never use `--add-dir`. If the lane must write files outside the worktree, allow exactly that folder:
  `--allow "Write(<folder>/**)" --allow "Edit(<folder>/**)"` (tested: works; without it every outside write needs approval).
- The repo must be trusted once (GbotAR0 trusted 2026-12-04 18:15 ET; worktrees inherit it). A launcher must
  never leave a TUI sitting on the trust screen: check the window ~15 s after launch.
- Keep the lane's original --permission-mode (acceptEdits): Bash/MCP calls still ask for approval; nobody but
  Edgar should pick "always-approve".
- Verify the new TUI shows the worktree banner (⎇ <branch> worktree ...) and has started on the prompt before
  ending the old window. End old TUIs only by their recorded pid / their own window.
- Max 6 writing TUIs at once (GbotQ1 cap).

## Folder -> repo map used
AGNG2 = ~/Desktop/openai-codex-execution-prompt-ag-ng-2 · Chaucer = ~/Desktop/Chaucer · GbotAR0 = ~/Desktop/GbotAR0
GbotE1 email / quiz / apply lanes -> GbotAR0 (apps/email-calendar-ops), branches e1-lane-<group>-<NN>.

## Tooling here
Reference tooling: ~/agent-scratch/grok-reopen-2026-12-04/relaunch.py <group> <lane> [session]  (PREPARE=1 = make worktree+branch+launcher only)
~/agent-scratch/grok-reopen-2026-12-04/run-next.py N  — launch next N from queue.txt, verify, then SIGTERM the matching old 2026-12-04 TUI pid.
