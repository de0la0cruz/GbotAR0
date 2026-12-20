# Teatro Lluvia: handoff package from the MacBook Air

Retrieved 2026-12-07, 20:20–20:24 ET, by a mini Claude Code session over `ssh air-tail` (Tailscale). The copy was add-only (`rsync --ignore-existing`). Nothing was posted, no browser was used, and nothing was changed or deleted on either host. No credentials, `.env` files or tokens were read or copied.

## What is here

| Path | Source on the Air | Notes |
|---|---|---|
| `bot-repos-teatro-lluvia/` | `~/Desktop/bot-repos/teatro-lluvia/` (working tree, `.git` excluded) | 8 files. Snapshot taken at HEAD `6782559`. See "Repo comparison" below. `claude-backend.json` is the untracked GbotAR0 hook pointer: paths only, no secrets. |
| `home/teatro-lluvia-publication-air-copy.jsonl` | `~/teatro-lluvia-publication-air-copy.jsonl` | 17 rows (05–09, ch10 attempt, IG duplicate finding). All 17 lines are byte-identical to rows in the iCloud log. |
| `home/teatro-lluvia-publication-pending.jsonl` | `~/teatro-lluvia-publication-pending.jsonl` | 8 rows (FB 04, Bluesky 04–10). All 8 are byte-identical to rows in the iCloud log, so nothing is left pending. |
| `air-icloud-PUBLICATION.jsonl` | iCloud `Teatro Lluvia/PUBLICATION.jsonl` (local, not dataless, 40,436 B, mtime Dec 7 14:01) | 50 rows. This is the authoritative Air log. |
| `nov27-release/` | `~/Movies/Teatro Lluvia/` | LIVE-LINKS.md, PUBLICATION.json, POSTING.md, MASTER_IDENTITIES.json, SERIES.json, CREDITS.md, and `captions/` (40 files: NN.txt, NN-short.txt, NN.srt, NN-english.srt). |
| `nov27-release/LARGE-FILES.sha256` | computed on the Air | sha256 and size of `films/01–10.mp4` (masters, about 55 MB each) and `Teatro Lluvia - 10 chapter social release.zip` (553,439,125 B). Not copied. |
| `up/01.mp4` … `up/10.mp4` | Air `/private/tmp/claude-501/s/164324181208/scratchpad/tl-upload/` | The Air's actual upload copies: 720x1280, 180.0 s, about 9.67 MB. Each hash matches the `media_sha256` in its receipts. `up/` is git-ignored. |
| `MANIFEST.sha256` | (written here) | sha256 of every file in this folder except itself. |

Not copied (by instruction): the 553 MB zip, `films/`, `audio/`, `picture/`, `posters/`, `archive/`, `production/`, `US archival editions/`, `PLAY.html`, `CONTACT SHEET.jpg`. iCloud files on the Air that are dataless (`HANDOFF.md`, `MASTER_IDENTITIES.json`, `POSTING.md`, `VERIFY.sha256`) were not read.

## Upload copies (Air), all found

`up/10.mp4` = `d0a675f8a43074e8eb7071e721aed5e52b86221fde775e44553d72ac51bd97ef` (9,671,004 B). This is the exact file the Air used for the chapter 10 attempt. Use it instead of re-encoding: the mini's `../encode.sh` would produce a different hash.

| Ch | sha256 (first 16) | bytes |
|---|---|---|
| 01 | 74afdfbe34e819c6 | 9,667,733 |
| 02 | ea3b8354b9240c7b | 9,669,002 |
| 03 | 01a6ac39ca2da62f | 9,665,323 |
| 04 | f73a820d3a75e2b1 | 9,668,259 |
| 05 | 4b7d2ea9059e4f9c | 9,670,900 |
| 06 | 66620fa598be93cc | 9,664,634 |
| 07 | ea8fecbcf9b4b00d | 9,666,536 |
| 08 | 2f1ab8048b494101 | 9,668,661 |
| 09 | af81791f8eddae06 | 9,664,580 |
| 10 | d0a675f8a43074e8 | 9,671,004 |

