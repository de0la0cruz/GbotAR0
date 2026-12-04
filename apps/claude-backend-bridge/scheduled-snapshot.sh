#!/bin/bash
# GbotAR0 scheduled claude-backend.json snapshot (Edgar decision 2026-12-03 21:50 ET:
# claude-backend.json stays IN Git and is committed on a schedule, every 5 minutes).
#
# Contract:
#   * Commits ONLY claude-backend.json files (tracked-modified or new), message
#     'chore(claude-backend): scheduled snapshot', using `git commit --only` so other lanes'
#     staged/unstaged edits in the live checkout are never committed or disturbed.
#   * Then fetches origin/main and rebases in a throw-away worktree (live tree is dirty, so a
#     plain `pull --rebase` there is impossible). Only claude-backend.json conflicts are
#     auto-resolved (newest local pointer wins); any other conflict aborts and is logged.
#   * Pushes with a plain non-force push to origin main (retries a few times on race).
#     Hosts without GitHub auth (the Linux box) just log PUSH-PENDING; the rebased local
#     commits are pushed later via Studio (git bundle).
#   * Moves the live checkout to the rebased tip with `git reset --keep` (never discards local
#     edits; refuses and logs if a local edit is in the way). Zero deletions, never force-push.
#   * Never reads/uses AG_NG_GITHUB_TOKEN or any GH token env var.
# Usage: scheduled-snapshot.sh [--dry-run]     Log: 00-Olympus/backend/claude-backend-snapshot.log
set -u
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
unset AG_NG_GITHUB_TOKEN GH_TOKEN GITHUB_TOKEN GH_ENTERPRISE_TOKEN GITHUB_ENTERPRISE_TOKEN
export GIT_TERMINAL_PROMPT=0 LC_ALL=C GIT_EDITOR=true
DRY=0; [ "${1:-}" = "--dry-run" ] && DRY=1
command -v timeout >/dev/null 2>&1 || timeout() { shift; "$@"; }   # macOS without coreutils
MSG='chore(claude-backend): scheduled snapshot'
REPO="${GBOTAR0_REPO:-$HOME/Desktop/GbotAR0}"
# Lead decision 2026-12-03 21:58 ET: ONLY the Mac Studio commits claude-backend.json on a schedule
# (box/Mini/Air must not; set CLAUDE_SNAPSHOT_FORCE=1 to override deliberately).
case "$(hostname -s 2>/dev/null)" in *[Ss]tudio*) ;; *) [ "${CLAUDE_SNAPSHOT_FORCE:-0}" = 1 ] || exit 0 ;; esac
HOSTTAG="$(hostname -s 2>/dev/null || echo host)"
LOG="$REPO/00-Olympus/backend/claude-backend-snapshot.log"
mkdir -p "$(dirname "$LOG")" 2>/dev/null
log() { printf '%s [%s] %s\n' "$(TZ=America/Detroit date '+%Y-%m-%d %H:%M:%S ET')" "$HOSTTAG" "$*" >> "$LOG"; }

LOCK="${TMPDIR:-/tmp}/gbotar0-claude-backend-snapshot.lock"
if ! mkdir "$LOCK" 2>/dev/null; then
  OLD="$(cat "$LOCK/pid" 2>/dev/null || true)"
  if [ -n "$OLD" ] && kill -0 "$OLD" 2>/dev/null; then exit 0; fi
fi
echo $$ > "$LOCK/pid"
WT=""
cleanup() {
  if [ -n "$WT" ] && [ -d "$WT" ]; then git -C "$REPO" worktree remove --force "$WT" >/dev/null 2>&1; rm -rf "$(dirname "$WT")" 2>/dev/null; fi
  rm -f "$LOCK/pid"; rmdir "$LOCK" 2>/dev/null
}
trap cleanup EXIT

cd "$REPO" 2>/dev/null || { log "ERROR repo not found: $REPO"; exit 1; }
git rev-parse --git-dir >/dev/null 2>&1 || { log "ERROR not a git repo"; exit 1; }
[ "$(git symbolic-ref --short -q HEAD)" = "main" ] || { log "SKIP live checkout not on main"; exit 0; }
[ -e "$(git rev-parse --git-dir)/index.lock" ] && { log "SKIP index.lock present (another git op running)"; exit 0; }

# 1) collect claude-backend.json changes (tracked-modified + new), skip any with secret-looking lines
CAND="$( { git diff --name-only -- '*claude-backend.json'; git ls-files --others --exclude-standard -- '*claude-backend.json'; } | sort -u | grep -E '(^|/)claude-backend\.json$' )"
FILES=""
SECRET_RE='(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[bp]-[A-Za-z0-9-]{10,}|BEGIN [A-Z ]*PRIVATE KEY|AG_NG_GITHUB_TOKEN"? *[:=] *"?[A-Za-z0-9_])'
for f in $CAND; do
  if grep -Eq "$SECRET_RE" "$f" 2>/dev/null; then log "EXCLUDED $f (secret-pattern match)"; else FILES="$FILES $f"; fi
done
if [ -n "$FILES" ]; then
  if [ "$DRY" = 1 ]; then log "DRY would commit:$FILES"; else
    NEW_UNTRACKED="$(git ls-files --others --exclude-standard -- $FILES)"
    [ -n "$NEW_UNTRACKED" ] && git add -N -- $NEW_UNTRACKED 2>/dev/null
    OUT="$(git commit --only -q -m "$MSG" -- $FILES 2>&1)" && log "COMMITTED $(git rev-parse --short HEAD): $(echo $FILES | wc -w | tr -d ' ') claude-backend.json file(s)" || log "WARN commit failed: $(echo "$OUT" | tr '\n' ' ' | cut -c1-200)"
  fi
