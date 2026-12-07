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
#   * Personal-data pre-check (2026-12-06, owner request): every added line is also checked for email addresses and
#     US-style phone numbers (regexes and allowlist in the PII block below); flagged files are left out the same way
#     (logged by name + reason pii-email / pii-phone, never by value). Only ADDED lines count, so content already in a
#     file never blocks it; history and existing files are untouched.
#   * Shared lock, bounded wait (2026-12-06, owner request "fix the double launch"): com.edgar.autocommit.all runs this
#     same script for Chaucer and Capp0 every 120 s and shares the lock on purpose (one git writer at a time across the
#     mesh-linked repos). A tick that finds the lock held now WAITS up to LOCK_WAIT_SECS (default 240; Chaucer ticks take
#     ~35-45 s, GbotAR0 ticks up to ~2 min) instead of skipping, so the GbotAR0 5-minute tick no longer loses collisions.
#   * Stale-host guard on the main allowlist (2026-12-06): a host pushes to main only the allowlisted files IT changed
#     since its last sync (working tree vs merge-base of HEAD and origin/main, plus new untracked files), and never a
#     file that main changed since then. A host whose working tree lags main can no longer revert newer main content.
#   * Pushes only  refs/heads/auto-sync/studio-main -> origin  as a plain fast-forward push.
#     If the remote branch has diverged, the tick logs DIVERGED and skips (never forces).
#   * Optional: AUTO_PUSH_MAIN=1 also fast-forwards origin/main from the sync branch, only when the
#     branch tip descends from origin/main (pure fast-forward). Default OFF.
#
#   * WHY A SECOND FILE (2026-12-06): this is auto-commit-push-5m.sh plus the PII gate, the lock wait and the stale-host
#     guard. It lives at a new path because a host still running the old copy (the MacBook Air: its working tree does
#     not fast-forward) pushes its old copy of every allowlisted file it HAS over main, which reverted the old path
#     twice on 2026-12-06 (4f4fee3c, d5b17331). The old script never touches a file the host does not have, so this
#     path stays. On the Studio, com.edgar.gbotar0.autocommit5m and ~/.edgar-mirror/autocommit-all.sh run THIS file;
#     the old path is kept unchanged for hosts not yet repointed. Repoint a host only after its working tree has synced.
# Usage: auto-commit-push-5m-v2.sh [--dry-run]     (or DRY_RUN=1)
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
LOG="${AUTOCOMMIT_LOG:-$REPO/00-Olympus/backend/auto-commit-5m.log}"
HOSTTAG="$(hostname -s 2>/dev/null || echo host)"
mkdir -p "$(dirname "$LOG")" 2>/dev/null

et() { TZ=America/Detroit date '+%Y-%m-%d %H:%M:%S ET'; }
log() { printf '%s [%s%s] %s\n' "$(et)" "$HOSTTAG" "$([ "$DRY" = 1 ] && echo ' DRY')" "$*" >> "$LOG"; }

# --- single-instance lock (mkdir is atomic; stale lock reclaimed only if its pid is dead) ---
# Shared with the Chaucer/Capp0 runs of com.edgar.autocommit.all: wait for the holder (bounded) instead of skipping.
LOCK="${TMPDIR:-/tmp}/gbotar0-autocommit5m.lock"
LOCK_WAIT="${LOCK_WAIT_SECS:-240}"; WAITED=0; HOLDER=""
while ! mkdir "$LOCK" 2>/dev/null; do
  OLD="$(cat "$LOCK/pid" 2>/dev/null || true)"
  [ -n "$OLD" ] && HOLDER="$OLD"
  LM="$(stat -f %m "$LOCK" 2>/dev/null || stat -c %Y "$LOCK" 2>/dev/null)"; case "$LM" in ''|*[!0-9]*) LM="$(date +%s)";; esac
  AGE=$(( $(date +%s) - LM ))
  if { [ -n "$OLD" ] && ! kill -0 "$OLD" 2>/dev/null; } || { [ -z "$OLD" ] && [ "$AGE" -gt 900 ]; }; then
    # stale lock (holder dead, or no pid for 15 min): take it over, then make sure no other waiter took it too
    echo $$ > "$LOCK/pid" 2>/dev/null; sleep 1
    [ "$(cat "$LOCK/pid" 2>/dev/null)" = "$$" ] && { log "lock: reclaimed stale lock (holder ${OLD:-none} gone)"; break; }
    continue
  fi
  if [ "$WAITED" -ge "$LOCK_WAIT" ]; then log "tick skipped: another tick still running after ${WAITED}s wait (pid ${OLD:-?})"; exit 0; fi
  sleep 5; WAITED=$((WAITED + 5))
