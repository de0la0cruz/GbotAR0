# Edgar's Posting Protocol Ruling

**Issued by:** Edgar de la Cruz, spoken on a voice call, Wednesday Dec 9, 2026, about 3:25–3:30 PM ET
**Status:** Standing protocol for every voice memo posting lane (GbotAR0, GbotV1, Studio posting lane). Enforced as a hard gate by `voice-memo-bot/scripts/protocol_gate.py`.
**Structure:** Layer 1 governs. Layer 2 is interpretive scaffolding only. The gate hashes and tracks **Layer 1 only** (the text between the `LAYER1` markers); any change to Layer 1 blocks every voice-memo dispatch until `posting_protocol.json` is deliberately re-sealed.

---

## LAYER 1 — Authoritative text (governs)

<!-- LAYER1:BEGIN -->
> **Wording note:** The body below records Edgar's ruling as it was relayed from the live call. It is **not yet a word-for-word transcript**. Edgar's exact words from "We're not just throwing volume at the wall" through his Truth Social credential offer will replace it once the call's transcript is saved.

### Ruling

1. **No raw volume.** "We're not just throwing volume at the wall." Memos are picked based on what has already been posted. Gaps are filled from the 2,082 unpublished memos.
2. **Every selected memo is posted to all of the following:**
   1. **Apple Podcasts**, as a podcast video.
   2. **Spotify**, on Edgar's account, as a podcast video.
   3. **YouTube**, as **two distinct posts** on the same channel:
      - a YouTube reel (Short), and
      - a separate YouTube podcast video.
   4. **Instagram**, on both accounts, which share one Meta login.
   5. **Threads and Facebook**, through that same Meta account.
   6. **Bluesky**, as **Edgar in the Moment**.
   7. **Truth Social**. Edgar offered his credentials. **If access becomes an issue, skip Truth Social. Don't block the other platforms on it.**

### Verbatim transcript, pending

> *Verbatim transcript, pending: inserted from the 2026-12-09 call ce9aa676 once its transcript is saved.*
> (No quotation is supplied here until that transcript exists. Inserting it changes the Layer 1 hash, so the gate will block until the protocol is re-sealed against the new text.)
<!-- LAYER1:END -->

### Open items (outside both layers; not hashed)

- **YouTube channel name, needs Edgar's confirmation:** The posting ledger, the AGNG Posting config and every existing upload use **Daidalos Zeus** (@Daidalos_Zeus, channel id UCu8m4hZOpTtpmazTa3WffRg). On the call Edgar said **"Zetalo Zeus."** Edgar, which is correct? Are they the same channel, or is Zetalo Zeus a different one? The channel is a setting in `posting_protocol.json` (`targets.youtube_short.channel` / `targets.youtube_podcast_video.channel`), so it can be changed without touching Layer 1.
- **Truth Social credentials** go to the vault, never into this file or the chat.

---

## LAYER 2 — Interpretive scaffolding (non-governing; Layer 1 controls any conflict)

*Method.* This is a close reading of Layer 1 against Edgar's earlier standing rules. It uses only sources that were actually read on Dec 9, 2026: the Studio's `voice-memo-bot` repo (SOP.md, docs/SOP-PODCAST-VIDEO-DIRECT-UPLOAD.md, data/podcast-upload-status.json, data/vm-posting-audit.jsonl, data/posted-memos.json), the Studio's `AGNG-Posting/config/platforms.json`, and the compiled chat-and-call record `edgar-gbotar0-last5000-2026-12-09.md` (cited as **[CR line N]**). Speaker labels in that compiled record are not reliable: some lane reports are tagged "Edgar". Call entries there are relayed requests, not verbatim audio. Where a source paraphrases Edgar, the reading says so. When Layer 2 and Layer 1 disagree, Layer 1 wins.

### 2.1 "Not throwing volume at the wall": coverage over throughput

