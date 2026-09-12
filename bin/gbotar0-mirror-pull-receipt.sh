#!/usr/bin/env bash
# Box-side after a successful Mini→box pull. Does not extract. Does not write canon.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export GBOTAR0_HOME="${GBOTAR0_HOME:-$ROOT}"
exec "$ROOT/bin/gbotar0" mirror-pull-receipt "${1:-}"
