#!/bin/sh
# GAR-71: GbotAR0 Ollama/Qwen client pinned to this host's local Ollama. Usage: run-ollama-local.sh --probe --smoke | --chat "hi"
D="$(cd "$(dirname "$0")" && pwd)"
. "$D/ollama-local.env"
case " $* " in *" --model "*) exec node "$D/ollama-qwen-client.js" "$@";; *) exec node "$D/ollama-qwen-client.js" "$@" --model "$GBOTAR0_OLLAMA_MODEL";; esac
