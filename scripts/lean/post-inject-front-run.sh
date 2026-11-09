#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# One bounded local tick. No SSH, receipt glob, pane probe, model or resend.
# A Face clock STOP passes --clock-stop. --look leaves the cursor unconsumed.
exec python3 "$ROOT/lib/lean/cli.py" front-run "$@"