fi
[ "$DRY" = 1 ] && exit 0

# 2) rebase onto origin/main in a throw-away worktree, push, then move live checkout
timeout 90 git fetch -q --no-tags origin +refs/heads/main:refs/remotes/origin/main 2>/dev/null || { log "WARN fetch failed (offline?) - local commit kept"; exit 0; }
AHEAD="$(git rev-list --count origin/main..HEAD)"; BEHIND="$(git rev-list --count HEAD..origin/main)"
if [ "$AHEAD" = 0 ] && [ "$BEHIND" = 0 ]; then exit 0; fi
if [ "$AHEAD" = 0 ]; then
  git merge -q --ff-only origin/main >/dev/null 2>&1 && log "FF live checkout to origin/main $(git rev-parse --short HEAD)" || log "PENDING ff to origin/main blocked by local edits (behind=$BEHIND)"
  exit 0
fi
TD="$(mktemp -d "${TMPDIR:-/tmp}/gbotar0snap.XXXXXX")"; WT="$TD/wt"
git worktree add -q --detach "$WT" HEAD >/dev/null 2>&1 || { log "ERROR worktree add failed"; exit 1; }

rebase_onto_origin() {
  git -C "$WT" rebase -q origin/main >/dev/null 2>&1 && return 0
  local n=0 RD; RD="$(git -C "$WT" rev-parse --absolute-git-dir)"
  while [ -d "$RD/rebase-merge" ] || [ -d "$RD/rebase-apply" ]; do
    n=$((n+1)); [ $n -gt 80 ] && break
    local C; C="$(git -C "$WT" diff --name-only --diff-filter=U)"
    if [ -z "$C" ]; then git -C "$WT" rebase --continue >/dev/null 2>&1 || git -C "$WT" rebase --skip >/dev/null 2>&1 || break; continue; fi
    if echo "$C" | grep -Evq '(^|/)claude-backend\.json$'; then
      log "CONFLICT non-claude-backend files, aborting rebase: $(echo "$C" | grep -Ev 'claude-backend\.json$' | head -3 | tr '\n' ' ')"; git -C "$WT" rebase --abort >/dev/null 2>&1; return 1
    fi
    for f in $C; do git -C "$WT" checkout --theirs -- "$f" >/dev/null 2>&1; git -C "$WT" add -- "$f"; done
    git -C "$WT" rebase --continue >/dev/null 2>&1 || git -C "$WT" rebase --skip >/dev/null 2>&1 || true
  done
  ! [ -d "$RD/rebase-merge" ] && ! [ -d "$RD/rebase-apply" ]
}
rebase_onto_origin || { log "ERROR rebase failed - live checkout untouched"; exit 1; }
NEWTIP="$(git -C "$WT" rev-parse HEAD)"

PUSHED=0
for i in 1 2 3; do
  if [ "$(git -C "$WT" rev-list --count origin/main..HEAD)" = 0 ]; then PUSHED=1; break; fi
  if PO="$(timeout 120 git -C "$WT" push -q origin HEAD:refs/heads/main 2>&1)"; then PUSHED=1; log "PUSHED origin/main -> $(git -C "$WT" rev-parse --short HEAD) (non-force)"; break; fi
  if echo "$PO" | grep -Eqi 'rejected|non-fast-forward|fetch first'; then
    timeout 90 git fetch -q --no-tags origin +refs/heads/main:refs/remotes/origin/main 2>/dev/null; rebase_onto_origin || break; NEWTIP="$(git -C "$WT" rev-parse HEAD)"
  else
    log "PUSH-PENDING (no auth or network): $(echo "$PO" | tr '\n' ' ' | cut -c1-160)"; break
  fi
done
[ $PUSHED = 1 ] || log "PUSH-PENDING rebased tip $(git rev-parse --short "$NEWTIP") kept locally"
# keep the rebased tip reachable (no ref = gc risk) and move live checkout to it
git update-ref refs/gbotar0/snapshot-tip "$NEWTIP" 2>/dev/null
OLDHEAD="$(git rev-parse HEAD)"
if [ "$NEWTIP" != "$OLDHEAD" ]; then
  if git reset -q --keep "$NEWTIP" >/dev/null 2>&1; then
    log "live checkout now at $(git rev-parse --short HEAD)"
  else
    # other lanes have uncommitted edits on paths that changed upstream: move HEAD+index only (mixed),
    # then refresh working-tree files that were clean at the old HEAD; locally edited files keep their
    # bytes (they simply show as modified vs the new tip). Nothing is deleted or overwritten.
    git reset -q --mixed "$NEWTIP" >/dev/null 2>&1 || { log "PENDING live checkout kept at $(git rev-parse --short HEAD)"; exit 0; }
    KEPT=0
    for f in $(git diff --name-only "$OLDHEAD" "$NEWTIP" --diff-filter=ACMRT); do
      OLDB="$(git rev-parse -q --verify "$OLDHEAD:$f" 2>/dev/null || true)"
      if [ -n "$OLDB" ] && [ -f "$f" ] && [ "$(git hash-object -- "$f")" = "$OLDB" ]; then git checkout -q -- "$f" 2>/dev/null
      elif [ -z "$OLDB" ] && [ ! -e "$f" ]; then git checkout -q -- "$f" 2>/dev/null
      else KEPT=$((KEPT+1)); fi
    done
    log "live checkout now at $(git rev-parse --short HEAD) (mixed move; $KEPT locally-edited path(s) preserved as-is)"
  fi
fi
exit 0
