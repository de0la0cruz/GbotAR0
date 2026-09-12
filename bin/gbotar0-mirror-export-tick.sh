#!/usr/bin/env bash
# Mini-side ship tick. Safe when Relay gbotar0-mini-mirror-pull is paused.
# Writes ~/Desktop/GbotAR0-shard.tgz so the next CopyToBox is one small hop.
# Does not resume the paused routine. Does not write the full tree.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export GBOTAR0_HOME="${GBOTAR0_HOME:-$ROOT}"
exec "$ROOT/bin/gbotar0" update ship
