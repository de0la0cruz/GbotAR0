#!/usr/bin/env bash
# Shared helpers for Capp0 (Codex Desktop / ChatGPT.app) courier automation.
# Owner-authorized desktop paste path — NOT signing authority; Relay remains courier only.
#
# RCA 2026-09-12 (t1954u):
#   Run1 (authority paste, manual cliclick loop) → chat bubble LANDED (Thinking).
#   Run2 (gbotar0 capp0 send --act) → Cmd+V only; send chevron miss → STALLED in message bar.
# Law: COMPOSER_STAGED ≠ PASTE_LANDED. Refuse ok until bubble verified (peer of tty-inject
#      refusing done without ExecutionReceipt / cli_confirmed).
set -euo pipefail

CAPP0_SCRIPTS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GBOTAR0_HOME="$(cd "$CAPP0_SCRIPTS_ROOT/../.." && pwd)"
# shellcheck disable=SC1091
source "$GBOTAR0_HOME/lib/common.sh"
capp0_log() { printf '[GbotAR0] %s\n' "$*" >&2; }
# Prefer capp0_log in submit path so stdout stays machine-readable

CAPP0_APP_NAME="${CAPP0_APP_NAME:-ChatGPT}"
CAPP0_PROCESS="${CAPP0_PROCESS:-ChatGPT}"
CAPP0_BUNDLE_ID="${CAPP0_BUNDLE_ID:-com.openai.codex}"
CAPP0_CONVERSATION="${CAPP0_CONVERSATION:-Capp0}"
CAPP0_SHOT_DIR="${CAPP0_SHOT_DIR:-$GBOTAR0_HOME/var/capp0-courier}"
CLICLICK_BIN="${CLICLICK_BIN:-$(command -v cliclick || true)}"
CAPP0_SUBMIT_RETRIES="${CAPP0_SUBMIT_RETRIES:-6}"

capp0_utc_stamp() { date -u +%Y%m%dT%H%M%SZ; }

capp0_sha256_file() {
  local f="$1"
  if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$f" | awk '{print $1}'
  else
    sha256sum "$f" | awk '{print $1}'
  fi
}

capp0_require_macos() {
  [[ "$(uname -s)" == "Darwin" ]] || die "capp0 send requires macOS Mini desktop"
}

capp0_require_app() {
  if ! pgrep -xq "$CAPP0_PROCESS" && ! pgrep -xq "Codex"; then
    die "process '$CAPP0_PROCESS' not running — open Codex Desktop / ChatGPT.app and pin conversation '$CAPP0_CONVERSATION'"
  fi
}

capp0_activate() {
  osascript <<APPLESCRIPT
tell application "$CAPP0_APP_NAME" to activate
delay 0.45
tell application "System Events"
  if exists process "$CAPP0_PROCESS" then
    tell process "$CAPP0_PROCESS"
      set frontmost to true
    end tell
  end if
end tell
APPLESCRIPT
}

capp0_window_geom() {
  osascript <<APPLESCRIPT
tell application "System Events"
  tell process "$CAPP0_PROCESS"
    set win to window 1
    set {x, y} to position of win
    set {w, h} to size of win
    return (x as text) & " " & (y as text) & " " & (w as text) & " " & (h as text)
  end tell
end tell
APPLESCRIPT
}

capp0_clipboard_load() {
  local f="$1"
  [[ -f "$f" ]] || die "paste file missing: $f"
  pbcopy < "$f"
  local want have
  want="$(capp0_sha256_file "$f")"
  have="$(pbpaste | shasum -a 256 | awk '{print $1}')"
  [[ "$want" == "$have" ]] || die "clipboard sha mismatch want=$want have=$have"
  printf '%s\n' "$want"
}

# Focus composer (bottom-center of content pane, left of right sidebar) then paste.
capp0_focus_composer() {
  local geom x y w h
  geom="$(capp0_window_geom)"
  read -r x y w h <<<"$geom"
  local sidebar=300
  local cx=$((x + (w - sidebar) / 2))
  local cy=$((y + h - 70))
  if [[ -n "$CLICLICK_BIN" ]]; then
    "$CLICLICK_BIN" "c:${cx},${cy}" || true
  else
    osascript -e "tell application \"System Events\" to click at {$cx, $cy}" || true
  fi
  sleep 0.2
}

capp0_paste_keys() {
  capp0_focus_composer
  osascript <<APPLESCRIPT
tell application "System Events"
  tell process "$CAPP0_PROCESS"
    set frontmost to true
    delay 0.15
    keystroke "v" using command down
  end tell
end tell
APPLESCRIPT
}

# Submit: Owner t1954u — a keystroke is required; chevron-only often leaves text in the bar.
# Order matched to successful Run1 + Owner note: Cmd+Return, Return, then chevron clicks, retry.
capp0_submit_once() {
  local geom x y w h
  geom="$(capp0_window_geom)"
  read -r x y w h <<<"$geom"
  local sidebar=300
  local content_right=$((x + w - sidebar))

  # 1) keystrokes (Owner: "a keystroke was needed to submit")
  osascript <<'APPLESCRIPT' || true
tell application "System Events"
  keystroke return using command down
  delay 0.15
  key code 36
  delay 0.15
  keystroke return using {command down, shift down}
end tell
APPLESCRIPT

  # 2) send-chevron candidates (Run1 success path)
  local pts=(
    "$((content_right - 28)),$((y + h - 52))"
    "$((content_right - 40)),$((y + h - 48))"
    "$((content_right - 24)),$((y + h - 60))"
    "$((content_right - 36)),$((y + h - 44))"
    "$((x + w - 56)),$((y + h - 48))"
    "$((x + w - 72)),$((y + h - 56))"
  )
  local p
  if [[ -n "$CLICLICK_BIN" ]]; then
    for p in "${pts[@]}"; do
      "$CLICLICK_BIN" "c:$p" || true
      sleep 0.12
    done
  else
    IFS=, read -r sx sy <<<"${pts[0]}"
    osascript -e "tell application \"System Events\" to click at {$sx, $sy}" || true
  fi
}

