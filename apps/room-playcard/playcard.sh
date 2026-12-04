#!/usr/bin/env bash
set -euo pipefail
OLLAMA_URL="${OLLAMA_HOST:-http://127.0.0.1:11434}"
MODEL="${GBOTAR0_OLLAMA_MODEL:-qwen2.5:1.5b-instruct}"
DISCERNER_URL="${GBOTAR0_DISCERNER_URL:-http://127.0.0.1:8795}"

cmd="${1:-help}"
shift || true

case "$cmd" in
  status|"PLAY: STATUS")
    echo "=== GbotAR0 Playcard :: STATUS ==="
    curl -sf "$OLLAMA_URL/api/tags" >/dev/null && echo "Ollama ($OLLAMA_URL): UP" || echo "Ollama ($OLLAMA_URL): DOWN"
    curl -sf "$DISCERNER_URL/health" && echo "" || echo "Discerner ($DISCERNER_URL): DOWN"
    ;;
  discern)
    text="$*"
    curl -sf -X POST "$DISCERNER_URL/discern" -H "Content-Type: application/json" \
      -d "{\"text\":$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1]))' "$text")}"
    echo ""
    ;;
  ask)
    prompt="$*"
    curl -sf -X POST "$OLLAMA_URL/api/generate" -H "Content-Type: application/json" \
      -d "{\"model\":\"$MODEL\",\"prompt\":$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1]))' "$prompt"),\"stream\":false}" \
      | python3 -c 'import json,sys; print(json.load(sys.stdin).get("response",""))'
    ;;
  *)
    echo "Usage: $0 {status | discern <text> | ask <prompt>}"
    echo "Owner Playcard: PLAY: STATUS | PLAY: RUN NEXT 3 | PLAY: SYNC & VERIFY"
    ;;
esac
