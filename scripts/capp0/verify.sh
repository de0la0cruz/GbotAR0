#!/usr/bin/env bash
# gbotar0 capp0 verify — positive bubble evidence (Owner t2084u).
#
# Law: composer cleared of needle ≠ bubble landed (FALSE_PASTE_LANDED / RCA b6ff89ad…).
# VERIFIED_BUBBLE=true only if shot/OCR/AX shows needle (or distinctive tokens)
# in chat-thread evidence — NOT merely empty composer.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
source "$SCRIPT_DIR/lib.sh"

usage() {
  cat <<USAGE
gbotar0 capp0 verify — require positive bubble evidence for a paste needle

Usage:
  gbotar0 capp0 verify --needle "…" [--shot PATH]
  gbotar0 capp0 verify --needle "…" --shot PATH

Flags:
  --needle TEXT   required; paste identity (usually first non-empty line)
  --shot PATH     evidence PNG (default: fresh Capp0 / full screencapture)
  --tokens "a|b"  optional extra tokens if full needle is OCR-noisy

Exit:
  0  VERIFIED_BUBBLE=true
  1  VERIFIED_BUBBLE=false (FALSE_PASTE_LANDED class) or missing evidence
USAGE
}

NEEDLE=""
SHOT=""
TOKENS=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help|help) usage; exit 0 ;;
    --needle) NEEDLE="${2:-}"; shift 2 ;;
    --shot) SHOT="${2:-}"; shift 2 ;;
    --tokens) TOKENS="${2:-}"; shift 2 ;;
    *) die "unknown arg: $1" ;;
  esac
done

[[ -n "$NEEDLE" ]] || { usage; die "need --needle"; }

capp0_require_macos
STAMP="$(capp0_utc_stamp)"
RECV_DIR="$CAPP0_SHOT_DIR/verify/$STAMP"
mkdir -p "$RECV_DIR" "$GBOTAR0_HOME/state/capp0" "$CAPP0_SHOT_DIR"

if [[ -z "$SHOT" ]]; then
  capp0_require_app 2>/dev/null || true
  capp0_activate 2>/dev/null || true
  sleep 0.25
  SHOT="$RECV_DIR/evidence.png"
  if ! capp0_screenshot_window "$SHOT" 2>/dev/null; then
    capp0_screenshot "$SHOT"
  fi
fi
[[ -f "$SHOT" ]] || die "evidence shot missing: $SHOT"
SHOT_ABS="$(cd "$(dirname "$SHOT")" && pwd)/$(basename "$SHOT")"
SHOT_SHA="$(capp0_sha256_file "$SHOT_ABS")"

METHOD="none"
HAY=""
REASON="no_needle_in_evidence"

# 1) AX window haystack
AX_OUT="$(capp0_ax_chat_haystack 2>/dev/null || true)"
if [[ -n "${AX_OUT//[[:space:]]/}" ]]; then
  HAY="$AX_OUT"
  METHOD="ax"
fi

# 2) OCR — tesseract or Swift Vision
OCR_TXT="$RECV_DIR/ocr.txt"
OCR_OK=0
if command -v tesseract >/dev/null 2>&1; then
  if tesseract "$SHOT_ABS" "${OCR_TXT%.txt}" -l eng >/dev/null 2>"$RECV_DIR/ocr.err"; then
    OCR_OK=1
  fi
elif command -v swift >/dev/null 2>&1 && [[ -f "$SCRIPT_DIR/ocr_shot.swift" ]]; then
  if swift "$SCRIPT_DIR/ocr_shot.swift" "$SHOT_ABS" >"$OCR_TXT" 2>"$RECV_DIR/ocr.err"; then
    OCR_OK=1
  fi
fi
if [[ "$OCR_OK" -eq 1 && -s "$OCR_TXT" ]]; then
  HAY="${HAY}"$'\n'"$(cat "$OCR_TXT")"
  if [[ "$METHOD" == "ax" ]]; then METHOD="ax+ocr"; else METHOD="ocr"; fi
elif [[ "$METHOD" == "none" ]]; then
  METHOD="shot_only"
  REASON="no_ax_no_ocr_owner_visual_required"
fi

export CAPP0_VERIFY_NEEDLE="$NEEDLE"
export CAPP0_VERIFY_TOKENS="$TOKENS"
export CAPP0_VERIFY_HAY="$HAY"
MATCH_JSON="$(python3 - <<'PY'
import os, json, re
needle = os.environ.get("CAPP0_VERIFY_NEEDLE", "")
extra = os.environ.get("CAPP0_VERIFY_TOKENS", "") or ""
hay = os.environ.get("CAPP0_VERIFY_HAY", "") or ""
hay_l = hay.lower()
toks = []
if needle.strip():
    toks.append(needle.strip())
