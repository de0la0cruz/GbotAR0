# ai-notary — backend notarizer for non-local (paid third-party) AI activity

Host: `air` (MacBook Air M1, 8 GB). Part of the GbotAR0 backend, alongside
`claude-backend-bridge`.

## What it does

Every action taken on this host by an AI that is **not** a locally hosted LLM —
Claude Code (Anthropic), Codex (OpenAI), Grok (xAI) — is captured, attributed as
**paid third-party / non-local**, optionally classified by a local Ollama model,
and appended write-forward to its own hash-chained ledger.

```
Claude Code hooks ─┐
Codex rollouts ────┼─→ notary.py ─→ Ollama (classify) ─→ ai-notary-ledger-1 (hash chain)
Grok sandbox ──────┘                                  └─→ bridge feed (ai-notary-actions.jsonl)
```

## Attribution recorded per event

```json
"attribution": {
  "provider": "anthropic",      // anthropic | openai | xai | ollama
  "surface": "claude-code",     // claude-code | codex | grok | ollama-local
  "paid_third_party": true,     // the thing you asked to be flagged
  "local_llm": false,
  "non_local_ai": true
}
```

`scope.in_scope_folder` is `true` when the action's `cwd` is inside a configured
`scope_roots` entry (currently the "Edgar's AI Apps" folder). Out-of-scope
actions are still recorded — write-forward, nothing dropped — just flagged
`false`.

## Guardrails honoured

- **Write-forward only, zero deletions.** Entries are only ever appended.
- **Never forks `claude-bridge-ledger-1`.** This app keeps a *separate* chain
  (`ai-notary-ledger-1`). The existing 54k-height bridge chain is never written.
- **Never touches `AG_NG_GITHUB_TOKEN`.**
- Appends are serialized with `flock` so parallel runs cannot fork the chain.

## Commands

```bash
ai-notary status     # wiring, chain tip, model tiers, cloud availability
ai-notary backfill   # sweep existing events (windowed; structural, no LLM)
ai-notary once       # one pass over new events  (--enrich to classify)
ai-notary run        # daemon loop (launchd entrypoint)
ai-notary verify     # re-verify the whole hash chain
```

## Model tiers — and the hardware reality

This is an **8 GB M1 with a 5.3 GiB Metal budget**. Measured, not assumed:

| Tier | Model | Local RAM | Verdict |
|---|---|---|---|
| `tier_live` | `qwen2.5:1.5b-instruct` | ~1.0 GB | the only safe local daemon tier |
| `tier_deep` | `granite4.2:3b` | ~2.2 GB | manual / on-demand only |
| `tier_largest_cloud` | `nemotron-3-super` | **0 GB** | needs `ollama signin` |

**`qwen2.5:7b-instruct` must not be used by the daemon.** Measured: it resides
at 5.46 GB of 8 GB and only partially offloads (26/29 layers), after which
trivial inference calls took 90–122 s instead of ~2.4 s. It is listed in
`never_autoload_local`.

**"Largest LLM" is not achievable locally on this machine.** 8 GB RAM and a
97%-full disk cap you at a 7B, and that 7B is itself what starves the box. The
real path is Ollama **cloud** models: they run on Ollama's hardware at zero local
RAM, reached through the same `localhost:11434` the backend already uses.

```bash
ollama signin        # then: ai-notary status  →  tier_largest_cloud: AVAILABLE
```

`notary.py` probes for cloud availability once per run and switches to the cloud
tier automatically when it answers; no config edit needed.

## Classification: deterministic first, model second

A 1.5b model is not trustworthy for security judgement, so it is deliberately
not the authority:

- **`risk`** has a **deterministic floor** from pattern matching
  (`HIGH_PATTERNS` / `MEDIUM_PATTERNS`). The model may only *raise* risk above
  the floor, never lower it. Both `risk_llm` and `risk_floor` are recorded in
  every entry so you can audit which one decided.
- **`kind`** is derived from the tool name in the event (`Read`/`Glob` → read,
  `Write`/`Edit` → write, `Bash`/`function_call` → exec, `WebFetch` → net), with
  network egress patterns overriding it. `kind_source` records
  `deterministic` or `llm`.
- **`one_line`** is the only field the model truly owns, and placeholder echoes
  are discarded (falls back to the source event's own summary).

Why this matters, measured on this box: unaided, the 1.5b rated both
`rm -rf build/` and `git push origin main` as **low** risk, and classified a
`Read` of README.md as **net**. With the floor and tool-derived kind:

| Event | risk | kind |
|---|---|---|
| `rm -rf build/` | **high** (model said medium) | exec |
| `git push origin main` | medium | exec |
| `read README.md` | low | read |
| `curl -H 'x-api-key: …' https://…` | medium | **net** |
| `wrote src/app.py` | medium | write |

Warm latency is 0.5–0.8 s per event; first call after idle ~4.3 s (model load).

## Volume / disk

Full history is **353,673 events ≈ 547 MB** at ~1.5 KB/entry. The disk is 97%
full (~15 GB free), so:

- entry payloads are truncated to 220 B per field,
- `backfill.window_days` (default 7) bounds the historical sweep, and Codex
  rollout files older than the window are skipped by mtime without being parsed,
- **live capture going forward is complete** — the window only limits history.

## Install the daemon (covers future tasks)

```bash
cp /Users/edgardelacruz/Desktop/GbotAR0/apps/ai-notary/com.gbotar0.ai-notary.plist ~/Library/LaunchAgents/
launchctl load -w ~/Library/LaunchAgents/com.gbotar0.ai-notary.plist
launchctl list | grep ai-notary
```

Runs at `Nice 5`, `LowPriorityIO`, `ProcessType Background`, 15 s poll, with
`KeepAlive` on unsuccessful exit so it survives reboots and crashes.

To stop it:

```bash
launchctl unload ~/Library/LaunchAgents/com.gbotar0.ai-notary.plist
```

## Coverage notes (known limits)

- **Claude Code** — complete. Consumed from the existing hook feed
  (`claude-actions.jsonl`), so no change to your hook config was needed.
- **Codex** — rollout JSONL, filtered to `event_msg` + `response_item`.
  `world_state`, `token_usage_record`, `turn_context` and
  `inter_agent_communication_metadata` are read for `cwd`/session attribution
  but not notarized as actions (volume control). Codex also has
  `plugin_hooks = true`, so real-time hook capture is possible as a later
  upgrade.
- **Grok** — partial. `~/.grok/sandbox-events.jsonl` is sparse (23 events, last
  from July). Grok's richer activity lives in `~/.grok/agent-host-daemon/`
  (`daemon.log`, `data.sqlite`), which is not yet wired in.
- **Ollama local** — declared in config as the `local_llm: true` / `paid: false`
  counterpart so the distinction is explicit in the ledger; the `ollama_ps`
  reader is not implemented yet.
