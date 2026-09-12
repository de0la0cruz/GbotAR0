#!/usr/bin/env bash
# Playable Capp0 courier — peer of `gbotar0 route send <LANE> --file … --act`.
#
# Default = LOOK (dry).
# --act   = paste + keystroke-submit until chat bubble lands (not message-bar stall).
#
# Lifecycle (peer of Agentastic INJECTED≠DONE):
#   COMPOSER_STAGED  — text still in message bar → ok=false (incomplete)
#   PASTE_LANDED     — composer cleared of needle → ok=true (still ≠ SIGNED)
#
# RCA t1954u: Run2 claimed PASTE_ATTEMPTED while stalled in bar. Forbidden now.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
source "$SCRIPT_DIR/lib.sh"

usage() {
  cat <<USAGE
gbotar0 capp0 send — courier a text packet into Codex Desktop conversation Capp0

Peer of:  gbotar0 route send <LANE> --file IR --act

Usage:
  gbotar0 capp0 send --file PATH           # LOOK / dry plan
  gbotar0 capp0 send --file PATH --act     # paste + fire until bubble lands
  gbotar0 capp0 send --help

Flags:
  --file PATH   paste body (required)
  --act         perform UI paste/send (default is dry LOOK)
  --no-shot     with --act, skip screencapture evidence
  --shot-only   after prior paste, only capture a shot (debug)

Law:
  COMPOSER_STAGED ≠ PASTE_LANDED ≠ SIGNED
  Refuse success while text remains in the message bar (t1954u).
  Relay never holds Owner private key.
USAGE
}

FILE=""
ACT=0
NO_SHOT=0
SHOT_ONLY=0
ARGS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help|help) usage; exit 0 ;;
    --file) FILE="${2:-}"; shift 2 ;;
    --act) ACT=1; shift ;;
    --no-shot) NO_SHOT=1; shift ;;
    --shot-only) SHOT_ONLY=1; shift ;;
    --) shift; ARGS+=("$@"); break ;;
    *) ARGS+=("$1"); shift ;;
  esac
done

