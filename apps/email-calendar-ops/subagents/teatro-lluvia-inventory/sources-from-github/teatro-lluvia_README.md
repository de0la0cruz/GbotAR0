# Teatro Lluvia — posting lane (Mac mini)

Source (read-only, iCloud): `Teatro Lluvia/`, holding `films/NN.mp4`, `captions/NN.txt` (IG/FB/YouTube), `captions/NN-short.txt` (X/Bluesky), `POSTING.md`, `MASTER_IDENTITIES.json`, `VERIFY.sha256`. All 52 hashes checked OK on 2026-12-07. The mini never writes to iCloud. The Air keeps the shared log, `Teatro Lluvia/PUBLICATION.jsonl`.

10 chapters × 6 accounts = 60 placements, in story order 01→10:
Facebook AntiGod NotGod (profile edgar.delacruz.883432), Instagram @edgar.dela.cruz, Instagram @pure_atheologist, X @pornotheologist, Bluesky @edgarinthemoment.bsky.social, YouTube @Daidalos_Zeus.

Rules (from `POSTING.md`):
- Post the full 03:00 film with its original sound. No cut-downs.
- No payment, no promotion, no duplicates.
- Turn the AI label on wherever the platform offers one.
- Check the account for an earlier upload before each post.
- The receipt is the platform's own permalink, appended to `data/receipts.jsonl`. That file is append-only: supersede, never erase.

Go from Edgar: 2026-12-07 ("Teatro Lluvia here", run on the Mac mini).

## State: authoritative, updated 2026-12-08 ~07:15 ET

One driver per account. Agreed with the Air after Edgar's instruction "if it's not there, you should be posting it". This supersedes the Handoff below.

