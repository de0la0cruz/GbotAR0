#!/usr/bin/env bash
# Stage 1 compatibility door. No provider/process/confirmation effect.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
exec python3 -I -S "$ROOT/lib/supervisor/legacy_seat.py" "$@"