Every Air receipt's `media_sha256` (X, FB and IG, 01–09) matches the file here for its chapter. The Nov 27 master hashes in `LARGE-FILES.sha256` match the receipts' `master_sha256` (for example, 10 is `fabf3bc2…`).

## Repo comparison (Air vs mini)

- At the snapshot (20:20 ET), the Air was at HEAD `6782559`, which is also the mini's previous commit. `git status --short` showed only `?? claude-backend.json` (the hook pointer). There were no tracked changes, so no `air-uncommitted.diff` was written (`git diff` was empty).
- At 20:20:22 ET the mini committed `b303fcf` (a README handover section). The Air's mirror auto-fast-forwarded to `b303fcf` at 20:20:36 ET.
- Both hosts are now at `b303fcf`, and their READMEs are byte-identical (`6158859d…`).
- The README in `bot-repos-teatro-lluvia/` is the pre-`b303fcf` version. It is the same as the mini's text minus the "Handover ~2:30 PM ET" section. All other files are identical to the mini's, including `data/receipts.jsonl` (48 rows).
- The Air's only unique content is the logs and upload copies above. The repo itself has nothing that the mini lacks.

## State per account per chapter (from the Air's iCloud log + `data/receipts.jsonl`, as of the Air stopping ~1:36 PM ET)

Legend: ✔ = permalink recorded (time ET). Hosts: Bluesky and YouTube = mini; X = Air; FB and IG pure = mini for 01, Air for 02+. IG @edgar.dela.cruz: nothing posted (0/10, mini lane, blocked on Edgar signing in).

| Ch | X @pornotheologist | FB AntiGod NotGod (`/reel/`) | IG @pure_atheologist (Dec 7) | IG pure Nov 27 copy | Bluesky | YouTube |
|---|---|---|---|---|---|---|
| 01 | ✔ 2129957705372864724 (10:14) | ✔ 1573345351512050 (~9:57, mini) | ✔ DgpsdbWMEwz (~9:58, mini) **2nd copy** | DgQZf1BMxef | ✔ 3n43ldp3vbk23 | ✔ Jmi6uGZnB54 |
| 02 | ✔ 2129961545354678335 (10:29) | ✔ 1528389452471206 (10:22) | ✔ DgpvfFpMxRa (10:23) **2nd copy** | DgQZ1O7Ma_u | ✔ 3n43nd5oxe22l | ✔ cRDHE0GTdRE |
| 03 | ✔ 2129963863399338057 (10:38) | ✔ 2088550028514906 (10:35) | ✔ Dgpw1JPMVOE (10:36) **2nd copy** | DgQaI0lMe3B | ✔ 3n43ngxdzi22l | ✔ DR442OfhgpQ |
| 04 | ✔ 2129970985000472995 (11:07) | ✔ 1184788727219702 (11:10) | ✔ Dgpz8IwM-1T (11:02) **2nd copy** | DgQaeJAsMHw | ✔ 3n43nkta24c27 | ✔ UpmRGITTlsc |
| 05 | ✔ 2129996938070143100 (12:50) | ✔ 1487354480241008 (12:50) | ✔ Dgp18yrsLzm (11:20) **2nd copy** | DgQauPYsseg | ✔ 3n43nshr6fs2q | ✔ oeHPZOG0saM |
| 06 | ✔ 2129998542790107507 (12:56) | ✔ 1873433430330513 (12:56) | ✔ DgqA7giMFdY (12:56) **2nd copy** | DgQa8Zpsixh | ✔ 3n43nwyayd22v | ✔ cARmse8j6kA |
| 07 | ✔ 2130002073370673243 (1:10) | ✔ 29743718611906401 (1:10) | ✔ DgqCdsfM8qA (1:09) **2nd copy** | DgQbP6esYiU | ✔ 3n43o6p3m6k27 | ✔ iFD5-C7QwWE |
| 08 | ✔ 2130003648470294630 (1:16) | ✔ 2748506075551969 (1:17) | ✔ DgqDUeixfQk (1:17) **2nd copy** | DgQbcQ4sgyu | ✔ 3n43odnns7c27 | ✔ iMdGqPYh_C8 |
| 09 | ✔ 2130005301537468818 (1:23) | ✔ 2062566654430109 (1:23) | ✔ DgqEEJKOZl4 (1:23) **2nd copy** | DgQbvh9M688 | ✔ 3n43oqenxnc2i | ✔ gu05u2Tj9qM |
| 10 | **? attempt_unknown_outcome**: Post clicked once 1:33:35 PM | **? attempt_unknown_outcome**: Post clicked ~1:35 PM | **HOLD, do not post**: staged, Share NOT clicked | DgQcR6hMIvh (already covers 10) | ✔ 3n43ovv76zs2i | ✔ Asy0WSY4Ia4 |

