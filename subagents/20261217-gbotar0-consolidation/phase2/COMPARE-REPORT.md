# GbotAR0 package vs iCloud GbotAR0 trees — COMPARE REPORT
Generated 2026-12-17 ~13:35 ET (America/Detroit). Plan only. Nothing written to iCloud.

Package: GbotAR0-consolidated-20261217.tar.gz (v4), sha256 19f37a1e…52d4d, 209,374 files.
- Mapped to tree paths (package GbotAR0/workspace/GbotAR0/X and GbotAR0/home/box/GbotAR0/X → <tree>/X): 66304 entries, 1078.1 MB. 183 relpaths exist in both box trees with different content.
- Extra (other box content: regex canon, edgars-ai-applications, Chaucer, sand-data, etc.): 143070 files, 4488.6 MB. These have no tree path, so they are matched by sha or name+size only.

Method: Studio-side Python scandir walk, which skips .git/node_modules/.venv/__pycache__/.next internals. The dataless flag is read from st_flags. sha256 was computed only for downloaded local files under 64 MiB. Cloud-only files were never opened or downloaded; they are compared by path or name plus size and marked UNVERIFIED-CLOUD-ONLY. Package .git internals (29,473 files) are not compared.

## 1. The trees compared with each other (Edgar's question)
| tree | path | files | size | cloud-only | sha-hashed | newest mtime (ET) | newest file | files ≥ Dec 11 |
|---|---|---|---|---|---|---|---|---|
| T1-mini-desktop | CloudDocs/Desktop - Edgar’s Mac mini/GbotAR0 | 5295 | 18.0 MB | 5286 | 8 | 2026-12-14 14:13 | state/loop/LAST.md | 63 |
| T2-clouddocs-root | CloudDocs/GbotAR0 | 17774 | 199.9 MB | 17680 | 93 | 2026-12-11 12:42 | apps/agentastic-relay-chat/execution-log.md | 11 |
| T3-studio-desktop | ~/Desktop/Desktop - Edgar’s Mac Studio/GbotAR0 (iCloud Desktop) | 18026 | 441.7 MB | 2589 | 15435 | 2026-12-17 13:24 | 00-Olympus/backend/auto-commit-5m.log | 171 |
| T4-workbench | CloudDocs/04 Workbench/Projects and Apps/GbotAR0 | 11931 | 7101.8 MB | 11892 | 38 | 2026-12-09 08:26 | LANES-INDEX.md | 0 |
| T5-air-desktop | ~/Desktop/Desktop - Edgar’s MacBook Air - 1/GbotAR0 | 17653 | 417.8 MB | 17645 | 8 | 2026-12-14 18:02 | 00-Olympus/state/git-mesh-parity.json | 34 |
| T6-air-aiapps | ~/Desktop/Desktop - Edgar’s MacBook Air - 1/Edgar's AI Apps/GbotAR0 (walk stopped at 240 s limit — partial) | 7539 | 114.1 MB | 7531 | 8 | 2026-12-08 23:55 | daycycle/capsules/2026-12-08/FANIN_2026-12-08.md | 0 |
| T7-relay-1211-update | CloudDocs/Desktop - Edgar’s Mac mini/Edgar's AI Applications/GbotAR0 Relay - 2026-12-11 update/GbotAR0 | 4523 | 0.5 MB | 4523 | 0 | 2026-12-10 19:51 | 00-Olympus/discerner/inbox/gar82-test-1.json | 0 |
| L1-relay-work | ~/relay-work/GbotAR0 (local, not iCloud) | 324 | 8.5 MB | 0 | 324 | 2026-12-16 09:09 | docs/LLM-Master-Skill.md | 324 |
| L2-backups | ~/Backups/GbotAR0 (local; one 88.7 MB GbotAR0-mirror.tgz) | 1 | 88.7 MB | 0 | 0 | 2026-11-25 21:33 | GbotAR0-mirror.tgz | 0 |

