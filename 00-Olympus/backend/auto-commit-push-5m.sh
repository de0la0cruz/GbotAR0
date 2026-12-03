#!/bin/bash
# GAR-78 — GbotAR0 5-minute write-forward auto-commit & push.
#
# Safety contract (never relaxed):
#   * NEVER force-push. NEVER delete, reset, rebase, checkout, or touch HEAD/main/the real index.
#   * NEVER reads or uses AG_NG_GITHUB_TOKEN (or any GH/GITHUB token env var): they are unset here.
#     Auth is the existing `gh`/osxkeychain git credential helper only.
#   * Commits are built with git plumbing (temporary index + commit-tree + update-ref) onto the
#     dedicated branch  auto-sync/studio-main  so `main` (diverged from origin/main) is never moved
#     and other agents' working-tree edits are never disturbed.
#   * Secret-pattern pre-check runs on every added line BEFORE a file is allowed into the commit;
#     flagged files are left out (and logged by name + pattern class, never by value).
#   * Pushes only  refs/heads/auto-sync/studio-main -> origin  as a plain fast-forward push.
#     If the remote branch has diverged, the tick logs DIVERGED and skips (never forces).
#   * Optional: AUTO_PUSH_MAIN=1 also fast-forwards origin/main from the sync branch, only when the
#     branch tip descends from origin/main (pure fast-forward). Default OFF.
#
# Usage: auto-commit-push-5m.sh [--dry-run]     (or DRY_RUN=1)
# Log:   00-Olympus/backend/auto-commit-5m.log   (append-only, one line per event, ET timestamps)
set -u
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
unset AG_NG_GITHUB_TOKEN GH_TOKEN GITHUB_TOKEN GH_ENTERPRISE_TOKEN GITHUB_ENTERPRISE_TOKEN
export GIT_TERMINAL_PROMPT=0 GIT_OPTIONAL_LOCKS=0 LC_ALL=C

DRY="${DRY_RUN:-0}"; [ "${1:-}" = "--dry-run" ] && DRY=1
REPO="${GBOTAR0_REPO:-$HOME/Desktop/GbotAR0}"
BRANCH="${SYNC_BRANCH:-auto-sync/studio-main}"
REMOTE="${SYNC_REMOTE:-origin}"
MAX_FILE_BYTES="${MAX_FILE_BYTES:-10485760}"   # files > 10 MB are left out of the commit (logged)
LOG="$REPO/00-Olympus/backend/auto-commit-5m.log"
HOSTTAG="$(hostname -s 2>/dev/null || echo host)"
mkdir -p "$(dirname "$LOG")" 2>/dev/null

et() { TZ=America/Detroit date '+%Y-%m-%d %H:%M:%S ET'; }
log() { printf '%s [%s%s] %s\n' "$(et)" "$HOSTTAG" "$([ "$DRY" = 1 ] && echo ' DRY')" "$*" >> "$LOG"; }

# --- single-instance lock (mkdir is atomic; stale lock reclaimed only if its pid is dead) ---
LOCK="${TMPDIR:-/tmp}/gbotar0-autocommit5m.lock"
if ! mkdir "$LOCK" 2>/dev/null; then
  OLD="$(cat "$LOCK/pid" 2>/dev/null || true)"
  if [ -n "$OLD" ] && kill -0 "$OLD" 2>/dev/null; then log "tick skipped: another tick running (pid $OLD)"; exit 0; fi
  echo $$ > "$LOCK/pid" 2>/dev/null
else
  echo $$ > "$LOCK/pid"
fi
TMPIDX="$(mktemp -t gbotar0idx.XXXXXX)"; rm -f "$TMPIDX"
cleanup() { rm -f "$TMPIDX" "$TMPIDX.lock" 2>/dev/null; rm -f "$LOCK/pid" 2>/dev/null; rmdir "$LOCK" 2>/dev/null; }
trap cleanup EXIT

cd "$REPO" 2>/dev/null || { log "ERROR repo not found: $REPO"; exit 1; }
git rev-parse --git-dir >/dev/null 2>&1 || { log "ERROR not a git repo: $REPO"; exit 1; }
log "tick start (dry=$DRY) HEAD=$(git rev-parse --short HEAD 2>/dev/null) branch=$(git symbolic-ref --short -q HEAD || echo detached)"

