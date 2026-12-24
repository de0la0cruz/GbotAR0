# SOP-relay-80-20-q4-7b (Effective 2026-12-15 7:43 PM ET)

**Authority.** Standing directive from Edgar de la Cruz, given live on a call 2026-12-15 7:43 PM ET (tasks GAR-178, GAR-179). Studio-only hosting order added 2026-12-15 8:06 PM ET. Write forward only, zero deletions. Where this conflicts with SOP-OllamaDefault for Relay's delegated work, this newer dated SOP wins. SOP-OllamaDefault's per-host defaults for other apps are unchanged.

## 1. Rule

Relay (GbotAR0) delegates **80% of its work** to the local Q4-quantized 7B Llama model ("QN4 7B") and personally steers the remaining **20%**: directing, reviewing and synthesizing what the 7B produces. Applies to every task from 2026-12-15 7:43 PM ET on, including GitHub repo work, machine health checks and agent-lane management.

The 7B drafts; Relay decides. Nothing the 7B writes leaves the box, gets committed, or is told to Edgar without Relay's review.

## 2. What goes to the 7B (the 80%)

- Summarizing logs, transcripts and lane statuses.
- First-draft reports and status summaries.
- Classification and triage (sort items, tag severity, group repos or lanes).
- Drafting commit messages and status tables.
- Parsing and condensing command output (git, df, uptime, tailscale, ollama, gh).

## 3. What stays with Relay (the 20%)

- Decisions, and anything that needs Edgar's approval (question cards).
- Safety, privacy and redaction checks (standing exclusions, secrets, [child] masking).
- Anything that sends, posts or messages anyone.
- git commits and pushes, GitHub settings, deletions (only on Edgar's word).
- Final review of every 7B draft: check facts against the source before use.

## 4. Endpoint and model

| Item | Value |
|---|---|
| Model tag | `llama2:7b-chat-q4_K_M` (Llama 2 7B chat, Q4_K_M, digest `fe3834f64df5`, 4.1 GB on disk, about 6.3 GB loaded, ctx 4096) |
| Host | **Mac Studio only** (agng2 Studio Ollama 0.40.13, launchd `dev.agng.studio.ollama`) |
| Primary endpoint | `http://STUDIO_TAILSCALE_IP:11434` (Studio over Tailscale, DELACRUZ identity) |
| Fallback | `http://127.0.0.1:11434` (on the Studio itself; pin 127.0.0.1, not localhost) |
| Mac Mini | Does **not** host the 7B (Edgar, 2026-12-15 8:06 PM). Do not pull or load it there. Mini callers use the Studio endpoint. |
| MacBook Air | Does not host the 7B. Calls the Studio endpoint over Tailscale. (A 4.08 GB partial blob from a stopped pull remains in `~/.ollama/models/blobs`; not deleted.) |

Notes: the Studio daemon runs with `OLLAMA_MAX_LOADED_MODELS=1` and `OLLAMA_NUM_PARALLEL=1`, so loading the 7B evicts any other resident model and requests queue one at a time. Check `ollama ps` before a burst of calls while long jobs are running. Never restart the daemon to make room.

## 5. How to call it

```sh
bin/q7 "Summarize in 5 bullets: ..."
some_command | bin/q7 "Summarize this output:"
bin/q7 -f /tmp/some.log "Summarize this log. Problems: line at the end."
```

Env overrides: `Q7_ENDPOINT`, `Q7_MODEL`, `Q7_CTX` (default 4096), `Q7_TIMEOUT`. Reply goes to stdout; endpoint, model, latency and token counts go to stderr.

Raw API: `curl -s http://STUDIO_TAILSCALE_IP:11434/api/generate -d '{"model":"llama2:7b-chat-q4_K_M","prompt":"...","stream":false}'`

## 6. Review rules (what Relay checks)

Proof run 2026-12-15 (docs/relay-q7/2026-12-15/) showed the 7B is fast (1.7–3.3 s per summary) but makes factual errors: it called failed repo creations successes, said Tailscale was "not found" on Macs where it was connected, and invented a model on the Air. So:

1. Keep each input under about 3,000 tokens (about 10 KB of log). Split bigger logs; at 4k tokens the input is truncated silently.
2. Ask for bullets plus a `Problems:` line, and tell it to state only what is in the text.
3. Spot-check every count, success/failure claim and name against the source (grep the log) before relaying.
4. Never pass secrets or private content. Redact before calling.
5. Save the raw 7B output and Relay's review side by side under docs/relay-q7/<date>/.

## 7. Lanes and routines

Edgar stopped all lanes and Relay's routines at 2026-12-15 5:02 PM ET. Lanes get this SOP when he resumes them; no lane was messaged and no routine was resumed to deploy it.
