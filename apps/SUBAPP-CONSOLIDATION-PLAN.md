# SUBAPP-CONSOLIDATION-PLAN — GbotAR0 themed sub-apps (GAR-79)

**Authority.** Voice call `voice:call-305d435e-fa81-40b3-9f0d-1e532bd41afd` (GAR-79), 2026-12-03, America/Detroit. Mirror Chaucer's modular sub-app structure inside `GbotAR0/apps/` so overlapping utilities consolidate into a streamlined set of themed sub-apps. Operating mode: write-forward only, zero deletions, maximum rigor. This GAR writes only this plan and `subapps-manifest.json`. No existing folder is moved or deleted.

**Sibling records (do not modify in this GAR):** `SOP-OllamaDefault.md` (GAR-76), `apps/master-task-list/` and any `GbotAR0/master-task-list/` or `GbotAR0/recovered-ledger/` (GAR-77), `00-Olympus/backend/` (GAR-78), `apps/voice-memo-bot-link.json`, `apps/INDEX.md`, `apps/registry.json`.

**Machine-readable twin:** `apps/subapps-manifest.json`.

---

## 1. Audit snapshot (2026-12-03, America/Detroit)

Read-only inspection of Mac Studio (`46e57831-ef46-426d-857d-81572bbb9e31`) and the Linux box. Nothing below was changed as part of the audit.

### 1.1 Chaucer — Studio `~/Desktop/Chaucer/`

Clean modular layout (the pattern to mirror, not a tree to merge into GbotAR0):

| Surface | Role |
|---|---|
| `00-Olympian/` | Olympian annex (counterpart of GbotAR0 `00-Olympus/`) |
| `Apps/` | Live modular app folders, plus fleet indexes |
| `CONSOLIDATED-APPS/` | Roster mirror with `INDEX.md`, `RHIZOME-MAP.md`, `apps-registry.json`, `TASK-APP-MAP.md`, `COVERAGE-LEDGER.md` |
| `REALTIME/` | Live event stream (`olympus-events.ndjson`) |
| `ollama-qwen-sync/` | Local Ollama / Qwen wiring and `SOP-OllamaDefault.md` |
| `mcp-bridge/`, `graph/`, `total-archive/`, `documents/`, `Gallery/`, `REGEX-runtime/`, `Cosmos Organism/` | Supporting organs (not absorbed into GbotAR0) |

**`Apps/` count.** 70 directories: **69 app folders** plus `assets/` (shared hero art, explicitly not an app). Fleet registry `Apps/apps-registry.json` lists **63** registered apps. Chaucer's Dec 1 consolidation pass recorded a registry merge of **72 → 58** under the standing rule *new work along an existing theme extends the owning app; a new app is created only when a use case has no thematic owner*. Source folders for merged slugs (for example `archive-vault`, `six-surfaces`, `the-doctrine`, `application-calendar-deck`) remain on disk — registry merge, not deletion. That is the quarantine pattern this plan copies.

Chaucer's earlier five-app lane map (Posting Command, The Invitation Desk, Star One, The Archive & Ledger, Operations Command / now `operations-console`) is the thematic grouping model. GbotAR0 does not import Chaucer's job-search, court, money, or creative-work apps; those stay in the Chaucer fleet and are named below only as rhizomic counterparts.

### 1.2 GbotAR0 — Studio `~/Desktop/GbotAR0/` vs box `/workspace/GbotAR0/`

| Surface | Studio | Box |
|---|---|---|
| `00-Olympus/` | Present (annex; backend, dumps, playable Ollama, SOPs, grill) | Present (same annex role) |
| `apps/` | 16 app folders + `INDEX.md` + `registry.json` + `voice-memo-bot-link.json` | Same 16 folders and three root files |
| Root SOPs | Including `SOP-OllamaDefault.md` (GAR-76) | Same |
| Core OS dirs (`aide/`, `app/`, `axioms/`, `bin/`, `cards/`, `catalogs/`, `config/`, `daycycle/`, `docs/`, `lanes/`, `lib/`, `machine/`, `memory/`, `ose/`, `p2/`, `planes/`, `runbooks/`, `schemas/`, `scripts/`, `sectors/`, `sessions/`, `skills/`, `state/`, `templates/`, `topology/`) | Present (GbotAR0 operating system; **out of scope** for app consolidation) | Not fully mirrored; box tree is the slim SOP + Olympus + apps hub |
| `GbotAR0/recovered-ledger/` | Not present at audit time | Not present at audit time |
| `GbotAR0/master-task-list/` (root) | Not present; the live app is `apps/master-task-list/` | Same |

