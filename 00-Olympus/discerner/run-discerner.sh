#!/bin/bash
# GAR-82 Discerner launcher. Write-forward; secret-free. Foreground (exec) so launchd/nohup own the PID.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PATH="/opt/homebrew/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
GB_ROOT="$(cd "$HERE/../.." && pwd)"
for c in "${DISCERNER_CHAUCER_SYNC:-}" "$(dirname "$GB_ROOT")/Chaucer/ollama-qwen-sync" "$(dirname "$GB_ROOT")/chaucer/ollama-qwen-sync" "$HOME/Desktop/Chaucer/ollama-qwen-sync" /workspace/chaucer/ollama-qwen-sync; do
  if [ -n "$c" ] && [ -f "$c/ollama-local.env" ]; then export DISCERNER_CHAUCER_SYNC="$c"; set -a; . "$c/ollama-local.env"; set +a; break; fi
done
# SOP-OllamaDefault: always 127.0.0.1, never localhost
export PYTHONDONTWRITEBYTECODE=1
export OLLAMA_BASE_URL="http://127.0.0.1:11434"
export DISCERNER_PORT="${DISCERNER_PORT:-8795}"
exec python3 "$HERE/discerner.py"