*Lexical.* The phrase echoes the idiom "throw spaghetti at the wall and see what sticks", which means undirected trial by quantity. Saying "*not just* throwing volume" denies quantity as the measure of success while still accepting that posting continues.

*Semantic.* The operative clause, "picked based on what has already been posted", makes selection depend on the state of the ledger. The unit that counts is the memo across the full matrix, not the post. A memo is only finished when it is covered on every required target. "Gaps are filled from the 2,082 unpublished memos" sets a priority order: complete what is already partly out, then draw from the never-posted pool.

*Pragmatic.* The ruling corrects a practice visible in the record. Earlier runs were ordered by count and batch: "run100 (Edgar 2026-12-05: next 100 from 159)" in the YouTube audit notes, and SOP.md §13, where "Rounds 21–50 post four platforms per round (X, Facebook, Instagram @pure_atheologist, YouTube)". The Dec 9 ledger shows the result: 13 posts that day, all of them Facebook or YouTube. Under the ruling a memo is not "done" because many memos went to two platforms; it is done when its own row is complete.

*Operational consequence (gate rule 1).* The gate ranks memos as follows: partly-covered memos first, in ascending memo order, then the unpublished pool, excluding owner holds. Only memos inside the selection window may be dispatched.

### 2.2 One memo, distinct formats: why each target is its own speech act

Layer 1 lists formats, not just places: "podcast video" for Apple and Spotify, and on YouTube "a reel (Short), and a separate podcast video". The word *separate*, together with "two distinct posts", blocks the reading that one upload satisfies both. This matches an earlier ruling. SOP.md §12 (Edgar, 2026-12-07 7:59 AM ET) quotes him: "For YouTube, we're doing both YouTube podcasts and YouTube Reels. So do both." It then records that "the two uploads are one memo in two formats, not a duplicate repost". That rule superseded §11's "always a regular video and never a Short".

In speech-act terms, the same content is performed toward different audiences under different conventions. A Short is a vertical, short-form item in a feed of discovery content. A podcast video is a long-form episode in a show, where listeners subscribe and expect an episode sequence. Treating them as distinct keeps both genres intact. It also explains why the gate counts `youtube_short` and `youtube_podcast_video` as separate required targets.

*Record check.* The Studio audit ledger has 210 YouTube "posted" rows. All are 16:9 regular uploads (SOP.md §11: "16:9 1920×1080 for YouTube, so it is always a regular video and never a Short"). The one Short on record, for memo 160 (`iPFrPcluyJ8`), was superseded and kept Private (SOP.md, visibility section). No public Short of a voice memo appears in the ledger.

### 2.3 The Meta single-identity constraint

"Both accounts, which share one Meta login" and "Threads and Facebook, through that same Meta account" describe one identity with several public faces. The AGNG config names them: Instagram @pure_atheologist and @edgar.dela.cruz, Threads @pure_atheologist, and the Facebook page AntiGod NotGod. The constraint has two parts. Descriptively, these four targets are reached through one sign-in. Normatively, no target in this group may be left out on the grounds that it is "another account". The config also shows an operational fact the ruling does not address: the two Instagram accounts are currently signed in on different Macs' Chrome (platforms.json `login` notes: @pure_atheologist on the Studio, @edgar.dela.cruz on the Mini). One login does not mean one browser session. The gate treats each of the four as a separately required target.

### 2.4 Truth Social as a defeasible obligation

Item 7 is the only conditional in the matrix. Truth Social is required by default ("Edgar offered his credentials", which signals that he wants the post). The obligation is defeated by one named condition, "if access becomes an issue". The consequence is limited: "skip Truth Social. Don't block the other platforms on it." In deontic terms this is a defeasible obligation with a non-propagating failure. A defeater cancels only that target, never the rest of the memo's matrix. It also does not license skipping Truth Social when access is fine. The gate encodes this exactly: Truth Social is the only `required: false, skip_if_blocked: true` target. A missing route there is logged as SKIPPED and never yields BLOCK.

