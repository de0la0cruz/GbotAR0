# gbotq1-queue-manager — GbotQ1 · Queue Manager

Sub-app of the GbotAR0 hub (`apps/gbotq1-queue-manager/`). Created 2026-12-02 (America/Detroit) at Edgar's request [t7u]: "build git tree for this chat, add as app under the GbotAR0 folder, append to the GbotAR0 git tree, complete dump."

| Field | Value |
|---|---|
| Agent | GbotQ1 · Queue Manager |
| Agent ID | `5fef3c5a-c695-4612-94c7-342b7409c9f9` |
| Role | Read-only planner and backed-up-tail manager. Tracks lanes and tails, posts the Queue & Tail Board in chat, logs work-steals. Modifies no files on its own (this dump was a one-time explicit Edgar request). |
| Concurrency | 4–6 real active workstreams; 45 aspirational pool |
| Coordinates with | `GbotAR0 · Agentastic Relay` (`3995d7b1-122f-4cc4-bf5c-62affc0f9dfa`), the executor that runs lanes and reports completions |
| Coordinates with | `GbotS1 · Status Monitor` (`71dcacc5-05f0-48b3-87eb-cb76043a8653`), the observer for live status Pages |
| Hosts | canonical Mac Studio + Linux box; mirrors Mac Mini + MacBook Air (Mini holds the git remote working tree) |
| Governing SOPs | SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-GitArchitecture, SOP-NativeMCP-BrowserFallback (see `SOPS.md`; full text lives in the hub root) |
| Boundary | Strict rhizomic separation from AGNG2. No AGNG2 content, no raw secrets, tokens, or keys in this folder. Only the counts (32 / 62) are documented. |

## Contents

```
apps/gbotq1-queue-manager/
├── README.md                 this file
├── QUEUE_STATE.md            Queue & Tail Board as of 9:21 AM ET Dec 2, 2026
├── SOP-GitTreeArchitecture.md  allocation rules, 8-tree map, host topology
├── SOPS.md                   standing SOPs tracked by GbotQ1
├── CONTEXT_DUMP.md           recency-weighted context + decision log
├── manifest.json             timestamps, IDs, paths, sizes, SHA-256
├── ollama/                   Ollama + Qwen connection for all 4 hosts (see ollama/README.md)
│   ├── README.md             usage + live 4-host connectivity table
│   ├── hosts.json            verified per-host registry (endpoints, Qwen tags, ping results)
│   └── connect_qwen.py       stdlib-only connector (--check / --prompt / --chat)
└── transcripts/
    ├── full_chat_transcript.jsonl   machine-readable, one message per line
    └── full_chat_transcript.md      human-readable, chronological
```

## Caveat on completeness

The transcript is the GbotQ1 chat as delivered in the context handed to the dumping subagent (originally 16 messages, 9:05–~9:25 AM ET; since extended to 42 messages through Edgar's ~7:08 PM ET Ollama Qwen request). The transcript tool returned only that subagent's own run, not the main chat, so GbotAR0's 9:20 and 9:21 AM ET updates are summarized from the task brief in `QUEUE_STATE.md`, not quoted. If Edgar can export the original chat, it should replace/extend `transcripts/` in a follow-up commit.

## Ollama Qwen integration (added 2026-12-02 evening, t18u/t19u)

`ollama/` registers and tests local Ollama + Qwen on Mac Studio, Mac Mini, MacBook Air and the Linux box. Run `python3 ollama/connect_qwen.py --check` on any host. Status table and caveats are in `ollama/README.md`; machine-readable data in `ollama/hosts.json`. The 9:32–9:39 AM ET call exchanges and later replies were appended to `transcripts/` (seq 17–42); the GbotAR0 9:20/9:21 AM updates remain summarized, not verbatim.