`00-Olympus/` stays a top-level annex so it sorts first and can borrow GbotAR0 context. It is not moved under `apps/`.

### 1.3 Current `GbotAR0/apps/` inventory (16 folders)

Registered in `apps/registry.json` (9):

| Folder | Role |
|---|---|
| `gbotq1-queue-manager` | GbotQ1 queue manager |
| `gbot-s1-status-monitor` | GbotS1 status monitor (includes GAR-71 `ollama-qwen` launchers) |
| `fotos-fam` | Fotos - Fam |
| `latest-in-ai` | Latest in AI (GbotL1) |
| `agng2-maintainer` | Pointer-only AGNG2 maintainer (no AGNG2 history or files) |
| `regex` | REGEX (GbotR1) |
| `pornotheologist` | pornotheologist |
| `voice-live-transcript` | Live voice-call transcript server (GAR-58) |
| `master-task-list` | Versioned Git-tree master task list (GAR-77; do not modify in this GAR) |

Present on disk but **not** in `registry.json` (7 stubs / older utilities):

| Folder | Purpose (from each README) |
|---|---|
| `status-and-queues` | Live Pages plus GbotS1 / GbotQ1 (overlaps the two dedicated apps) |
| `four-host-ops` | Four-host disk audits, Drive offload, real-time mirror topology |
| `github-security-sync` | Git-tree automation, repo sync, secret-rotation tracking (inventory only) |
| `social-posting` | Multi-platform voice-memo and video posting pipelines |
| `podcast-weekly-ai` | Weekly AI Updates RSS and multi-platform video podcast distribution |
| `publishing-skeleton` | Aphorism Reel / publishing skeleton (media extras live outside the tree) |
| `memory-archive` | Recency-weighted standing-instruction archive |

Rhizomic (not a folder in this tree): `voice-memo-bot-link.json` points at the separate private repo `https://github.com/de0la0cruz/voice-memo-bot`. Histories are never merged.

**Overlap found.** `status-and-queues` restates `gbot-s1-status-monitor` and `gbotq1-queue-manager`. `social-posting`, `podcast-weekly-ai`, and `publishing-skeleton` are one publishing theme (with Voice Memo Bot linked rhizomically). `four-host-ops` and `github-security-sync` are one host/git-ops theme.

---

## 2. The rule (mirroring Chaucer)

1. Every current GbotAR0 app folder, and the Voice Memo Bot link, maps to **exactly one** themed sub-app (or remains a preserved rhizomic link).
2. Fewer apps is better **only if nothing is lost**. Every folder keeps its on-disk path until Edgar later verifies a quarantine mark. This plan never schedules a deletion.
3. New work along an existing theme extends the owning themed sub-app. A new GbotAR0 sub-app is created only when a use case has no thematic owner.
4. Preserve `00-Olympus/`, rhizomic links (`voice-memo-bot-link.json` and `INDEX.md`), and **AGNG2 separation** (pointer only; no history merge, no vendored files, no shared `.git` or working directory).
5. GbotAR0 does not absorb the Chaucer fleet. Chaucer counterparts are recorded so agents can cross the rhizome; they stay in `~/Desktop/Chaucer/`.
6. Canonical copies of this plan and manifest are byte-identical on Studio and the box. Mirrors (Air, lean Mini) follow in a later sync; Mini stays below the 5 GB floor, so no media is staged there.

---

## 3. The map — 16 folders consolidate into 11 themed sub-apps

