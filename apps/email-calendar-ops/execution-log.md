# Execution log

Append-only double ledger. Newest entry at the top. No secrets, phones, private emails, or employer identities.

## 2026-12-03 — live Ollama play runs (probe, gmail, zoom, icloud, calendar)

- **Action.** Ran `./run.exe probe`, `gmail`, `zoom`, `icloud`, `calendar` live against local Ollama (`127.0.0.1:11434`, v0.40.13) at 11:18 AM ET. All five exited 0 in about 12 s total. Probe selected `qwen3-coder:30b` (also present: qwen2.5:7b-instruct, qwen3.5, qwen2.5-coder:7b, qwen2.5:1.5b/0.5b, gemma4:12b, mistral).
- **Result.** Each play returned a DO NOW / DO NOT / REFER brief. These are advisory only: the plays still have no live Gmail / iCloud / Calendar adapter ("synthetic board"). Live data was read separately, read-only, by the operator.
- **Bug found.** On first run every play failed with `run-lib.sh: line 168: : command not found` because `NODE_BIN` is empty inside `run_play` (the resolver ran in a subshell). Workaround: `export NODE_BIN=$(command -v node)` before `./run.exe`. Proper fix: call the node resolver in `run_play` before the `$(...)` lookups. Not patched in this run.
- **Safety.** Nothing sent; no calendar events or reminders created, edited or deleted; no commit or push.

## 2026-12-03 — run.exe + discernment-update

- **Action.** Added root `run.exe` and nested `master-task-list/run.exe` (POSIX bash, chmod +x, `--list` / `--help` / direct plays via local Ollama Qwen). Added `scripts/discern-update.js` (Discerner `127.0.0.1:8795`, Ollama `127.0.0.1:11434` fallback) and write-forward `discerner/` archive. Documented the standing rule that every new app and nested sub-app must ship `run.exe`.
- **Documentation.** `DISCERNER.md`, `scripts/discern-update.md`, updates to INSTRUCTIONS / REFERENCE / PLAYBOOK / PLAY.html / SOP / MODUS-OPERANDI / GIT-TREE.
- **Evidence.** `./run.exe --list`, `node master-task-list/append-task.js --check`, `./scripts/secret-scan.sh` (recorded after this filing).

## 2026-12-03 — public repository stand-up

- **Action.** Built the public-safe Email & Calendar Operations tree from the Chaucer 6-file playable skeleton and the GbotAR0 master-task-list schema 1.1.0. Dashboard, SOP (updated T−5 reminder, T−60 Zoom cancel, no overlaps), modus operandi, eight numbered tasks, `append-task.js`, and `scripts/secret-scan.sh`.
- **Documentation.** This log; `GIT-TREE.md`; generated `master-task-list/*.md`.
- **Evidence.** `node master-task-list/append-task.js --check` → CHECK OK (8 tasks, 12 generated files in sync). `./scripts/secret-scan.sh` → SECRET-SCAN OK. Engine smoke: T−60 CANCEL, phone-employer-calls GREEN, overlap refused. CLI `--add` / `--update` / `--check` verified on a throwaway copy.
- **Browser verification (2026-12-03).** Tabs hide correctly; T−60 CANCEL is visible until watch runs; next-open-slot is in the future; weekend / Wednesday-before-11 / 5 PM end / 15-minute gap / Tue-Thu 6–7 PM hard block all refuse; mobile 390px does not overflow.
- **Not done.** Live Gmail / iCloud / USPS / Apple Calendar adapters (require git-ignored credentials and Edgar's approval). Demo board uses synthetic fixtures only.