Pairwise overlap: same relpath / same relpath+size / both hashed / sha equal / only in A / only in B

| A | B | common | same size | both hashed | sha equal | only A | only B |
|---|---|---|---|---|---|---|---|
| T1-mini-desktop | T2-clouddocs-root | 5229 | 5205 | 8 | 8 | 66 | 12545 |
| T1-mini-desktop | T3-studio-desktop | 5235 | 5216 | 8 | 8 | 60 | 12791 |
| T1-mini-desktop | T4-workbench | 3648 | 3622 | 8 | 8 | 1647 | 8283 |
| T1-mini-desktop | T5-air-desktop | 5232 | 5209 | 8 | 8 | 63 | 12421 |
| T1-mini-desktop | T6-air-aiapps | 2297 | 2283 | 8 | 8 | 2998 | 5242 |
| T1-mini-desktop | T7-relay-1211-update | 3373 | 3369 | 0 | 0 | 1922 | 1150 |
| T2-clouddocs-root | T3-studio-desktop | 17763 | 17715 | 93 | 93 | 11 | 263 |
| T2-clouddocs-root | T4-workbench | 11895 | 11786 | 38 | 38 | 5879 | 36 |
| T2-clouddocs-root | T5-air-desktop | 17498 | 17460 | 8 | 8 | 276 | 155 |
| T2-clouddocs-root | T6-air-aiapps | 7484 | 7473 | 8 | 8 | 10290 | 55 |
| T2-clouddocs-root | T7-relay-1211-update | 4523 | 4522 | 0 | 0 | 13251 | 0 |
| T3-studio-desktop | T4-workbench | 11929 | 11804 | 38 | 38 | 6097 | 2 |
| T3-studio-desktop | T5-air-desktop | 17617 | 17574 | 8 | 8 | 409 | 36 |
| T3-studio-desktop | T6-air-aiapps | 7539 | 7500 | 8 | 8 | 10487 | 0 |
| T3-studio-desktop | T7-relay-1211-update | 4523 | 4522 | 0 | 0 | 13503 | 0 |
| T4-workbench | T5-air-desktop | 11859 | 11742 | 8 | 8 | 72 | 5794 |
| T4-workbench | T6-air-aiapps | 2882 | 2808 | 8 | 8 | 9049 | 4657 |
| T4-workbench | T7-relay-1211-update | 2844 | 2844 | 0 | 0 | 9087 | 1679 |
| T5-air-desktop | T6-air-aiapps | 7514 | 7487 | 8 | 8 | 10139 | 25 |
| T5-air-desktop | T7-relay-1211-update | 4523 | 4521 | 0 | 0 | 13130 | 0 |
| T6-air-aiapps | T7-relay-1211-update | 1971 | 1971 | 0 | 0 | 5568 | 2552 |

**Verdict:** these are not identical copies. They are snapshots of one tree, taken at different times.
- T7 (Dec 10 Relay update) is contained in T2 (CloudDocs/GbotAR0, newest Dec 11). T2 is contained in T3 apart from 11 files.
- T6 (Air AI Apps, newest Dec 8) is contained in T3 for every file walked.
- T5 (Air desktop, Dec 14) shares 17,617 paths with T3. It has 36 paths T3 lacks.
- T1 (Mini desktop, Dec 14) is a smaller 5.3k-file subset. It has about 60 paths of its own, mostly state/loop.
- T4 (Workbench, newest Dec 9, 7.1 GB) is an older fork. It has large files, and 6,097 of T3's paths are missing from it.
- Where both copies were hashed, the sha256 matched in every case. The only differences are files that were edited later.

**Merge target: T3 (~/Desktop/Desktop - Edgar’s Mac Studio/GbotAR0).** It is newest: it was being written at 13:24 ET today by 00-Olympus/backend/auto-commit-5m.log, and 171 of its files date from Dec 11 or later. It is the largest set of current paths, and 86% of it is downloaded on the Studio, so it can actually be verified by sha. It is also a live working tree with a 5-minute auto-commit, so any merge has to run with that loop in mind.

