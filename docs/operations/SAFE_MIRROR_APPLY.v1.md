# Isolated mirror updates

Use the shard's guarded PULL.sh / SAFE_APPLY.py, not the legacy APPLY.py path.
Transfer only the exact code release. Never full-mirror pull state, keys or binds.

```bash
python3 -I -S SAFE_APPLY.py --dest /actual/existing/box/GbotAR0 \
  --pack-dir /actual/extracted/shards --expect-manifest FULL_TRUSTED_SHA
# Only after PREFLIGHT_PASS and the admitted apply:
python3 -I -S SAFE_APPLY.py --dest /actual/existing/box/GbotAR0 \
  --pack-dir /actual/extracted/shards --expect-manifest FULL_TRUSTED_SHA --act
```

Expected SHA comes from the transfer/handoff, not a digest invented from received
bytes. The installer verifies manifest, archive members, file hashes, scope and
version before candidate testing. It accepts only existing Linux GbotAR0 mirrors.

The temporary candidate contains copied baseline code, release overlays, and four
existing box-owned test inputs (registry/catalogue/standing/worktree bind). These
inputs are not installed or rewritten. No .venv is copied, moved, deleted or seeded.

Candidate tests run with -I -S and GBOTAR0_HOME=candidate. PYTHONPATH, PYTHONHOME,
VIRTUAL_ENV, PYTHONUSERBASE and launcher overrides are stripped. The suite rejects
foreign-tree reads, foreign module origins, non-fixture writes, process/network
effects. Proof lists actual module origins and actual test count, not a stale
hardcoded "Ran 124" text check (124 remains the minimum coverage floor).

Apply reconciles targets/inputs again, backs up prior bytes/modes, installs scoped
files atomically, checks every installed SHA/mode, and leaves an exact receipt.
No service, routine, pane, provider, HOLD, key or worktree action follows.
On partial failure: preserve backup + receipt; no blind rollback over newer edits.
Restore only listed prior files whose current digests still equal this install;
quarantine newly added files only under a separately scoped recovery. Never reset
the tree, delete operational state or reset all services.

Tests: `python3 -I -S scripts/check-tower-hardening.py` and
`python3 -I -S scripts/check-face-apply.py`. The latter simulates Linux mirrors in
disposable fixtures; its success is not a cloud deployment receipt.