done
[ "$(cat "$LOCK/pid" 2>/dev/null)" = "$$" ] || echo $$ > "$LOCK/pid"
TMPIDX="$(mktemp -t gbotar0idx.XXXXXX)"; rm -f "$TMPIDX"
cleanup() {
  rm -f "$TMPIDX" "$TMPIDX.lock" "$TMPIDX.main" "$TMPIDX.main.lock" "$TMPIDX.cand" 2>/dev/null
  # release the lock only if this tick holds it
  if [ "$(cat "$LOCK/pid" 2>/dev/null)" = "$$" ]; then rm -f "$LOCK/pid" 2>/dev/null; rmdir "$LOCK" 2>/dev/null; fi
}
trap cleanup EXIT

cd "$REPO" 2>/dev/null || { log "ERROR repo not found: $REPO"; exit 1; }
git rev-parse --git-dir >/dev/null 2>&1 || { log "ERROR not a git repo: $REPO"; exit 1; }
log "tick start (dry=$DRY) HEAD=$(git rev-parse --short HEAD 2>/dev/null) branch=$(git symbolic-ref --short -q HEAD || echo detached)"
[ "$WAITED" -gt 0 ] && log "lock: waited ${WAITED}s for another tick (pid ${HOLDER:-?}) instead of skipping"

# --- 2026-12-03 (Edgar 21:50 ET): claude-backend.json stays in Git; scheduled snapshot every tick (own lock/log) ---
SNAP="$REPO/apps/claude-backend-bridge/scheduled-snapshot.sh"
[ "$DRY" = 1 ] || { [ -x "$SNAP" ] && GBOTAR0_REPO="$REPO" timeout 240 /bin/bash "$SNAP" >/dev/null 2>&1; }

# --- 2026-12-03 (Edgar t1u/t2u 22:06 ET): two-way repo mesh. Cross-repo discerner routes new commits in linked repos
#     (shared SOPs to in-sync carriers, pointers to the hub log, app code stays put). Studio is the single writer;
#     it commits only, git-mesh-sync pushes fast-forward. Fails closed without the host-local private deny file.
ROUTER="$REPO/00-Olympus/tools/mesh-router.py"
[ "$DRY" = 1 ] || { [ -f "$ROUTER" ] && [ -f "$HOME/.git-mesh/private-deny.txt" ] && timeout 240 python3 "$ROUTER" --apply >/dev/null 2>&1; }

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
# Host-neutral rule (SOP-HOST-NEUTRAL-TRACKED-FILES.md, Edgar 2026-12-04 12:48 PM ET): per-host live files are never
# snapshotted; keep them at the parent's state in the TEMP index (no churn, nothing deleted).
for HN_LOCAL in ${HOST_LOCAL_ONLY:-00-Olympus/bridge/claude-actions.jsonl apps/claude-backend-bridge/ledger/cosmos_chain.jsonl}; do
  git reset -q "$BASE" -- "$HN_LOCAL" >/dev/null 2>&1 || true
done

BLOCK_RE_PATH='(^|/)(\.env($|\.)|\.credentials/|id_rsa|id_ed25519|.*\.pem$|.*\.p12$|.*\.pfx$|.*\.key$|mcp\.bearer$|.*\.keychain(-db)?$|\.npmrc$|\.netrc$)'
SECRET_RE='(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(^|[^A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|AIza[0-9A-Za-z_-]{35}|xai-[A-Za-z0-9]{20,}|AG_NG_GITHUB_TOKEN[ ]*=[ ]*[^ ]|(api[_-]?key|secret|token|passwd|password|bearer)["'"'"' ]*[:=]["'"'"' ]*[A-Za-z0-9_/+=-]{24,})'

