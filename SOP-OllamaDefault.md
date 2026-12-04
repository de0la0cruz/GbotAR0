# SOP-OllamaDefault (Effective 2026-12-03)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-03 (t3823u). Sibling of SOP-GitArchitecture, SOP-Four-Host-Maximization, SOP-WorkStealing; companions SOP-Parallelism, SOP-Sequentialism, SOP-NativeMCP-BrowserFallback. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, zero deletions.

## 1. Rule

Whenever **GbotAR0** or **Chaucer** are called on or run autonomously — whether on Ollama, a local app on Edgar's computers, Mesh, Grok Bot, or Muse, prompted or unprompted — route execution through local Ollama (`http://127.0.0.1:11434`) on that host by default.

This applies equally when the call comes from this Grok Bot app, from the Muse app, from Mesh, or from any other autonomous runner, and it applies whether or not a prompt was issued.

Default means:

1. Use the host-local Ollama daemon at `http://127.0.0.1:11434`. Do not use the hostname `localhost` (see the Studio dual-daemon note in §2).
2. Use that host's verified default model from the table in §2, unless Edgar names a different installed local model for that run.
3. Do not route GbotAR0 or Chaucer inference through a remote or cloud model by default. A remote path is an exception that requires Edgar's explicit instruction for that run.
4. Launch and env wiring go through the GAR-71 launchers and `ollama-local.env` files listed in §3.

## 2. Per-host default endpoints and models (verified GAR-71, 2026-12-03)

Every host uses the same endpoint. The default model is the one verified live on that host.

| Host | Machine id (prefix) | Endpoint | Default model |
|---|---|---|---|
| Mac Studio | `46e57831` | `http://127.0.0.1:11434` | `qwen3-coder:30b` |
| Mac Mini | `ec55850d` | `http://127.0.0.1:11434` | `qwen2.5:7b-instruct` |
| MacBook Air | `9a4a92f7` | `http://127.0.0.1:11434` | `qwen2.5-coder:7b` |
| Box (Linux) | — | `http://127.0.0.1:11434` | `qwen2.5:1.5b-instruct` |

**Studio dual-daemon note.** Mac Studio has two Ollama daemons bound to port 11434. `127.0.0.1` reaches the daemon that holds the installed models (including `qwen3-coder:30b`). `localhost` may resolve to `::1` and hit the empty `Ollama.app` daemon (also listening on LAN `*:11434`). Always pin `127.0.0.1`. The GAR-71 launchers already do this.

## 3. Launchers and env (GAR-71)

Source `ollama-local.env` or run the matching launcher. Do not edit the Chaucer `mcp-bridge/` tree to change the endpoint; the Chaucer launcher sources the env and then starts the existing bridge.

**GbotAR0** (`run-ollama-local.sh` + `ollama-local.env`):

- Studio / Mini / Air: `~/Desktop/GbotAR0/apps/gbot-s1-status-monitor/ollama-qwen/`
- Box: `/workspace/GbotAR0/apps/gbot-s1-status-monitor/ollama-qwen/`

Usage: `run-ollama-local.sh --probe --smoke` or `run-ollama-local.sh --chat "…"`. The launcher sources `ollama-local.env` and pins `--model` to `GBOTAR0_OLLAMA_MODEL` unless a `--model` argument is already present.

**Chaucer** (`run-chaucer-bridge-local.sh` + `ollama-local.env`):

- Studio / Mini / Air: `~/Desktop/Chaucer/ollama-qwen-sync/`
- Box: `/workspace/chaucer/ollama-qwen-sync/`

Usage: `run-chaucer-bridge-local.sh` (stdio) or with the bridge's existing `--http` flag. The launcher sources `ollama-local.env` (sets `OLLAMA_BASE_URL=http://127.0.0.1:11434` and `CHAUCER_OLLAMA_MODEL`) and execs `../mcp-bridge/server.js`.

Each host's `ollama-local.env` is local to that host. It sets `OLLAMA_BASE_URL`, `OLLAMA_QN_BASE`, `CHAUCER_HOST_ROLE`, `GBOTAR0_OLLAMA_MODEL`, and `CHAUCER_OLLAMA_MODEL`. The `OLLAMA_API_KEY=ollama` value in those files is a placeholder, not a secret.

## 4. Operating constraints

- Write-forward only. Zero deletions. No force-push, no history rewrite, no merge of diverged git histories as part of applying this SOP.
- This SOP is a byte-identical file in the GbotAR0 SOP directory (alongside `SOP-GitArchitecture.md`) and in each Chaucer `ollama-qwen-sync/` directory.
- Host notes from GAR-71 that remain in force: MacBook Air is memory-constrained; Mac Mini free disk is below the 5 GB floor and has no room for larger models; the box is limited to the installed 0.5B / 1.5B models while the Ollama registry CDN is blocked from there. Do not pull or overwrite models as part of ordinary GbotAR0 or Chaucer launches.

---

*End of SOP-OllamaDefault. Effective 2026-12-03. Authority: t3823u. Sibling: SOP-GitArchitecture.*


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
