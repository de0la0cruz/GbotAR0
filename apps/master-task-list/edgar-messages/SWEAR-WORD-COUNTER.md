# Swear-Word Counter — Edgar's saved messages

Generated 2026-12-02 7:30 PM ET · America/Detroit · write-forward only · exact observed counts only (no estimates).

**Live-call caveat:** the in-progress live voice call's audio is not written to disk until the call ends, so this tally covers all *saved* Edgar messages/transcripts in the gleaning window. Re-run after the call is saved (append a new dated tier; never edit this one).

## Headline tally (messages inside the winning bound + saved 8-hour window)
Messages scanned: **175** (173 in the combined-last-1,000 window + 2 saved Edgar messages in the 8-hour window). Total hits: **0**.

| Word | Hits |
|---|---|
| fuck | 0 |
| shit | 0 |
| bitch | 0 |
| ass | 0 |
| damn | 0 |
| hell | 0 |
| crap | 0 |
| bastard | 0 |
| dick | 0 |
| piss | 0 |
| wtf | 0 |
| omfg | 0 |
| stfu | 0 |
| cunt | 0 |
| prick | 0 |
| douche | 0 |

## All tiers (hits / messages scanned / messages with a hit)
| Tier | Source | Scanned | With hit | Total hits |
|---|---|---:|---:|---:|
| T1_combined_last1000_window_edgar_msgs | Linux box GbotAR0 chat store snapshot (store.db transcript_entries, role=user) | 173 | 0 | 0 |
| T2_8h_window_saved_edgar_msgs | GbotQ1 transcript dump in GbotAR0 git tree (user:Edgar t18u, t19u at ~7:08 PM ET) | 2 | 0 | 0 |
| X1_extended_last1000_edgar_only | Linux box chat store snapshot, last 1,000 Edgar messages | 1000 | 0 | 0 |
| X2_extended_all_snapshot_edgar | Linux box chat store snapshot, all Edgar messages | 2192 | 1 | 1 |
| X3_dec2_saved_edgar_in_q1_dump | GbotQ1 transcript dump, Dec 2 9:2x AM-7:08 PM ET (9:xx entries are outside the 8h window) | 12 | 0 | 0 |
| X4_dec2_archive_edgar_voice_turns | GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md blocks tagged [EDGAR] (~9:xx AM ET, outside 8h window; archive blocks also quote assistant text) | 12 | 0 | 0 |
| X5_saved_voice_call_nudges | voice-calls/call-3cf2d267 nudges (saved call file) | 1 | 0 | 0 |
| X6_in_context_typed | parent chat typed message t3759u (not on disk) | 1 | 0 | 0 |

## By word and tier
| Word | T1_combined_last1000_window_edgar_msgs | T2_8h_window_saved_edgar_msgs | X1_extended_last1000_edgar_only | X2_extended_all_snapshot_edgar | X3_dec2_saved_edgar_in_q1_dump | X4_dec2_archive_edgar_voice_turns | X5_saved_voice_call_nudges | X6_in_context_typed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| fuck | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| shit | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| bitch | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ass | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| damn | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hell | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| crap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bastard | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dick | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| piss | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| wtf | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| omfg | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| stfu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| cunt | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| prick | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| douche | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Host / app breakdown
| Source system | Host(s) holding it | Notes |
|---|---|---|
| GbotAR0 chat store snapshot (`store.db`) | Linux box (canonical read) | Tiers T1, X1, X2. Snapshot spans 2026-08-17 to 2026-09-14; it holds no Dec 2 messages. |
| GbotQ1 transcript dump (`apps/gbotq1-queue-manager/transcripts/`) | Box canonical; mirrored to Studio/Mini/Air | Tiers T2, X3. |
| Standing-instruction archive | Box, Studio, Mini, Air (byte-identical copies) | Tier X4. |
| Saved voice call file | Linux box | Tier X5. |
| Parent chat (typed) | not on disk | Tier X6, hand-inspected. |

Verbatim text is not stored here; hit message ids are in `swear-word-counter.json`. Method and word list are in that JSON (`patterns`). `hell`/`ass` are counted even when non-pejorative.
