# MERGE-RECEIPT — Phase 3, Option A into T3
Authorized by Edgar, 2:47 PM ET Dec 17 2026 [pt4561u]: "Merge into T3, but merge it into the archives into the same gbot AR0 folder, so it all stays within the same folder. So please proceed."
Executed ~2:50 PM ET on the Mac Studio. Target: ~/Desktop/Desktop - Edgar’s Mac Studio/GbotAR0 (T3, iCloud Desktop).
Source: ~/relay-work/gbotar0-pkg-20261217/GbotAR0-consolidated-20261217.tar.gz (sha256 19f37a1e…52d4d, re-checked before extraction).

## Results
| item | files | bytes |
|---|---|---|
| COPY-NEW copied | 976 | 243,392,688 |
| REPLACE+ARCHIVE-OLD: old moved to archive/, package version copied in | 43 unique files (72 plan entries) | 1,806,119 new bytes |
| REVIEW-TREE-NEWER left untouched | 3 live files (5 plan entries) | — |
| SKIP-CONFLICT-LOSER skipped | 183 entries | — |
| OPTIONAL-COPY-EXTRA not copied | 142,992 entries | — |
| Unexpected differences / errors | 0 | — |

Note on the REPLACE count: the plan's 72 REPLACE+ARCHIVE-OLD entries cover only 43 distinct destination paths. The other 29 are second entries for the same path, one from GbotAR0/workspace/GbotAR0 and one from GbotAR0/home/box/GbotAR0, and in all 29 cases the two sources have the same sha256. Each destination was therefore replaced once. The workspace copy was used as the source.

## Verification
- Extracted: only the 1,019 needed members, into ~/relay-work/gbotar0-pkg-20261217/extract-t3/ (235 MB). All 1,019 are regular files, and each matched its MANIFEST sha256 before the merge.
- Preflight: all 976 COPY-NEW destinations were absent, and all 43 REPLACE destinations existed with different content. T3/archive did not exist before the merge.
- After the merge, sha256 of all 1,019 written files in T3 matched the MANIFEST: 1,019 match, 0 mismatch.
- All 43 archived older files are present under T3/archive/<rel>.pre-20261217, and each matches the sha256 recorded when it was moved.
- Review files hashed before and after: unchanged.
  - 00-Olympus/backend/auto-commit-5m.log 33ba41ff…
  - 00-Olympus/bridge/claude-actions.jsonl 5a0dde66…
  - state/claude-backend.studio.json ff2679bd…
- Studio free space after the merge: 43 GiB.

## Hygiene
Nothing was deleted (moves only, via os.rename within T3). No processes were stopped. known_hosts and authorized_keys were not touched. The extraction directory extract-t3/ is kept.

Files: merge-log.tsv (per-file results plus archive moves), merge-items.tsv (deduplicated plan), merge-result.json, merge_t3.py.
