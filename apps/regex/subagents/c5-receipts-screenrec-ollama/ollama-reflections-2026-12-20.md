# Ollama Reflections — Series 3 staging (Child 5 `c5-receipts-screenrec-ollama`, `GbotR1 · REGEX`)

> Written 2026-12-20 ~10:16 AM ET. **Public-safe:** operational rules only; no private-tier content, no personal, family, court, health, finance or credential details. The private SOP was read locally for rules and is never copied here.
> WRITE_FORWARD: create-once file. Nothing posted, sent, committed or pushed.

## 1. Ollama run status (exact)

| Field | Value |
|---|---|
| Endpoint used | Mac Studio Ollama `http://100.82.160.85:11434` (Ollama 0.40.24) |
| `/api/tags` | HTTP 200; `llama3.3:70b-32k` listed (also `llama3.3:70b`, `llama3.3:70b-omb-64k`, and a HELD model that was not used) |
| `/api/ps` before (≈10:13 AM ET) | `llama3.3:70b-32k` loaded, context 32768, keep-alive pinned (far-future expiry) |
| `/api/ps` immediately before call (10:14 AM ET) | `llama3.3:70b-32k` loaded, context **16384**, expiry 10:19 AM ET — another client had reloaded the runner at 16K between checks |
| Call | `POST /api/generate`, non-streaming, 1 call, `num_ctx` 32768, temperature 0.3, num_predict 1100; 10:14:16 → 10:14:57 AM ET |
| Result | HTTP 200, done_reason `stop`; prompt 892 tokens, output 574 tokens; total 40.7 s (load 11.1 s, prompt eval 2.2 s, eval 27.4 s) |
| `/api/ps` after (10:15 AM ET) | `llama3.3:70b-32k` loaded, context 32768, keep-alive pinned again |
| Codex check | Not possible from the box (no Studio shell). Proxy: no 128K `llama3.3:70b` Codex runner was loaded in any `/api/ps` snapshot. |
| Mini fallback | Checked only for reachability: `http://edgars-mac-mini.tail9ff217.ts.net:11434/api/ps` HTTP 200, `gemma4:12b` loaded. Not used. |
| Box-local Ollama | No listener on `127.0.0.1:11434`; not started. |
| Prompt content | Bounded, public-safe operational excerpts only (SOP rules and lane reflection summaries). No private-tier text sent. |

**Deviation to report honestly:** the pre-call `/api/ps` showed the runner at 16K context, but the request asked for 32K, so the 11.1 s load indicates the runner was reloaded at 32K. This departs from the compute-hygiene rule "reuse a loaded runner with its exact tag and num_ctx". After the call the runner was back at 32K with pinned keep-alive (the state seen at 10:13). Future calls from this lane must copy the `context_length` from the `/api/ps` snapshot taken right before the call.

Split: 1 local Ollama synthesis call did the drafting pass; the child audited it against the sources and assembled this file (the 20%). Raw request and response are kept on the box at `/workspace/regex-c5-scratch/` (request sha256 `f287faba5838e9033c084b3bc07fd7d885e901fcfb4cd7a494df4c88c247da26`, response sha256 `5453ecb42bfdb20d961bdc48cb916e6f2ad2100b0584f2bd7a94d1395f1340af`).

## 2. Raw model output (verbatim, `llama3.3:70b-32k`)

### (a) How to Work with Edgar
* Ensure all instructions from Edgar are in his own words, voice, or text to maintain authority and authenticity.
* When receiving new instructions, restate the new order in one line, archive the old one, and pivot without defensiveness to ensure a smooth transition.
* Lead with the answer in 1-2 sentences, providing evidence and next steps in a warm, direct, and concise manner.
* Implement the 80/20 rule, where local synthesis handles ~80% of deep reading and synthesis, and the agent handles 20% for steering and auditing.
* Record and log all interactions, including host, model, calls, tokens, and elapsed time, to ensure transparency and accountability.
* Ensure all files and records are public-safe, as the playable folder may be picked up by a public repo auto-commit hook.

### (b) How to Work with the AI
* Act first on everything reversible and in scope, asking only at a hard gate or a genuine collision of instructions to minimize delays.
* Provide a consolidated decision card when asking for clarification, and never repeat a status already given or a question already answered.
* Use the "read" function to verify against live disk/ledger before answering a stale status, ensuring accuracy and up-to-date information.
* Prepare everything, stop before the act, and show exact target + exact content + consequence to ensure careful planning and execution.
* Implement compute hygiene by reading /api/ps before calling, reusing loaded runners, and never evicting another client's model or restarting Ollama.
* Use a Cosmos-style posting ledger to ensure append-only, hash or receipt per leg, fork/duplication detection, and remainder list.

