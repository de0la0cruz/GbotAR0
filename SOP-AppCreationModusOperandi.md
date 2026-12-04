# SOP-AppCreationModusOperandi (Effective 2026-12-03)

**Authority.** Standing modus operandi from Edgar de la Cruz, given 2026-12-03 on live voice call `voice:call-305d435e-fa81-40b3-9f0d-1e532bd41afd` (GAR-80), and refined the same morning with the Active Discernment-and-Filing Layer (Discerner Protocol). Sibling of SOP-GitArchitecture, SOP-OllamaDefault, SOP-Four-Host-Maximization, SOP-WorkStealing; companions SOP-Parallelism, SOP-Sequentialism, SOP-NativeMCP-BrowserFallback. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, maximum rigor, no undo, zero deletions. Never force-push. Never touch `AG_NG_GITHUB_TOKEN`.

## 0. Master task list — creation-basis pointer (read-only record)

This pointer was verified read-only on 2026-12-03 (America/Detroit). The path named in the request, `~/Desktop/GbotAR0/master-task-list/`, does **not** exist on Mac Studio, Mac Mini, or MacBook Air. The canonical creation basis is the path-scoped app below. This SOP records the pointer only; it does not modify `apps/master-task-list/` or any GAR-77 / GAR-78 / GAR-79 files.

### 0.1 GbotAR0 — single source of truth for creating every app

| Host | Path |
|---|---|
| Mac Studio, Mac Mini, MacBook Air | `~/Desktop/GbotAR0/apps/master-task-list/` |
| Box (Linux / Muse computer) | `/workspace/GbotAR0/apps/master-task-list/` |
| GitHub hub (intended) | `https://github.com/de0la0cruz/GbotAR0/tree/main/apps/master-task-list` inside `https://github.com/de0la0cruz/GbotAR0.git`, branch `main` |

Canonical files inside that directory (observed 2026-12-03):