for t in re.split(r"[|]", extra):
    t = t.strip()
    if t and t not in toks:
        toks.append(t)
skip = {"http","https","with","from","this","that","have","will","your","into"}
for w in re.findall(r"[A-Za-z0-9_./-]{4,}", needle):
    if w.lower() not in skip and w not in toks:
        toks.append(w)
hits = []
if needle and needle.lower() in hay_l:
    hits.append({"kind": "needle", "value": needle[:120]})
for t in toks:
    if needle and t.lower() == needle.lower():
        continue
    if len(t) >= 4 and t.lower() in hay_l:
        hits.append({"kind": "token", "value": t[:80]})
verified = (bool(needle) and needle.lower() in hay_l) or (
    len([h for h in hits if h["kind"] == "token"]) >= 2
)
print(json.dumps({"verified": verified, "hits": hits[:12], "hay_len": len(hay), "tokensTried": toks[:12]}))
PY
)"

VERIFIED="$(python3 -c 'import json,sys; print("true" if json.loads(sys.argv[1])["verified"] else "false")' "$MATCH_JSON")"

if [[ "$VERIFIED" == "true" ]]; then
  REASON="needle_or_tokens_in_evidence"
else
  if [[ -z "${HAY//[[:space:]]/}" ]]; then
    REASON="no_ax_no_ocr_owner_visual_required"
  else
    REASON="FALSE_PASTE_LANDED"
  fi
fi

# Still in composer → never verified bubble
if [[ "$VERIFIED" == "true" ]] && capp0_composer_still_holds "$NEEDLE" 2>/dev/null; then
  VERIFIED=false
  REASON="composer_still_holds_needle"
fi

STATE_REC="$GBOTAR0_HOME/state/capp0/VERIFY.$STAMP.v1.json"
COURIER_REC="$CAPP0_SHOT_DIR/VERIFY.$STAMP.v1.json"
export CAPP0_VERIFY_MATCH_JSON="$MATCH_JSON"
export CAPP0_VERIFY_SHOT="$SHOT_ABS"
export CAPP0_VERIFY_SHOT_SHA="$SHOT_SHA"
export CAPP0_VERIFY_METHOD="$METHOD"
export CAPP0_VERIFY_REASON="$REASON"
export CAPP0_VERIFY_FLAG="$VERIFIED"
export CAPP0_VERIFY_STATE_REC="$STATE_REC"
export CAPP0_VERIFY_COURIER_REC="$COURIER_REC"
python3 - <<'PY'
import json, os, datetime
doc = {
  "schema": "gbotar0.capp0.verify/1.0",
  "at": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
  "ownerCite": "t2084u",
  "rca": "FALSE_PASTE_LANDED — composer clear ≠ bubble (b6ff89ad…)",
  "needle": os.environ["CAPP0_VERIFY_NEEDLE"],
  "shot": os.environ["CAPP0_VERIFY_SHOT"],
  "shotSha256": os.environ["CAPP0_VERIFY_SHOT_SHA"],
  "method": os.environ["CAPP0_VERIFY_METHOD"],
  "verifiedBubble": os.environ["CAPP0_VERIFY_FLAG"] == "true",
  "reason": os.environ["CAPP0_VERIFY_REASON"],
  "match": json.loads(os.environ["CAPP0_VERIFY_MATCH_JSON"]),
  "law": [
    "COMPOSER_STAGED ≠ PASTE_LANDED ≠ VERIFIED_BUBBLE ≠ SIGNED",
    "empty composer alone is FALSE_PASTE_LANDED",
    "Owner visual until OCR/AX confirms when method=shot_only",
  ],
}
for p in (os.environ["CAPP0_VERIFY_STATE_REC"], os.environ["CAPP0_VERIFY_COURIER_REC"]):
    with open(p, "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
print(json.dumps(doc, indent=2))
PY

REC_SHA="$(capp0_sha256_file "$STATE_REC")"
printf '%s\n' "$REC_SHA" > "$STATE_REC.sha256"
log "capp0 verify · verifiedBubble=$VERIFIED · method=$METHOD · reason=$REASON · receipt=$STATE_REC sha=$REC_SHA"

if [[ "$VERIFIED" == "true" ]]; then
  exit 0
fi
exit 1
