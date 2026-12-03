# ollama/ — GbotQ1 Ollama Qwen connection (4 hosts)

Wires GbotQ1 · Queue Manager to local **Ollama + Qwen** on every host (Edgar's t18u/t19u request, 2026-12-02). Read-only registry and a stdlib-only connector; nothing here pulls models, writes files, or stores secrets.

Verified live 2026-12-02 ~19:27 ET (America/Detroit):

| Host | Ollama | Daemon | Qwen models | Default | Live ping (`Reply OK`) |
|---|---|---|---|---|---|
| Mac Studio (EdgarsMacStudio) | daemon 0.40.13 (client 0.40.19) | running | `qwen2.5:1.5b-instruct`, `qwen2.5:0.5b` | `qwen2.5:1.5b-instruct` | PASS (`qwen2.5:1.5b-instruct`, 0.1s) |
| Mac Mini (Edgars-Mac-mini) | 0.33.0 | running | `qwen2.5:7b-instruct` | `qwen2.5:7b-instruct` | PASS (`qwen2.5:7b-instruct`, 4.6s) |
| MacBook Air (Edgars-MacBook-Air) | 0.40.19 | running | `qwen2.5-coder:7b`, `qwen3.5:9b` | `qwen2.5-coder:7b` | PASS (`qwen2.5-coder:7b`, 9.5s) |
| Linux box (cloud, /workspace) | 0.40.19 | running | `qwen2.5:1.5b-instruct` | `qwen2.5:1.5b-instruct` | PASS (`qwen2.5:1.5b-instruct`, 2.9s) |

Details, LAN IPs, per-host notes: `hosts.json`.

## Usage

```bash
cd apps/gbotq1-queue-manager
python3 ollama/connect_qwen.py --check                 # auto-detect host, verify /api/tags, ping "Reply OK"
python3 ollama/connect_qwen.py --check --all-local     # ping every Qwen tag on this host
python3 ollama/connect_qwen.py --prompt "Summarize the queue"          # /api/generate with GbotQ1 system context
python3 ollama/connect_qwen.py --chat --prompt "What is the cap?"      # /api/chat with GbotQ1 system context
python3 ollama/connect_qwen.py --host air --check --json               # registry host (endpoints are loopback: run on that host)
python3 ollama/connect_qwen.py --endpoint http://127.0.0.1:11434 --model qwen2.5:1.5b-instruct --prompt "Reply OK"
```

Exit codes: `0` ok, `1` endpoint unreachable, `2` no Qwen installed, `3` inference failed. Python 3.8+, no dependencies. `OLLAMA_HOST_URL` overrides the endpoint.

## Notes

- All Ollama daemons listen on `127.0.0.1:11434`; port 11434 is not reachable across the LAN (tested from the Mini). `--host X` therefore only works when run on host X, or after Edgar deliberately exposes a daemon. That setting was not changed.
- **Box**: `ollama pull` fails in the sandbox (registry blob host resolves to a non-public address). Qwen2.5-1.5B-Instruct q4_k_m came from the official `Qwen/Qwen2.5-1.5B-Instruct-GGUF` repo and was imported with `ollama create`. The GGUF is not in git.
- **Studio**: no Qwen was installed at audit time; `qwen2.5:1.5b-instruct` was imported from the official GGUF (same file and model ID as the box) because `ollama pull qwen2.5:7b-instruct` ran at ~1 MB/s and was stopped at ~7% (resume with `ollama pull qwen2.5:7b-instruct`). A `qwen2.5:0.5b` tag also appeared during the task from another process.
- **Air**: `qwen3.5:9b` cannot load while `qwen2.5-coder:7b` is resident (8 GiB RAM); default is `qwen2.5-coder:7b`.
- **Mini**: `qwen2.5:7b-instruct` (default). The Mini is below the 1 GiB free-disk SOP floor, so nothing was pulled or written there.
- Governance: SOP-GitArchitecture (no AGNG2 content, no secrets), SOP-Sequentialism, SOP-Parallelism, zero deletions.
