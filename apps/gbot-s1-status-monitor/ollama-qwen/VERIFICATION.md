# Ollama Qwen: four-host verification (GbotS1 · Status Monitor)

Run: 2026-12-02 19:12–19:22 ET. Client: `ollama-qwen-client.js --probe --smoke` (Node), identical bytes on all four hosts
(client sha256 `5e4c5a70...47df4a0`, config sha256 `97bdc62d...4d024a7`).

| Host | Ollama | Endpoint | LAN IP | Qwen model(s) | Live ping (stream:false, ≤16 tokens) |
| --- | --- | --- | --- | --- | --- |
| Mac Studio | 0.40.13 | http://127.0.0.1:11434 | 192.168.1.156 | qwen2.5:0.5b | OK `pong` 873 ms |
| Mac Mini | 0.33.0 | http://127.0.0.1:11434 | 192.168.1.77 | qwen2.5:7b-instruct | OK `pong` 290 ms (also raw /api/chat → `OK`) |
| MacBook Air | 0.40.19 | http://127.0.0.1:11434 | 192.168.1.104 | qwen2.5-coder:7b, qwen3.5:9b | OK `pong` 28.8 s cold load (raw /api/chat → `OK`) |
| Box (cloud) | 0.40.19 | http://127.0.0.1:11434 | 172.30.0.2 | qwen2.5:0.5b, qwen2.5:1.5b-instruct | OK `pong` 142 ms |

## Findings
- Studio had **no Qwen installed** at check time (gemma4:12b, mistral, embeddinggemma only). Another agent's pulls of qwen3-coder:30b,
  qwen2.5-coder:7b and qwen2.5:7b-instruct are still downloading (~3.5 MB/s over Wi-Fi). Until they land, Studio uses tiny `qwen2.5:0.5b`.
- Box had Ollama running but **zero models**; the ollama registry blob CDN is blocked from the box. Provisioned the tiny model from HuggingFace GGUF (see hosts.json).
- Mini is 95% full (~0.9 GiB free): no pulls attempted; existing qwen2.5:7b-instruct is used.
- Studio has two daemons on port 11434 (agng2 Studio daemon 0.40.13 on 127.0.0.1 and Ollama.app on *:11434); `ollama list` / loopback hit the agng2 daemon.
- Zero deletions on any host. No secrets stored in this folder.

## Use
`node ollama-qwen-client.js --probe --smoke` · `--chat "prompt" [--model name]` · `--models`
Remote: `OLLAMA_QN_BASE=http://<lan-ip>:11434` (LAN only; Studio's Ollama.app listens on all interfaces).
