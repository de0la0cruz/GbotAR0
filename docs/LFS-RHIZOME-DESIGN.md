# Dual Rhizome Design: Git Tree + Git LFS

**Written:** Friday, 4 December 2026, evening, America/Detroit (Eastern Time)  
**Authority:** Edgar de la Cruz, 8:12 PM ET (measure, size, and design the LFS rhizome; write it into GitHub) and 8:19 PM ET (make this the most comprehensive rhizome: two linked rhizomes, covering Chaucer, every Desktop app, every app in Edgar's AI Applications, and every large file, kept current through the existing five-minute auto-commit and push).  
**Status:** Design only. Nothing was purchased, enabled, migrated, or rewritten.  
**Companions:** `docs/LFS-SIZING-2026-12-04.md` (measured sizes and billing math), `SOP-GitArchitecture.md`, `SOP-AppCreationModusOperandi.md`, `00-Olympus/bridge/RHIZOME-BRIDGE.json`, `00-Olympus/state/git-mesh-manifest.json`, `SOP-EAA-CANONICAL-PATHS.md`.

This document designs **two linked rhizomes**:

1. **The Git-tree rhizome** — ordinary Git history for source, SOPs, ledgers, registries, and app grounds.  
2. **The Git LFS rhizome** — a large-file storage structure for media, archives, the website, and every file at or above 100 MiB.

They share one map (`RHIZOME-BRIDGE.json`), one mesh (`git-mesh-manifest.json`), and one write-forward clock (the Discerner, then the five-minute auto-commit and push hook). They never merge histories, never force-push, and never delete.

---

## 0. What this is built from (4 December 2026)

The design is the union of work already in the trees today, not a replacement for it:

- **Union merge, keep both sides.** Edgar's rule for merging GitHub into the Studio copies of GbotAR0 and Chaucer: the merge is accretive, accumulative, and leveraged. It is not a chance to delete. Essential history on either side is kept.
- **Existing topology.** GbotAR0 is the hub. Chaucer is the archive and app-suite spoke. The AGNG2 corpus is a separate private tree, referenced only by pointer (`SOP-GitArchitecture.md`, `EXTERNAL-REPOS.md`). The owner control-room website is its own public repo. Bot apps hang off the hub as separate remotes under `~/Desktop/bot-repos`, already listed in `RHIZOME-BRIDGE.json` (`bot_apps`) and in the git-mesh manifest (24 registered remotes as of this writing).
- **167-app grounds.** `Edgar's AI Applications/00-schematics-and-audit/APPS-REGISTRY.json` lists 167 app entries. The master `run.exe` lists and runs any of them. Each grounded app is a spoke in the Git-tree rhizome; any large artifact it holds is a spoke object in the LFS rhizome.
- **Cosmos ledgers.** Three chains already cross-anchor: the GbotAR0 cosmos ledger, the Chaucer cosmos organism ledger, and the AGNG2 ledger (tip-hash only in the hub). The LFS rhizome adds a fourth, write-forward ledger of LFS pointer commits and storage use, and each LFS push is cross-anchored on the GbotAR0 and Chaucer chains the same way other reconciliations already are (shared `actionId`, no vendored content).
- **Four-host mirrors.** Studio is canonical. The MacBook Air, the Linux box, and the Mac Mini hold real-time mirrors of lean trees. Mini stays above its free-disk floor (standing rule 5 GiB; the Mini was at 222 MiB free at measurement time, so it stays read-only for bulky work and must not checkout LFS objects until space is recovered).
- **Five-minute auto-commit and push.** Already live on Studio as GAR-78: `00-Olympus/backend/auto-commit-push-5m.sh`, append-only log `00-Olympus/backend/auto-commit-5m.log`, sync branch `auto-sync/studio-main`. It never force-pushes, never rewrites `main`, never uses the standing-forbidden GitHub token environment variable, and it skips if the remote sync branch has diverged. The Discerner classifies and files first; the hook only commits what was filed. Both rhizomes ride this hook once LFS tracking is turned on (a later, approved step — not part of this design commit).

---

## 1. The two rhizomes, and how they link

```
                    RHIZOME-BRIDGE.json  (the map)
                              |
              +---------------+---------------+
              |                               |
     Git-tree rhizome                  Git LFS rhizome
     (source, SOPs, ledgers,           (media, archives,
      167 app grounds,                  website, every file
      mesh remotes)                     >= 100 MiB)
              |                               |
              +-------- pointer files --------+
              |      (.gitattributes +        |
              |       LFS pointer commits)    |
              +-------------+-----------------+
                            |
                 5-minute auto-commit / push
                 (after Discerner filing)
```

- A **path** in a working tree belongs to the Git-tree rhizome unless it matches an LFS pattern or is at or above 100 MiB (or is website content, per Edgar's standing rule that the whole website goes into LFS).
- In Git, an LFS-tracked file is a small pointer in the Git-tree rhizome. The bytes live in the LFS rhizome (GitHub LFS storage, billed to the repository owner).
- The two rhizomes are **linked, not merged**. No subtree merge, no history rewrite, no `git lfs migrate` on any branch that has already been pushed.
- Private content stays in **separate private-mirror repos**. Public hub files never name those private remotes.

---

## 2. Git-tree rhizome (regular GitHub)

### 2.1 Hubs

| Hub | Role | Visibility | Canonical path (Studio) |
|---|---|---|---|
| **GbotAR0** | Relay hub, SOPs, mesh registry, Discerner, five-minute hook, bridge map | Public (`de0la0cruz/GbotAR0`) | `~/Desktop/GbotAR0` |
| **Chaucer** | Archive and app suite, cosmos organism, Gallery and documents | Private GitHub remote (name withheld in public docs); working tree on every host | `~/Desktop/Chaucer` |

GbotAR0 refers to Chaucer and to the AGNG2 corpus only by manifest and pointer. Histories never intersect (`SOP-GitArchitecture.md`).

### 2.2 Spokes

Spokes are one GitHub repo each, already the mesh rule (separate repos, zero merged histories):

- **Website.** Public repo `de0la0cruz/edgardaiappswebsite`. Canonical path: `~/Desktop/Edgar's AI Applications/edgardaiappswebsite`. The whole website goes into LFS (see §3). Source and config still have a Git-tree presence as pointers plus any text that stays under the 100 MiB rule until LFS is enabled.
- **Bot and team remotes** already in the mesh and the bridge `bot_apps` list, living under `~/Desktop/bot-repos` and linked from `Edgar's AI Applications/02-independent-bot-apps/links`. Public examples include the voice-memo, latest-in-ai, email-calendar, podcast, regex, queue, status, and master-team remotes. Private bot remotes stay private; public docs list them only as "private bot/app mirrors."
- **The 167 registry entries** in `APPS-REGISTRY.json`. Many are already git remotes. The rest (Desktop apps and control-room copies that do not yet have their own repo) become spokes by **forward-only** creation of a new repo, or by being filed as a path under a hub, without importing foreign history.
- **AGNG2.** Separate private corpus tree. Canonical Studio path: `~/Desktop/openai-codex-execution-prompt-ag-ng-2`. A second Studio folder, `~/Desktop/agng2`, holds related working material (including a git tree under `agng2 Studio`). The hub points at it; it is never vendored into GbotAR0.
- **Sapp0.** A large Desktop app (`~/Desktop/Sapp0.app`, also materialized under Edgar's AI Applications). It is a spoke of its own, not folded into GbotAR0 or Chaucer.
- **Other Desktop apps** that are not yet git repos (Chaucer Studio, Muse AI, Mini-Offload-Archives, Anima Renaissance, life-feed, shards, and similar) are first-class coverage targets. They join the Git-tree rhizome as new forward-only repos or as registered paths in the bridge, with their large files in the LFS rhizome.

### 2.3 Hosts and mirrors

| Host | Role in the Git-tree rhizome |
|---|---|
| Mac Studio (canonical) | Writer. Union-merges GitHub into the local trees, keeping both sides. Runs the five-minute hook. |
| MacBook Air | Mirror of lean trees. 15 GiB free at measurement time; may hold source checkouts; bulky LFS smudge is opt-in. |
| Linux box | Mirror of lean trees (`/workspace/GbotAR0`, `/workspace/chaucer`, `/workspace/edgars-ai-applications`). Many box copies omit bulky files on purpose. |
| Mac Mini | Lean control-layer only while free disk is under the floor. No bulky checkout, no LFS smudge, no staging of media. |

iCloud folder mirrors exist for several apps. This design never walks `~/Library/Mobile Documents` or iCloud Drive. Local materialized copies under `Edgar's AI Applications/apps/03-extraneous-desktop-and-icloud-apps/` are inventoried as copies; they are not a second canonical and must not be pushed as a duplicate LFS payload.

### 2.4 Write rules (Git-tree)

- Write-forward only. Zero deletions. Union merge keeps both sides.
- Path-exact adds. Privacy scan before every commit (no secrets, no private-repo names in public files, never stage local environment or credential files).
- No force-push, no history rewrite, no `git lfs migrate` on pushed branches.
- One writer on a given `.git` at a time, coordinated with the five-minute hook (if the hook reports divergence, skip; do not force).

---

## 3. Git LFS rhizome (large-file storage)

### 3.1 What goes into LFS

Edgar's rules, applied together:

- Every file **at or above 100 MiB**, any extension.
- **Media and archives** at or above 100 MiB (video, audio, images, zip/tar/dmg and similar).
- **The whole website** (`edgardaiappswebsite`), not only its files over 100 MiB.

Files between 50 MiB and 100 MiB are listed in the sizing table so a later tightening is possible; they are **not** required to enter LFS under the 100 MiB rule. Cache directories (for example language-toolchain `uv` caches) must not be tracked.

### 3.2 LFS hub and spokes

The LFS rhizome is **not** one bucket. It is a hub-and-spoke layout that parallels the Git-tree rhizome, so a clone of a spoke does not download every other spoke's media.

| LFS spoke | Holds | Linked Git-tree hub/spoke |
|---|---|---|
| Website LFS (same public website repo, LFS-enabled going forward) | The whole website | `edgardaiappswebsite` |
| Chaucer LFS (new private LFS mirror, or forward-only tracking on new commits in the existing private Chaucer remote) | Chaucer media, Gallery, document archives, files >= 100 MiB | Chaucer working tree |
| AGNG2 LFS (new private LFS mirror of the corpus tree; never mixed into GbotAR0) | Corpus media and files >= 100 MiB | AGNG2 canonical folder |
| Sapp0 LFS (private, new mirror) | Sapp0 payloads >= 100 MiB | `Sapp0.app` / AI Applications copy |
| Desktop-apps LFS (private, new mirror, one repo or one repo per bulky app) | Mini-Offload archives, Anima, gallery copies, generation packs, and other Desktop or AI Applications bulky files that are not already in a spoke | Registered paths in the bridge |
| Bot-app LFS | Only if a bot remote later holds a file >= 100 MiB (none of the lean bot remotes did, at measurement time) | That bot remote |

GbotAR0 itself is lean (about 0.19 GiB on Studio) and should stay a normal Git repo. If a GbotAR0 path ever crosses 100 MiB, track that path going forward; do not migrate hub history.

**New LFS mirror repos** are the default for trees that already have pushed history with large binaries in ordinary Git objects. A new empty repo, LFS enabled, receives a **forward-only copy** of current large files (and, if Edgar asks, of the current tree). The original repo is left intact. This avoids `git lfs migrate`, which rewrites history.

**Forward-only `git lfs track`** is the default for repos whose large files have not yet been pushed, or for new files added after the patterns land in `.gitattributes`. Old commits keep their ordinary blobs; new commits store pointers.

### 3.3 `.gitattributes` patterns

Land these in each LFS-enabled repo on a new commit (never by rewriting the past):

```
# Media
*.mp4 filter=lfs diff=lfs merge=lfs -text
*.mov filter=lfs diff=lfs merge=lfs -text
*.mkv filter=lfs diff=lfs merge=lfs -text
*.webm filter=lfs diff=lfs merge=lfs -text
*.avi filter=lfs diff=lfs merge=lfs -text
*.mp3 filter=lfs diff=lfs merge=lfs -text
*.wav filter=lfs diff=lfs merge=lfs -text
*.aiff filter=lfs diff=lfs merge=lfs -text
*.m4a filter=lfs diff=lfs merge=lfs -text
*.flac filter=lfs diff=lfs merge=lfs -text
*.png filter=lfs diff=lfs merge=lfs -text
*.jpg filter=lfs diff=lfs merge=lfs -text
*.jpeg filter=lfs diff=lfs merge=lfs -text
*.gif filter=lfs diff=lfs merge=lfs -text
*.webp filter=lfs diff=lfs merge=lfs -text
*.tif filter=lfs diff=lfs merge=lfs -text
*.tiff filter=lfs diff=lfs merge=lfs -text
*.psd filter=lfs diff=lfs merge=lfs -text

# Archives and disk images
*.zip filter=lfs diff=lfs merge=lfs -text
*.7z filter=lfs diff=lfs merge=lfs -text
*.rar filter=lfs diff=lfs merge=lfs -text
*.tar filter=lfs diff=lfs merge=lfs -text
*.gz filter=lfs diff=lfs merge=lfs -text
*.tgz filter=lfs diff=lfs merge=lfs -text
*.bz2 filter=lfs diff=lfs merge=lfs -text
*.xz filter=lfs diff=lfs merge=lfs -text
*.dmg filter=lfs diff=lfs merge=lfs -text
*.iso filter=lfs diff=lfs merge=lfs -text

# Documents commonly over the threshold
*.pdf filter=lfs diff=lfs merge=lfs -text
*.epub filter=lfs diff=lfs merge=lfs -text
```

`.gitattributes` cannot express "any file >= 100 MiB" by size. A small pre-commit helper (sibling to the five-minute hook, not a rewrite of it) must `git lfs track` or otherwise add any staged file at or above 100 MiB, regardless of extension, and must refuse to commit a >= 100 MiB file as a normal Git blob.

For the website repo, also track the published asset tree (the whole site), not only the extensions above.

Do not track `uv-cache/`, `node_modules/`, `.git/`, or other toolchain caches.

### 3.4 How `RHIZOME-BRIDGE.json` maps each one

A later write-forward patch to `00-Olympus/bridge/RHIZOME-BRIDGE.json` (not in this commit) should add, for every node:

- `git_rhizome`: the existing `repo`, `branch`, `visibility`, and `paths` (already present for GbotAR0, Chaucer, AGNG2, and the website).
- `lfs_rhizome`: `{ "repo": "<same or new LFS mirror URL>", "mode": "forward-only-track" | "new-mirror", "patterns": "docs/LFS-RHIZOME-DESIGN.md §3.3", "threshold_mib": 100, "website_all": true|false, "smudge_hosts": ["studio"], "skip_smudge_hosts": ["mini"] }`.

Private mirror URLs stay out of public files; the public bridge may say `"visibility": "private"` and `"repo": "private-mirror"` without a slug.

The git-mesh manifest (`00-Olympus/state/git-mesh-manifest.json`) should grow a matching `lfs: true` flag and `exclude_hosts: ["mini"]` for bulky spokes, consistent with today's `max_clone_kb` and `lean_hosts` settings.

### 3.5 Real-time upkeep (five-minute hook)

Once Edgar approves enabling LFS (a later step):

1. Discerner files work into the correct app path (unchanged).  
2. The pre-commit helper applies LFS patterns and the 100 MiB rule.  
3. The existing GAR-78 hook commits path-exact allowlisted changes and pushes. Add `git lfs push` for any repo that has LFS pointers, on the same schedule.  
4. Unchanged large files are not re-added. Re-committing a slightly edited 500 MiB file stores another 500 MiB of LFS storage (GitHub bills each version in full). The hook must not touch LFS objects that the Discerner did not file.  
5. Same guards: no force, no history rewrite, no token env vars, skip on divergence, Mini never smudges.

Bandwidth is billed on **download**, not upload. Mirrors that run `git lfs pull` or a full clone count against the owner's monthly bandwidth. Air and the box should use `GIT_LFS_SKIP_SMUDGE=1` by default and fetch named objects only when needed. Mini must skip smudge always, until free disk is safely above the floor.

---

## 4. Migration order (when Edgar says to proceed)

Nothing in this list has been done. Do not enable billing, do not create repos, and do not rewrite history until asked.

1. **Set a Git LFS budget** on the GitHub billing page (see the sizing companion). Do not start uploads with no budget cap.  
2. **Install Git LFS on Studio only** first. Leave Mini, Air, and the box on skip-smudge.  
3. **Website first** (smallest bulky public tree; whole site in LFS). Forward-only `git lfs track` on new commits, or a new LFS-enabled mirror if the two current files over 100 MiB are already in pushed history.  
4. **Chaucer next**, as a new private LFS mirror of current large files (22 files over 100 MiB in the Studio tree). Do not run `git lfs migrate` on the existing pushed branch.  
5. **Desktop and AI Applications bulky apps that are not already in a hub** (gallery copy, Mini-Offload, Anima, generation packs, and so on) into the Desktop-apps LFS spoke.  
6. **Sapp0** as its own private LFS mirror (204 files over 100 MiB).  
7. **AGNG2 last**, and only inside its own private LFS mirror, never into GbotAR0. This is the bulk of the storage. Quarantined credentials in the AGNG2 tree stay in AGNG2 and are never copied, named, or rotated from GbotAR0 (`SOP-GitArchitecture.md` §2).  
8. After each spoke, update the bridge map and the cosmos ledgers with a single-sentence dated block and a shared `actionId`.  
9. Only then consider opt-in smudge on Air or the box. Mini stays skipped.

Union-merge any GitHub-side changes into Studio at each step, keeping both sides. The migration is not a chance to delete.

---

## 5. What this commit does not do

- It does not buy Git LFS, set a budget, or enter a payment method.  
- It does not enable LFS on any repo, add `.gitattributes`, or run `git lfs track` / `git lfs migrate` / `git lfs push`.  
- It does not rewrite history, force-push, or delete.  
- It does not name private repository slugs in this public file.

The measured sizes, the recommended monthly budget, and the GitHub billing link are in `docs/LFS-SIZING-2026-12-04.md`.
