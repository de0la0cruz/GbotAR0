#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# No hardcoded stale panes, UI scraping, model calls, or discarded TTY reads.
exec python3 "$ROOT/lib/lean/cli.py" poll "$@"