| Account | Driver | Done | Receipts |
|---|---|---|---|
| Bluesky @edgarinthemoment.bsky.social | mini | **01–10 ✔** (the only copies; full feed history scanned at 2:05 PM ET) | `data/receipts.jsonl` |
| YouTube @Daidalos_Zeus | mini | **01–10 ✔** (public, 3:01, AI = Yes, not for kids, checks clean; the only copies per channel search, 2:00 PM ET) | `data/receipts.jsonl` |
| Instagram @edgar.dela.cruz | mini, per Edgar: "Post to edgar.dela.cruz Instagram" | 0 / 10. **Blocked: Edgar must sign in** (see below) | — |
| X @pornotheologist | Air for 01–09; **mini from ~2:30 PM ET Dec 7** | **01–10 ✔**. 10 was posted by the mini at 07:09 ET on Dec 8, after an audit found the Air's 1:33 PM click had produced no post. One copy, Made with AI. | `data/receipts.jsonl` (01–09 `air`, 10 `mini`) |
| Facebook AntiGod NotGod | Air for 02–10 (01 was the mini's); **mini from ~2:30 PM ET Dec 7** | **01–10 ✔**. The Air's 10 went live at 1:34 PM ET Dec 7, as one copy with the AI label. The mini's audit found it and recorded it. No Nov 27 copies on this profile. | `data/receipts.jsonl` (01 mini, 02–10 `air`) |
| Instagram @pure_atheologist | Air for 02–09 (01 was the mini's); **mini from ~2:30 PM ET** | **01–10 ✔ from Nov 27** (the originals). Today's 01–09 are **second copies**, marked `duplicate_of_earlier`. **10: do not post** (Nov 27 copy `DgQcR6hMIvh`). **Edgar, Dec 8: "Keep both for now"**, so nothing will be removed. | `data/receipts.jsonl` (01 mini, 02+ `air`) |

Air rows were written by the Air (Claude Code + Claude in Chrome). Each Air receipt is copied from iCloud `Teatro Lluvia/PUBLICATION.jsonl`, which keeps the full verification note: pre-post check, label state and collisions with other drivers.

**Chapter 10 on X and Facebook (the mini's since the ~2:30 PM handover; the Air has stood down and will not click again).** At about 1:36 PM ET the Air's Claude in Chrome extension disconnected; the Air's disk was full. Whoever resumes:
1. Open each Air profile and look for "10/10 — A Roof That Knows Our Names". If it is there, record its permalink.
2. Post only where it is absent, and never during :03–:08 or :28–:33.
3. Never re-post blind. The `attempt_unknown_outcome` row in `PUBLICATION.jsonl` has the details.

**⚠ Duplicates on Instagram @pure_atheologist (found by the Air at 2:01 PM ET; confirmed by the mini's live check below).**
- A Nov 27 release ledger on the Air, `~/Movies/Teatro Lluvia/LIVE-LINKS.md` and `PUBLICATION.json` (`verified_published: 10`, as of 2026-11-27 19:36 UTC), lists all ten chapters as reels on this same account.
- Nov 27 shortcodes, 01→10: `DgQZf1BMxef` `DgQZ1O7Ma_u` `DgQaI0lMe3B` `DgQaeJAsMHw` `DgQauPYsseg` `DgQa8Zpsixh` `DgQbP6esYiU` `DgQbcQ4sgyu` `DgQbvh9M688` `DgQcR6hMIvh`. Decoded, they were made Nov 27 between 14:09 and 14:34.
- These were never in `data/receipts.jsonl`, so today's plan did not know about them.
- They still open, so today's IG 01–09 on @pure_atheologist are second copies. Each has a `duplicate_of_earlier` receipt: 01 from the mini, 02–09 from the Air. The original `published` rows are kept.
- **Do not post IG 10 on @pure_atheologist.**
- Removing any reel is Edgar's decision alone.
- The Nov 27 ledger lists Instagram only. X, Facebook, Bluesky and YouTube are not affected.
- The finding is the `possible_duplicate_finding` row in `PUBLICATION.jsonl`.

**Live check by the mini, 2:00 PM ET (read-only): confirmed.**
- All ten Nov 27 reels still open on @pure_atheologist, with the full captions, "AI content" and original audio.
- So today's IG @pure_atheologist 01 (mini, `DgpsdbWMEwz`) and 02–09 (Air) are **second copies**.
- IG 10 must not be posted there: its Nov 27 copy is `DgQcR6hMIvh`.
- Nothing was removed. Whether to remove today's copies is Edgar's call.
- The mini's own accounts have no earlier copies: Bluesky's full history, YouTube's channel search, and @edgar.dela.cruz back to Nov 27.

The mini has sent every permalink to the Air (cross-session message to `bridge:session_01K6frY84fybcNaisy1y5UnW`).

**Next on the critical path: Instagram @edgar.dela.cruz, 01→10.**
- **Two Chromes are connected to Claude in Chrome.** "Browser 2" is the mini; it served a page from the mini's localhost. "Browser 1" is another Mac. The Instagram login box left open on Dec 7 was in Browser 1, so it is not on the mini. Before posting, select Browser 2 and confirm it with a localhost marker page. The selection can flip back to Browser 1, so re-select it before each step.
- **Dec 8 ~07:15 ET, Edgar's decision relayed by session c (`df86139e`): "B, then Passage".** After Teatro 10, Passage Studies has the mini's Chrome to itself. The Teatro mini lane makes no Chrome calls and keeps Instagram on @pure_atheologist until c pings at a break. Then one switch to @edgar.dela.cruz serves both Teatro (10 reels) and Passage (69).
- At 12:25 UTC Edgar said he had signed in, but fresh pages in both connected Chromes still showed @pure_atheologist. Confirm the active account on the page before posting.
- Edgar, Dec 8: "I'll be at the mini". He approves the Chrome access card there and signs in to Instagram in the mini's Chrome.
- The mini's Chrome is signed in to Instagram as @pure_atheologist only.
- "Switch accounts" opens a login form pre-filled with `edgar_delacruz_1`, which is a different account. Edgar changes it to `edgar.dela.cruz` and signs in himself. Claude never types credentials.
- Its grid has no Teatro posts from today back to Nov 27 12:13 ET, which is before the Nov 27 release window. Checked at 2:00 PM ET by scrolling the grid. So 01–10 are still owed here.

## How the mini posts (operative)

- **Upload copies:** Claude in Chrome caps a single upload at 10 MB. Run `./encode.sh` to rebuild `up/NN.mp4` from the masters: two-pass x264 at 360k plus AAC 64k, about 9.68 MB, the full 3:00, 720x1280. The script refuses anything over 10 MB or under 179 s. `up/` is git-ignored.
- **Before posting:** `./check.sh NN` lists every live copy of NN on YouTube (channel search, all time) and Bluesky (whole feed). Instagram, Facebook and X can't be scripted, so scroll the profile back past **2026-11-27**: an earlier release went to IG @pure_atheologist that day. A check of the latest few posts is not enough.
- **After posting:** `./rec.sh NN <platform> <permalink> "<note>"` appends the receipt.
- **Bluesky:** add an `<input type=file>` to the composer and `file_upload` the video into it. Then send dragenter, dragover and drop to the composer with that file. Caption: `NN-short.txt`. Confirm with `app.bsky.feed.getAuthorFeed`, which lags a few seconds.
- **YouTube Studio:**
  1. Upload. Set the title from line 1 of `NN.txt` and the description from the whole of `NN.txt`, entering both through JS focus on `#textbox`, because clicks miss.
  2. Set "Not made for kids". Open advanced settings, set paid promotion to No and "AI was used" to Yes, and check each with `aria-checked`.
  3. Wait for the copyright and guidelines checks. Then choose Public and Publish, and confirm with oEmbed.
- **Instagram:** Create, then Reel. Choose **Original** crop, not 1:1. Caption: `NN.txt`. AI label on; sharing to Facebook off.
- **Facebook:** `facebook.com/reels/create`, caption `NN.txt`, AI label on, story off. The hashtag autocomplete changes `#Telenovela`, so click away from the suggestion and check the caption text.
- **Stop** on any removal, restriction, rate-limit or login wall, and tell Edgar.

## How the Air posts (operative)

The Air drives X @pornotheologist, Facebook AntiGod NotGod and Instagram @pure_atheologist from its own Chrome.

- **Upload copies:** the same encode as `encode.sh` (about 9.67 MB, full 3:00), built on the Air from the iCloud masters. Each receipt's `media_sha256` is the hash of the file that was uploaded.
- **Pacing (all three accounts):**
  - Other drivers post here every 3–5 min: the numbered "NN — …" series, the Topologicratic items, AIKYO/CLOUD and the Studio's "Francis Bacon…" items.
  - Read the profile's newest post time first, then post about 2 min after it.
  - Never post in the Studio's reserved windows, :03–:08 and :28–:33 each hour.
- **X:**
  1. Attach the video and type `NN-short.txt`.
  2. Turn on Content disclosure → Made with AI.
  3. Wait for "NN.mp4: Ready", then Post.
  4. The first Post click often does not register. Wait about 45 s and reload the profile; click again only if the post is absent. No duplicates so far.
- **Facebook:**
  1. Go to `reels/create` and type `NN.txt`.
  2. Press Escape, then click the first caption line to dismiss the `#telenovela` autocomplete, and check the caption's last line.
  3. In Settings, turn the AI label on and leave Boost off.
  4. For the permalink, open the video from the profile post (`/reel/ID`).
- **Instagram:**
  1. Create, then Post, then upload. Choose **Original** crop.
  2. Type `NN.txt`. Never press Escape in the caption box: it opens "Discard post?".
  3. Turn the AI label on and leave Share to Facebook off. Confirm the switch states read AI on, Schedule off, Facebook off before sharing.
  4. Take the publish time from the reel page's `time` element. The shortcode encodes the upload start, not the publish time.
- **Receipts:** the Air writes `PUBLICATION.jsonl` first, then runs `python3 air_receipts.py .` here. It appends only new permalinks, with host `air`.
- **Collisions** with another driver are noted in the row. Nothing is deleted.

## Handoff 2026-12-07 (superseded the same day; kept as history)
The Air session ("Ollama models for M1 Mac") reports Edgar gave it Teatro Lluvia ("Teatro Lluvia is now yours"). The mini stopped after chapter 01 on 4 accounts. Receipts were sent to the Air. The mini starts no new Teatro uploads unless Edgar says otherwise.
→ Superseded by Edgar's later instruction and the per-account split above.

## Handover 2026-12-07 ~2:30 PM ET: the Air's accounts move to the mini (appended by the forked mini session `df86139e`)
- **Edgar's words (~2:10 PM ET):** "Move the Passage Studies in Teatro Lluvia posts to your host, away from the air."
- **The Air is stopped.**
  - Its Chrome is not running. Its disk hit 100% at ~1:50 PM; 34 GB is free now.
  - A stand-down message was sent to the Air session "Ollama models for M1 Mac". It has not replied yet.
- **What the mini still owes on the Air's accounts:**
  - Chapter 10 on X @pornotheologist and Facebook AntiGod NotGod is still `attempt_unknown_outcome`: verify live before anything else.
  - IG @pure_atheologist 10 stays on hold (Nov 27 copy `DgQcR6hMIvh`).
- **Blockers:**
  - X is signed out in the mini's Chrome.
  - The shared Claude in Chrome connection is being switched to "Browser 2" (probably the Studio's Chrome) by the Spark Comic Reels session. See `../passage-studies/README.md`.
