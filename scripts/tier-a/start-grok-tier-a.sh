#!/usr/bin/env bash
# Historical entry retained; Stage 1 refuses all unattended launch effects.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
exec python3 -I -S "$ROOT/lib/supervisor/legacy_seat.py" Grok "$@"
