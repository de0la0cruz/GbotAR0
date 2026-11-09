#!/usr/bin/env bash
# Playable Capp0 courier — peer of `gbotar0 route send <LANE> --file … --act`.
#
# Default = LOOK (dry).
# --act   = paste + keystroke-submit until chat bubble lands (not message-bar stall).
#
# Lifecycle (peer of Agentastic INJECTED≠DONE):
#   COMPOSER_STAGED      — text still in message bar → ok=false (incomplete)
#   PASTE_LANDED         — composer cleared of needle (intermediate; not success alone)
#   FALSE_PASTE_LANDED   — composer clear but bubble NOT evidenced → ok=false (t2084u / b6ff89ad…)
#   VERIFIED_BUBBLE      — shot/OCR/AX shows needle in chat thread → ok=true (still ≠ SIGNED)
#
# RCA t1954u: Run2 claimed PASTE_ATTEMPTED while stalled in bar. Forbidden now.
# RCA FALSE_PASTE_LANDED: capp0_verify_landed only checked composer empty — insufficient.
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
  gbotar0 capp0 send --file PATH --act     # paste + fire + verify bubble
  gbotar0 capp0 fire --file PATH           # alias → send --act (t2083u)
  gbotar0 capp0 send --help

Flags:
  --file PATH   paste body (required)
  --act         perform UI paste/send (default is dry LOOK)
  --no-shot     with --act, skip screencapture evidence
  --shot-only   after prior paste, only capture a shot (debug)

Law:
  COMPOSER_STAGED ≠ PASTE_LANDED ≠ VERIFIED_BUBBLE ≠ SIGNED
  Refuse success while text remains in the message bar (t1954u).
  Refuse success on empty composer alone — need capp0 verify (t2084u FALSE_PASTE_LANDED).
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
  "schema": "gbotar0.capp0.send/1.2",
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
  "law": "COMPOSER_STAGED ≠ PASTE_LANDED ≠ VERIFIED_BUBBLE ≠ SIGNED",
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
VERIFIED_BUBBLE=false
VERIFY_RECEIPT=""
if LIFE_OUT="$(capp0_paste_and_fire "$NEEDLE")"; then
  LIFECYCLE="PASTE_LANDED"
  # Composer clear is intermediate only — require positive bubble evidence (t2084u).
else
  LIFECYCLE="COMPOSER_STAGED"
  OK=false
  EXIT=1
  log "INCOMPLETE · text still in message bar (t1954u class failure) · Owner may keystroke-submit"
fi

SHOT=""
if [[ "$NO_SHOT" -eq 0 ]]; then
  SHOT="$CAPP0_SHOT_DIR/$STAMP/after_send.png"
  if ! capp0_screenshot_window "$SHOT" 2>/dev/null; then
    capp0_screenshot "$SHOT"
  fi
  log "shot $SHOT"
fi

if [[ "$LIFECYCLE" == "PASTE_LANDED" ]]; then
  if [[ "$NO_SHOT" -eq 1 ]]; then
    log "NO_SHOT set · cannot verify bubble · FALSE_PASTE_LANDED"
    LIFECYCLE="FALSE_PASTE_LANDED"
    OK=false
    EXIT=1
    VERIFIED_BUBBLE=false
  elif "$SCRIPT_DIR/verify.sh" --needle "$NEEDLE" --shot "$SHOT"; then
    LIFECYCLE="VERIFIED_BUBBLE"
    OK=true
    EXIT=0
    VERIFIED_BUBBLE=true
    log "bubble verified · needle evidenced in shot/AX/OCR"
  else
    LIFECYCLE="FALSE_PASTE_LANDED"
    OK=false
    EXIT=1
    VERIFIED_BUBBLE=false
    log "FALSE_PASTE_LANDED · composer clear but needle not evidenced in chat (b6ff89ad…/t2084u)"
  fi
  VERIFY_RECEIPT="$(ls -1t "$GBOTAR0_HOME/state/capp0"/VERIFY.*.v1.json 2>/dev/null | head -1 || true)"
fi

RECEIPT_NAME="RELAY_CAPP0_SEND.$STAMP.v1.md"
RECEIPT_BODY=$(cat <<MD
# Relay Capp0 send receipt

- status: \`$LIFECYCLE\`
- ok: \`$OK\`
- verifiedBubble: \`$VERIFIED_BUBBLE\`
- measuredAtUtc: \`$(date -u +%Y-%m-%dT%H:%M:%SZ)\`
- tool: \`gbotar0 capp0 send --act\` (schema 1.2)
- conversation: \`$CAPP0_CONVERSATION\`
- app: \`$CAPP0_APP_NAME\` / \`$CAPP0_BUNDLE_ID\`
- file: \`$FILE\`
- fileSha256: \`$FILE_SHA\`
- clipboardSha256: \`$CLIP_SHA\`
- needle: \`$NEEDLE\`
- evidenceShot: \`${SHOT#$GBOTAR0_HOME/}\`
- verifyReceipt: \`$VERIFY_RECEIPT\`

## Law

- COMPOSER_STAGED ≠ PASTE_LANDED ≠ VERIFIED_BUBBLE ≠ SIGNED
- Refuse success while text remains in the message bar (Owner t1954u)
- Empty composer alone is FALSE_PASTE_LANDED — require \`gbotar0 capp0 verify\` (Owner t2084u / RCA b6ff89ad…)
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

python3 - "$GBOTAR0_HOME" "$OK" "$LIFECYCLE" "$VERIFIED_BUBBLE" "$FILE" "$FILE_SHA" "$CLIP_SHA" "$NEEDLE" "$CAPP0_CONVERSATION" "$GBOTAR0_HOME/receipts/$RECEIPT_NAME" "$REC_SHA" "$SHOT" "$VERIFY_RECEIPT" <<'PY'
import json, sys
from pathlib import Path
(home, ok, life, bubble, file, fsha, csha, needle, conversation, receipt, rsha, shot, verify) = sys.argv[1:]
sys.path.insert(0, str(Path(home) / "lib"))
from lean.courier import record_courier
data = {
  "schema": "gbotar0.capp0.send/1.3", "look": False, "act": True,
  "ok": ok == "true", "lifecycle": life, "verifiedBubble": bubble == "true",
  "file": file, "fileSha256": fsha, "clipboardSha256": csha, "needle": needle,
  "conversation": conversation, "receipt": receipt, "receiptSha256": rsha,
  "shot": shot or None, "verifyReceipt": verify or None,
  "law": "VERIFIED_BUBBLE is transport only, not task execution",
  "next": "Read the courier receipt; no resend by implication. Await a separate Capp0 work receipt."
}
try:
    data["lean"] = record_courier(data)
except (OSError, ValueError, TypeError, KeyError) as exc:
    data["lean"] = {"ok": False, "reason": str(exc), "doNotResend": True}
print(json.dumps(data, indent=2))
PY
log "receipt $RECEIPT_NAME sha=$REC_SHA lifecycle=$LIFECYCLE ok=$OK"
exit "$EXIT"
