# SOP: Host-neutral tracked files (four-host Git)

Owner decision: Edgar de la Cruz, 2026-12-04 12:43 PM ET. Write-forward: this file is added, nothing is deleted or overwritten.
Status words: never GREEN or LIVE. A host that misses its heartbeat is ASLEEP and still counts against LIVE.

## Why
The Claude Code hook used to rewrite about two dozen tracked `claude-backend.json` pointer files on every tool call,
each time with the writing host's absolute folder paths, host name and timestamps. With four hosts (Studio, Mini, Air, box)
committing on a schedule, each host kept replacing the others' version, which caused churn and merge conflicts.

## The rule
1. **Scheduled commit of hook-written files runs from the Mac Studio only.** `apps/claude-backend-bridge/scheduled-snapshot.sh`
   exits on any host whose short host name does not contain "Studio". Mini, Air and box never commit `claude-backend.json`.
   Keep it Studio-only until the fixes below are verified on every host; widening it is Edgar's call.
2. **Tracked files stay host-neutral.** A tracked file written by a hook or script holds relative paths only:
   no host name, no absolute `/Users/...` or `/workspace/...` path, no timestamp, no "last action".
3. **Live per-event records go only to the bridge activity feed** (`00-Olympus/bridge/claude-actions.jsonl`) and the
   per-host state file. Never into a tracked pointer.
4. **Each host's own copy lives in an untracked sibling file**, e.g. `state/claude-backend.<host>.json`
   (git-ignored by `state/` in the root `.gitignore` and by `.git/info/exclude`). Absolute paths, host name and times belong there.
5. **Rewrite only on a real content change.** Build the normalized content, compare it to the file on disk,
   and skip the write when identical (no mtime bump, no diff, nothing to commit).
6. Pulling hosts fast-forward only (`git merge --ff-only origin/main`); no force push, no history rewrite, zero deletions.

## Where it is implemented
- `apps/claude-backend-bridge/claude_bridge.py` (pointer schema `gbotar0.claude-backend-pointer/v2`,
  `write_app_pointers()` compare-before-write, `write_host_state()` per-host untracked state) - commit `c7acaffd`, 2026-12-03 9:59 PM ET.
- `apps/claude-backend-bridge/scheduled-snapshot.sh` (Studio-only guard) and `SCHEDULED-SNAPSHOT.md`.
- One-time normalization of the tracked pointers to v2: commit `06ed58a8` (Studio, 2026-12-03 10:00 PM ET).

## Checklist for any new hook, script or app
- [ ] Does it write a tracked file? Then: relative paths, no host, no time; compare before write.
- [ ] Per-host / per-event data goes to the bridge feed or an untracked `*.<host>.json` sibling that is git-ignored.
- [ ] Only the Studio commits it on a schedule.
- [ ] Run the hook several times on two hosts: `git status` must stay clean and the file hash/mtime unchanged.

## Open items (not yet decided)
- The bridge feed `00-Olympus/bridge/claude-actions.jsonl` and `apps/claude-backend-bridge/ledger/cosmos_chain.jsonl`
  are still tracked and get appended locally on every host (host name and absolute cwd included); no scheduled job commits
  them. Each host's ledger forks after height 1. Untracking them needs `git rm --cached`, which is an index removal and needs
  Edgar's explicit yes; the alternative is a per-host ledger file name.
- Copies of this SOP into each app and sub-app folder are HELD until the file copy into Edgar's AI Applications finishes
  on each host (queue order: copy and sweep first, then the SOP copy).

## Update 2026-12-04 12:55 PM ET (Edgar: "just fix it")
- The open item above is closed: `00-Olympus/bridge/claude-actions.jsonl` and `apps/claude-backend-bridge/ledger/cosmos_chain.jsonl`
  are no longer tracked (`git rm --cached`; every host keeps its own copy on disk) and are listed in `.gitignore`, together with `*.local.*.json`.
  Reason: the Studio's side-branch auto-sync was committing them every few minutes with host names, absolute paths and times.
- Scheduled commit jobs `com.edgar.gitmesh.sync` and `com.edgar.autocommit.all` are booted out and disabled on the Mac Mini and
  MacBook Air (plists kept, backups `*.plist.disabled-20261204` beside them). Only the Studio's scheduled commit runs.
  Re-enable (Edgar's call only): `launchctl enable gui/$(id -u)/<label> && launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/<label>.plist`.
- Before a host fast-forwards past this change it runs `git rm --cached` on the same two paths, so the merge never removes its local copy.
