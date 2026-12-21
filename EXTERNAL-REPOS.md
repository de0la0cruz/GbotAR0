# EXTERNAL-REPOS (GbotAR0 hub manifest)

Rhizomic link manifest per SOP-GitArchitecture. GbotAR0 references external repos by URL only. No history is merged, no files are vendored, no working directory is shared. Read-only verification on 2026-12-02 (`git remote -v`).

| Name | Role | GitHub URL | Local path (Mini) | Link type |
|---|---|---|---|---|
| GbotAR0 | Hub (this repo) | https://github.com/de0la0cruz/GbotAR0.git | `~/Desktop/GbotAR0` | self |
| AGNG2 | Separate, quarantined tree | https://github.com/de0la0cruz/agng-corpus-architect.git | `~/Desktop/openai-codex-execution-prompt-ag-ng-2` | external reference (manifest only; no `.gitmodules` yet) |

Boundary: the 32 leaked tokens and 62 private keys in old `ag-ng-2` snapshots live only inside the AGNG2 tree. They are never referenced from, copied into, or rotated by GbotAR0.

Upgrade path (only with Edgar's approval): a clean submodule pointer, `git submodule add <AGNG2 URL> external/agng2`, which records URL + commit SHA only. Not applied.

## Update 2026-12-02 (GAR-53): AGNG2 host paths and per-chat trees

AGNG2 (`https://github.com/de0la0cruz/agng-corpus-architect.git`) is referenced by path only; observed read-only on 2026-12-02:

| Host | AGNG2 path |
|---|---|
| Mac Studio | `~/Desktop/openai-codex-execution-prompt-ag-ng-2` (remote `origin` = agng-corpus-architect) |
| Mac Studio iCloud | `~/Library/Mobile Documents/com~apple~CloudDocs/Desktop/openai-codex-execution-prompt-ag-ng-2` |
| Mac Mini | `~/Desktop/openai-codex-execution-prompt-ag-ng-2` |
| MacBook Air | `~/Desktop/agng2/ag-ng-2` |
| Linux box | `/workspace/ag-ng-2` |

Per-chat trees (each is a path-scoped tree inside GbotAR0; each manifest names AGNG2 as a manifest-only link; no standalone GitHub repos created):

| Tree | Path in GbotAR0 | Manifest | Link to GbotAR0 | Link to AGNG2 |
|---|---|---|---|---|
| GbotQ1 · Queue Manager | `apps/gbotq1-queue-manager/` | `apps/gbotq1-queue-manager/app.manifest.json` | child app (hub) | manifest-only external reference |
| GbotS1 · Status Monitor | `apps/gbot-s1-status-monitor/` | `apps/gbot-s1-status-monitor/app.manifest.json` | child app (hub) | manifest-only external reference |
| Fotos - Fam | `apps/fotos-fam/` | `apps/fotos-fam/app.manifest.json` | child app (hub) | manifest-only external reference |
| Latest in AI (GbotL1) | `apps/latest-in-ai/` | `apps/latest-in-ai/app.manifest.json` | child app (hub) | manifest-only external reference |
| AGNG2 Maintainer | `apps/agng2-maintainer/` | `apps/agng2-maintainer/app.manifest.json` | child app (hub) | manifest-only external reference |
| REGEX (GbotR1) | `apps/regex/` | `apps/regex/app.manifest.json` | child app (hub) | manifest-only external reference |
| pornotheologist | `apps/pornotheologist/` | `apps/pornotheologist/app.manifest.json` | child app (hub) | manifest-only external reference |

Boundary unchanged: no AGNG2 history, files, symlinks, `.gitmodules`, shared `.git` or working directory. Machine-readable list: `apps/registry.json`.

## Update 2026-12-03 (t22u): email-calendar-ops tree

| Tree | Path in GbotAR0 | Manifest | Link to GbotAR0 | Link to AGNG2 | Public mirror |
|---|---|---|---|---|---|
| Email & Calendar Operations (EMAIL) | `apps/email-calendar-ops/` | `apps/email-calendar-ops/app.manifest.json` | child app (hub) | manifest-only external reference | `https://github.com/de0la0cruz/email-calendar-ops.git` (`main`, public-safe files only; host copies are file mirrors, not clones) |

Same convention as the per-chat trees above: path-scoped tree, no nested `.git`, no `.gitmodules`, no standalone clone inside the hub. Personal deliverables in this app are git-ignored. Boundary unchanged.

## Update 2026-12-04: Agents & Backlog (agents-backlog)

| Tree | Public repo | Link to GbotAR0 | Notes |
|---|---|---|---|
| Agents & Backlog | `https://github.com/de0la0cruz/agents-backlog.git` (`main`) | hub branch, URL pointer only (also in `00-Olympus/tools/mesh-links.json`) | Ollama-playable roster (11 bots, 44 helper slots), heartbeat and task-assignment app. Own repo, no history merged, no `.gitmodules`. Not GREEN, not LIVE. Roster context: `apps/agent-roster/`. |

## Update 2026-12-21: workspace archive, public pointer and private bytes

One archive, two repos. No history is merged. No archive bytes are copied into GbotAR0. No `.gitmodules`.

| Tree | Repo | Visibility | Link to GbotAR0 |
|---|---|---|---|
| Workspace archive link | `https://github.com/de0la0cruz/edgar-workspace-link.git` (`main`, `91e6251`) | public | URL pointer only, also in `00-Olympus/tools/mesh-links.json`. Checksums and the integrity note. No chunk files. |
| Workspace archive bytes | `https://github.com/de0la0cruz/edgar-workspace-2026-12-18.git` (`main`) | private | URL pointer only. The name is not written into `mesh-links.json`. A host-local deny line keeps the mesh from routing it into a public repo. |

Local paths on the Studio: public checkout `~/Desktop/edgar-workspace-link`. Private checkout `~/Desktop/Edgar-workspace-2026-12-18`. Joined file, iCloud only: `~/Library/Mobile Documents/com~apple~CloudDocs/Edgar-workspace-2026-12-18/Edgar-workspace.tar.gz`. The joined gzip is truncated because part 03 is short in both source copies. Source part files were not modified.