Totals: Bluesky 10/10, YouTube 10/10, X 9/10 + 1 unknown, FB 9/10 + 1 unknown, IG pure 10/10 counting Nov 27 (with 9 Dec 7 second copies), IG @edgar.dela.cruz 0/10.

## Chapter 10: `attempt_unknown_outcome` (row 49 of `air-icloud-PUBLICATION.jsonl`)

- Title: "A Roof That Knows Our Names". Master `fabf3bc2…`, upload copy `d0a675f8…` (= `up/10.mp4`).
- Posted from the MacBook Air, Claude Code session, using Claude in Chrome in the Air's Chrome.
- **X @pornotheologist:** "Post clicked once at **1:33:35 PM ET**". X's first click had not registered on 04–09, but this one is **not reconciled**.
- **Facebook AntiGod NotGod:** "Post clicked about **1:35 PM ET**". The extension connection dropped before the result came back. Outcome **unknown**.
- **Instagram @pure_atheologist:** staged (Original crop, 398-character caption, AI on, FB share off). **Share was NOT clicked.**
- Cause: at about 1:36 PM ET the Air's Claude in Chrome extension disconnected (load average 28, low free memory). The Air's disk then hit 100% at ~1:50 PM.
- The row's rule: reconcile on each profile before any new click. Search for "10/10 — A Roof That Knows Our Names" and record the permalink if present. Never re-post blind; a draft is not evidence of a post.
- Air status now: Chrome is not running and posting is stopped. At 20:20 ET the load average was about 5.4 and 50 GB was free.

## IG @pure_atheologist duplicate finding (row 50 of the log)

- Found by the Air at 2:01 PM ET. Lead: the Diagnose session's `CONTENT-SERIES-INVENTORY-2026-12-07.md`.
- Source: `nov27-release/LIVE-LINKS.md` and `PUBLICATION.json` (`verified_published: 10`, as of 2026-11-27 19:36:50 UTC). All ten chapters were already reels on @pure_atheologist. Shortcodes decode to Nov 27 14:09–14:34.
- Nov 27 shortcodes, 01→10: `DgQZf1BMxef DgQZ1O7Ma_u DgQaI0lMe3B DgQaeJAsMHw DgQauPYsseg DgQa8Zpsixh DgQbP6esYiU DgQbcQ4sgyu DgQbvh9M688 DgQcR6hMIvh`.
- The Air logged this row as UNCONFIRMED. The mini then checked live at 2:00 PM ET (receipt row 48, the README) and **confirmed** that all ten Nov 27 reels are still up. Dec 7 IG pure 01 (mini, `DgpsdbWMEwz`) and 02–09 (Air) are therefore second copies on the same account.
- Rule: do NOT share IG 10 on @pure_atheologist. Removing any reel is Edgar's decision only.
- The Nov 27 ledger lists Instagram only. Its "Other destinations" table shows nothing was submitted on Nov 27 to IG @edgar.dela.cruz, FB, YouTube, X or Bluesky. So X, FB, Bluesky and YouTube Dec 7 posts are not duplicates by this ledger.

## Missing / not retrieved

- Nothing requested is missing. All 10 Air upload copies were found (not only 10).
- The README in `bot-repos-teatro-lluvia/` predates `b303fcf` (see above). Because the copy was add-only, it was not refreshed.
- The Air's iCloud `Teatro Lluvia/HANDOFF.md` (Nov 27, 1,023 B) is dataless and was not read.
