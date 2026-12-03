# SOP-GitArchitecture (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02. Sibling of SOP-WorkStealing; companions SOP-Parallelism, SOP-Sequentialism, SOP-Four-Host-Maximization. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, zero deletions.

## 1. Architecture: two separate repos, one rhizomic hub

| Tree | GitHub repo (remote `origin`) | Role |
|---|---|---|
| **GbotAR0** | `https://github.com/de0la0cruz/GbotAR0.git` | Hub. Own clean history. App tree with sub-apps under `apps/`. |
| **AGNG2** | `https://github.com/de0la0cruz/agng-corpus-architect.git` (remote of Mini `~/Desktop/openai-codex-execution-prompt-ag-ng-2`) | Separate tree. Holds the old `ag-ng-2` snapshots and the quarantine. |

Rules:

1. `GbotAR0` and `AGNG2` are **separate GitHub repositories**. They never intersect directly, never merge histories, never share a working directory, and never share a `.git`.
2. Connection is **rhizomic**, with `GbotAR0` as the hub. `GbotAR0` refers to `AGNG2` only by an **external link / manifest** (`EXTERNAL-REPOS.md` in the GbotAR0 root), or, if Edgar later approves it, a clean **submodule pointer** (`.gitmodules` entry that records a URL and a commit SHA, with no history imported). No subtree merge, no `git merge --allow-unrelated-histories`, no copying of AGNG2 files into GbotAR0, no symlink from one working tree into the other.
3. The link is one-directional for references: GbotAR0 may name AGNG2; AGNG2 content is never vendored into GbotAR0.
4. Link mechanism today: **`EXTERNAL-REPOS.md` manifest** (URL, purpose, local path per host, link type = external reference). No `.gitmodules` exists yet. Adding one is a separate approved action.

## 2. Quarantine boundary (hard rule)

- The **32 leaked GitHub tokens** and **62 private keys** found in old `ag-ng-2` snapshots stay **quarantined strictly inside the AGNG2 tree**.
- They are **never pulled into, copied into, referenced by, or rotated from** the GbotAR0 tree. No GbotAR0 file, commit message, manifest, log, or SOP may contain a raw value, a fingerprint, or a path that points at one. Counts (32 / 62) are the only thing GbotAR0 documents.
- Rotation and revocation of those credentials is handled as an AGNG2-side task by Edgar, outside GbotAR0 automation. GbotAR0 agents do not touch them.
- Before any GbotAR0 commit, a secret-pattern scan of the staged paths must come back clean. A hit halts the commit.

## 3. GbotAR0 history and credentials

- GbotAR0 keeps a **clean, linear-intent history**: no force-push, no history rewrite, no imported AGNG2 commits. Commits are made by explicit path, with a summary message, under the Standing Git-Tree Update Rule (one writer on `.git` at a time).
- Access uses **new minimum-scope GitHub PATs scoped to the GbotAR0 repository only**, with the minimum permissions for **push and read** (fine-grained: Contents read/write, Metadata read). No AGNG2 scope, no org-wide or `repo`-wide classic tokens.
- PATs are stored only in the GbotAR0 credentials location on the Mini, Studio, and Linux box, outside any tracked path (git-ignored, mode 600). Reports name the token (name only) and the storage path, never the value.
- Old tokens that were scoped to GbotAR0 are revoked or left unused. Creating or revoking a token is done by Edgar's explicit approval.

## 4. Per-host notes

- Mini and Studio hold the GbotAR0 git working tree. The Linux box and MacBook Air hold byte-identical SOP copies.
- Mirrors are real-time mirrors of the canonical tree (Studio and Linux box canonical). Git writes happen on one host at a time.
- The AGNG2 working directory on the Mini is read from only with read-only commands such as `git remote -v`. Its history and contents are never altered by GbotAR0 work.

---

*End of SOP-GitArchitecture. Effective 2026-12-02. Sibling: SOP-WorkStealing.*