**Headline.** 16 existing `apps/` folders + 1 rhizomic Voice Memo Bot link (17 items) consolidate into **11 themed sub-apps** + **1 preserved rhizomic link** (12 application units). The `00-Olympus/` annex stays at repo root. Eight folders already are clean standalone themes and stay as those sub-apps. The other eight folders are grouped into three new wrapper sub-apps in a later write-forward GAR; the eight source folders remain in place.

### 3.1 `operations-console` — status, queues, and live pages

- **Canonical path (to be created later, not in this GAR):** `GbotAR0/apps/operations-console/`
- **Absorbs (stay in place):** `gbot-s1-status-monitor`, `gbotq1-queue-manager`, `status-and-queues`
- **Chaucer counterparts:** `operations-console`, `operations-deck`, `agent-board`, `backend-progress` under `~/Desktop/Chaucer/Apps/`
- **Why.** `status-and-queues` already describes itself as the GbotS1 + GbotQ1 surface. One themed console is the home; the two dedicated agent apps remain the detailed trees.
- **Status:** planned-wrapper
- **Note.** GAR-71 Ollama launchers today live under `apps/gbot-s1-status-monitor/ollama-qwen/`. The wrapper will point at those paths. The launchers themselves are not moved in this GAR.

### 3.2 `four-host-watchtower` — four-host ops and git/security sync

- **Canonical path (later):** `GbotAR0/apps/four-host-watchtower/`
- **Absorbs (stay in place):** `four-host-ops`, `github-security-sync`
- **Chaucer counterparts:** `hosts-watchtower`, `aikido-security`, and the evidence role of `audit-trail`
- **Why.** Disk/mirror topology and git-tree/security automation are one host-operations theme (`SOP-Four-Host-Maximization`, `SOP-GitArchitecture`).
- **Status:** planned-wrapper
- **Constraint.** Mac Mini is below the 5 GB free-disk floor (about 1.7 GiB free at last check). Never stage or buffer there.

### 3.3 `posting-command` — social, podcast, and publishing pipelines

- **Canonical path (later):** `GbotAR0/apps/posting-command/`
- **Absorbs (stay in place):** `social-posting`, `podcast-weekly-ai`, `publishing-skeleton`
- **Rhizomic link (never merged, never vendored):** `apps/voice-memo-bot-link.json` → `https://github.com/de0la0cruz/voice-memo-bot`
- **Chaucer counterparts:** `posting-command`, `podcast-video-posting`, `the-listening-hall`, `daily-series-stage`, `video-atelier`, `narration-studio`, `mushroom-channel`, `les-bonheurs-podcast`
- **Why.** These are one publishing/posting theme. Voice Memo Bot stays a separate private Git tree (SOP-GitArchitecture).
- **Status:** planned-wrapper
- **Constraint.** Publishing media extras (~44 GB) stay outside this tree. Mini mirrors stay lean (no media).

### 3.4 Standalone themes that stay as their own sub-apps (8)

| Themed sub-app | Canonical path (already exists) | Chaucer counterpart | Status |
|---|---|---|---|
| `voice-live-transcript` | `apps/voice-live-transcript/` | `answering-bell`; Chaucer `REALTIME/` | preserved-standalone |
| `memory-archive` | `apps/memory-archive/` | `archive-and-ledger`, `archive-vault`, `conversation-archive`, `journal` | preserved-standalone. Neighbor root path `GbotAR0/recovered-ledger/` is reserved for GAR-77 and is not touched or absorbed here. |
| `latest-in-ai` | `apps/latest-in-ai/` | `Apps/latest-in-ai/` (same theme already exists in both fleets) | preserved-standalone |
| `regex` | `apps/regex/` | `REGEX-runtime/`, `REGEX-REGISTRY.md` (Chaucer top-level, not an Apps folder) | preserved-standalone |
| `fotos-fam` | `apps/fotos-fam/` | `family-desk`, `sibling-channels` (partial; family media only) | preserved-standalone |
| `pornotheologist` | `apps/pornotheologist/` | none (GbotAR0-only content project) | preserved-standalone |
| `agng2-maintainer` | `apps/agng2-maintainer/` | none. External tree: `https://github.com/de0la0cruz/agng-corpus-architect.git` (path reference only; see `EXTERNAL-REPOS.md`) | preserved-pointer-only |
| `master-task-list` | `apps/master-task-list/` | `Apps/master-task-list/`, plus filing organs `critical-list`, `completed-hall` | preserved-do-not-touch (GAR-77) |