if [[ -z "$FILE" && ${#ARGS[@]} -gt 0 ]]; then
  FILE="${ARGS[0]}"
fi
[[ -n "$FILE" ]] || { usage; die "need --file PATH"; }
[[ -f "$FILE" ]] || die "file not found: $FILE"
FILE="$(cd "$(dirname "$FILE")" && pwd)/$(basename "$FILE")"
FILE_SHA="$(capp0_sha256_file "$FILE")"
STAMP="$(capp0_utc_stamp)"
# needle = first non-empty line (stable identity of this paste in composer)
NEEDLE="$(python3 - <<PY
from pathlib import Path
for line in Path("$FILE").read_text().splitlines():
  if line.strip():
    print(line.strip()[:120])
    break
PY
)"

plan_json() {
  python3 - <<PY
import json
print(json.dumps({
  "schema": "gbotar0.capp0.send/1.1",
  "look": True,
  "act": False,
  "file": "$FILE",
  "fileSha256": "$FILE_SHA",
  "needle": "$NEEDLE",
  "app": "$CAPP0_APP_NAME",
  "process": "$CAPP0_PROCESS",
  "conversation": "$CAPP0_CONVERSATION",
  "next": "re-run with --act to paste+fire until PASTE_LANDED",
  "peer": "gbotar0 route send <LANE> --file … --act",
  "law": "COMPOSER_STAGED ≠ PASTE_LANDED ≠ SIGNED",
  "rca": "t1954u Run2 stalled in message bar — submit keystroke required",
}, indent=2))
PY
}

if [[ "$SHOT_ONLY" -eq 1 ]]; then
  capp0_require_macos
  capp0_activate
  shot="$CAPP0_SHOT_DIR/$STAMP/shot.png"
  capp0_screenshot "$shot"
  log "shot $shot"
  exit 0
fi

if [[ "$ACT" -eq 0 ]]; then
  log "LOOK capp0 send · file=$FILE · sha=$FILE_SHA · conversation=$CAPP0_CONVERSATION"
  plan_json
  log "dry · next= gbotar0 capp0 send --file \"$FILE\" --act"
  exit 0
fi

capp0_require_macos
capp0_require_app
mkdir -p "$CAPP0_SHOT_DIR/$STAMP" "$GBOTAR0_HOME/receipts" "$WT/.context/relay"

log "ACT capp0 send · loading clipboard · needle=${NEEDLE:0:60}"
CLIP_SHA="$(capp0_clipboard_load "$FILE")"
log "clipboard sha=$CLIP_SHA"

capp0_activate
sleep 0.3
LIFECYCLE="COMPOSER_STAGED"
OK=false
EXIT=1
if LIFE_OUT="$(capp0_paste_and_fire "$NEEDLE")"; then
  LIFECYCLE="PASTE_LANDED"
  OK=true
  EXIT=0
else
  LIFECYCLE="COMPOSER_STAGED"
  OK=false
  EXIT=1
  log "INCOMPLETE · text still in message bar (t1954u class failure) · Owner may keystroke-submit"
fi

SHOT=""
if [[ "$NO_SHOT" -eq 0 ]]; then
  SHOT="$CAPP0_SHOT_DIR/$STAMP/after_send.png"
  capp0_screenshot "$SHOT"
  log "shot $SHOT"
fi

RECEIPT_NAME="RELAY_CAPP0_SEND.$STAMP.v1.md"
RECEIPT_BODY=$(cat <<MD
# Relay Capp0 send receipt

- status: \`$LIFECYCLE\`
- ok: \`$OK\`
- measuredAtUtc: \`$(date -u +%Y-%m-%dT%H:%M:%SZ)\`
- tool: \`gbotar0 capp0 send --act\` (schema 1.1)
- conversation: \`$CAPP0_CONVERSATION\`
- app: \`$CAPP0_APP_NAME\` / \`$CAPP0_BUNDLE_ID\`
- file: \`$FILE\`
- fileSha256: \`$FILE_SHA\`
- clipboardSha256: \`$CLIP_SHA\`
- needle: \`$NEEDLE\`
- evidenceShot: \`${SHOT#$GBOTAR0_HOME/}\`

## Law

- COMPOSER_STAGED ≠ PASTE_LANDED ≠ SIGNED
- Refuse success while text remains in the message bar (Owner t1954u)
- Peer: \`gbotar0 route send\` does not claim DONE without confirmed inject

## RCA note

- Run1 2026-09-12 authority paste: multi-point cliclick → bubble LANDED
- Run2 2026-09-12 v2 permit paste: chevron miss / no verified keystroke → STAGED in bar
- Fix: keystroke submit (Cmd+Return / Return) + retries until composer clears needle

Receipt id: \`$RECEIPT_NAME\`
MD
)

for dest in "$GBOTAR0_HOME/receipts/$RECEIPT_NAME" "$WT/.context/relay/$RECEIPT_NAME"; do
  printf '%s\n' "$RECEIPT_BODY" > "$dest"
  printf '%s\n' "$(capp0_sha256_file "$dest")" > "$dest.sha256"
done
REC_SHA="$(capp0_sha256_file "$GBOTAR0_HOME/receipts/$RECEIPT_NAME")"

python3 - <<PY
import json
print(json.dumps({
  "schema": "gbotar0.capp0.send/1.1",
  "look": False,
  "act": True,
  "ok": json.loads("$OK"),
  "lifecycle": "$LIFECYCLE",
  "file": "$FILE",
  "fileSha256": "$FILE_SHA",
  "clipboardSha256": "$CLIP_SHA",
  "needle": "$NEEDLE",
  "conversation": "$CAPP0_CONVERSATION",
  "receipt": "$GBOTAR0_HOME/receipts/$RECEIPT_NAME",
  "receiptSha256": "$REC_SHA",
  "shot": "$SHOT" or None,
  "law": "COMPOSER_STAGED ≠ PASTE_LANDED ≠ SIGNED",
  "next": "if COMPOSER_STAGED: Owner keystroke or re-run --act; if PASTE_LANDED: await Capp0 work receipt",
}, indent=2))
PY
log "receipt $RECEIPT_NAME sha=$REC_SHA lifecycle=$LIFECYCLE ok=$OK"
exit "$EXIT"