### 2.5 Fit with Edgar's earlier standing rules (by date)

| Date (ET) | Earlier rule, as recorded | Source | Relation to this ruling |
|---|---|---|---|
| 2026-12-04 5:33 PM | "Direct upload no more rss for apple. Keep in sync with all shows in youtube and spotify. Video podcasts from now on wjere possible. Like apple for example does take video podcats." | docs/SOP-PODCAST-VIDEO-DIRECT-UPLOAD.md (Edgar's words, quoted) | **Consistent.** Apple is direct upload, the shows stay in sync, and podcasts are video wherever possible, including Apple. |
| 2026-12-04 5:32 PM | Relayed answers t179u: "Apple Podcasts is direct upload only, no more RSS … Every show stays in sync with its YouTube and Spotify twin under the same name, and every podcast goes up as video, not MP3, wherever the platform takes it." | [CR line 9225] (relayed) | **Consistent.** |
| 2026-12-04 8:08 PM | "Apple Podcasts: audio, by direct upload … YouTube and Spotify: the same animated, captioned video file." | SOP-PODCAST-VIDEO-DIRECT-UPLOAD.md, update section | **Superseded for Apple.** Layer 1 now says Apple gets a podcast *video*. |
| 2026-12-07 7:59 AM | "For YouTube, we're doing both YouTube podcasts and YouTube Reels. So do both. … I meant Apple Podcasts direct as MP3 because only Apple Podcasts is going to be audio. The rest are going to be video" | SOP.md §12 (Edgar's words, quoted); go recorded in data/podcast-upload-status.json `go_log` | **YouTube: consistent** (two formats). **Apple: superseded** (MP3 becomes podcast video). |
| 2026-12-04 / 12-07 | "Edgar's Life is its own show. It is not merged into AntiGod NotGod Rhizombics (Apple 6842717667) unless Edgar says so." Edgar's Life is "the voice-memo podcast". | SOP-PODCAST-VIDEO-DIRECT-UPLOAD.md; SOP.md §12 | **Consistent and presupposed.** The podcast-video targets mean episodes of *Edgar's Life*. That show exists on YouTube as an RSS-fed podcast with 155 episodes; Spotify and Apple were signed out at the 2026-12-07 1:10 PM check (podcast-upload-status.json `observations`). |
| 2026-12-09 10:04 AM (call) | Whenever voice memos go to the social platforms (X, Facebook, both Instagrams, Bluesky, Threads, YouTube Reels), also post "a video podcast version to YouTube and Spotify, and an MP3 audio version to Apple Podcasts." | [CR line 9705] (relayed call request) | **Superseded for Apple** (MP3 becomes video). **X:** that rule named X. This ruling does not. |

*Reading of the Apple conflict.* The record moves from "video wherever possible, Apple included" (Dec 4, 5:33 PM), to "Apple = MP3" (Dec 4 8:08 PM; Dec 7; Dec 9 10:04 AM), to "Apple = podcast video" (this ruling). Under *lex posterior* and the Layer-1-governs clause, Apple is now video. It is still worth one confirming question to Edgar, because his most recent rule before this one said the opposite.

*Reading of the X omission.* The ruling's matrix leaves out X (@pornotheologist), which was present in every earlier list. Silence is not prohibition. The gate therefore neither requires X nor bans it: X dispatches still have to pass the memo-level gate. This is flagged for Edgar rather than resolved here.

*Reading of "Zetalo Zeus".* All recorded YouTube activity is on @Daidalos_Zeus. "Zetalo Zeus" is most likely a speech-to-text rendering of "Daidalos Zeus", but this is unconfirmed (see Open items). The channel is a setting, not Layer 1 text.

### 2.6 What this reading does not do

It adds no obligations, quotations or platforms beyond Layer 1. It does not settle the open items. It will be revised, not relied on, once the verbatim transcript is inserted into Layer 1.