## 2. The package compared with each tree individually
Classes: IDENTICAL (sha equal, or same sha at another path), CHANGED (sha differs, or cloud-only and the size differs), NEW (not present by path, sha, or name+size), UNVERIFIED-CLOUD-ONLY (same path/name and size, but the content can't be hashed without a download), UNVERIFIED (local but not hashed: over 64 MiB).

| tree | scope | IDENTICAL | CHANGED | NEW | UNVERIFIED-CLOUD-ONLY | UNVERIFIED |
|---|---|---|---|---|---|---|

Rollup: against the merge target T3, the mapped content breaks down as IDENTICAL 30,449 (527.9 MB), CHANGED 226 (46.6 MB), NEW 976 (243.4 MB), UNVERIFIED-CLOUD-ONLY 5,178 (0.3 MB) and UNVERIFIED 2 (45.0 MB). Of the 143,070 extra files, 76 are already in T3 (same sha) and 142,992 (4.49 GB) are NEW to every tree. The "other GbotAR0 folders as a group" (L1 relay-work, L2 Backups; the 14 SOP Canon Archive snapshots, Studio Offload, Air staging, CERG and lowercase gbotar0 app hubs were found by mdfind but not walked) add little: L1 has 792 IDENTICAL, 9 CHANGED and 22 extra IDENTICAL. L2 is a single tgz.

## 3. Copy plan against T3 (PLAN ONLY — not executed)
| action | files | bytes |
|---|---|---|
| COPY-NEW | 976 | 243.4 MB |
| SKIP-CONFLICT-LOSER | 183 | 72.9 MB |
| REVIEW-TREE-NEWER | 5 | 8.1 MB |
| REPLACE+ARCHIVE-OLD | 72 | 2.4 MB |
| OPTIONAL-COPY-EXTRA | 142992 | 4487.9 MB |

- COPY-NEW: the package file goes to T3/<rel>.
- REPLACE+ARCHIVE-OLD: the T3 file moves (never deleted) to T3/archive/<rel>.pre-20261217, then the package version goes in place.
- REVIEW-TREE-NEWER: T3's copy was modified today, after the package was built. Do not overwrite; Edgar decides.
- SKIP-CONFLICT-LOSER: the home/box/GbotAR0 copy differs from workspace/GbotAR0 at the same relpath, so the workspace/GbotAR0 version is preferred.
- OPTIONAL-COPY-EXTRA: non-tree box content (4.49 GB) would go to T3/_box-consolidated-20261217/… only if Edgar wants it inside GbotAR0. The Studio has about 47 GiB free, so this fits above the 20 GiB floor.
- Executing any of this writes into iCloud Desktop and needs Edgar's go.

Files: compare.tsv (every package file vs T3), COPY-PLAN.tsv, analysis.json, trees/*.tsv (per-tree listings).

## 4. Local-only GbotAR0 folders on the other Macs (Spotlight; iCloud, Desktop and Canon Archive paths filtered out; not walked)
- Mac mini: ~/gar87-staging/x/gbotar0, ~/gar87-staging/v2/gbotar0, ~/ollama-fix-2026-12-04/bundle/patches/gbotar0, ~/Backups/GbotAR0, ~/consol-staging-2026-12-03/relay-stage/GbotAR0, ~/Library/Application Support/GbotAR0 Scheduler/discerner-runtime/GbotAR0.
- MacBook Air: Spotlight returned none. Its index may be off, so this is not proof that none exist.

## 5. Package staged on the Studio (outside iCloud)
The package is at ~/relay-work/gbotar0-pkg-20261217/GbotAR0-consolidated-20261217.tar.gz: 1,568,360,011 bytes, shasum -a 256 OK against 19f37a1e…52d4d, gzip -t OK. The MANIFEST and INDEX are alongside it. Parts are kept, and a stray redundant part-10 is in stray/. Studio free space is 41 GiB.
