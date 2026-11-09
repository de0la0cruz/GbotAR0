#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
ID="${1:?chase id}"
shift || true
exec python3 "$ROOT/lib/lean/cli.py" provider-watch --id "$ID" "$@"