# --- PII gate (2026-12-06): the ONE place for the personal-data patterns. Checked on ADDED lines only. ---
# Email: any address, except the allowlist (GitHub noreply, noreply@/no-reply@, git@<host> SSH remotes, example.com/org/net,
# *.test, *.local, localhost, and image-density asset names such as icon@2x.png).
PII_EMAIL_RE='[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
PII_EMAIL_ALLOW_RE='(@users\.noreply\.github\.com$|^(noreply|no-reply)@|^git@|@example\.(com|org|net)$|\.test$|\.local$|@localhost$|@[0-9]+(\.[0-9]+)?x\.[A-Za-z]+$)'
# Phone: US-style with separators ((NXX) NXX-XXXX, NXX-NXX-XXXX, NXX.NXX.XXXX, +1 NXX NXX XXXX, 1-NXX-NXX-XXXX) or +1 and
# ten digits. Area code and exchange start 2-9; no digit, letter, dot or hyphen may touch either end, so dates, times,
# versions, SHAs, IPs and long digit runs do not match.
PII_PHONE_RE='(^|[^0-9A-Za-z.-])(\+?1[ .-]?)?(\([2-9][0-9]{2}\) ?|[2-9][0-9]{2}[ .-])[2-9][0-9]{2}[ .-][0-9]{4}([^0-9A-Za-z.-]|$)|(^|[^0-9A-Za-z.-])\+1[2-9][0-9]{9}([^0-9A-Za-z.-]|$)'
# pii_reason: reads added lines on stdin, prints pii-email or pii-phone (never the value), or nothing.
pii_reason() {
  local A; A="$(cat)"
  [ -z "$A" ] && return 0
  if printf '%s\n' "$A" | grep -Eio "$PII_EMAIL_RE" | grep -Eviq "$PII_EMAIL_ALLOW_RE"; then echo "pii-email"; return 0; fi
  if printf '%s\n' "$A" | grep -Eq "$PII_PHONE_RE"; then echo "pii-phone"; fi
}

# filter_index <parent>: drops (in the TEMP index only) blocked paths, oversize files, secret-pattern hits and personal-data (PII) hits. Sets BLOCKED.
filter_index() {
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
  if [ -z "$REASON" ]; then
    ADDED="$(git diff --cached --text -U0 "$1" -- "$F" 2>/dev/null | grep -E '^\+[^+]|^\+$')"
    if [ -n "$ADDED" ]; then
      if printf '%s\n' "$ADDED" | grep -Eqi "$SECRET_RE"; then REASON="secret-pattern"
      else REASON="$(printf '%s\n' "$ADDED" | pii_reason)"; fi
    fi
  fi
  if [ -n "$REASON" ]; then
    git reset -q "$1" -- "$F" 2>/dev/null   # restore this path in the TEMP index to the parent's state
    BLOCKED=$((BLOCKED+1)); log "EXCLUDED $F reason=$REASON (file left untouched in working tree)"
  fi
done < <(git diff --cached --name-only -z "$1")
}

filter_index "$BASE"