### 3.5 Preserved rhizomic link (not a GbotAR0 sub-app folder)

| Unit | Record | Remote tree | Status |
|---|---|---|---|
| Voice Memo Bot | `apps/voice-memo-bot-link.json` and the Voice Memo Bot section of `apps/INDEX.md` | `https://github.com/de0la0cruz/voice-memo-bot` (private, separate history) | rhizomic-link-only |

### 3.6 Preserved annex (not under `apps/`)

| Unit | Path | Chaucer counterpart | Status |
|---|---|---|---|
| Olympus | `GbotAR0/00-Olympus/` | `Chaucer/00-Olympian/` | preserved-annex. `00-Olympus/backend/` is GAR-78 and is not modified here. |

---

## 4. Write-forward migration steps (later GARs — not executed here)

This GAR (Phase 0) stops after the two files land with SHA-256 parity on Studio and the box.

**Phase 1 — additive wrappers.** Create only the three new folders `apps/operations-console/`, `apps/four-host-watchtower/`, and `apps/posting-command/`, each with `README.md`, `app.manifest.json`, and `LINKS.md` (or `CONNECTIONS.md`) pointing at the existing source folders. Optionally add a Chaucer-style `READER.md` + `INSTRUCTIONS.md` entry card. Write canonical Studio + box, verify SHA-256, then mirror Air and lean Mini. Zero moves.

**Phase 2 — additive registry.** Extend `apps/registry.json` with the three new slugs and a `theme` / `group` field for every sub-app, **without removing** existing slugs. Add a "themed sub-apps" section to `apps/INDEX.md`. Do not rewrite `voice-memo-bot-link.json`.

**Phase 3 — hooks only.** Each new or updated `app.manifest.json` records the Ollama-default hook (§6) and the real-time backend hook (§7). Do not edit `SOP-OllamaDefault.md` or `00-Olympus/backend/` as part of declaring the hook.

**Phase 4 — optional quarantine marks, never deletion.** After Edgar verifies a wrapper is complete, source stubs may be marked `status: quarantined-in-place` in the manifest (still readable, no longer the thematic entry point). Automatic deletion is forbidden. A later deletion would require a separate, explicit Edgar approval after verification, and is not part of this plan.

**Out of scope forever for this consolidation.** Studio core OS directories listed in §1.2, AGNG2 working trees, the Voice Memo Bot repo, `apps/master-task-list/` contents, `GbotAR0/recovered-ledger/`, `GbotAR0/master-task-list/` (root, if/when created), and any secret or credential path.

---

## 5. Zero-deletion quarantine rules

1. Write-forward only. No undo, no `rm`, no `mv` of existing app folders, no force-push, no history rewrite, no merge of GbotAR0, Chaucer, Voice Memo Bot, or AGNG2 histories.
2. Source folders listed under "Absorbs (stay in place)" remain at their current paths for as long as this plan is in force.
3. "Quarantined-in-place" means an additive status flag only. The files stay; the themed wrapper becomes the entry point.
4. Mini: lean mirrors only, no media, no staging while free disk is under the 5 GB floor.
5. Secret-pattern scan before any later commit of wrapper files. Zero tokens, keys, or credentials in this tree.
6. One git writer per repo at a time, in a later GAR. This GAR does not commit or push.
7. If a later agent finds a conflict between this plan and a newer dated SOP, the newer dated SOP wins; this plan is not deleted — a superseding addendum is appended.

---

## 6. Ollama-default hooks (SOP-OllamaDefault, GAR-76)

Do not edit `SOP-OllamaDefault.md`. Every themed sub-app, and any runner that calls GbotAR0 or Chaucer from this app, the Muse app, Mesh, or any autonomous loop, inherits that SOP:

