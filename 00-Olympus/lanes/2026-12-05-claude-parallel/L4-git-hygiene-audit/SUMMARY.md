# L4 git-hygiene-audit — public summary (2026-12-05, America/Detroit)

The full report names files whose contents must stay private, so it was moved outside the repo (coordinator copy,
mode 600). This summary holds counts and dispositions only.

| Group | Paths | Disposition |
|---|---|---|
| Modified tracked files | 9 | commit only by explicit path in their owning lane; bridge files via the reviewed commit |
| Untracked files | 126 | see below |
| Multi-host mirror leftovers (`.from-*`, `.pre-*`, `.studio-local`) | 105 | owner reconciles; none is byte-identical to its base (7 newer than base, 43 diverged from a newer base, 25 contained in base, 4 equal to the committed version, 4 host-local feed/ledger copies, 22 carry lines an earlier commit redacted); never commit; archive outside the repo only on owner OK (move, never delete) |
| `tmp_pack_*` leftovers in `.git/objects/pack` | 0 (0 bytes) | none |

**Secret-pattern scan:** 14 pattern matches in 5 files; 10 look real (access tokens inside links) and 4 are false
positives or synthetic test values. Details went to the owner privately. At 21:40 ET none of the flagged files was
on `origin/main` or `origin/auto-sync/studio-main`. No GitHub PAT, `sk-` key, Slack, AWS, private-key or
`AG_NG_GITHUB_TOKEN` value was found.

**Owner decisions surfaced:** the 5-minute auto-sync loop stages the whole tree (`git add -A` into a temporary index)
onto the public branch `auto-sync/studio-main`, which already carries mirror leftovers and one `.env` file with
loopback-only values; its filters (`*.env`, `.from-*` siblings), the `00-Olympus/backend` allow-list entry, and
`.gitignore` additions for never-public files need the owner's call.
