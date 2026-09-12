#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
source "$SCRIPT_DIR/lib.sh"
capp0_require_macos
capp0_require_app
capp0_activate
geom="$(capp0_window_geom)"
log "focused $CAPP0_APP_NAME conversation=$CAPP0_CONVERSATION geom=$geom"
