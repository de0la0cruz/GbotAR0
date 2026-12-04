#!/bin/sh
# 00-Olympus outage launcher (GAR-63). Runs Olympus on local Ollama/Qwen with zero cloud dependency.
#   sh play-olympus-qwen.sh                 interactive
#   sh play-olympus-qwen.sh --dry-run       verify prompt pack only
#   sh play-olympus-qwen.sh --check         show installed models
#   sh play-olympus-qwen.sh --ask "…"       one-shot
DIR="$(cd "$(dirname "$0")" && pwd)"
NODE="$(command -v node || ls /opt/homebrew/bin/node "$HOME/.local/bin/node" /usr/local/bin/node 2>/dev/null | head -1)"
[ -z "$NODE" ] && { echo "node not found (needs Node 16+)"; exit 1; }
if ! curl -s -m 2 "${OLLAMA_HOST:-http://127.0.0.1:11434}/api/tags" >/dev/null 2>&1; then
  case "$*" in *--dry-run*) ;; *) command -v ollama >/dev/null 2>&1 && { echo "[olympus] starting ollama serve"; (ollama serve >/dev/null 2>&1 &); sleep 3; } ;; esac
fi
exec "$NODE" "$DIR/olympus-qwen-runner.js" "$@"
