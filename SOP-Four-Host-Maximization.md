# SOP-Four-Host-Maximization

Version: 1.0 · Date: 2026-12-02 (America/Detroit) · Owner: Edgar de la Cruz
Applies to: every Grok Bot agent, lane, and sub-app working inside `GbotAR0`.
Companions: `SOP-Parallelism.md`, `SOP-Sequentialism.md`,
`GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md`.

## 1. Purpose
Use all four hosts at once, connected on the backend, so no host idles and no
work is duplicated. `GbotAR0` is one logical folder that is mirrored live
across the hosts — never hand-copied.

## 2. Hosts (verified 2026-12-02)
| Host | Hardware | RAM | Free disk | Role in GbotAR0 |
| --- | --- | --- | --- | --- |
| Mac Studio | Apple M5 Ultra (30 CPU / 64 GPU) | 96 GiB | 816 GiB | CANONICAL. Heavy archiving, staging, browser platform checks. |
| Linux box | 8 vCPU, no GPU | 15 GiB | 42 GiB (`/workspace`) | CANONICAL. Scripting, SOP mirror, light text work, git. |
| Mac Mini | Apple M4 Pro (12 CPU / 16 GPU) | 24 GiB | 1.6 GiB (below 5 GB floor) | MIRROR. Live panes, RSS handling, source of offload jobs. |
| MacBook Air | Apple M1 (8 CPU / 8 GPU) | 8 GiB | 29 GiB | MIRROR. Light work and backup. |

Constraint: the Mini has almost no free disk. Never stage, buffer, or create
temp archives on the Mini. Stream off it (SSH, once approved) or work on the
Studio. Never write large files to the Mini or the Air.

## 3. Real-time mirror topology (not ad-hoc copies)
- Canonical `GbotAR0` lives on Mac Studio (`~/Desktop/GbotAR0`) and the Linux
  box (`/workspace/GbotAR0`). The two canonicals hold identical content.
- Mac Mini (`~/Desktop/GbotAR0`) and MacBook Air are mirrors. A change to either
  canonical must propagate to the mirrors in real time. A mirror is a live
  replica, not a snapshot.
- Mirrors are read-mostly. Edit canonical, never a mirror. A change made on a
  mirror is a conflict to surface, not a silent overwrite.
- Propagation is by a live sync channel (file watcher plus sync, or git
  fetch/pull on change). Until it is set up, the interim rule is: write both
  canonicals identically, verify with sha256, then update the mirrors. Label
  the gap in `GbotS1` instead of calling it "mirrored".
- Every sync is verified by sha256 on both ends. Mismatch halts the lane.
- Zero deletions. Sync never removes files on a host without owner approval.
- Git (GitHub through the existing connection) is the durable history. Pull
  before push. If the remote is ahead (the Mini has 2 remote commits), pull
  first. Rotate any leaked secret before pushing; never commit one.

## 4. Backend-connected execution
- AI runs in the cloud; shell and file operations run on the host that owns the
  data. Place each job on the host where its inputs live or where disk is free.
- Studio: archives, zips, staging, Chrome-based checks (Drive upload, podcast
  platform checks).
- Linux box: scripts, verification, hashing, SOP and doc authoring, git.
- Mini: RSS feed handling and live panes only; source of streamed offloads.
- Air: light work and backup targets within its 29 GiB.
- Mini-to-Studio streaming needs the Mini's SSH public key authorized on the
  Studio. That is a pending owner approval; do not self-authorize.
- Large data goes host-to-host (stream, no temp copy) or Studio-to-Drive. The
  Google Drive connector caps at about 750 KB per call; use it only for small
  files.

## 5. Concurrency
- Active workstream cap: 4–6 at once. The platform cannot honestly run more.
- 45 is the aspirational pool, held as queued tails by `GbotQ1 · Queue Manager`.
  Items move from the pool into the 4–6 active slots as slots free up, so no
  agent idles.
- Disjoint paths or hosts, and read-only observers, run in parallel
  (`SOP-Parallelism`). Overlapping paths, verification gates, and
  delete-after-upload dependencies run in strict write-forward order
  (`SOP-Sequentialism`). Halt on a failed verification.
- Google Drive offload budget: 70 GB total (Lane A 44 GB plus 26 GB headroom).

## 6. Per-prompt governance rule
Every prompt or significant action must:
1. Discern which part of the app it touches — which sub-app under
   `GbotAR0/apps/`, which lane, which host.
2. Update the matching artifacts, and only those that changed:
   a. the `GbotAR0` git tree (commit with a message summarizing the change; push
      to GitHub),
   b. the master task list,
   c. the SOPs (`SOP-Parallelism`, `SOP-Sequentialism`, this SOP),
   d. the modus operandi / standing-instruction archive.
3. Record the result in `GbotS1 · Status Monitor` and queue the next tail in
   `GbotQ1 · Queue Manager`.
4. Verify by sha256 on every host holding a canonical copy.

## 7. Lanes (status as of 2026-12-02)
- A · Gallery Drive upload, 44 GB, via Studio Chrome.
- B · Workbench zip to Studio, 36.17 GiB.
- C · AGNG2 quarantine with audit log.
- D · Four-host cleanup within the 70 GB Drive budget.
- E · Podcast (Weekly AI Updates) multi-platform verification.
Streaming for A–D is gated on the Mini-to-Studio SSH key approval.

## 8. Hard rules
- Zero deletions without explicit owner approval.
- No secrets in git or in chat. Inventory counts only (32 leaked tokens and 62
  private keys in old ag-ng-2 snapshots are to be rotated).
- Irreversible or externally visible actions need explicit owner approval.
- AGNG posts publish only as videos.