### (c) How to Work with the System
* Implement write-forward approach, appending or versioning instead of replacing, deleting, or overwriting, and use dated backups before rewriting canon.
* Ensure every state claim carries a receipt (path + bytes + SHA-256, permalink, ledger row) or is labeled PENDING/REPORTED/BLOCKED, using status words: COMPLETE, EXISTING, PENDING, REPORTED, BLOCKED, HOLD.
* Size production to posting capacity, closing older owed legs first, and resuming from the last posted item on each platform.
* Implement duplicate-check before every leg, and never disturb Ollama, Codex, tmux, or launchd sessions that were not launched by the agent.
* Record rules in playable folders at the end of every task, ensuring future sessions inherit them, and date work by in-file timestamps, ledger rows, and live checks.
* Use a max of 5 child slots per agent, reusing the existing child with the most context, and ensure every agent and child writes a session log and reflections.

## 3. Audit of the model output (child, 20%)

- No invented facts, names or metrics; all points trace to the supplied excerpts.
- Mostly restatement, not improvement; pillars are partly mis-sorted (the 80/20 split and telemetry landed under Edgar; ledger and compute hygiene landed under "the AI").
- Generic "implement" phrasing; little specific to a staged 7-platform run.
- The audit below keeps the model's usable points and adds concrete Series 3 staging improvements.

## 4. Audited synthesis — three pillars

### (a) How to Work with Edgar
1. Treat the Series 3 order as relayed context until Edgar's own words authorize live posting; staging, receipts and drafts proceed, posting waits.
2. Lead every report with the state in one or two sentences: what is staged, what is PENDING approval, what is BLOCKED and why. Then receipts (path, bytes, SHA-256), then next step.
3. Hand Edgar one consolidated approval card for the run: per platform, the resume point, the exact items, the exact captions and images, and the consequence — lettered choices with A as the single recommendation.
4. When he changes the order mid-flight, restate the new order in one line, keep the old one as history, and continue from the staged state without resetting.
5. Report each leg as it goes live with its receipt; never call anything posted, GREEN or LIVE without a permalink or file receipt he can open.
6. Keep system register (gates, lanes, HOLD) out of messages to him; never imitate his voice in captions.

### (b) How to Work with the AI
1. Parent and children share one ledger and one writer per resource; children write only inside their own `subagents/<name>/` folder plus the folders they were assigned.
2. Every child reads the SOP, the parent's reflections and the latest session log before acting, and writes its own playable activity log before going offline.
3. Audit every model output against its sources before using it; this run's output mostly restated the sources and mis-sorted pillars.
4. Before any Ollama call, read `/api/ps` and match the loaded runner's exact tag and `context_length`; send calls one at a time; never unload or restart another client's model. (This run missed the context match; see §1.)
5. Act first on reversible staging work; stop at any outward-act gate and ask once, consolidated.
6. Coordinate through GbotAR0 as the lens before external acts; non-blocking status uses non-priority messages.

### (c) How to Work with the System
1. Ledger: `/workspace/GbotAR0/apps/regex/receipts/series3-agng-rhizome-ledger.jsonl` is append-only. Each posted leg appends one block with `seq`, ET timestamp, platform, item, permalink or file receipt, duplicate-check result, `prev_hash` (the previous block's `sha256`) and its own `sha256`. "Posted" is a receipt state, not a memory.
2. Per-platform resume: keep an owed-legs table (platform · route · last posted item · next item · status · receipt · duplicate-check) so lagging platforms catch up from their own last posted item.
3. Unknown effects: a timeout or lost session is quarantined as PENDING and checked on the live platform before any retry; never blind-retry.
4. Rate limit or block on one platform: stop that platform, record its remaining queue, continue the others.
5. Screen recording: record each posting run to `/workspace/GbotAR0/apps/regex/recordings/` with the verified ffmpeg x11grab template (see the activity log) and log the exact path, bytes and SHA-256 beside the leg's receipt.
6. WRITE_FORWARD everywhere: create-once or versioned files, append-only logs and ledger, zero deletions; identity is bytes and SHA-256.
7. Public-repo guard: `apps/regex/` is not gitignored in the public GbotAR0 repo, so every file here stays public-safe and passes a privacy scan.
8. Date work by in-file ET timestamps and ledger rows, not box mtimes.