# --- fetch remote-tracking refs only (never touches working tree, main, or HEAD) ---
FETCH_OUT="$(timeout 90 git fetch --quiet --no-tags "$REMOTE" "+refs/heads/main:refs/remotes/$REMOTE/main" 2>&1)" || log "WARN fetch main failed: $(echo "$FETCH_OUT" | tr '\n' ' ' | cut -c1-200)"
REMOTE_SYNC="$(timeout 60 git ls-remote "$REMOTE" "refs/heads/$BRANCH" 2>/dev/null | awk '{print $1}')"
if [ -n "$REMOTE_SYNC" ] && ! git cat-file -e "$REMOTE_SYNC^{commit}" 2>/dev/null; then
  timeout 90 git fetch --quiet --no-tags "$REMOTE" "refs/heads/$BRANCH:refs/remotes/$REMOTE/$BRANCH" >/dev/null 2>&1 || true
fi
if [ -n "$(git rev-parse -q --verify "refs/remotes/$REMOTE/main")" ]; then
  AB="$(git rev-list --left-right --count "HEAD...refs/remotes/$REMOTE/main" 2>/dev/null | tr '\t' ' ')"
  log "main vs $REMOTE/main (ahead behind): $AB  (main is never modified by this script)"
fi

# --- choose parent: existing local sync branch > remote sync branch > current HEAD ---
LOCAL_SYNC="$(git rev-parse -q --verify "refs/heads/$BRANCH" || true)"
if   [ -n "$LOCAL_SYNC" ]; then BASE="$LOCAL_SYNC"; BASESRC="local-$BRANCH"
elif [ -n "$REMOTE_SYNC" ] && git cat-file -e "$REMOTE_SYNC^{commit}" 2>/dev/null; then BASE="$REMOTE_SYNC"; BASESRC="remote-$BRANCH"
else BASE="$(git rev-parse HEAD)"; BASESRC="HEAD"; fi
log "parent=$(echo "$BASE" | cut -c1-8) ($BASESRC)"

# --- build the snapshot tree in a TEMPORARY index (real index untouched) ---
export GIT_INDEX_FILE="$TMPIDX"
git read-tree "$BASE" || { log "ERROR read-tree failed"; exit 1; }
git add -A -- . >/dev/null 2>&1 || log "WARN git add reported errors (continuing with what staged)"

BLOCK_RE_PATH='(^|/)(\.env($|\.)|\.credentials/|id_rsa|id_ed25519|.*\.pem$|.*\.p12$|.*\.pfx$|.*\.key$|mcp\.bearer$|.*\.keychain(-db)?$|\.npmrc$|\.netrc$)'
SECRET_RE='(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(^|[^A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|AIza[0-9A-Za-z_-]{35}|xai-[A-Za-z0-9]{20,}|AG_NG_GITHUB_TOKEN[ ]*=[ ]*[^ ]|(api[_-]?key|secret|token|passwd|password|bearer)["'"'"' ]*[:=]["'"'"' ]*[A-Za-z0-9_/+=-]{24,})'

BLOCKED=0; BIG=0
while IFS= read -r -d '' F; do
  [ -z "$F" ] && continue
  REASON=""
  if echo "$F" | grep -Eqi "$BLOCK_RE_PATH"; then REASON="blocked-path"; fi
  if [ -z "$REASON" ]; then
    SHA="$(git ls-files -s -- "$F" | awk '{print $2}' | head -1)"
    if [ -n "$SHA" ]; then
      SZ="$(git cat-file -s "$SHA" 2>/dev/null || echo 0)"
      if [ "$SZ" -gt "$MAX_FILE_BYTES" ]; then REASON="oversize-${SZ}B"; BIG=$((BIG+1)); fi
    fi
  fi
  if [ -z "$REASON" ] && git diff --cached --text -U0 "$BASE" -- "$F" 2>/dev/null | grep -E '^\+[^+]|^\+$' | grep -Eqi "$SECRET_RE"; then REASON="secret-pattern"; fi
  if [ -n "$REASON" ]; then
    git reset -q "$BASE" -- "$F" 2>/dev/null   # restore this path in the TEMP index to the parent's state
    BLOCKED=$((BLOCKED+1)); log "EXCLUDED $F reason=$REASON (file left untouched in working tree)"
  fi
done < <(git diff --cached --name-only -z "$BASE")

TREE="$(git write-tree)" || { log "ERROR write-tree failed"; exit 1; }
BASE_TREE="$(git rev-parse "$BASE^{tree}")"
NFILES="$(git diff --cached --name-only "$BASE" | wc -l | tr -d ' ')"

NEW=""
if [ "$TREE" = "$BASE_TREE" ]; then
  log "no changes to commit (tree identical to parent) excluded=$BLOCKED"
else
  SUMMARY="$(git diff --cached --shortstat "$BASE" | sed 's/^ *//')"
  MSG="auto-sync(${HOSTTAG}): ${NFILES} file(s) @ $(et) [GAR-78]