- `master-task-list.json` — machine source of truth (`schemaVersion` 1.1.0; last generated 2026-12-02 7:30 PM ET)
- `MASTER-TASK-LIST.md` — human index (numbered table, gleaning window, links to MO / SOPs)
- `tasks/NNN-<slug>.md` — one versioned, append-only file per numbered task
- `modus-operandi.md`, `sops.md`, `reapportionment.md` — standalone sections generated from the JSON
- `append-task.js` — path-scoped add/update/regen CLI (`--commit` is local only and never force-pushes)
- `app.manifest.json` — app manifest (`gitTree.scope` = `apps/master-task-list/` inside the GbotAR0 hub; `standaloneRepo` is not created and needs Edgar's approval)
- Isolated rooms: `ai-activity/`, `edgar-messages/`; Cosmos proposals only in `cosmos-ledger-proposals/`

**Honesty note (2026-12-03 ~8:31 AM ET).** The directory is present and byte-mirrored on all four hosts, but on Studio it is still untracked in `~/Desktop/GbotAR0` (Studio `main` was ahead 3 / behind 43 vs `origin/main`). This SOP does not stage or alter those files.

### 0.2 Chaucer — structural formulation to copy (read-only)

Chaucer is the structure-and-formulation model for new app trees, not a second competing source of truth for GbotAR0 app *content*.

| Host | Path |
|---|---|
| Mac Studio, Mac Mini, MacBook Air | `~/Desktop/Chaucer/` |
| Box | `/workspace/chaucer/` (lean sync: `mcp-bridge/`, `ollama-qwen-sync/`; not the full Chaucer tree) |

Observed formulation anchors on Studio (read-only, 2026-12-03):

- Tree docs: `~/Desktop/Chaucer/GIT-TREE.md`, `~/Desktop/Chaucer/INSTRUCTIONS.md`, `~/Desktop/Chaucer/SOP-CONSOLIDATED.md`
- Playable master-task-list app: `~/Desktop/Chaucer/Apps/master-task-list/` (`INSTRUCTIONS.md`, `REFERENCE.md`, `PLAY.html`, `PLAYBOOK.md`, `README.md`, `TASKS.json`, `SOP-CONSOLIDATED.md`, `execution-log.md`, `master-task-list.md`)
- The same instruction-and-reference + playable skeleton is used by adopted Chaucer apps under `~/Desktop/Chaucer/Apps/` and `~/Desktop/Chaucer/CONSOLIDATED-APPS/` (example: `answering-bell/`, `ollama-engine-room/`)
- Root ledgers (do not treat as the GbotAR0 source of truth): `~/Desktop/Chaucer/master-task-list.md`, `~/Desktop/Chaucer/agent-task-list.md`

**Honesty note.** As of 2026-12-03, `~/Desktop/Chaucer` is **not** a git working tree on Studio, Mini, or Air (no `.git` at that root). Do not initialize one as a side effect of applying this SOP.

## 1. The master task list is the single source and basis for creating every app

Every app is authorized by one or more items on the GbotAR0 master task list in §0.1. No app is invented off-list. Creating an app starts by reading the authorizing task (and its dependencies), then filing the new app as a write-forward result of that task. Chaucer supplies the *structure* to copy (§0.2, §3); the master task list supplies the *reason* and the *work item*.

## 2. Every app is instruction-and-reference based and playable, modeled on BioLama

Edgar's standing model is BioLama: an app is not a static folder of notes. It is instruction-and-reference based, and it is playable.

Each new app — and each GbotAR0 sub-app under `apps/` — must include at least this Chaucer/BioLama playable set (names may be extended, never silently dropped):

| File | Role |
|---|---|
| `INSTRUCTIONS.md` | How to run and operate the app |
| `REFERENCE.md` | Canonical references, links, and constraints |
| `PLAY.html` and/or `PLAYBOOK.md` | The playable entry |
| `README.md` | Short landing page |
| `TASKS.json` | Machine-readable task hook for the app |
| `execution-log.md` | Append-only execution history |

Local execution of any playable or autonomous behavior of GbotAR0 or Chaucer routes through **local Ollama** per `SOP-OllamaDefault.md`: endpoint `http://127.0.0.1:11434` (never the hostname `localhost` on Studio), that host's verified default model, and the GAR-71 launchers / `ollama-local.env` files. A remote or cloud model is an exception that requires Edgar's explicit instruction for that run.

## 3. Each app gets its own Git tree, copied from the Chaucer app's structure and formulation

1. Copy the Chaucer formulation in §0.2 and the BioLama file set in §2 into the new app's tree. Do not merge Chaucer's (or AGNG2's) git history into the new tree.
2. Each app gets its **own Git tree** — a separate repository when Edgar approves one, otherwise a path-scoped tree under the GbotAR0 hub (`apps/<app>/`) until that approval. `app.manifest.json` for `master-task-list` already records that a standalone repo has not been created.
3. GbotAR0 remains the rhizomic hub (`SOP-GitArchitecture.md`). Apps may be linked by manifest / external reference (example already in force: private `https://github.com/de0la0cruz/voice-memo-bot`). Histories are never merged across GbotAR0, AGNG2, Chaucer, or sibling app repos as part of ordinary app creation.
4. New trees follow the same git rules as GbotAR0: clean linear-intent history, secret-pattern scan before every commit, no force-push, no history rewrite, GbotAR0-scoped credentials only, never `AG_NG_GITHUB_TOKEN`.

## 4. Five-minute auto push-and-commit, cross-device action logging, and sub-app consolidation remain in force

These rules from the prior standing request remain in force, under strict write-forward-only mode, maximum rigor, and no undo. This SOP does not modify GAR-77 / GAR-78 / GAR-79 files.

1. **Five-minute auto push-and-commit.** The existing GAR-78 hook is the implementation on Studio: `~/Desktop/GbotAR0/00-Olympus/backend/auto-commit-push-5m.sh`, append-only log `~/Desktop/GbotAR0/00-Olympus/backend/auto-commit-5m.log`, dedicated branch `auto-sync/studio-main`. It must never force-push, never rewrite `main`/HEAD, never use `AG_NG_GITHUB_TOKEN` or other GH token env vars, and it must skip (not force) if the remote sync branch has diverged. This hook runs *after* the Discerner has classified and filed (§5). It is not itself the classifier.
2. **Cross-device action logging.** Every prompt, message, and action taken on any device — Mac Studio, Mac Mini, MacBook Air, the Muse computer / box, iPhone 16, iPhone 12, or any host GbotAR0 or Chaucer runs on — is captured as a Discerner input event (§5.3) and, after classification, updates the corresponding GbotAR0 or Chaucer app folder in near real time. Passive dump-into-git without discernment is not compliance.
3. **Sub-app consolidation.** Inside GbotAR0, mirror Chaucer's structure by breaking work into sub-apps under `apps/` so the application set stays consolidated and streamlined, each sub-app still satisfying §1–§3.

Shared guardrails for this section and for §5: write-forward only; zero deletions until a verified forward copy exists and Edgar approves cleanup; one git writer at a time; Mini git writes halt under 1 GiB free and stay tiny-text/JSON while under the 5 GB floor; approval gates still apply (posting, purchases, public repos, live chain writes, deletions); zero fabrication (never invent GREEN or LIVE).

## 5. Active Discernment-and-Filing Layer (Discerner Protocol)

### 5.1 Role

Every prompt and every action is **not passively logged**. It is **actively discerned** by a spawned agent, program, or protocol running via local Ollama per `SOP-OllamaDefault.md`. That layer classifies the input, files it into the correct tree and path, and only then may the five-minute auto-commit/push hook pick up the filed artifacts.

### 5.2 Pipeline position

The Discerner sits **between** the app structures and the five-minute auto-commit/push hook:

```
raw prompt / action / message / transcription
  -> Discerner classify & file
  -> target app folders / master-task-list / SOPs
  -> 5-minute auto-commit / push
```

The hook must never be the first writer of an unclassified raw event.

### 5.3 Input event schema

Every captured prompt or action is normalized to this schema before classification. No secrets, tokens, passwords, session cookies, government IDs, or raw credentials may appear in the event or in any later classification or filing artifact. Use a non-secret summary plus an optional pointer or content hash, never a pasted secret.

```json
{
  "schema": "gbotar0.discerner.event/v1",
  "eventId": "<uuid>",
  "observedAt": "<ISO-8601 with offset>",
  "timezone": "America/Detroit",
  "source": {
    "host": "studio|mini|air|box|muse|iphone16|iphone12|other",
    "machineId": "<registered machine id or null>",
    "channel": "<voice:call-…|chat|app|mesh|muse|other>",
    "actor": "edgar|gbotar0|chaucer|other-agent",
    "app": "GbotAR0|Chaucer|Muse|other"
  },
  "kind": "prompt|action|message|transcription|system-event",
  "payload": {
    "summary": "<non-secret short summary>",
    "textRef": "<optional pointer or sha256, never a secret>",
    "action": "<what was requested or observed>"
  },
  "related": {
    "taskIds": [],
    "sopIds": [],
    "appIds": []
  }
}
```

Write-forward event archive (when the Discerner app is stood up; do not invent a live writer in this SOP's apply step): GbotAR0 `apps/discerner/events/`; Chaucer `Apps/discerner/events/` once that app exists.

### 5.4 Classification contract — (a) / (b) / (c)

The Discerner MUST classify every input into one of the following. Multi-label is allowed only when each label is honestly required; each label then gets its own filing action. Guessing is forbidden.

| Class | Meaning | Filing rule |
|---|---|---|
| `(a)` | A new master task list item | Append a new task in `apps/master-task-list/` through `append-task.js --add` (or an equivalent write-forward append). Never overwrite an existing `tasks/NNN-*.md`; later progress is `--update` history. |
| `(b)` | An update to the modus operandi or an SOP | Write-forward a dated entry on the relevant root `SOP-*.md` and/or `apps/master-task-list/modus-operandi.md` / `sops.md`. Newest dated instruction wins. Do not silently rewrite older authority. |
| `(c)` | Another category (subtype required) | File to the matching row in the routing table (§5.5). |

Required `(c)` subtypes:

- `app-state` — state of an existing app
- `reference-artifact` — reference material for an app
- `ledger-event` — Cosmos / double-ledger event; **proposal only** unless Edgar has approved a live chain write
- `sub-app-change` — create or update a GbotAR0 or Chaucer sub-app folder
- `isolated-room` — `ai-activity/` or `edgar-messages/` (counts and indexes only; no verbatim private text, no secrets)
- `hold-skip` — insufficient information; file a deferred record with the rationale and do not invent an app, SOP rewrite, or task

Classification record:

```json
{
  "schema": "gbotar0.discerner.classification/v1",
  "eventId": "<uuid, matches the input event>",
  "classifiedAt": "<ISO-8601 with offset>",
  "timezone": "America/Detroit",
  "host": "<host>",
  "model": {
    "endpoint": "http://127.0.0.1:11434",
    "name": "<that host's SOP-OllamaDefault default model>"
  },
  "labels": [
    {
      "class": "a|b|c",
      "subtype": "<required when class is c; else null>",
      "confidence": 0.0,
      "rationale": "<short, non-secret>"
    }
  ],
  "routes": [
    {
      "tree": "GbotAR0|Chaucer",
      "path": "<path relative to that tree root>",
      "op": "append|create-new-file|update-dated-entry"
    }
  ],
  "guardrails": {
    "writeForwardOnly": true,
    "noUndo": true,
    "zeroDeletions": true,
    "forcePush": false
  }
}
```

Low-confidence, conflicting, or unverified classifications are filed as `(c)` `hold-skip` with the rationale. Do not invent GREEN, LIVE, or a new app in order to close the ticket. Classification archives: GbotAR0 `apps/discerner/classifications/`; Chaucer `Apps/discerner/classifications/` once present.

### 5.5 Target routing table

| Class / subtype | Destination tree | Target path | Writer |
|---|---|---|---|
| `(a)` new master task list item | GbotAR0 | `apps/master-task-list/` (`master-task-list.json`, generated Markdown, new `tasks/NNN-*.md` via `append-task.js`) | Discerner or follow-on worker |
| `(b)` modus operandi / SOP update | GbotAR0 | Root `SOP-*.md`; `apps/master-task-list/modus-operandi.md`; `apps/master-task-list/sops.md` | Same; dated write-forward entry only |
| `(c)` `app-state` or `sub-app-change` | GbotAR0 or Chaucer, as applicable | `apps/<app>/` or `~/Desktop/Chaucer/Apps/<app>/` (box Chaucer: only if that app exists under `/workspace/chaucer/`) | Follow-on worker |
| `(c)` `reference-artifact` | Same as the owning app | That app's `REFERENCE.md` or `docs/` | Append or create; never delete |
| `(c)` `ledger-event` | GbotAR0 | `apps/master-task-list/cosmos-ledger-proposals/` | Proposal only; no live chain write |
| `(c)` `isolated-room` | GbotAR0 | `apps/master-task-list/ai-activity/` or `apps/master-task-list/edgar-messages/` | Counts / index only |
| `(c)` `hold-skip` | GbotAR0 | `apps/discerner/holds/` | Deferred record plus rationale |

After filing, the same Discerner or a follow-on worker updates the corresponding application folders in the respective Git trees (`GbotAR0` and `Chaucer`). Only then does the five-minute auto-commit/push hook (§4) see the change.

### 5.6 Local Ollama invocation

The Discerner runs locally, on the host that observed the event, per `SOP-OllamaDefault.md`:

1. Endpoint is always `http://127.0.0.1:11434`. On Studio, do not use the hostname `localhost` (dual-daemon pin).
2. Model is that host's verified default unless Edgar names a different *installed* local model for the run: Studio `qwen3-coder:30b`; Mini `qwen2.5:7b-instruct`; Air `qwen2.5-coder:7b`; box `qwen2.5:1.5b-instruct`.
3. Launch and env wiring go through the GAR-71 files: GbotAR0 `run-ollama-local.sh` + `ollama-local.env`; Chaucer `run-chaucer-bridge-local.sh` + `ollama-local.env`.
4. The model step is classify-only. It returns a classification record (§5.4). It does not write files, commit, push, or call side-effecting tools. A follow-on worker applies the routes under the guardrails in §5.7.
5. No cloud or remote model fallback unless Edgar explicitly authorizes that run.

### 5.7 Guardrails

- Write-forward only. Maximum rigor. No undo. Zero deletions.
- Never force-push, never rewrite history, never reset or rebase as part of filing or auto-commit.
- Never read, copy, or use `AG_NG_GITHUB_TOKEN` or any other GitHub token environment variable.
- Secret-pattern scan of staged paths must come back clean before any commit; a hit halts that commit.
- One git writer at a time. Studio is the git writer for GbotAR0 commits unless Edgar names a different writer for that step.
- Do not modify GAR-77, GAR-78, or GAR-79 files as a side effect of discernment or of applying this SOP.
- Approval gates still bind: posting, purchases, payments, public repos, live chain writes, and deletions require Edgar's explicit approval.
- Zero fabrication. Report only observed classifications, hashes, and statuses.

---

*End of SOP-AppCreationModusOperandi. Effective 2026-12-03. Authority: live voice call `voice:call-305d435e-fa81-40b3-9f0d-1e532bd41afd` (GAR-80), including the Discerner Protocol refinement. Siblings: SOP-GitArchitecture, SOP-OllamaDefault.*

---

## Addendum 2026-12-03 (EMA-3) — Standing rule: every app and nested sub-app ships `run.exe`

**Authority.** Edgar de la Cruz, 2026-12-03 (America/Detroit), via the Email & Calendar Ops request: every application inside GbotAR0 and Chaucer, and every nested sub-app within them, must have a `run.exe` that runs all of that app's play commands through Ollama, now and every time a new app is created. Write-forward only; this addendum is appended and changes nothing above it.

**Rule (binds every new app and every nested sub-app created from this date on):**

1. **`run.exe` Ollama runner.** Each app folder, and each nested sub-app folder, contains an executable `run.exe` (`#!/usr/bin/env bash`, `chmod +x`). It reads that folder's own `PLAYBOOK.md`, `INSTRUCTIONS.md`, `REFERENCE.md`, `TASKS.json` and `README.md`. It supports `./run.exe --list`, `./run.exe --help`, `./run.exe --dry-run <cmd>` and `./run.exe <play-command> [args...]`. A play command calls `${OLLAMA_HOST:-http://127.0.0.1:11434}/api/generate` with the installed Qwen model: `OLLAMA_MODEL` if set, otherwise auto-detected from `/api/tags` (host default first: `qwen3-coder:30b`, `qwen2.5:7b-instruct`, `qwen2.5-coder:7b`, `qwen2.5:1.5b-instruct`, then any `qwen*`), with fallback `qwen2.5:latest` / `qwen3:latest`. The model step is classify/plan-only (SOP-OllamaDefault §5.4/§5.7). Every run is appended write-forward to that folder's `execution-log.md`. The runner never reads `.env`, `.credentials`, or `AG_NG_GITHUB_TOKEN`.
2. **Never overwrite a custom `run.exe`.** Installers skip any folder that already has one (file or symlink) and report it as skipped.
3. **Docs and play card kept current.** The app's `INSTRUCTIONS.md`, `REFERENCE.md`, `PLAYBOOK.md` and `PLAY.html` are created or updated in the same act as the app, and list its play commands in a form `run.exe` can parse: backticked `` `NAME: command` `` forms, `N. ns.command — description` lines, `## Play: <name>` headings, or `TASKS.json` entries.
4. **Discernment-update hook.** Every chat prompt and response is evaluated by the dedicated discernment agent (Discerner Protocol above, with `./run.exe discern "<prompt>"` as the local Ollama classify-only fallback) to decide whether it should update this app, its docs, its play card and its work tree. A "no update" outcome is logged as a decision. A "yes" outcome is filed forward under the guardrails in §5.7.
5. **Mirroring and Git.** New apps and their `run.exe` files are mirrored write-forward to Studio, Mini (5 GB free-disk floor respected) and Air, and to the box. The hub is `https://github.com/de0la0cruz/GbotAR0`, with a standalone public repo only on Edgar's approval. Secret-scan comes back clean before any commit. No force-push.
6. **Installer.** Use the same template for every new app: copy the canonical `run.exe` from `GbotAR0/run.exe` into the new app folder and into each nested sub-app folder.

**Applied 2026-12-03 on Mac Studio:** `run.exe` installed in `GbotAR0` (root, `apps/*`, nested sub-apps) and in `Chaucer` (root, `Apps/*`, `CONSOLIDATED-APPS/*`, nested sub-apps). Counts are in the EMA-3 report.

*End of Addendum 2026-12-03 (EMA-3).*

## ElevenLabs Creator Voice Standard (2026-12-03)
- **Provider & Tier:** ElevenLabs AI (**Creator** subscription), operated through **Chrome**.
- **Voices:** Female or male voices in **French** or **English**, as specified per video or podcast episode.
- **Scope:** Applies to all videos and podcasts moving forward across all `GbotAR0` apps, sub-apps, standalone bot repos, and all 4 hosts (Studio, Mini, Air, box).
- **Canonical SOP:** `SOP-ElevenLabs-Voice-Standard.md` and `00-Olympus/sops/SOP-ElevenLabs-Voice-Standard.md`.



## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.

## Canonical locations for Edgar's AI Applications (2026-12-04)

**Authority.** Edgar de la Cruz, Master Team 2 room, 2026-12-04 1:43 PM America/Detroit (ET): put the location of Edgar's AI Applications in the SOP and the modus operandi so agents do not measure or copy into two different places. Write-forward only; this addendum is appended and changes nothing above it.

The canonical name is **Edgar's AI Applications**, pending Edgar's final word on **Edgar's AI Apps**. One exact path per host, plus iCloud, and the shared 53-app measuring rule, live in [`docs/sops/SOP-CANONICAL-APP-LOCATIONS.md`](docs/sops/SOP-CANONICAL-APP-LOCATIONS.md). GbotAR0, GbotE1 and GbotS1 all measure completeness against those same paths and that same manifest. Any later merge is a copy-in with zero deletions. Do not create or rename a top-level **Edgar's AI Apps** folder until Edgar says so.