# --- main allowlist push: ADDITIVE commit of allowlisted paths on top of origin/main, plain fast-forward push ---
# Only paths listed in auto-main-allowlist.txt are considered; nothing else ever reaches main from this script.
# Zero-deletion rule: temp index starts at origin/main, paths are added with --ignore-removal, and the tick aborts if the
# result would delete anything relative to origin/main. Same secret/oversize/blocked-path filters as above.
main_allowlist() {
ALLOW="$REPO/00-Olympus/backend/auto-main-allowlist.txt"
if [ "${MAIN_ALLOWLIST_PUSH:-1}" = "1" ] && [ -f "$ALLOW" ] && [ -n "$(git rev-parse -q --verify "refs/remotes/$REMOTE/main")" ]; then
  MB="$(git rev-parse "refs/remotes/$REMOTE/main")"
  export GIT_INDEX_FILE="$TMPIDX.main"; rm -f "$GIT_INDEX_FILE"
  # Stale-host guard: compare against the last main this host synced to (merge-base of HEAD and origin/main).
  SB="$(env -u GIT_INDEX_FILE git merge-base HEAD "$MB" 2>/dev/null)"
  if [ -z "$SB" ]; then log "main-allowlist: skipped (HEAD and $REMOTE/main share no history)"; rm -f "$TMPIDX.main"; unset GIT_INDEX_FILE; return 0; fi
  git read-tree "$MB" && {
    STALE=""; NSTALE=0
    while IFS= read -r P; do
      case "$P" in ''|\#*) continue;; esac
      [ -e "$P" ] || continue
      # candidates: files this host changed since SB (tracked) plus new untracked files; deletions are never staged
      { env -u GIT_INDEX_FILE git diff --name-only "$SB" -- "$P"; env -u GIT_INDEX_FILE git ls-files --others --exclude-standard -- "$P"; } 2>/dev/null | sort -u > "$TMPIDX.cand"
      while IFS= read -r F; do
        [ -f "$F" ] || continue
        if ! git diff --quiet "$SB" "$MB" -- "$F" 2>/dev/null && [ "$(git hash-object -- "$F" 2>/dev/null)" != "$(git rev-parse -q --verify "$MB:$F" 2>/dev/null)" ]; then
          NSTALE=$((NSTALE + 1)); [ "$NSTALE" -le 6 ] && STALE="$STALE $F"; continue
        fi
        git add -- "$F" >/dev/null 2>&1
      done < "$TMPIDX.cand"
    done < "$ALLOW"
    rm -f "$TMPIDX.cand"
    [ "$NSTALE" -gt 0 ] && log "main-allowlist: left $NSTALE file(s) at $REMOTE/main because main changed them after this host's last sync $(echo "$SB" | cut -c1-8) (stale-host guard):$STALE"
    filter_index "$MB"
    DELS="$(git diff --cached --diff-filter=D --name-only "$MB" | wc -l | tr -d ' ')"
    MTREE="$(git write-tree)"
    if [ "$DELS" != "0" ]; then log "MAIN-ALLOWLIST ABORT: would delete $DELS path(s) vs $REMOTE/main; skipping (zero-deletion rule)"
    elif [ "$MTREE" = "$(git rev-parse "$MB^{tree}")" ]; then log "main-allowlist: nothing new vs $REMOTE/main ($(echo "$MB" | cut -c1-8))"
    else
      MN="$(git diff --cached --name-only "$MB" | wc -l | tr -d ' ')"
      if [ "$DRY" = 1 ]; then log "DRY main-allowlist would commit $MN file(s) on $(echo "$MB" | cut -c1-8): $(git diff --cached --name-only "$MB" | head -12 | tr '\n' ' ')"
      else
        UN="$(env -u GIT_INDEX_FILE git config user.name || true)"; UE="$(env -u GIT_INDEX_FILE git config user.email || true)"
        [ -z "$UN" ] && UN="Edgar de la Cruz (auto-commit-5m)"; [ -z "$UE" ] && UE="auto-commit@gbotar0.local"
        MC="$(GIT_AUTHOR_NAME="$UN" GIT_AUTHOR_EMAIL="$UE" GIT_COMMITTER_NAME="$UN" GIT_COMMITTER_EMAIL="$UE" git commit-tree "$MTREE" -p "$MB" -m "auto-sync(main-allowlist,${HOSTTAG}): ${MN} file(s) @ $(et) [GAR-78]

Additive-only commit of allowlisted paths on top of $REMOTE/main ($(echo "$MB" | cut -c1-8)); zero deletions verified; secret scan clean.")"
        git update-ref "refs/heads/integration/gar78-write-forward" "$MC" 2>/dev/null
        OUT="$(env -u GIT_INDEX_FILE timeout 180 git push --porcelain "$REMOTE" "$MC:refs/heads/main" 2>&1)"; RC=$?
        if [ $RC -eq 0 ]; then log "MAIN-ALLOWLIST PUSHED $REMOTE/main $(echo "$MB" | cut -c1-8) -> $(echo "$MC" | cut -c1-12) ($MN file(s), fast-forward, non-force)"
        else log "MAIN-ALLOWLIST PUSH FAILED rc=$RC (likely remote moved or protected; will retry next tick, never forced): $(echo "$OUT" | tr '\n' ' ' | cut -c1-300)"; fi
      fi
    fi
  }
  rm -f "$TMPIDX.main" "$TMPIDX.main.lock"; unset GIT_INDEX_FILE
fi
}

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
if [ "$DRY" = 1 ]; then log "DRY skip push (local tip=$(echo "${TIP:-none}" | cut -c1-8) remote tip=$(echo "${REMOTE_SYNC:-none}" | cut -c1-8))"; main_allowlist; log "tick end (dry)"; exit 0; fi
if [ -z "$TIP" ]; then log "nothing to push (sync branch not created yet)"; main_allowlist; log "tick end"; exit 0; fi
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

main_allowlist

# --- optional pure fast-forward of origin/main (default OFF) ---
if [ "${AUTO_PUSH_MAIN:-0}" = "1" ] && git merge-base --is-ancestor "refs/remotes/$REMOTE/main" "$TIP" 2>/dev/null; then
  OUT="$(timeout 180 git push --porcelain "$REMOTE" "refs/heads/$BRANCH:refs/heads/main" 2>&1)" && log "FAST-FORWARDED $REMOTE/main" || log "main ff push failed: $(echo "$OUT" | tr '\n' ' ' | cut -c1-200)"
else
  git merge-base --is-ancestor "refs/remotes/$REMOTE/main" "$TIP" 2>/dev/null && log "note: $BRANCH descends from $REMOTE/main (ff-eligible; AUTO_PUSH_MAIN=${AUTO_PUSH_MAIN:-0})" || log "note: $BRANCH does not descend from $REMOTE/main (diverged; main not touched)"
fi
log "tick end"
exit 0