# Best-effort: does front window UI still hold a large composer value matching needle?
# Returns 0 if STILL_STAGED (bad), 1 if cleared / not found (good-ish).
capp0_composer_still_holds() {
  local needle="$1"
  # Escape for AppleScript string: backslash and quote
  local esc
  esc="$(printf '%s' "$needle" | python3 -c 'import sys; print(sys.stdin.read().replace("\\","\\\\").replace("\"","\\\""))')"
  local out
  out="$(osascript <<APPLESCRIPT 2>/dev/null || true
tell application "System Events"
  tell process "$CAPP0_PROCESS"
    set frontmost to true
    set hay to ""
    try
      set hay to value of text area 1 of window 1 as text
    end try
    if hay is "" then
      try
        set hay to value of text field 1 of window 1 as text
      end try
    end if
    -- also scan AXTextAreas
    if hay is "" then
      try
        repeat with t in (every text area of window 1)
          set hay to hay & (value of t as text)
        end repeat
      end try
    end if
    if hay contains "$esc" then
      return "STAGED"
    else
      return "CLEAR"
    end if
  end tell
end tell
APPLESCRIPT
)"
  if [[ "$out" == *STAGED* ]]; then
    return 0
  fi
  return 1
}

# Verify land: composer must NOT still hold the needle; optional shot for Owner.
# Exit 0 = PASTE_LANDED, 1 = COMPOSER_STAGED / unverified.
capp0_verify_landed() {
  local needle="$1"
  sleep 0.6
  if capp0_composer_still_holds "$needle"; then
    return 1
  fi
  return 0
}

capp0_screenshot() {
  local out="$1"
  mkdir -p "$(dirname "$out")"
  screencapture -x "$out"
  [[ -f "$out" ]] || die "screencapture failed: $out"
  printf '%s\n' "$out"
}

# Paste + submit with retries until composer clears of needle (first line of paste).
# Prints lifecycle to stdout last line: PASTE_LANDED | COMPOSER_STAGED
capp0_paste_and_fire() {
  local needle="$1"
  local attempt=1
  local max="${CAPP0_SUBMIT_RETRIES}"
  capp0_paste_keys
  sleep 0.35
  while [[ "$attempt" -le "$max" ]]; do
    capp0_log "submit attempt $attempt/$max (keystroke + chevron)"
    capp0_submit_once
    sleep 0.7
    if capp0_verify_landed "$needle"; then
      capp0_log "bubble land verified · composer no longer holds needle"
      printf '%s\n' "PASTE_LANDED"
      return 0
    fi
    capp0_log "composer still holds needle · retry"
    attempt=$((attempt + 1))
  done
  printf '%s\n' "COMPOSER_STAGED"
  return 1
}

# --- Bubble verify helpers (Owner t2084u / FALSE_PASTE_LANDED) ---

# Collect AX text from the front Capp0 window (chat + chrome). Positive evidence path.
capp0_ax_chat_haystack() {
  osascript <<APPLESCRIPT 2>/dev/null || true
tell application "System Events"
  tell process "$CAPP0_PROCESS"
    set frontmost to true
    set hay to ""
    try
      repeat with t in (every text area of window 1)
        try
          set hay to hay & (value of t as text) & linefeed
        end try
      end repeat
    end try
    try
      repeat with t in (every static text of window 1)
        try
          set hay to hay & (value of t as text) & linefeed
        end try
      end repeat
    end try
    try
      repeat with g in (every group of window 1)
        try
          repeat with t in (every static text of g)
            try
              set hay to hay & (value of t as text) & linefeed
            end try
          end repeat
        end try
        try
          repeat with t in (every text area of g)
            try
              set hay to hay & (value of t as text) & linefeed
            end try
          end repeat
        end try
      end repeat
    end try
    return hay
  end tell
end tell
APPLESCRIPT
}

# Window screencapture via CGWindowList / screencapture -l when window id known.
capp0_screenshot_window() {
  local out="$1"
  mkdir -p "$(dirname "$out")"
  local wid
  wid="$(osascript <<APPLESCRIPT 2>/dev/null || true
tell application "System Events"
  tell process "$CAPP0_PROCESS"
    try
      return id of window 1 as text
    end try
  end tell
end tell
APPLESCRIPT
)"
  if [[ -n "$wid" && "$wid" =~ ^[0-9]+$ ]]; then
    screencapture -x -l "$wid" "$out" 2>/dev/null || screencapture -x "$out"
  else
    # Fallback: capture front window via -w interactive is bad; use full screen.
    screencapture -x "$out"
  fi
  [[ -f "$out" ]] || return 1
  printf '%s\n' "$out"
}

# Positive bubble verify: delegates to verify.sh playable.
# Exit 0 = VERIFIED_BUBBLE; 1 = FALSE_PASTE_LANDED / unverified.
capp0_verify_bubble() {
  local needle="$1"
  local shot="${2:-}"
  local args=(--needle "$needle")
  [[ -n "$shot" ]] && args+=(--shot "$shot")
  "$CAPP0_SCRIPTS_ROOT/verify.sh" "${args[@]}"
}