1. Default inference is the host-local Ollama daemon at `http://127.0.0.1:11434`. Never pin the hostname `localhost` (Studio has a second empty daemon on `::1` / `*:11434`).
2. Use the host's verified default model unless Edgar names a different installed local model for that run: Studio `qwen3-coder:30b`, Mini `qwen2.5:7b-instruct`, Air `qwen2.5-coder:7b`, box `qwen2.5:1.5b-instruct`.
3. Do not route GbotAR0 or Chaucer inference through a remote or cloud model by default.
4. Launch through the existing GAR-71 launchers and `ollama-local.env` files (GbotAR0: `apps/gbot-s1-status-monitor/ollama-qwen/`; Chaucer: `~/Desktop/Chaucer/ollama-qwen-sync/` or box `/workspace/chaucer/ollama-qwen-sync/`).
5. Each later wrapper manifest sets `"ollamaDefault": true` and names the SOP path `SOP-OllamaDefault.md` without copying or editing that SOP.

---

## 7. Real-time backend hooks

This GAR does not start or modify servers. Later wrapper manifests should declare, and later wiring GARs should implement, the following hooks:

1. **Canonical pair.** Every app-side change lands on Mac Studio `~/Desktop/GbotAR0/` and the box `/workspace/GbotAR0/` in the same act, claimed only after SHA-256 read-back matches.
2. **Mirrors.** MacBook Air `~/Desktop/GbotAR0/` and Mac Mini `~/Desktop/GbotAR0/` (lean) follow after the canonical pair verifies. Mini never receives media or large publishing extras.
3. **Olympus events.** Append-only event records may be sent to the existing `00-Olympus/backend/` (GAR-78) without editing that backend in this GAR. Chaucer's `REALTIME/olympus-events.ndjson` is the Chaucer-side counterpart, not a file to overwrite from GbotAR0.
4. **Cross-device actions.** Prompts, messages, and actions on Studio, Mini, Air, the Muse computer, iPhone 16, iPhone 12, or any host GbotAR0/Chaucer runs on should update the owning themed sub-app (or `master-task-list` when the work is a filed task) in real time, once that wiring (GAR-78 and successors) is live.
5. **Five-minute auto-commit**, if enabled by a later GAR, is scoped per tree and never force-pushes. It is not turned on by this plan.

---

## 8. Counts (the receipt)

| Measure | Number |
|---|---|
| Chaucer `Apps/` directories audited | 70 (69 app folders + `assets/`) |
| Chaucer `apps-registry.json` registered apps | 63 |
| GbotAR0 `apps/` folders audited | 16 |
| Of those, registered in `apps/registry.json` | 9 |
| Of those, unregistered stubs / utilities | 7 |
| Rhizomic links preserved | 1 (`voice-memo-bot`) |
| Existing items in the consolidation count | 17 (16 folders + 1 link) |
| Folders that stay as their own themed sub-app | 8 |
| Folders grouped into new wrappers | 8 → 3 wrappers |
| **Themed sub-apps after consolidation** | **11** |
| Preserved rhizomic links | 1 |
| Resulting application units | 12 |
| Olympus annex preserved at repo root | 1 (`00-Olympus/`) |
| Files written by this GAR | 2 (`SUBAPP-CONSOLIDATION-PLAN.md`, `subapps-manifest.json`) |

---

## 9. File locations

Byte-identical canonical copies (this GAR):

- Mac Studio: `~/Desktop/GbotAR0/apps/SUBAPP-CONSOLIDATION-PLAN.md`
- Mac Studio: `~/Desktop/GbotAR0/apps/subapps-manifest.json`
- Linux box: `/workspace/GbotAR0/apps/SUBAPP-CONSOLIDATION-PLAN.md`
- Linux box: `/workspace/GbotAR0/apps/subapps-manifest.json`

Later mirrors (not written in this GAR): `~/Desktop/GbotAR0/apps/` on MacBook Air and Mac Mini.

---

*End of SUBAPP-CONSOLIDATION-PLAN. GAR-79. Generated 2026-12-03T08:33:00-05:00 (America/Detroit). Write-forward only, zero deletions.*
