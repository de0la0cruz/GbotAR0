# EXTERNAL-REPOS (GbotAR0 hub manifest)

Rhizomic link manifest per SOP-GitArchitecture. GbotAR0 references external repos by URL only. No history is merged, no files are vendored, no working directory is shared. Read-only verification on 2026-12-02 (`git remote -v`).

| Name | Role | GitHub URL | Local path (Mini) | Link type |
|---|---|---|---|---|
| GbotAR0 | Hub (this repo) | https://github.com/de0la0cruz/GbotAR0.git | `~/Desktop/GbotAR0` | self |
| AGNG2 | Separate, quarantined tree | https://github.com/de0la0cruz/agng-corpus-architect.git | `~/Desktop/openai-codex-execution-prompt-ag-ng-2` | external reference (manifest only; no `.gitmodules` yet) |

Boundary: the 32 leaked tokens and 62 private keys in old `ag-ng-2` snapshots live only inside the AGNG2 tree. They are never referenced from, copied into, or rotated by GbotAR0.

Upgrade path (only with Edgar's approval): a clean submodule pointer, `git submodule add <AGNG2 URL> external/agng2`, which records URL + commit SHA only. Not applied.

## Update 2026-12-03 (t22u): email-calendar-ops tree

| Tree | Path in GbotAR0 | Manifest | Link to GbotAR0 | Link to AGNG2 | Public mirror |
|---|---|---|---|---|---|
| Email & Calendar Operations (EMAIL) | `apps/email-calendar-ops/` | `apps/email-calendar-ops/app.manifest.json` | child app (hub) | manifest-only external reference | `https://github.com/de0la0cruz/email-calendar-ops.git` (`main`, public-safe files only; host copies are file mirrors, not clones) |

Same convention as the per-chat trees above: path-scoped tree, no nested `.git`, no `.gitmodules`, no standalone clone inside the hub. Personal deliverables in this app are git-ignored. Boundary unchanged.