${SUMMARY}
Write-forward snapshot via 5-minute auto-commit (plumbing, temp index). main untouched.
Excluded by safety checks this tick: ${BLOCKED}."
  if [ "$DRY" = 1 ]; then
    log "DRY would commit $NFILES file(s): $SUMMARY (excluded=$BLOCKED) tree=$(echo "$TREE" | cut -c1-8)"
    git diff --cached --name-status "$BASE" | head -60 | while read -r l; do log "DRY   $l"; done
  else
    UN="$(env -u GIT_INDEX_FILE git config user.name || true)"; UE="$(env -u GIT_INDEX_FILE git config user.email || true)"
    [ -z "$UN" ] && UN="Edgar de la Cruz (auto-commit-5m)"; [ -z "$UE" ] && UE="auto-commit@gbotar0.local"
    NEW="$(GIT_AUTHOR_NAME="$UN" GIT_AUTHOR_EMAIL="$UE" GIT_COMMITTER_NAME="$UN" GIT_COMMITTER_EMAIL="$UE" git commit-tree "$TREE" -p "$BASE" -m "$MSG")" || { log "ERROR commit-tree failed"; exit 1; }
    if [ -n "$LOCAL_SYNC" ]; then git update-ref -m "auto-commit-5m" "refs/heads/$BRANCH" "$NEW" "$LOCAL_SYNC"
    else git update-ref -m "auto-commit-5m" "refs/heads/$BRANCH" "$NEW" "0000000000000000000000000000000000000000"; fi
    [ $? -eq 0 ] && log "COMMITTED $(echo "$NEW" | cut -c1-12) on $BRANCH: $NFILES file(s), $SUMMARY (excluded=$BLOCKED)" || { log "ERROR update-ref failed (no commit recorded)"; exit 1; }
  fi
fi
unset GIT_INDEX_FILE

# --- push (plain, non-force). Push whenever local branch tip != remote branch tip (also retries earlier failures) ---
TIP="$(git rev-parse -q --verify "refs/heads/$BRANCH" || true)"
if [ "$DRY" = 1 ]; then log "DRY skip push (local tip=$(echo "${TIP:-none}" | cut -c1-8) remote tip=$(echo "${REMOTE_SYNC:-none}" | cut -c1-8))"; log "tick end (dry)"; exit 0; fi
if [ -z "$TIP" ]; then log "nothing to push (sync branch not created yet)"; log "tick end"; exit 0; fi
if [ "$TIP" = "$REMOTE_SYNC" ]; then
  log "push not needed: $REMOTE/$BRANCH already at $(echo "$TIP" | cut -c1-12)"
else
  if [ -n "$REMOTE_SYNC" ] && git cat-file -e "$REMOTE_SYNC^{commit}" 2>/dev/null && ! git merge-base --is-ancestor "$REMOTE_SYNC" "$TIP"; then
    log "DIVERGED: $REMOTE/$BRANCH ($(echo "$REMOTE_SYNC" | cut -c1-8)) is not an ancestor of local ($(echo "$TIP" | cut -c1-8)); NOT pushing, NOT forcing. Needs human/agent merge."
  else
    OUT="$(timeout 180 git push --porcelain "$REMOTE" "refs/heads/$BRANCH:refs/heads/$BRANCH" 2>&1)"; RC=$?
    if [ $RC -eq 0 ]; then log "PUSHED $REMOTE/$BRANCH -> $(echo "$TIP" | cut -c1-12) (rc=0, non-force)"
    else log "PUSH FAILED rc=$RC: $(echo "$OUT" | tr '\n' ' ' | cut -c1-300)"; fi
  fi
fi

# --- optional pure fast-forward of origin/main (default OFF) ---
if [ "${AUTO_PUSH_MAIN:-0}" = "1" ] && git merge-base --is-ancestor "refs/remotes/$REMOTE/main" "$TIP" 2>/dev/null; then
  OUT="$(timeout 180 git push --porcelain "$REMOTE" "refs/heads/$BRANCH:refs/heads/main" 2>&1)" && log "FAST-FORWARDED $REMOTE/main" || log "main ff push failed: $(echo "$OUT" | tr '\n' ' ' | cut -c1-200)"
else
  git merge-base --is-ancestor "refs/remotes/$REMOTE/main" "$TIP" 2>/dev/null && log "note: $BRANCH descends from $REMOTE/main (ff-eligible; AUTO_PUSH_MAIN=${AUTO_PUSH_MAIN:-0})" || log "note: $BRANCH does not descend from $REMOTE/main (diverged; main not touched)"
fi
log "tick end"
exit 0
