#!/usr/bin/env bash
# Mac-clock chase tick. Not Bot MCP. Do not load wf-drain from here.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export GBOTAR0_HOME="${GBOTAR0_HOME:-$ROOT}"
exec "$ROOT/bin/gbotar0" chase
