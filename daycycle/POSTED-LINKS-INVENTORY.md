# Voice memo posted-links inventory

Built 2026-12-11 ~10:00 AM ET by GbotAR0 (Relay) on the Mac Studio. Read-only over the source files.

Sources: `data/vm-posting-audit.jsonl` (2,281 rows, last write 8:54 AM ET), `data/podcast-upload-status.json` (Spotify receipts incl. the Dec 8 batch of 155), `data/posted-memos.json` (Dec 3 baseline, used only as a cross-check), `docs/engine-sop/platforms.json` (profile URLs), and `edgars-life-feed/site/feed-apple-video.xml`.

Counting rule: one memo counts once per platform. A memo is counted when the ledger has a `posted` or `provenance` row with a URL, a `ledger_correction` that records an existing published post, or (Spotify only) a receipt in podcast-upload-status.json. The ledger alone has 61 Spotify rows; the other 155 Spotify episodes were published Dec 8 and are recorded only in podcast-upload-status.json.

## Summary

| Platform | Memos posted | Series / show / profile link |
|---|---|---|
| Apple Podcasts — Edgar's Life | 0 published (feed built, not submitted) | Apple show page: **none on record**. Apple-only video feed: https://de0la0cruz.github.io/edgars-life-feed/feed-apple-video.xml (154 episodes, memo 1 left out; not yet submitted to Apple) |
| Spotify — Edgar's Life (video episodes) | 216 | Public Spotify show URL: **not recorded** in the ledger or app files. The show id on record is `0B5nj9Hxzdt25swEY6RskV` (creators.spotify.com episode URLs in data/podcast-upload-status.json; `related_show_uri` spotify:show:0B5nj9Hxzdt25swEY6RskV in the Dec 11 public receipts). |
| YouTube video — @Daidalos_Zeus (regular videos) | 224 | Channel: https://www.youtube.com/channel/UCu8m4hZOpTtpmazTa3WffRg (docs/engine-sop/platforms.json). Handle @Daidalos_Zeus. |
| YouTube Shorts — @Daidalos_Zeus | 13 | Channel Shorts tab: https://www.youtube.com/@Daidalos_Zeus/shorts (recorded in app files). Channel: https://www.youtube.com/channel/UCu8m4hZOpTtpmazTa3WffRg. |
| Facebook — AntiGod NotGod (page) | 240 | Page URL: **not recorded** (platforms.json lists only https://www.facebook.com/). Page name on record: AntiGod NotGod. |
| Instagram — @pure_atheologist | 217 | Profile: https://www.instagram.com/pure_atheologist/ (platforms.json). |
| Instagram — @edgar.dela.cruz | 130 | Profile: https://www.instagram.com/edgar.dela.cruz/ (platforms.json). |
| X — @pornotheologist | 224 | Profile: https://x.com/pornotheologist (platforms.json). |
| Bluesky — edgarinthemoment.bsky.social | 175 | Profile: https://bsky.app/profile/edgarinthemoment.bsky.social (platforms.json). |
| Threads — @pure_atheologist | 151 | Profile: https://www.threads.com/@pure_atheologist (platforms.json). |
| Truth Social — @daidalos | 105 | Profile: https://truthsocial.com/@daidalos (platforms.json). |
| YouTube podcast — Edgar's Life playlist | 157 playlist entries (existing videos, no new uploads) | https://www.youtube.com/playlist?list=PLRFPerr2wmFQ |
| TikTok | 0 (no ledger rows) | none on record |
| LinkedIn | 0 (no ledger rows) | none on record |

Distinct memos posted on at least one platform: **243** (highest memo number 260). Catalog total on record: 2,312.

Platforms with zero posts: **Apple Podcasts, TikTok, LinkedIn**.

Note on iCloud: iCloud is not a posting destination. Nothing is posted "on iCloud"; iCloud holds source audio and Photos used for visuals. Edgar's "iCloud" in the 9:56 AM message is read as Apple (Podcasts).

## Apple Podcasts

- Published episodes on Apple: **0**. No Apple episode receipt exists in the ledger or podcast-upload-status.json. The last recorded Podcasts Connect check (Dec 10, 11:04 PM ET) asked for sign-in.
- Apple-only video RSS feed (built 9:54 AM ET Dec 11, commit 63d385f in edgars-life-feed): https://de0la0cruz.github.io/edgars-life-feed/feed-apple-video.xml — HTTP 200 at check time. 154 video episodes, memos 2–15, 17–90, 92–98, 100–118, 120–140, 142–154, 156–158, 195, 252, 254. Memo 1 is left out.
- Apple show page URL: **none on record** (the feed has not been submitted to Apple).

## Spotify — Edgar's Life (video episodes)

- Memos posted: **216**
- Memo numbers: 1–15, 17–90, 92–98, 100–118, 120–140, 142–154, 156–165, 167–168, 171–175, 177–179, 181–186, 188, 190–192, 194–201, 203–204, 206–207, 209–216, 218, 221, 226–230, 232–235, 237–239, 252, 254, 259
- Series link: Public Spotify show URL: **not recorded** in the ledger or app files. The show id on record is `0B5nj9Hxzdt25swEY6RskV` (creators.spotify.com episode URLs in data/podcast-upload-status.json; `related_show_uri` spotify:show:0B5nj9Hxzdt25swEY6RskV in the Dec 11 public receipts).
- The 155 episodes published Dec 8 are recorded with Spotify for Creators URLs (creators.spotify.com, the publisher view). The later 61 are recorded with public open.spotify.com/episode URLs. Both forms are listed as recorded; no URL was rewritten.

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3ewA0vKkeiqBD5JDrrFwtM | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:39 PM ET |
| 2 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3o2aKIPnIupuhnumEtgJBb | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:41 PM ET |
| 3 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3WgIFwZRQ6ij4Hw1jVgiCt | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:47 PM ET |
| 4 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1MH6CCZFtBrDY9upczsdyR | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:48 PM ET |
| 5 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2sfm65kVzA9GBvj71EjeDL | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:51 PM ET |
| 6 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7rFbDEZMsBBTnWNUWWLi9u | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:54 PM ET |
| 7 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4oZ9GhjS88djEOIcyEZ5s4 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:55 PM ET |
| 8 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4mulXaRee7tVkRLRtsRRxb | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:56 PM ET |
| 9 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/07GcNHwKmbRm0hIXWqHm1g | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:57 PM ET |
| 10 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1TayadJuE4VvtZRtZVpged | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 05:59 PM ET |
| 11 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7dLMfJLy5f9HNVUJx7eFP6 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:01 PM ET |
| 12 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1qkJH06LAJ83TwtS9yWmxT | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:02 PM ET |
| 13 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4zV8ivru8yDpAPQyTkZzo4 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:04 PM ET |
| 14 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5jpUTaN1OKAPXd9EbflQAJ | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:09 PM ET |
| 15 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1EFB8tlq07aeOis0AA9tnL | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:12 PM ET |
| 17 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/25qwla9E8Zv2kMrCMVeiP6 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:15 PM ET |
| 18 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0Y6pP4R7RPCvBz6jGnYyLm | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:17 PM ET |
| 19 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1cPbhrxs676MZ8w5ghgYOq | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:18 PM ET |
| 20 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5rCN8wUfpQm6W7tfw6HNDF | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:19 PM ET |
| 21 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3UNd0h1wGLrOPpRsAeGX9D | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:24 PM ET |
| 22 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6Boi6FWlUO6dO01HUabQKO | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:25 PM ET |
| 23 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7GoygcuQlsNoBVMk5AG3UY | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:29 PM ET |
| 24 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5AoE3Dl7tlrztea5qLCQAT | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:31 PM ET |
| 25 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/74mP8ikBczsQ0yXaMRiHVc | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:32 PM ET |
| 26 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3j7KhmrZDLsz1fLaj3gzvC | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:33 PM ET |
| 27 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/30FJu7iMDnsGIdccoDAk2H | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:35 PM ET |
| 28 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/05Q0wRDTB0jszxr87UxRHG | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:37 PM ET |
| 29 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6G4aoRk7EAkZjtUrwJ5wJH | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:39 PM ET |
| 30 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/62GcSGdT9SjEgAL7OcM9zA | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:41 PM ET |
| 31 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5PzLpw4D0jNtacnr6bIp91 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:45 PM ET |
| 32 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7kWkBiQlxwIa3ZYITbvIGJ | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:48 PM ET |
| 33 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/49jexa50i0VSMh4lWG52tt | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:50 PM ET |
| 34 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4w3CaBokw6EBqmKKLtXleB | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:52 PM ET |
| 35 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2r1pOV7UorxfsJrqi7y1Nh | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:54 PM ET |
| 36 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/73mjetHydQpdSnXKVKCV4H | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:57 PM ET |
| 37 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7gHwL6kIYb4XovWIYPuJVe | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 06:59 PM ET |
| 38 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0brCLsrNZxtGyykuB1Hrho | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:03 PM ET |
| 39 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/42yfhTubnU3nXYSetGdzVt | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:07 PM ET |
| 40 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3Gqapa5Y2O4PSeve7m2WDO | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:42 PM ET |
| 41 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7enQdALG7ERGGflkpYjqwY | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:44 PM ET |
| 42 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6veurFQjwehrULeuccn3cV | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:46 PM ET |
| 43 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1CYjionBwkQqaXyhCyeBv0 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:48 PM ET |
| 44 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6umtBNZd0iNkv4QffnEZAF | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:50 PM ET |
| 45 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5brfEtpHijkrNXnGzjqkne | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:53 PM ET |
| 46 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/35hTb8qd43sSjvNdEozxnT | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:56 PM ET |
| 47 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1T8Twlavk6mPIFTidhvrZG | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 07:59 PM ET |
| 48 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7mHHLXrOjfqF6008I76iK0 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 08:03 PM ET |
| 49 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7rTaBWfSJO8bl4FYeB3QxS | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 08:04 PM ET |
| 50 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4feuAXV78NnoBT61GwvlYp | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-08 08:10 PM ET |
| 51 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/31g2YJks07CFtd8nzMsejO | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:04 AM ET |
| 52 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2MoWQchcCMjb6nYLOeTRcj | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:05 AM ET |
| 53 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2A9cmkN9BYOiSoZi0uzfr0 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:07 AM ET |
| 54 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4Sf9dCEZlIiFXCvGXWdjZd | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:08 AM ET |
| 55 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1NjDDoagaVjt0jcXRK59sY | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:10 AM ET |
| 56 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1R3GaudlVTydCnLPlrjgEb | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:11 AM ET |
| 57 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6qc3cpsErXfyuZpSG0hAAo | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:12 AM ET |
| 58 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7IWqJlk2DzfUHfm4MeVWWr | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:13 AM ET |
| 59 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7FQwEmms0IpAb5WjFhbH0e | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:14 AM ET |
| 60 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1N47IVGIAP5olL3SUAoUEi | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:15 AM ET |
| 61 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7w3wAdCm7IOygCmZiduqVn | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:16 AM ET |
| 62 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4XL7PFTOvk21idRDZl7d5K | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:17 AM ET |
| 63 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/616Y3O9Niurz6vlbsqIl4i | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:19 AM ET |
| 64 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/37msDdens2dlxD3jKpVpcS | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:20 AM ET |
| 65 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1sUQLMgAgjXzP4jk1xVUDO | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:22 AM ET |
| 66 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3jbobhMLz9mRYH3g2rMMAM | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:23 AM ET |
| 67 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6uCmJk0U6SED7RxpdCa5I3 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:25 AM ET |
| 68 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4f87A07Dr5oUxaULjXoSFQ | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:26 AM ET |
| 69 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/35B9s949VikXLH6QMoatMw | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:27 AM ET |
| 70 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5WbgdCv2uCT3rVE4TwPQNJ | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:28 AM ET |
| 71 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0Tp9hMevJBmzKBrBOVjPjk | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:29 AM ET |
| 72 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/517efxDHMq7pRqvzaP9Q5F | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:31 AM ET |
| 73 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7fMs1gEXgiCMtiR8yRqJiC | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:32 AM ET |
| 74 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3SYCRnTsNw9cPKb9jmlyol | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:33 AM ET |
| 75 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0Ni1a66fXV2waGSdbgBEmF | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:35 AM ET |
| 76 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/10lXNje3NBqHvFbqHWqlXz | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:36 AM ET |
| 77 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/43l2aWa1wJOsVnMnHfvICW | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:37 AM ET |
| 78 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/37vSfU2vDFw20BWnPQNSTW | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:39 AM ET |
| 79 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1WWD6MZURs5NB8gbIvAyNZ | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:40 AM ET |
| 80 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2jQcRPJlFw7xb98AeJrpG1 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:41 AM ET |
| 81 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7x5OriUrqJccmexgUYnevl | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:42 AM ET |
| 82 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2xQb0c1WdzaOwAYzyKVS8X | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:43 AM ET |
| 83 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1x0HPsdSFsI6bWLb0IAPJN | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:44 AM ET |
| 84 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3FumRl0BKfqqy3RdIwFlsO | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:46 AM ET |
| 85 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6UgxHisuQVEoWV9w4jvpe7 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:47 AM ET |
| 86 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5thd5T6xrHeK5ADJWkJVxr | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:47 AM ET |
| 87 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7G3U2sSKYbuaGfsPkcVHxc | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:49 AM ET |
| 88 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6AinMvS0XZMWsGGSUvYl8R | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:49 AM ET |
| 89 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/44RpSENlrT2zstf4EiXHw5 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:51 AM ET |
| 90 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0jRlcY8gZJWj31uWZL7fnp | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:52 AM ET |
| 92 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1MJ4vnRT9OLiwDVnURNyNG | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:53 AM ET |
| 93 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5SlDF94w9s8ew2LzB3UNeC | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:54 AM ET |
| 94 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1ZcwozZCGKEmS2Fpl3tgHp | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:55 AM ET |
| 95 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4IQcTCPneMJqvmZMjXbGWL | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:57 AM ET |
| 96 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1ZrxlmuB9o03ZcTER04lpW | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:58 AM ET |
| 97 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/21JI0DGGgta00DL5GePrRc | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 08:59 AM ET |
| 98 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6wMTaE05eXgbjvYzv677tT | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:00 AM ET |
| 100 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1bofuz4YidZRAD8Qw1imTR | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:02 AM ET |
| 101 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3qCf3bdYjn58jTDgw1QjQS | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:03 AM ET |
| 102 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1k2DLUkNFTg4oT3cTkfjOY | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:04 AM ET |
| 103 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0EZY3ji0ZeJEESHhEwy2B4 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:05 AM ET |
| 104 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3PJh0P3F5bsxNA8eJG51MQ | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:06 AM ET |
| 105 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/136jZPaA99j71mCjafcAX8 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:07 AM ET |
| 106 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/501TApLUfMZeYn8TDLq35Q | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:08 AM ET |
| 107 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0oEPqPPjISUkupCAJJinur | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:09 AM ET |
| 108 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5Pvwcv5umsiS8WAyd7EcDI | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:10 AM ET |
| 109 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6QA8pwengPNOsDznZflUlH | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:12 AM ET |
| 110 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/70rt8iuXu9oy798swEOBgr | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:13 AM ET |
| 111 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/36V7nt1i7HESEYRwvfLY8w | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:14 AM ET |
| 112 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1Reee535Xs3syCqFFyQtwR | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:15 AM ET |
| 113 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2Crf4U1rE3bxW0j9vpMLzq | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:17 AM ET |
| 114 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5x8PopWY6yiN0BHE3ws8PH | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 05:41 PM ET |
| 115 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6K8vVSkEsR0ZIjxFdNQnNs | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:28 PM ET |
| 116 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3iBOx9AJjzpu8B4AtAUQb3 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:32 PM ET |
| 117 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2WWvASbKMoSa5BWFIKWSiP | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-09 09:35 PM ET |
| 118 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1cllheO1flCUzrioEn7z3U | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:07 AM ET |
| 120 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6VjkpKTHZC3sxzpu2CvRey | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:09 AM ET |
| 121 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2fluEM1n7MU1uqamoNDhJX | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:11 AM ET |
| 122 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7FyfiU9zQRMdFX2TSsMrkr | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:12 AM ET |
| 123 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4q9n4AkOEVZwU1jk6FE8pz | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:14 AM ET |
| 124 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/76EnDwcwfEV89WX4pQ1lrr | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:15 AM ET |
| 125 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1rDQPk5BwN5jwazk343HO3 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:22 AM ET |
| 126 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1diRskoaOOwJB7LAe4NTN1 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:23 AM ET |
| 127 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/16CBIHgqtpwKKFHfjPnON9 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:24 AM ET |
| 128 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3D0IJhwxiUNdci08OlaYm2 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:25 AM ET |
| 129 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1weZcsdNWTIqBQMpJK1WjW | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:27 AM ET |
| 130 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0GQ7bxZ6Z3wzIpKXn6lWEv | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:29 AM ET |
| 131 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6AeULYAkn6KcFs91ixwsm7 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:38 AM ET |
| 132 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2IxZlh7z6TjlYM8LPQ2NYs | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:40 AM ET |
| 133 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5kPKHKrW2qC5ZKicUXYuWI | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:41 AM ET |
| 134 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/34c5tb3OOpraKmCRiM2rAA | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:45 AM ET |
| 135 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/455X4EZvKb1Yaxry0y9Tmx | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:47 AM ET |
| 136 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5CGYfYLXc6J8GqIcgOsNW2 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:52 AM ET |
| 137 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1j4b0sBvIFFl33tsBQEQKK | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:54 AM ET |
| 138 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7lhWXQRA931ETYbtidUXp9 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:56 AM ET |
| 139 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0k1ngBfQJxfsZSVgnxHyv4 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:57 AM ET |
| 140 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/1Mfw0CXQ5uhm0XJ6gyUuXV | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 02:58 AM ET |
| 142 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/7AW5FdNF8IClBPkB2577Be | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:00 AM ET |
| 143 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3ghsepN6ia41dffuYOPDqI | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:07 AM ET |
| 144 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3P3vshdTt4nqrkoah84vaA | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:09 AM ET |
| 145 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/3Su3TtTT2TWGfQs7n3BiEW | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:10 AM ET |
| 146 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5vCzB3UNvL9DkUgLUdNcrP | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:11 AM ET |
| 147 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/08QIE0tyAuKZtGcX78wjWE | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:12 AM ET |
| 148 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5NIneVkhTwExhrmgtFpzO1 | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:14 AM ET |
| 149 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6yyg6uQnKprrl8cP8W53HL | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:21 AM ET |
| 150 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6GFovwq6zhDjADtPlX7HRE | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:22 AM ET |
| 151 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5eaGHpBKpjDuLg0r2NkKzJ | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:24 AM ET |
| 152 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/5LTNxxx4y7GmvYOEBUD9hd | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:25 AM ET |
| 153 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2GNuOJXaFxiCgg1p5MmVHU | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:27 AM ET |
| 154 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/6tgqNQ0rVwLi1VHqxc4Ors | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:32 AM ET |
| 156 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/2fuIKdnN4yhQrJq8z3hysc | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:33 AM ET |
| 157 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/4UeG0i0rwlFmsDdrvdHJzq | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:34 AM ET |
| 158 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/35uRk5ZRgtFzCuy3zamP1v | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:36 AM ET |
| 159 | https://open.spotify.com/episode/4LLGRHymH9NaEkvGKCDMxE | ledger posted · 2026-12-10 08:34 PM ET |
| 160 | https://open.spotify.com/episode/4zJ7hrNum4DoEJQjETCEQ5 | ledger posted · 2026-12-10 08:43 PM ET |
| 161 | https://open.spotify.com/episode/2fQQslxkEWxMdVx5qNnfsw | ledger posted · 2026-12-10 08:48 PM ET |
| 162 | https://open.spotify.com/episode/0UAtQAujy4amDTdcrvSuvn | ledger posted · 2026-12-10 08:56 PM ET |
| 163 | https://open.spotify.com/episode/0d4BIWP4uwVdfHQuorbgMd | ledger posted · 2026-12-10 09:01 PM ET |
| 164 | https://open.spotify.com/episode/6ojB3eFS7n25zfufTGZtkL | ledger posted · 2026-12-10 09:05 PM ET |
| 165 | https://open.spotify.com/episode/2IRO9AE3oSrUxEK5yOfDxX | ledger posted · 2026-12-10 09:10 PM ET |
| 167 | https://open.spotify.com/episode/3CZyZfJV7g8gq6TyfFnYhj | ledger posted · 2026-12-10 09:16 PM ET |
| 168 | https://open.spotify.com/episode/7IMz4yJ3mFY0hukBLkqvPY | ledger posted · 2026-12-10 09:21 PM ET |
| 171 | https://open.spotify.com/episode/4fg6zIoMFrTS555YZAWewW | ledger posted · 2026-12-10 09:26 PM ET |
| 172 | https://open.spotify.com/episode/5l8qr1wv3ffDlEVLiZeIcL | ledger posted · 2026-12-10 09:31 PM ET |
| 173 | https://open.spotify.com/episode/5I4BeRSRR36LojA825QniM | ledger posted · 2026-12-10 09:34 PM ET |
| 174 | https://open.spotify.com/episode/3MObQBwbUBJ6CRvDgIS9BY | ledger posted · 2026-12-10 09:39 PM ET |
| 175 | https://open.spotify.com/episode/2UqY377ATq5BG3ZgeBRleo | ledger posted · 2026-12-10 09:44 PM ET |
| 177 | https://open.spotify.com/episode/05dLfuY7my49fpTfbVq1cg | ledger posted · 2026-12-10 09:46 PM ET |
| 178 | https://open.spotify.com/episode/3hWPPZXcUqP5O11I0qVFU0 | ledger posted · 2026-12-10 09:50 PM ET |
| 179 | https://open.spotify.com/episode/7m1Eihj0qmw805Wi5GGqH5 | ledger posted · 2026-12-10 09:55 PM ET |
| 181 | https://open.spotify.com/episode/1tiRQZsYZbzXCCviPfRffc | ledger posted · 2026-12-10 09:59 PM ET |
| 182 | https://open.spotify.com/episode/0Zs963IMm8E80G5XDcB019 | ledger posted · 2026-12-10 10:03 PM ET |
| 183 | https://open.spotify.com/episode/2ucOpsFAoX6ZfOd6yiJa4u | ledger posted · 2026-12-10 10:07 PM ET |
| 184 | https://open.spotify.com/episode/1lJzjNb392RXY7SWziZYsC | ledger posted · 2026-12-10 10:13 PM ET |
| 185 | https://open.spotify.com/episode/3nzW266Lx3UDJop7krt9Op | ledger posted · 2026-12-10 10:17 PM ET |
| 186 | https://open.spotify.com/episode/2D5QI8WOIHJWb5Jxvn3Lbf | ledger posted · 2026-12-10 10:21 PM ET |
| 188 | https://open.spotify.com/episode/4rq7wIbPcvj4AoIQmvmeTp | ledger posted · 2026-12-10 10:27 PM ET |
| 190 | https://open.spotify.com/episode/11GAUasrI2A4RyfHA6J6e7 | ledger posted · 2026-12-10 10:33 PM ET |
| 191 | https://open.spotify.com/episode/7pvyZjxNMn6TkELUOY4ILW | ledger posted · 2026-12-10 10:37 PM ET |
| 192 | https://open.spotify.com/episode/3AlhLA1bkelhGtHAL6BgrN | ledger posted · 2026-12-10 10:40 PM ET |
| 194 | https://open.spotify.com/episode/5vmUWWKiBlncA7DnSkb2Se | ledger posted · 2026-12-10 10:44 PM ET |
| 195 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/67xIgYP6lNosavUbVau7sU | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:37 AM ET |
| 196 | https://open.spotify.com/episode/6kIbL84RbguHbjUnFxxYIp | ledger posted · 2026-12-10 10:47 PM ET |
| 197 | https://open.spotify.com/episode/0MAoGBRZtSBtj5Rwrn7Yax | ledger posted · 2026-12-10 10:51 PM ET |
| 198 | https://open.spotify.com/episode/01K95TPuXcr3k6SzWmL3qg | ledger posted · 2026-12-10 10:56 PM ET |
| 199 | https://open.spotify.com/episode/4DKJx9ppQ5i2W3uH8xmgIV | ledger posted · 2026-12-10 11:01 PM ET |
| 200 | https://open.spotify.com/episode/7ddSIvf6BpstYDfEOMUsFT | ledger posted · 2026-12-10 11:08 PM ET |
| 201 | https://open.spotify.com/episode/2CliY8TNehiLwJGY6gmQun | ledger posted · 2026-12-10 11:12 PM ET |
| 203 | https://open.spotify.com/episode/3hMtzHA7NTN6LNSoKhe3sY | ledger posted · 2026-12-10 11:18 PM ET |
| 204 | https://open.spotify.com/episode/7LuJSjwj9naF1MnTEIHqeX | ledger posted · 2026-12-10 11:24 PM ET |
| 206 | https://open.spotify.com/episode/6xAaQdi1ltn1EHa43JsmrS | ledger posted · 2026-12-10 11:28 PM ET |
| 207 | https://open.spotify.com/episode/17GKOIdwV7v2Tnx0qz5VPg | ledger posted · 2026-12-10 11:33 PM ET |
| 209 | https://open.spotify.com/episode/6dxb5kW7F9RjfSojMccCvX | ledger posted · 2026-12-10 11:37 PM ET |
| 210 | https://open.spotify.com/episode/2T5mQ5ZPtzgZDN9bmpYcx5 | ledger posted · 2026-12-10 11:41 PM ET |
| 211 | https://open.spotify.com/episode/0A0dN6lUyg5fqdOJW8sb04 | ledger posted · 2026-12-10 11:46 PM ET |
| 212 | https://open.spotify.com/episode/3nDhyfnv4jeTmUhkJT9iba | ledger posted · 2026-12-10 11:49 PM ET |
| 213 | https://open.spotify.com/episode/1Gg15yzKeKoGiCKHJQuaqK | ledger posted · 2026-12-10 11:53 PM ET |
| 214 | https://open.spotify.com/episode/2AL0zYVcFI9YCnqyXc66c8 | ledger posted · 2026-12-10 11:57 PM ET |
| 215 | https://open.spotify.com/episode/2ciEYlo7RPVHL4ThxkmRx4 | ledger posted · 2026-12-11 12:03 AM ET |
| 216 | https://open.spotify.com/episode/6G9vDUlKCdzILT9IPriZUf | ledger posted · 2026-12-11 12:06 AM ET |
| 218 | https://open.spotify.com/episode/4FiC9oKL40IPRzhtgMsIj1 | ledger posted · 2026-12-11 12:13 AM ET |
| 221 | https://open.spotify.com/episode/2GBXMRsnK88htOaTVeVeu2 | ledger posted · 2026-12-11 12:17 AM ET |
| 226 | https://open.spotify.com/episode/2jZd6ZsqWiIy6nuiRrwGVF | ledger posted · 2026-12-11 12:23 AM ET |
| 227 | https://open.spotify.com/episode/3FGIsVbripZYVX9K1OUnaB | ledger posted · 2026-12-11 12:28 AM ET |
| 228 | https://open.spotify.com/episode/4VpNSY4udW12KmUEAfT1qR | ledger posted · 2026-12-11 12:33 AM ET |
| 229 | https://open.spotify.com/episode/2UERejSkvpAn3kTmO92ujj | ledger posted · 2026-12-11 12:40 AM ET |
| 230 | https://open.spotify.com/episode/6Sq1lnJhzb4qYRrA7xZwz3 | ledger posted · 2026-12-11 12:44 AM ET |
| 232 | https://open.spotify.com/episode/0jU1ce7bIkEJCVsRfHdXEz | ledger posted · 2026-12-11 12:48 AM ET |
| 233 | https://open.spotify.com/episode/7ElqLyTZEBS51qETRCS4by | ledger posted · 2026-12-11 12:54 AM ET |
| 234 | https://open.spotify.com/episode/5eEhHeq0NCWtLUI6MRwbLq | ledger posted · 2026-12-11 12:59 AM ET |
| 235 | https://open.spotify.com/episode/23958OdlO8YOvLjiVqkBmw | ledger posted · 2026-12-11 01:04 AM ET |
| 237 | https://open.spotify.com/episode/3Iu1Hp5HITuWIwDb2xdFrF | ledger posted · 2026-12-11 01:08 AM ET |
| 238 | https://open.spotify.com/episode/5nrTQd6xr3egcAkoI1Qh97 | ledger posted · 2026-12-11 01:12 AM ET |
| 239 | https://open.spotify.com/episode/5JLuIhFnXiyhfKZYWlXVVI | ledger posted · 2026-12-11 01:17 AM ET |
| 252 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/0ZM3258fVyKwO8MXdEchSP | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:42 AM ET |
| 254 | https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/20UEEMJmT9tjdCdwzdgiVK | data/podcast-upload-status.json (Spotify for Creators receipts) · 2026-12-10 03:44 AM ET |
| 259 | https://open.spotify.com/episode/0QU0GnllSISQCv52iqdRks | ledger posted · 2026-12-11 08:41 AM ET |

## YouTube video — @Daidalos_Zeus (regular videos)

- Memos posted: **224**
- Memo numbers: 1–15, 17–90, 92–98, 100–118, 120–140, 142–154, 156–165, 167–168, 171–175, 177–179, 181–186, 188–201, 203–216, 218, 221, 224, 226–230, 232–239, 241, 243, 246, 252, 254
- Series link: Channel: https://www.youtube.com/channel/UCu8m4hZOpTtpmazTa3WffRg (docs/engine-sop/platforms.json). Handle @Daidalos_Zeus.
- Includes memo 11 extra upload https://youtu.be/BSQ9QvILYiI (recorded as `youtube_extra_upload`: meant as a Short, filed by YouTube as a regular video).

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://youtu.be/wVuAw_utolY | ledger posted · 2026-12-05 12:25 PM ET |
| 2 | https://youtu.be/Crq_GJbfMo8 | ledger posted · 2026-12-05 12:25 PM ET |
| 3 | https://youtu.be/9eUFSnJ0jAY | ledger posted · 2026-12-05 12:25 PM ET |
| 4 | https://youtu.be/KQN_T-pzS3o | ledger posted · 2026-12-05 12:25 PM ET |
| 5 | https://youtu.be/S5cwL5qZ1G4 | ledger posted · 2026-12-05 12:25 PM ET |
| 6 | https://youtu.be/YZ-NjM3-iQU | ledger posted · 2026-12-05 12:25 PM ET |
| 7 | https://youtu.be/3XDS6tO1hjw | ledger posted · 2026-12-05 12:25 PM ET |
| 8 | https://youtu.be/zWgu19UiBSE | ledger posted · 2026-12-05 12:25 PM ET |
| 9 | https://youtu.be/Q8pdRcP2oC0 | ledger posted · 2026-12-05 12:25 PM ET |
| 10 | https://youtu.be/-U1QwrafNaI | ledger posted · 2026-12-05 12:25 PM ET |
| 11 | https://youtu.be/kiXbfrlxYsk | ledger posted · 2026-12-05 12:25 PM ET |
| 12 | https://youtu.be/9zlVkIu1EMM | ledger posted · 2026-12-05 12:25 PM ET |
| 13 | https://youtu.be/9TBjYOxGL0M | ledger posted · 2026-12-05 12:25 PM ET |
| 14 | https://youtu.be/ViH3NNcq6o4 | ledger posted · 2026-12-05 12:25 PM ET |
| 15 | https://youtu.be/Lbp2q1GIP8I | ledger posted · 2026-12-05 12:25 PM ET |
| 17 | https://youtu.be/cIZAMLNkFLY | ledger posted · 2026-12-05 12:25 PM ET |
| 18 | https://youtu.be/se6nrA-rBg0 | ledger posted · 2026-12-05 12:25 PM ET |
| 19 | https://youtu.be/4xFsJ-gYD2s | ledger posted · 2026-12-05 12:25 PM ET |
| 20 | https://youtu.be/vzQO_ccL40k | ledger posted · 2026-12-05 12:25 PM ET |
| 21 | https://youtu.be/tWiYLy9Y3OQ | ledger posted · 2026-12-05 12:25 PM ET |
| 22 | https://youtu.be/cj489q7X4L4 | ledger posted · 2026-12-05 12:25 PM ET |
| 23 | https://youtu.be/g7uIw9P-xSU | ledger posted · 2026-12-05 12:25 PM ET |
| 24 | https://youtu.be/oicv3Qf4lvs | ledger posted · 2026-12-05 12:25 PM ET |
| 25 | https://youtu.be/-CHBKyowEOo | ledger posted · 2026-12-05 12:25 PM ET |
| 26 | https://youtu.be/yWhEjVe8zUE | ledger posted · 2026-12-05 12:25 PM ET |
| 27 | https://youtu.be/fyNVAvAvc6E | ledger posted · 2026-12-05 12:25 PM ET |
| 28 | https://youtu.be/ReHfKuG3S6k | ledger posted · 2026-12-05 12:25 PM ET |
| 29 | https://youtu.be/CMPQFff0jsA | ledger posted · 2026-12-05 12:25 PM ET |
| 30 | https://youtu.be/dyBz0j9LWgc | ledger posted · 2026-12-05 12:25 PM ET |
| 31 | https://youtu.be/55vDXYZcRYo | ledger posted · 2026-12-05 12:25 PM ET |
| 32 | https://youtu.be/aNd9PnoMWOE | ledger posted · 2026-12-05 12:25 PM ET |
| 33 | https://youtu.be/4MDJEsOjb6I | ledger posted · 2026-12-05 12:25 PM ET |
| 34 | https://youtu.be/8AV_tmUC0o0 | ledger posted · 2026-12-05 12:25 PM ET |
| 35 | https://youtu.be/SJ7UzDDP6l4 | ledger posted · 2026-12-05 12:25 PM ET |
| 36 | https://youtu.be/RLqpBUhFjus | ledger posted · 2026-12-05 12:25 PM ET |
| 37 | https://youtu.be/Gs7wJswlK3I | ledger posted · 2026-12-05 12:25 PM ET |
| 38 | https://youtu.be/KNajBub1SNg | ledger posted · 2026-12-05 12:25 PM ET |
| 39 | https://youtu.be/oRVj0CrEXLs | ledger posted · 2026-12-05 12:25 PM ET |
| 40 | https://youtu.be/6u5XCOc3nkQ | ledger posted · 2026-12-05 12:25 PM ET |
| 41 | https://youtu.be/7CtKsxV7z8o | ledger posted · 2026-12-05 12:25 PM ET |
| 42 | https://youtu.be/FoBynYVFDws | ledger posted · 2026-12-05 12:25 PM ET |
| 43 | https://youtu.be/bruz-UXghk0 | ledger posted · 2026-12-05 12:25 PM ET |
| 44 | https://youtu.be/X-Wu8U3sJuU | ledger posted · 2026-12-05 12:25 PM ET |
| 45 | https://youtu.be/MgteWxQKrRs | ledger posted · 2026-12-05 12:25 PM ET |
| 46 | https://youtu.be/ENc_FsBscIo | ledger posted · 2026-12-05 12:25 PM ET |
| 47 | https://youtu.be/G9_9ah8yC_4 | ledger posted · 2026-12-05 12:25 PM ET |
| 48 | https://youtu.be/5H8tzNfkw-g | ledger posted · 2026-12-05 12:25 PM ET |
| 49 | https://youtu.be/h7_sOfoZTyw | ledger posted · 2026-12-05 12:25 PM ET |
| 50 | https://youtu.be/Kg0UA0AqQIE | ledger posted · 2026-12-05 12:25 PM ET |
| 51 | https://youtu.be/yvcV9vAJsQA | ledger posted · 2026-12-05 12:25 PM ET |
| 52 | https://youtu.be/MzneNH4Pkog | ledger posted · 2026-12-05 12:25 PM ET |
| 53 | https://youtu.be/BLdRg9G8FFk | ledger posted · 2026-12-05 12:25 PM ET |
| 54 | https://youtu.be/_I65HtA0WbQ | ledger posted · 2026-12-05 12:25 PM ET |
| 55 | https://youtu.be/Jy2pPl7gvag | ledger posted · 2026-12-05 12:25 PM ET |
| 56 | https://youtu.be/o6iRttnlChY | ledger posted · 2026-12-05 12:25 PM ET |
| 57 | https://youtu.be/AJWs6fBUhoM | ledger posted · 2026-12-05 12:25 PM ET |
| 58 | https://youtu.be/WgF_wtsSnrc | ledger posted · 2026-12-05 12:25 PM ET |
| 59 | https://youtu.be/_IOFiPmCIuQ | ledger posted · 2026-12-05 12:25 PM ET |
| 60 | https://youtu.be/rZDyeoUKOyE | ledger posted · 2026-12-05 12:25 PM ET |
| 61 | https://youtu.be/ijIVO1u5m0g | ledger posted · 2026-12-05 12:25 PM ET |
| 62 | https://youtu.be/3cshmKeQmuk | ledger posted · 2026-12-05 12:25 PM ET |
| 63 | https://youtu.be/H6SUAPUQJQc | ledger posted · 2026-12-05 12:25 PM ET |
| 64 | https://youtu.be/_n47LG8CyyU | ledger posted · 2026-12-05 12:25 PM ET |
| 65 | https://youtu.be/ljxEy-ZFfXk | ledger posted · 2026-12-05 12:25 PM ET |
| 66 | https://youtu.be/EZ5QU95sGaA | ledger posted · 2026-12-05 12:25 PM ET |
| 67 | https://youtu.be/xPxpa3-4bZQ | ledger posted · 2026-12-05 12:25 PM ET |
| 68 | https://youtu.be/2pvhAalrYyk | ledger posted · 2026-12-05 12:25 PM ET |
| 69 | https://youtu.be/KRFwyndbVz4 | ledger posted · 2026-12-05 12:25 PM ET |
| 70 | https://youtu.be/xneku7EihSQ | ledger posted · 2026-12-05 12:25 PM ET |
| 71 | https://youtu.be/nu3obeuy1HM | ledger posted · 2026-12-05 12:25 PM ET |
| 72 | https://youtu.be/cgQt7j6G4Tc | ledger posted · 2026-12-05 12:25 PM ET |
| 73 | https://youtu.be/0dHYntyLhdY | ledger posted · 2026-12-05 12:25 PM ET |
| 74 | https://youtu.be/jR9FfaiWKYs | ledger posted · 2026-12-05 12:25 PM ET |
| 75 | https://youtu.be/3IDobn0c6CM | ledger posted · 2026-12-05 12:25 PM ET |
| 76 | https://youtu.be/0zc0blaYHZQ | ledger posted · 2026-12-05 12:25 PM ET |
| 77 | https://youtu.be/uZE87acgg6M | ledger posted · 2026-12-05 12:25 PM ET |
| 78 | https://youtu.be/hk2fz5pXXHg | ledger posted · 2026-12-05 12:25 PM ET |
| 79 | https://youtu.be/G_1Hm_QcTm4 | ledger posted · 2026-12-05 12:25 PM ET |
| 80 | https://youtu.be/XXRrIsaq2Lk | ledger posted · 2026-12-05 12:25 PM ET |
| 81 | https://youtu.be/6bzKe9CcKDA | ledger posted · 2026-12-05 12:25 PM ET |
| 82 | https://youtu.be/o5vgJcKZaDo | ledger posted · 2026-12-05 12:25 PM ET |
| 83 | https://youtu.be/u0JeGvbqjxk | ledger posted · 2026-12-05 12:25 PM ET |
| 84 | https://youtu.be/zpYrzoOrn6k | ledger posted · 2026-12-05 12:25 PM ET |
| 85 | https://youtu.be/3hdcIYynp6o | ledger posted · 2026-12-05 12:25 PM ET |
| 86 | https://youtu.be/n2_OegN4U7Y | ledger posted · 2026-12-05 12:25 PM ET |
| 87 | https://youtu.be/9WKVRTsusxI | ledger posted · 2026-12-05 12:25 PM ET |
| 88 | https://youtu.be/C2VgefF3zMo | ledger posted · 2026-12-05 12:25 PM ET |
| 89 | https://youtu.be/ak4lwTuWOVQ | ledger posted · 2026-12-05 12:25 PM ET |
| 90 | https://youtu.be/uzsUkqvk6BE | ledger posted · 2026-12-05 12:25 PM ET |
| 92 | https://youtu.be/KR2i09-6bUc | ledger posted · 2026-12-05 12:25 PM ET |
| 93 | https://youtu.be/1QKHPnrRJUc | ledger posted · 2026-12-05 12:25 PM ET |
| 94 | https://youtu.be/Zdof9tZJ7L0 | ledger posted · 2026-12-05 12:25 PM ET |
| 95 | https://youtu.be/TrBmfbD4qVE | ledger posted · 2026-12-05 12:25 PM ET |
| 96 | https://youtu.be/pMsqoQqdhmY | ledger posted · 2026-12-05 12:25 PM ET |
| 97 | https://youtu.be/2SXLR-fBuSE | ledger posted · 2026-12-05 12:25 PM ET |
| 98 | https://youtu.be/qDxePMUYGBo | ledger posted · 2026-12-05 12:25 PM ET |
| 100 | https://youtu.be/-XbQg_3-4RQ | ledger posted · 2026-12-05 12:25 PM ET |
| 101 | https://youtu.be/KcTNZ4et01A | ledger posted · 2026-12-05 12:25 PM ET |
| 102 | https://youtu.be/AhNPogF_N4s | ledger posted · 2026-12-05 12:25 PM ET |
| 103 | https://youtu.be/p8ZiBhqQBMI | ledger posted · 2026-12-05 12:25 PM ET |
| 104 | https://youtu.be/26aVUZ77YrE | ledger posted · 2026-12-05 12:25 PM ET |
| 105 | https://youtu.be/rE6K4RrPpog | ledger posted · 2026-12-05 12:25 PM ET |
| 106 | https://youtu.be/itLpeGx8WN8 | ledger posted · 2026-12-05 12:25 PM ET |
| 107 | https://youtu.be/nsU3BoFQWV8 | ledger posted · 2026-12-05 12:25 PM ET |
| 108 | https://youtu.be/B4aFQaJrvVU | ledger posted · 2026-12-05 12:25 PM ET |
| 109 | https://youtu.be/tKmhflSlKCM | ledger posted · 2026-12-05 12:25 PM ET |
| 110 | https://youtu.be/nr9Yfo5PBWo | ledger posted · 2026-12-05 12:25 PM ET |
| 111 | https://youtu.be/jOf0sTf4uTk | ledger posted · 2026-12-05 12:25 PM ET |
| 112 | https://youtu.be/AMa798IGW-8 | ledger posted · 2026-12-05 12:25 PM ET |
| 113 | https://youtu.be/uPbD709TsMo | ledger posted · 2026-12-05 12:25 PM ET |
| 114 | https://youtu.be/AUyYKDDMPNs | ledger posted · 2026-12-05 12:25 PM ET |
| 115 | https://youtu.be/X4SBc8UNDTU | ledger posted · 2026-12-05 12:25 PM ET |
| 116 | https://youtu.be/2Q5a-7mxqYo | ledger posted · 2026-12-05 12:25 PM ET |
| 117 | https://youtu.be/ZHhdTCICk9w | ledger posted · 2026-12-05 12:25 PM ET |
| 118 | https://youtu.be/vA--drJ7ZPM | ledger posted · 2026-12-05 12:25 PM ET |
| 120 | https://youtu.be/8gEJ8G7I46I | ledger posted · 2026-12-05 12:25 PM ET |
| 121 | https://youtu.be/8T1qif8zFFM | ledger posted · 2026-12-05 12:25 PM ET |
| 122 | https://youtu.be/NqKyWJ38uxg | ledger posted · 2026-12-05 12:25 PM ET |
| 123 | https://youtu.be/32o2YSTUN1k | ledger posted · 2026-12-05 12:25 PM ET |
| 124 | https://youtu.be/LSsSPYKkRfM | ledger posted · 2026-12-05 12:25 PM ET |
| 125 | https://youtu.be/cBMoaFLTwCA | ledger posted · 2026-12-05 12:25 PM ET |
| 126 | https://youtu.be/2uyVxd-f_GM | ledger posted · 2026-12-05 12:25 PM ET |
| 127 | https://youtu.be/hCjAM4mDW6c | ledger posted · 2026-12-05 12:25 PM ET |
| 128 | https://youtu.be/Ac8jE1ruPBc | ledger posted · 2026-12-05 12:25 PM ET |
| 129 | https://youtu.be/FYPlWvbwbwM | ledger posted · 2026-12-05 12:25 PM ET |
| 130 | https://youtu.be/RwvLi2ndslg | ledger posted · 2026-12-05 12:25 PM ET |
| 131 | https://youtu.be/Co4xoEaS7Hc | ledger posted · 2026-12-05 12:25 PM ET |
| 132 | https://youtu.be/dHKIyh5mUrc | ledger posted · 2026-12-05 12:25 PM ET |
| 133 | https://youtu.be/esNAu1DK0dQ | ledger posted · 2026-12-05 12:25 PM ET |
| 134 | https://youtu.be/GVzQa-QcEH0 | ledger posted · 2026-12-05 12:25 PM ET |
| 135 | https://youtu.be/vGoLv19faI0 | ledger posted · 2026-12-05 12:25 PM ET |
| 136 | https://youtu.be/mTBHQO8qmNc | ledger posted · 2026-12-05 12:25 PM ET |
| 137 | https://youtu.be/uBL6hW4gdAY | ledger posted · 2026-12-05 12:25 PM ET |
| 138 | https://youtu.be/i9VV6YIn3-E | ledger posted · 2026-12-05 12:25 PM ET |
| 139 | https://youtu.be/rCy_i9SiWaw | ledger posted · 2026-12-05 12:25 PM ET |
| 140 | https://youtu.be/p-IG4XERwAU | ledger posted · 2026-12-05 12:25 PM ET |
| 142 | https://youtu.be/Gii1yXRcOJk | ledger posted · 2026-12-05 12:25 PM ET |
| 143 | https://youtu.be/4XFGujaYx90 | ledger posted · 2026-12-05 12:25 PM ET |
| 144 | https://youtu.be/jYs1vrOsiQE | ledger posted · 2026-12-05 12:25 PM ET |
| 145 | https://youtu.be/cgvOf2L_nZQ | ledger posted · 2026-12-05 12:25 PM ET |
| 146 | https://youtu.be/yOjUPo-ObJY | ledger posted · 2026-12-05 12:25 PM ET |
| 147 | https://youtu.be/MlgLpdjwt30 | ledger posted · 2026-12-05 12:25 PM ET |
| 148 | https://youtu.be/9rQ0zJtQdYA | ledger posted · 2026-12-05 12:25 PM ET |
| 149 | https://youtu.be/15LD5tMr608 | ledger posted · 2026-12-05 12:25 PM ET |
| 150 | https://youtu.be/-rdK52YVGhQ | ledger posted · 2026-12-05 12:25 PM ET |
| 151 | https://youtu.be/bEmxapP81zw | ledger posted · 2026-12-05 12:25 PM ET |
| 152 | https://youtu.be/FOHJfabQWWg | ledger posted · 2026-12-05 12:25 PM ET |
| 153 | https://youtu.be/fyHW_XfaTT4 | ledger posted · 2026-12-05 12:25 PM ET |
| 154 | https://youtu.be/vnx1JelBgJE | ledger posted · 2026-12-05 12:25 PM ET |
| 156 | https://youtu.be/yttB3tC4d0o | ledger posted · 2026-12-05 12:25 PM ET |
| 157 | https://youtu.be/QQcZgn9NjL0 | ledger posted · 2026-12-05 12:25 PM ET |
| 158 | https://youtu.be/B336OVtjfJQ | ledger posted · 2026-12-05 12:25 PM ET |
| 159 | https://youtu.be/zE0nT7RneR8 | ledger posted · 2026-12-05 12:27 PM ET |
| 160 | https://youtu.be/V4gKswgS0t0 | ledger posted · 2026-12-05 12:37 PM ET |
| 161 | https://youtu.be/DtTJNCq_8WA | ledger posted · 2026-12-05 12:41 PM ET |
| 162 | https://youtu.be/bt7gDDaxIJ0 | ledger posted · 2026-12-05 12:51 PM ET |
| 163 | https://youtu.be/AUbsvYsR5Ok | ledger posted · 2026-12-05 1:01 PM ET |
| 164 | https://youtu.be/OhsqWmE9arU | ledger posted · 2026-12-05 1:11 PM ET |
| 165 | https://youtu.be/KvPVSXbxmLQ | ledger posted · 2026-12-05 4:06 PM ET |
| 167 | https://youtu.be/emGwZs4PdhU | ledger posted · 2026-12-05 5:39 PM ET |
| 168 | https://youtu.be/q7XRZokCLuQ | ledger posted · 2026-12-05 9:59 PM ET |
| 171 | https://youtu.be/hzbbLLsj--w | ledger posted · 2026-12-06 8:25 AM ET |
| 172 | https://youtu.be/QxlRMCrAL4o | ledger posted · 2026-12-06 8:40 AM ET |
| 173 | https://youtu.be/3B0Ir3_-RQU | ledger posted · 2026-12-06 9:16 AM ET |
| 174 | https://youtu.be/7wSWLky2Xn8 | ledger posted · 2026-12-06 9:49 AM ET |
| 175 | https://youtu.be/lJrGuXatrz4 | ledger posted · 2026-12-06 10:02 AM ET |
| 177 | https://youtu.be/mrfBCO9WV-Y | ledger posted · 2026-12-06 10:13 AM ET |
| 178 | https://youtu.be/R6hDunqvyJM | ledger posted · 2026-12-06 10:24 AM ET |
| 179 | https://youtu.be/pRGOJWaQxec | ledger posted · 2026-12-06 10:35 AM ET |
| 181 | https://youtu.be/uZL7qZIV_Uw | ledger posted · 2026-12-06 10:46 AM ET |
| 182 | https://youtu.be/aslZm2AhjVc | ledger posted · 2026-12-06 10:56 AM ET |
| 183 | https://youtu.be/h6y3NHDc8sQ | ledger posted · 2026-12-06 11:07 AM ET |
| 184 | https://youtu.be/wgnplANeHiE | ledger posted · 2026-12-06 11:17 AM ET |
| 185 | https://youtu.be/kjGH28ckd-c | ledger posted · 2026-12-06 11:28 AM ET |
| 186 | https://youtu.be/0mBH2P3IjNg | ledger posted · 2026-12-07 8:47 AM ET |
| 188 | https://youtu.be/Nh-TnS2qTjg | ledger posted · 2026-12-07 8:58 AM ET |
| 189 | https://youtu.be/_ce2p-4QqyQ | ledger posted · 2026-12-07 9:14 AM ET |
| 190 | https://youtu.be/z6O7gdc8QcY | ledger posted · 2026-12-07 9:24 AM ET |
| 191 | https://youtu.be/zmHRqTDZgIs | ledger posted · 2026-12-07 10:02 AM ET |
| 192 | https://youtu.be/E068GTxeaVs | ledger posted · 2026-12-07 10:16 AM ET |
| 193 | https://youtu.be/txjUymNXRyI | ledger posted · 2026-12-07 10:27 AM ET |
| 194 | https://youtu.be/XHr1ZmLyA4o | ledger posted · 2026-12-07 10:37 AM ET |
| 195 | https://youtu.be/gT8z39jz3WU | ledger posted · 2026-12-05 12:25 PM ET |
| 196 | https://youtu.be/FqX_sbgJqvQ | ledger posted · 2026-12-07 10:48 AM ET |
| 197 | https://youtu.be/hEJOvXFZxbM | ledger posted · 2026-12-07 10:59 AM ET |
| 198 | https://youtu.be/6cPE2WQ3jHc | ledger posted · 2026-12-07 11:14 AM ET |
| 199 | https://youtu.be/LTb7N7UY2JM | ledger posted · 2026-12-07 11:24 AM ET |
| 200 | https://youtu.be/-7mr_y4uL68 | ledger posted · 2026-12-07 1:05 PM ET |
| 201 | https://youtu.be/HEPNPNLLJY4 | ledger posted · 2026-12-07 1:30 PM ET |
| 203 | https://youtu.be/Df76Oyzdv10 | ledger posted · 2026-12-07 1:59 PM ET |
| 204 | https://youtu.be/IRy3R3x8Sek | ledger posted · 2026-12-07 2:25 PM ET |
| 205 | https://youtu.be/anjEAj19ibo | ledger posted · 2026-12-07 8:36 PM ET |
| 206 | https://youtu.be/t32E7XVaPLo | ledger posted · 2026-12-08 7:09 AM ET |
| 207 | https://youtu.be/Vleb0M5_gDU | ledger posted · 2026-12-08 7:24 AM ET |
| 208 | https://youtu.be/WFPOkfzavzk | ledger posted · 2026-12-08 12:56 PM ET |
| 209 | https://youtu.be/mGw70SDE1iE | ledger posted · 2026-12-08 1:13 PM ET |
| 210 | https://youtu.be/XwJCciKtVtw | ledger posted · 2026-12-08 1:28 PM ET |
| 211 | https://youtu.be/Ft7W7wPa2KU | ledger posted · 2026-12-08 1:42 PM ET |
| 212 | https://youtu.be/Yo5FNDxE460 | ledger posted · 2026-12-08 1:59 PM ET |
| 213 | https://youtu.be/o3okKCVc2e8 | ledger posted · 2026-12-08 2:13 PM ET |
| 214 | https://youtu.be/eK-Uy4it_3Y | ledger posted · 2026-12-08 2:27 PM ET |
| 215 | https://youtu.be/VknTUvkcYzw | ledger posted · 2026-12-08 2:37 PM ET |
| 216 | https://youtu.be/KNlHGDPU9MI | ledger posted · 2026-12-09 10:37 AM ET |
| 218 | https://youtu.be/UJJFKOv_9cs | ledger posted · 2026-12-09 10:51 AM ET |
| 221 | https://youtu.be/WSjJZefUbKQ | ledger posted · 2026-12-09 11:00 AM ET |
| 224 | https://youtu.be/-ed6kDUPSqw | ledger posted · 2026-12-09 11:06 AM ET |
| 226 | https://youtu.be/wIsMibK4isE | ledger posted · 2026-12-09 11:09 AM ET |
| 227 | https://youtu.be/lwSx8redl9M | ledger posted · 2026-12-09 11:13 AM ET |
| 228 | https://youtu.be/QZXuJUwMdY8 | ledger posted · 2026-12-10 07:44 AM ET |
| 229 | https://youtu.be/D7Ih9EQ6QSs | ledger posted · 2026-12-10 07:53 AM ET |
| 230 | https://youtu.be/RYpaZqCf20M | ledger posted · 2026-12-10 07:58 AM ET |
| 232 | https://youtu.be/_mixObCY310 | ledger posted · 2026-12-10 08:16 AM ET |
| 233 | https://youtu.be/ZKVj7fU4lso | ledger posted · 2026-12-10 08:22 AM ET |
| 234 | https://youtu.be/APJyOMZtBr4 | ledger posted · 2026-12-10 07:21 PM ET |
| 235 | https://youtu.be/FwsQb2TSwqQ | ledger posted · 2026-12-10 07:30 PM ET |
| 236 | https://youtu.be/itxbgn5Zbdg | ledger posted · 2026-12-10 07:32 PM ET |
| 237 | https://youtu.be/iwDYF_-wOrw | ledger posted · 2026-12-10 07:34 PM ET |
| 238 | https://youtu.be/HuuEfI8yhsM | ledger posted · 2026-12-10 07:36 PM ET |
| 239 | https://youtu.be/QNNXgfksqtg | ledger posted · 2026-12-10 07:37 PM ET |
| 241 | https://youtu.be/w6mwmNtTID8 | ledger posted · 2026-12-10 07:39 PM ET |
| 243 | https://youtu.be/C84FZ0j0O5Y | ledger posted · 2026-12-10 07:42 PM ET |
| 246 | https://youtu.be/eGsAGJoKSWw | ledger posted · 2026-12-10 07:44 PM ET |
| 252 | https://youtu.be/GC8-AdNa51s | ledger posted · 2026-12-05 12:25 PM ET |
| 254 | https://youtu.be/I43LO4zF-5I | ledger posted · 2026-12-05 12:25 PM ET |

## YouTube Shorts — @Daidalos_Zeus

- Memos posted: **13**
- Memo numbers: 2–5, 8, 10, 15, 17–19, 25–26, 28
- Series link: Channel Shorts tab: https://www.youtube.com/@Daidalos_Zeus/shorts (recorded in app files). Channel: https://www.youtube.com/channel/UCu8m4hZOpTtpmazTa3WffRg.

| Memo | URL | Recorded |
|---|---|---|
| 2 | https://youtube.com/shorts/PChvnW6U91E | ledger posted · 2026-12-10 07:50 PM ET |
| 3 | https://youtube.com/shorts/xZ70isOHdY4 | ledger posted · 2026-12-10 07:52 PM ET |
| 4 | https://youtube.com/shorts/ZH1t3YT3PtM | ledger posted · 2026-12-10 07:54 PM ET |
| 5 | https://youtube.com/shorts/oGicTNBhlvQ | ledger posted · 2026-12-10 07:56 PM ET |
| 8 | https://youtube.com/shorts/IPLTTTL9WUY | ledger posted · 2026-12-10 07:58 PM ET |
| 10 | https://youtube.com/shorts/glkTwR0KQW8 | ledger posted · 2026-12-10 08:01 PM ET |
| 15 | https://youtube.com/shorts/9OeyqDPzSYg | ledger posted · 2026-12-10 08:08 PM ET |
| 17 | https://youtube.com/shorts/p5h8kE5WC7A | ledger posted · 2026-12-10 08:10 PM ET |
| 18 | https://youtube.com/shorts/f1Qq_g3c8tg | ledger posted · 2026-12-10 08:17 PM ET |
| 19 | https://youtube.com/shorts/BGCDV9AqD34 | ledger posted · 2026-12-10 08:20 PM ET |
| 25 | https://youtube.com/shorts/qt4uEx9fKK8 | ledger posted · 2026-12-10 08:22 PM ET |
| 26 | https://youtube.com/shorts/v1k4Gwn6OFI | ledger posted · 2026-12-10 08:24 PM ET |
| 28 | https://youtube.com/shorts/Y7hsh3l8FZE | ledger posted · 2026-12-11 08:35 AM ET |

## Facebook — AntiGod NotGod (page)

- Memos posted: **240**
- Memo numbers: 1–90, 92–98, 100–140, 142–154, 156–175, 177–179, 181–186, 188–201, 203–216, 218, 221, 224, 226–230, 232–239, 241, 243, 245–256, 259–260
- Series link: Page URL: **not recorded** (platforms.json lists only https://www.facebook.com/). Page name on record: AntiGod NotGod.

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://www.facebook.com/reel/1467593435587896 | ledger provenance |
| 2 | https://www.facebook.com/reel/1924524245590142 | ledger provenance |
| 3 | https://www.facebook.com/reel/3048909465459111 | ledger provenance |
| 4 | https://www.facebook.com/reel/1111237471893159 | ledger provenance |
| 5 | https://www.facebook.com/reel/1123536220525377 | ledger provenance |
| 6 | https://www.facebook.com/reel/3086105375065497 | ledger provenance |
| 7 | https://www.facebook.com/reel/3732601303544803 | ledger provenance |
| 8 | https://www.facebook.com/reel/2373435423479632 | ledger provenance |
| 9 | https://www.facebook.com/reel/1626982975183672 | ledger provenance |
| 10 | https://www.facebook.com/reel/1313359504268308 | ledger provenance |
| 11 | https://www.facebook.com/reel/1444530154502299 | ledger provenance |
| 12 | https://www.facebook.com/reel/1121009170772499 | ledger provenance |
| 13 | https://www.facebook.com/reel/1912949629864085 | ledger provenance |
| 14 | https://www.facebook.com/reel/1722373469505369 | ledger provenance |
| 15 | https://www.facebook.com/reel/1504279701567749 | ledger provenance |
| 16 | https://www.facebook.com/reel/1685225313270906 | ledger provenance |
| 17 | https://www.facebook.com/reel/1166248845983908 | ledger provenance |
| 18 | https://www.facebook.com/reel/1486987963311728 | ledger provenance |
| 19 | https://www.facebook.com/reel/1685742589556342 | ledger provenance |
| 20 | https://www.facebook.com/reel/1169090759451362 | ledger provenance |
| 21 | https://www.facebook.com/reel/4778313199056514 | ledger provenance |
| 22 | https://www.facebook.com/reel/1857843558554545 | ledger provenance |
| 23 | https://www.facebook.com/reel/2065559434159627 | ledger provenance |
| 24 | https://www.facebook.com/reel/1201164055675623/ | ledger provenance |
| 25 | https://www.facebook.com/reel/1606825921246334 | ledger provenance |
| 26 | https://www.facebook.com/reel/1073167242432456 | ledger provenance |
| 27 | https://www.facebook.com/reel/1161859533470372 | ledger provenance |
| 28 | https://www.facebook.com/reel/29446219428346318 | ledger provenance |
| 29 | https://www.facebook.com/reel/2342391279844082 | ledger provenance |
| 30 | https://www.facebook.com/reel/1709054864176560 | ledger provenance |
| 31 | https://www.facebook.com/reel/1840681970505040 | ledger provenance |
| 32 | https://www.facebook.com/reel/2133561077299622 | ledger provenance |
| 33 | https://www.facebook.com/reel/1832279215570471 | ledger provenance |
| 34 | https://www.facebook.com/reel/28420354927637944/ | ledger provenance |
| 35 | https://www.facebook.com/reel/918826964558416 | ledger provenance |
| 36 | https://www.facebook.com/reel/2621793154996803/ | ledger provenance |
| 37 | https://www.facebook.com/reel/29259638790363702/ | ledger provenance |
| 38 | https://www.facebook.com/reel/1478474184484705 | ledger provenance |
| 39 | https://www.facebook.com/reel/1844551250009843 | ledger provenance |
| 40 | https://www.facebook.com/reel/4866007306966716 | ledger provenance |
| 41 | https://www.facebook.com/reel/1253539640537860 | ledger provenance |
| 42 | https://www.facebook.com/reel/1697694131923623 | ledger provenance |
| 43 | https://www.facebook.com/reel/1675322430921831 | ledger provenance |
| 44 | https://www.facebook.com/reel/1175403151590529 | ledger provenance |
| 45 | https://www.facebook.com/reel/1156984323647143 | ledger provenance |
| 46 | https://www.facebook.com/reel/1827257924991319 | ledger provenance |
| 47 | https://www.facebook.com/reel/2309174643273082 | ledger provenance |
| 48 | https://www.facebook.com/reel/1879588986706406 | ledger provenance |
| 49 | https://www.facebook.com/reel/1139532225644791/ | ledger provenance |
| 50 | https://www.facebook.com/reel/1683091906798917 | ledger provenance |
| 51 | https://www.facebook.com/reel/1470188598416921 | ledger provenance |
| 52 | https://www.facebook.com/reel/1509803501061825 | ledger provenance |
| 53 | https://www.facebook.com/reel/1991968652252847 | ledger provenance |
| 54 | https://www.facebook.com/reel/1381400657247180/ | ledger provenance |
| 55 | https://www.facebook.com/reel/1468586625242779/ | ledger provenance |
| 56 | https://www.facebook.com/reel/1897359528289512/ | ledger provenance |
| 57 | https://www.facebook.com/reel/2223534878580288 | ledger provenance |
| 58 | https://www.facebook.com/reel/1934584754582246 | ledger provenance |
| 59 | https://www.facebook.com/reel/2354823401935343 | ledger provenance |
| 60 | https://www.facebook.com/reel/1143253705118819 | ledger provenance |
| 61 | https://www.facebook.com/reel/1132172299597148 | ledger provenance |
| 62 | https://www.facebook.com/reel/1084607141265791 | ledger provenance |
| 63 | https://www.facebook.com/reel/1517821570252980/ | ledger provenance |
| 64 | https://www.facebook.com/reel/4590825874536278 | ledger provenance |
| 65 | https://www.facebook.com/reel/2955078448199362 | ledger provenance |
| 66 | https://www.facebook.com/reel/1784241613710609/ | ledger provenance |
| 67 | https://www.facebook.com/reel/1149064070999554 | ledger provenance |
| 68 | https://www.facebook.com/reel/1803883064208496 | ledger provenance |
| 69 | https://www.facebook.com/reel/1664721832050436 | ledger provenance |
| 70 | https://www.facebook.com/reel/1693462399032311 | ledger provenance |
| 71 | https://www.facebook.com/reel/1616471950519047/ | ledger provenance |
| 72 | https://www.facebook.com/reel/1909155443796533 | ledger provenance |
| 73 | https://www.facebook.com/reel/2228144717736578/ | ledger provenance |
| 74 | https://www.facebook.com/reel/1973507360294958/ | ledger provenance |
| 75 | https://www.facebook.com/reel/1538648554755138 | ledger provenance |
| 76 | https://www.facebook.com/reel/2545906632551483 | ledger provenance |
| 77 | https://www.facebook.com/reel/1117093211123480/ | ledger provenance |
| 78 | https://www.facebook.com/reel/1730755062008481 | ledger provenance |
| 79 | https://www.facebook.com/reel/1158563043531189/ | ledger provenance |
| 80 | https://www.facebook.com/reel/2707640406362299/ | ledger provenance |
| 81 | https://www.facebook.com/reel/1138211535763006 | ledger provenance |
| 82 | https://www.facebook.com/reel/2130078581028132 | ledger provenance |
| 83 | https://www.facebook.com/reel/1433078678808482 | ledger provenance |
| 84 | https://www.facebook.com/reel/1149086534529421 | ledger provenance |
| 85 | https://www.facebook.com/reel/2676610486116831/ | ledger provenance |
| 86 | https://www.facebook.com/reel/929546723578593 | ledger provenance |
| 87 | https://www.facebook.com/reel/2114258302601371 | ledger provenance |
| 88 | https://www.facebook.com/reel/1720629102750493 | ledger provenance |
| 89 | https://www.facebook.com/reel/2245140803049768 | ledger provenance |
| 90 | https://www.facebook.com/reel/2766375230488874 | ledger provenance |
| 92 | https://www.facebook.com/reel/1937841610529612 | ledger provenance |
| 93 | https://www.facebook.com/reel/2069974543697914/ | ledger provenance |
| 94 | https://www.facebook.com/reel/1159017876619557 | ledger provenance |
| 95 | https://www.facebook.com/reel/1445072957745805 | ledger provenance |
| 96 | https://www.facebook.com/reel/1133262259575732 | ledger provenance |
| 97 | https://www.facebook.com/reel/2261878668094805/ | ledger provenance |
| 98 | https://www.facebook.com/reel/29161345496892417/ | ledger provenance |
| 100 | https://www.facebook.com/reel/882679771590601/ | ledger provenance |
| 101 | https://www.facebook.com/reel/1542891320997887 | ledger provenance |
| 102 | https://www.facebook.com/reel/1151501717739231 | ledger provenance |
| 103 | https://www.facebook.com/reel/1899412084525705 | ledger provenance |
| 104 | https://www.facebook.com/reel/937682215980122/ | ledger provenance |
| 105 | https://www.facebook.com/reel/1701972808127671 | ledger provenance |
| 106 | https://www.facebook.com/reel/1827952531688195 | ledger provenance |
| 107 | https://www.facebook.com/reel/2055869805076223 | ledger provenance |
| 108 | https://www.facebook.com/reel/1173739028314742/ | ledger provenance |
| 109 | https://www.facebook.com/reel/1630223481714810 | ledger provenance |
| 110 | https://www.facebook.com/reel/1710492060702549/ | ledger provenance |
| 111 | https://www.facebook.com/reel/4502865606594216 | ledger provenance |
| 112 | https://www.facebook.com/reel/2164882907460676 | ledger provenance |
| 113 | https://www.facebook.com/reel/4568847483337545/ | ledger provenance |
| 114 | https://www.facebook.com/reel/3365754083635222/ | ledger provenance |
| 115 | https://www.facebook.com/reel/1562101549272492/ | ledger provenance |
| 116 | https://www.facebook.com/reel/1700354835065801 | ledger provenance |
| 117 | https://www.facebook.com/reel/1169603685418126 | ledger provenance |
| 118 | https://www.facebook.com/reel/3007258439652414 | ledger provenance |
| 119 | https://www.facebook.com/reel/3275463982648979 | ledger provenance |
| 120 | https://www.facebook.com/reel/2155880101702994/ | ledger provenance |
| 121 | https://www.facebook.com/reel/1150905984403682/ | ledger provenance |
| 122 | https://www.facebook.com/reel/1130431016440467 | ledger provenance |
| 123 | https://www.facebook.com/reel/3355834001279645 | ledger provenance |
| 124 | https://www.facebook.com/reel/3074004866286928 | ledger provenance |
| 125 | https://www.facebook.com/reel/29081320284893905/ | ledger provenance |
| 126 | https://www.facebook.com/reel/4513442012256557/ | ledger provenance |
| 127 | https://www.facebook.com/reel/1547425153868623/ | ledger provenance |
| 128 | https://www.facebook.com/reel/1158608583755823/ | ledger provenance |
| 129 | https://www.facebook.com/reel/1656279335936502 | ledger provenance |
| 130 | https://www.facebook.com/reel/1782710346149327 | ledger provenance |
| 131 | https://www.facebook.com/reel/2432631377478192/ | ledger provenance |
| 132 | https://www.facebook.com/reel/1412212610703599 | ledger provenance |
| 133 | https://www.facebook.com/reel/2203683667215477/ | ledger provenance |
| 134 | https://www.facebook.com/reel/1612560987223431/ | ledger provenance |
| 135 | https://www.facebook.com/reel/1493454036084749/ | ledger provenance |
| 136 | https://www.facebook.com/reel/29786595024310532/ | ledger provenance |
| 137 | https://www.facebook.com/reel/1168351569035803 | ledger posted · 2026-12-04 11:20 PM ET |
| 138 | https://www.facebook.com/reel/1529891122344193/ | ledger posted · 2026-12-04 11:30 PM ET |
| 139 | https://www.facebook.com/reel/1706813924272684 | ledger posted · 2026-12-04 11:36 PM ET |
| 140 | https://www.facebook.com/reel/2255739435350313/ | ledger posted · 2026-12-04 11:45 PM ET |
| 142 | https://www.facebook.com/reel/2009163243378004 | ledger posted · 2026-12-05 12:01 AM ET |
| 143 | https://www.facebook.com/reel/1822524258870686 | ledger posted · 2026-12-05 12:12 AM ET |
| 144 | https://www.facebook.com/reel/1194413026418739 | ledger posted · 2026-12-05 1:03 AM ET |
| 145 | https://www.facebook.com/reel/1183981257403577 | ledger posted · 2026-12-05 1:12 AM ET |
| 146 | https://www.facebook.com/reel/1523409046267177 | ledger posted · 2026-12-05 1:19 AM ET |
| 147 | https://www.facebook.com/reel/1491652016267709 | ledger posted · 2026-12-05 1:27 AM ET |
| 148 | https://www.facebook.com/reel/1263812043001874 | ledger posted · 2026-12-05 1:35 AM ET |
| 149 | https://www.facebook.com/reel/1306536048317230 | ledger posted · 2026-12-05 1:44 AM ET |
| 150 | https://www.facebook.com/reel/1505645191682216 | ledger posted · 2026-12-05 1:52 AM ET |
| 151 | https://www.facebook.com/reel/2816102315451428 | ledger posted · 2026-12-05 2:00 AM ET |
| 152 | https://www.facebook.com/reel/4050164471959539 | ledger posted · 2026-12-05 2:07 AM ET |
| 153 | https://www.facebook.com/reel/1198798326159359 | ledger posted · 2026-12-05 2:15 AM ET |
| 154 | https://www.facebook.com/reel/29518354914450297 | ledger posted · 2026-12-05 2:22 AM ET |
| 156 | https://www.facebook.com/reel/1461283546129561 | ledger posted · 2026-12-05 2:32 AM ET |
| 157 | https://www.facebook.com/reel/4034750163500391 | ledger posted · 2026-12-05 2:39 AM ET |
| 158 | https://www.facebook.com/reel/1453464176949517 | ledger posted · 2026-12-05 2:47 AM ET |
| 159 | https://www.facebook.com/reel/1164964445917230 | ledger posted · 2026-12-05 2:56 AM ET |
| 160 | https://www.facebook.com/reel/1520002113324370 | ledger posted · 2026-12-05 3:10 AM ET |
| 161 | https://www.facebook.com/reel/998898339509827 | ledger posted · 2026-12-05 3:19 AM ET |
| 162 | https://www.facebook.com/reel/1135621006002948 | ledger posted · 2026-12-05 3:29 AM ET |
| 163 | https://www.facebook.com/reel/1838247920728194 | ledger posted · 2026-12-05 3:39 AM ET |
| 164 | https://www.facebook.com/reel/1031688953317884 | ledger posted · 2026-12-05 4:01 AM ET |
| 165 | https://www.facebook.com/reel/2419520915286103 | ledger posted · 2026-12-05 4:18 AM ET |
| 166 | https://www.facebook.com/reel/2970225163350438 | ledger posted · 2026-12-05 4:27 AM ET |
| 167 | https://www.facebook.com/reel/1490051640859119 | ledger posted · 2026-12-05 4:42 AM ET |
| 168 | https://www.facebook.com/reel/2615889152247407 | ledger posted · 2026-12-05 5:16 AM ET |
| 169 | https://www.facebook.com/reel/4535307043373883 | ledger posted · 2026-12-05 5:38 AM ET |
| 170 | https://www.facebook.com/reel/1124971220365762 | ledger posted · 2026-12-05 5:52 AM ET |
| 171 | https://www.facebook.com/reel/1125465123639679 | ledger posted · 2026-12-05 6:14 AM ET |
| 172 | https://www.facebook.com/reel/1738505267921238 | ledger posted · 2026-12-05 6:34 AM ET |
| 173 | https://www.facebook.com/reel/1869916670812070 | ledger posted · 2026-12-05 11:12 AM ET |
| 174 | https://www.facebook.com/reel/2224759871478561 | ledger posted · 2026-12-05 11:27 AM ET |
| 175 | https://www.facebook.com/reel/2359032954883702 | ledger posted · 2026-12-05 11:37 AM ET |
| 177 | https://www.facebook.com/reel/4555459771339111 | ledger posted · 2026-12-05 11:42 AM ET |
| 178 | https://www.facebook.com/reel/4665036967156673 | ledger posted · 2026-12-05 11:54 AM ET |
| 179 | https://www.facebook.com/reel/1030123499419208 | ledger posted · 2026-12-05 12:00 PM ET |
| 181 | https://www.facebook.com/reel/2160391877942431 | ledger posted · 2026-12-05 12:38 PM ET |
| 182 | https://www.facebook.com/reel/1619932889440234 | ledger posted · 2026-12-05 12:47 PM ET |
| 183 | https://www.facebook.com/reel/1255719587141335 | ledger posted · 2026-12-05 12:56 PM ET |
| 184 | https://www.facebook.com/reel/1530728648965102 | ledger posted · 2026-12-05 1:06 PM ET |
| 185 | https://www.facebook.com/reel/1516369680680463 | ledger posted · 2026-12-05 1:23 PM ET |
| 186 | https://www.facebook.com/reel/1059689163807476 | ledger posted · 2026-12-05 3:58 PM ET |
| 188 | https://www.facebook.com/reel/2408877656185891 | ledger posted · 2026-12-05 4:10 PM ET |
| 189 | https://www.facebook.com/reel/2963894587317609 | ledger posted · 2026-12-05 5:38 PM ET |
| 190 | https://www.facebook.com/reel/1022750087577143 | ledger posted · 2026-12-05 9:52 PM ET |
| 191 | https://www.facebook.com/reel/1892042558807477 | ledger posted · 2026-12-06 8:17 AM ET |
| 192 | https://www.facebook.com/reel/1704552521085883 | ledger posted · 2026-12-06 8:33 AM ET |
| 193 | https://www.facebook.com/reel/2248927812720060 | ledger posted · 2026-12-06 9:11 AM ET |
| 194 | https://www.facebook.com/reel/1685349086555516 | ledger posted · 2026-12-06 9:23 AM ET |
| 195 | https://www.facebook.com/reel/4596398087308621 | ledger provenance |
| 196 | https://www.facebook.com/reel/1473714708258454 | ledger posted · 2026-12-06 9:51 AM ET |
| 197 | https://www.facebook.com/reel/1800773414557764 | ledger posted · 2026-12-06 10:03 AM ET |
| 198 | https://www.facebook.com/reel/1010570614947171 | ledger posted · 2026-12-06 10:14 AM ET |
| 199 | https://www.facebook.com/reel/1464375811915756 | ledger posted · 2026-12-06 10:24 AM ET |
| 200 | https://www.facebook.com/reel/1490951079647924 | ledger posted · 2026-12-06 10:39 AM ET |
| 201 | https://www.facebook.com/reel/1794239509377236 | ledger posted · 2026-12-06 10:49 AM ET |
| 203 | https://www.facebook.com/reel/1866745877914435 | ledger posted · 2026-12-06 11:00 AM ET |
| 204 | https://www.facebook.com/reel/1657406682829018 | ledger posted · 2026-12-06 11:11 AM ET |
| 205 | https://www.facebook.com/reel/1023855194113505 | ledger posted · 2026-12-06 11:22 AM ET |
| 206 | https://www.facebook.com/reel/1886681632349452 | ledger posted · 2026-12-06 11:35 AM ET |
| 207 | https://www.facebook.com/reel/1190505203519623 | ledger posted · 2026-12-07 8:56 AM ET |
| 208 | https://www.facebook.com/reel/1030069813474405 | ledger posted · 2026-12-07 9:11 AM ET |
| 209 | https://www.facebook.com/reel/1971662867142826 | ledger posted · 2026-12-07 9:25 AM ET |
| 210 | https://www.facebook.com/reel/1164070649364832 | ledger posted · 2026-12-07 9:47 AM ET |
| 211 | https://www.facebook.com/reel/1863096774838644 | ledger posted · 2026-12-07 10:05 AM ET |
| 212 | https://www.facebook.com/reel/1665615179077871 | ledger posted · 2026-12-07 10:19 AM ET |
| 213 | https://www.facebook.com/reel/1855852705746076 | ledger posted · 2026-12-07 10:29 AM ET |
| 214 | https://www.facebook.com/reel/1421647536707088 | ledger posted · 2026-12-07 10:43 AM ET |
| 215 | https://www.facebook.com/reel/1836376737669668 | ledger posted · 2026-12-07 10:53 AM ET |
| 216 | https://www.facebook.com/reel/1136420455851942 | ledger posted · 2026-12-07 11:02 AM ET |
| 218 | https://www.facebook.com/reel/1080718781649925 | ledger posted · 2026-12-07 11:18 AM ET |
| 221 | https://www.facebook.com/reel/1672680000990798 | ledger posted · 2026-12-07 1:15 PM ET |
| 224 | https://www.facebook.com/reel/916416898165397 | ledger posted · 2026-12-07 1:44 PM ET |
| 226 | https://www.facebook.com/reel/1707160224078433 | ledger posted · 2026-12-07 2:13 PM ET |
| 227 | https://www.facebook.com/reel/2204105327146133 | ledger posted · 2026-12-07 8:20 PM ET |
| 228 | https://www.facebook.com/reel/4539697326271412 | ledger posted · 2026-12-07 8:37 PM ET |
| 229 | https://www.facebook.com/reel/1019979877837518 | ledger posted · 2026-12-08 7:11 AM ET |
| 230 | https://www.facebook.com/reel/1012199455279077 | ledger posted · 2026-12-08 7:22 AM ET |
| 232 | https://www.facebook.com/reel/1140212052155889 | ledger posted · 2026-12-08 12:56 PM ET |
| 233 | https://www.facebook.com/reel/1460111635739841 | ledger posted · 2026-12-08 1:14 PM ET |
| 234 | https://www.facebook.com/reel/2265818601002069 | ledger posted · 2026-12-08 1:27 PM ET |
| 235 | https://www.facebook.com/reel/1430989469245173 | ledger posted · 2026-12-08 1:43 PM ET |
| 236 | https://www.facebook.com/reel/1826564765261237 | ledger posted · 2026-12-08 2:12 PM ET |
| 237 | https://www.facebook.com/reel/1506957464834937 | ledger posted · 2026-12-08 2:21 PM ET |
| 238 | https://www.facebook.com/reel/2161868861361997 | ledger posted · 2026-12-08 2:35 PM ET |
| 239 | https://www.facebook.com/reel/1979712913441387 | ledger posted · 2026-12-09 10:16 AM ET |
| 241 | https://www.facebook.com/reel/1459467499185589 | ledger posted · 2026-12-09 10:24 AM ET |
| 243 | https://www.facebook.com/reel/2826543657782882 | ledger posted · 2026-12-09 10:34 AM ET |
| 245 | https://www.facebook.com/reel/1100559236350822 | ledger posted · 2026-12-09 10:45 AM ET |
| 246 | https://www.facebook.com/reel/1222932273609161 | ledger posted · 2026-12-09 10:57 AM ET |
| 247 | https://www.facebook.com/reel/1204447875601028 | ledger posted · 2026-12-09 11:04 AM ET |
| 248 | https://www.facebook.com/reel/4562766637319419 | ledger posted · 2026-12-09 11:12 AM ET |
| 249 | https://www.facebook.com/reel/1097043940062958 | ledger posted · 2026-12-10 07:42 AM ET |
| 250 | https://www.facebook.com/reel/1889856365796082 | ledger posted · 2026-12-10 07:48 AM ET |
| 251 | https://www.facebook.com/reel/1181782384448576 | ledger posted · 2026-12-10 07:56 AM ET |
| 252 | https://www.facebook.com/reel/1720275416278862 | ledger provenance |
| 253 | https://www.facebook.com/reel/1152327711026596 | ledger posted · 2026-12-10 08:00 AM ET |
| 254 | https://www.facebook.com/reel/29370605739225476 | ledger provenance |
| 255 | https://www.facebook.com/reel/1041429265675970 | ledger posted · 2026-12-10 08:08 AM ET |
| 256 | https://www.facebook.com/reel/1762877888730324 | ledger posted · 2026-12-10 08:18 AM ET |
| 259 | https://www.facebook.com/reel/1896646901648385 | ledger posted · 2026-12-10 07:14 PM ET |
| 260 | https://www.facebook.com/reel/29286236504338231 | ledger posted · 2026-12-10 07:27 PM ET |

## Instagram — @pure_atheologist

- Memos posted: **217**
- Memo numbers: 1–15, 17–90, 92–98, 100–140, 142–154, 156–165, 167–168, 171–175, 177–179, 181–186, 188–201, 203–216, 218, 221, 224, 226–230, 232–233, 235, 252, 254
- Series link: Profile: https://www.instagram.com/pure_atheologist/ (platforms.json).

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://www.instagram.com/reel/DgJVObZMEnv/ | ledger provenance |
| 2 | https://www.instagram.com/pure_atheologist/reel/DgJVqaPMrij/ | ledger provenance |
| 3 | https://www.instagram.com/pure_atheologist/reel/DgJYmSus9iS/ | ledger provenance |
| 4 | https://www.instagram.com/pure_atheologist/reel/DgJZMhBskE3/ | ledger provenance |
| 5 | https://www.instagram.com/pure_atheologist/reel/DgJZjrIsp9T/ | ledger provenance |
| 6 | https://www.instagram.com/pure_atheologist/reel/DgJbdGlsQdp/ | ledger provenance |
| 7 | https://www.instagram.com/pure_atheologist/reel/DgJbz7cMr2r/ | ledger provenance |
| 8 | https://www.instagram.com/pure_atheologist/reel/DgJ_8Hbs2KD/ | ledger provenance |
| 9 | https://www.instagram.com/pure_atheologist/reel/DgJcJacszOK/ | ledger provenance |
| 10 | https://www.instagram.com/pure_atheologist/reel/DgJebCSMo9W/ | ledger provenance |
| 11 | https://www.instagram.com/pure_atheologist/reel/DgJfW1PMHl-/ | ledger provenance |
| 12 | https://www.instagram.com/pure_atheologist/reel/DgKAid-slNP/ | ledger provenance |
| 13 | https://www.instagram.com/pure_atheologist/reel/DgJcaaOMHs4/ | ledger provenance |
| 14 | https://www.instagram.com/pure_atheologist/reel/DgKBhLZMoS6/ | ledger provenance |
| 15 | https://www.instagram.com/pure_atheologist/reel/DgJghAgsRZl/ | ledger provenance |
| 17 | https://www.instagram.com/pure_atheologist/reel/DgKC9sIsdaa/ | ledger provenance |
| 18 | https://www.instagram.com/pure_atheologist/reel/DgKEE5bsuEX/ | ledger provenance |
| 19 | https://www.instagram.com/pure_atheologist/reel/DgKE6hiMlIi/ | ledger provenance |
| 20 | https://www.instagram.com/pure_atheologist/reel/DgKFsFxsc1g/ | ledger provenance |
| 21 | https://www.instagram.com/pure_atheologist/reel/DgKGcHLMXlI/ | ledger provenance |
| 22 | https://www.instagram.com/pure_atheologist/reel/DgKHizPsGBd/ | ledger provenance |
| 23 | https://www.instagram.com/pure_atheologist/reel/DgKJ3I3MO7E/ | ledger provenance |
| 24 | https://www.instagram.com/pure_atheologist/reel/DgKb4u9suqD/ | ledger provenance |
| 25 | https://www.instagram.com/pure_atheologist/reel/DgJhqDysdsJ/ | ledger provenance |
| 26 | https://www.instagram.com/pure_atheologist/reel/DgKLV-rsluL/ | ledger provenance |
| 27 | https://www.instagram.com/pure_atheologist/reel/DgKMXk-sKCE/ | ledger provenance |
| 28 | https://www.instagram.com/pure_atheologist/reel/DgJiccUs-gX/ | ledger provenance |
| 29 | https://www.instagram.com/pure_atheologist/reel/DgJjXKqsAO_/ | ledger provenance |
| 30 | https://www.instagram.com/pure_atheologist/reel/DgJkZMsMNl0/ | ledger provenance |
| 31 | https://www.instagram.com/pure_atheologist/reel/DgJllHQMU_h/ | ledger provenance |
| 32 | https://www.instagram.com/pure_atheologist/reel/DgJmubvsPs9/ | ledger provenance |
| 33 | https://www.instagram.com/pure_atheologist/reel/DgKNqG1MQgM/ | ledger provenance |
| 34 | https://www.instagram.com/pure_atheologist/reel/DgKOhe3MBhY/ | ledger provenance |
| 35 | https://www.instagram.com/pure_atheologist/reel/DgJoFWCMC2h/ | ledger provenance |
| 36 | https://www.instagram.com/pure_atheologist/reel/DgJpeousnDC/ | ledger provenance |
| 37 | https://www.instagram.com/pure_atheologist/reel/DgKPSmqsNSS/ | ledger provenance |
| 38 | https://www.instagram.com/pure_atheologist/reel/DgJrA72MQNl/ | ledger provenance |
| 39 | https://www.instagram.com/pure_atheologist/reel/DgJ0X9_sU29/ | ledger provenance |
| 40 | https://www.instagram.com/pure_atheologist/reel/DgJ1MiUsAyA/ | ledger provenance |
| 41 | https://www.instagram.com/pure_atheologist/reel/DgJ1-7tM-dG/ | ledger provenance |
| 42 | https://www.instagram.com/pure_atheologist/reel/DgKQJNHMAEQ/ | ledger provenance |
| 43 | https://www.instagram.com/pure_atheologist/reel/DgJ20vKMbPd/ | ledger provenance |
| 44 | https://www.instagram.com/pure_atheologist/reel/DgJ32CVsXTc/ | ledger provenance |
| 45 | https://www.instagram.com/pure_atheologist/reel/DgJ4ixeM2tf/ | ledger provenance |
| 46 | https://www.instagram.com/pure_atheologist/reel/DgKRP72M6Eo/ | ledger provenance |
| 47 | https://www.instagram.com/p/DgKcrTbMGC0/ | ledger provenance |
| 48 | https://www.instagram.com/pure_atheologist/reel/DgKSIoYMd6h/ | ledger provenance |
| 49 | https://www.instagram.com/p/DgKdtrtsNHG/ | ledger provenance |
| 50 | https://www.instagram.com/pure_atheologist/reel/DgKTNVkMxY0/ | ledger provenance |
| 51 | https://www.instagram.com/pure_atheologist/reel/DgKevXiMh7u/ | ledger provenance |
| 52 | https://www.instagram.com/pure_atheologist/reel/DgKgQrns2qv/ | ledger provenance |
| 53 | https://www.instagram.com/pure_atheologist/reel/DgJ5f5OsFzj/ | ledger provenance |
| 54 | https://www.instagram.com/pure_atheologist/reel/DgJ6Yjss9ZL/ | ledger provenance |
| 55 | https://www.instagram.com/pure_atheologist/reel/DgJ7V1uMBgi/ | ledger provenance |
| 56 | https://www.instagram.com/pure_atheologist/reel/DgKUBLvMSxw/ | ledger provenance |
| 57 | https://www.instagram.com/pure_atheologist/reel/DgJ8bZSsUTE/ | ledger provenance |
| 58 | https://www.instagram.com/pure_atheologist/reel/DgJ9VaoM9xu/ | ledger provenance |
| 59 | https://www.instagram.com/pure_atheologist/reel/DgJ-aSCMmlE/ | ledger provenance |
| 60 | https://www.instagram.com/pure_atheologist/reel/DgJ_Q_rMeib/ | ledger provenance |
| 61 | https://www.instagram.com/pure_atheologist/reel/DgKhRXoMEaS/ | ledger provenance |
| 62 | https://www.instagram.com/pure_atheologist/reel/DgKVETnMHkl/ | ledger provenance |
| 63 | https://www.instagram.com/pure_atheologist/reel/DgKiWNyMjwM/ | ledger provenance |
| 64 | https://www.instagram.com/pure_atheologist/reel/DgKWH76MeSj/ | ledger provenance |
| 65 | https://www.instagram.com/pure_atheologist/reel/DgKjopbsVfl/ | ledger provenance |
| 66 | https://www.instagram.com/pure_atheologist/reel/DgKlrdDskOp/ | ledger provenance |
| 67 | https://www.instagram.com/pure_atheologist/reel/DgKmnZNs-lN/ | ledger provenance |
| 68 | https://www.instagram.com/pure_atheologist/reel/DgKn0BtMc89/ | ledger provenance |
| 69 | https://www.instagram.com/pure_atheologist/reel/DgKvx7Ps3Ns/ | ledger provenance |
| 70 | https://www.instagram.com/pure_atheologist/reel/DgKwtzKsjW6/ | ledger provenance |
| 71 | https://www.instagram.com/pure_atheologist/reel/DgKxul-MznQ/ | ledger provenance |
| 72 | https://www.instagram.com/pure_atheologist/reel/DgKpCGLsBIP/ | ledger provenance |
| 73 | https://www.instagram.com/reels/DgKyt-7s2Us/ | ledger provenance |
| 74 | https://www.instagram.com/pure_atheologist/reel/DgKqUy3Mnpl/ | ledger provenance |
| 75 | https://www.instagram.com/pure_atheologist/reel/DgKz-FAstJI/ | ledger provenance |
| 76 | https://www.instagram.com/pure_atheologist/reel/DgK0_jiMCDv/ | ledger provenance |
| 77 | https://www.instagram.com/pure_atheologist/reel/DgK2DXTMht7/ | ledger provenance |
| 78 | https://www.instagram.com/pure_atheologist/reel/DgKsm5qMdOq/ | ledger provenance |
| 79 | https://www.instagram.com/pure_atheologist/reel/DgKuy3oMdK6/ | ledger provenance |
| 80 | https://www.instagram.com/pure_atheologist/reel/DgKttXjsFiC/ | ledger provenance |
| 81 | https://www.instagram.com/reel/DgK2-2yMRl1/ | ledger provenance |
| 82 | https://www.instagram.com/reel/DgK3x39MpuO/ | ledger provenance |
| 83 | https://www.instagram.com/pure_atheologist/reel/DgK4lC5sppo/ | ledger provenance |
| 84 | https://www.instagram.com/p/DgK5hagMwfm/ | ledger provenance |
| 85 | https://www.instagram.com/pure_atheologist/reel/DgK6fkasI_K/ | ledger provenance |
| 86 | https://www.instagram.com/pure_atheologist/reel/DgK7YYBMkF5/ | ledger provenance |
| 87 | https://www.instagram.com/pure_atheologist/reel/DgK8RYysSG-/ | ledger provenance |
| 88 | https://www.instagram.com/pure_atheologist/reel/DgK9DoiM0OU/ | ledger provenance |
| 89 | https://www.instagram.com/reel/DgK98xesrel/ | ledger provenance |
| 90 | https://www.instagram.com/reel/DgK_E_Bs6D1/ | ledger provenance |
| 92 | https://www.instagram.com/reels/DgLAPAxMcYj/ | ledger provenance |
| 93 | https://www.instagram.com/pure_atheologist/reel/DgLBaQgsy3D/ | ledger provenance |
| 94 | https://www.instagram.com/pure_atheologist/reel/DgLCdEjs8Su/ | ledger provenance |
| 95 | https://www.instagram.com/pure_atheologist/reel/DgLDZriMayY/ | ledger provenance |
| 96 | https://www.instagram.com/pure_atheologist/reel/DgLES6JMeya/ | ledger provenance |
| 97 | https://www.instagram.com/pure_atheologist/reel/DgLIAvBM3L5/ | ledger provenance |
| 98 | https://www.instagram.com/pure_atheologist/reel/DgLIy9GsTka/ | ledger provenance |
| 100 | https://www.instagram.com/pure_atheologist/reel/DgLJvH6MwIn/ | ledger provenance |
| 101 | https://www.instagram.com/pure_atheologist/reel/DgLKlYLskZn/ | ledger provenance |
| 102 | https://www.instagram.com/pure_atheologist/reel/DgLL65DsiJm/ | ledger provenance |
| 103 | https://www.instagram.com/pure_atheologist/reel/DgLM0QRs_EH/ | ledger provenance |
| 104 | https://www.instagram.com/pure_atheologist/reel/DgLNcqEsuv9/ | ledger provenance |
| 105 | https://www.instagram.com/pure_atheologist/reel/DgLOcErsChn/ | ledger provenance |
| 106 | https://www.instagram.com/pure_atheologist/reel/DgLPO7xsL_P/ | ledger provenance |
| 107 | https://www.instagram.com/pure_atheologist/reel/DgLQFN5Mmld/ | ledger provenance |
| 108 | https://www.instagram.com/pure_atheologist/reel/DgLTH3ZsIj1/ | ledger provenance |
| 109 | https://www.instagram.com/pure_atheologist/reel/DgL0mNwMB3-/ | ledger provenance |
| 110 | https://www.instagram.com/pure_atheologist/reel/DgL1XJuMLME/ | ledger provenance |
| 111 | https://www.instagram.com/pure_atheologist/reel/DgL1_2QMId6/ | ledger provenance |
| 112 | https://www.instagram.com/pure_atheologist/reel/DgL272_MWUr/ | ledger provenance |
| 113 | https://www.instagram.com/pure_atheologist/reel/DgL357Ssx7-/ | ledger provenance |
| 114 | https://www.instagram.com/pure_atheologist/reel/DgL41WxsB6_/ | ledger provenance |
| 115 | https://www.instagram.com/pure_atheologist/reel/DgL5t9KMcnR/ | ledger provenance |
| 116 | https://www.instagram.com/pure_atheologist/reel/DgM6FNksXjH/ | ledger provenance |
| 117 | https://www.instagram.com/pure_atheologist/reel/DgM7NUhsXe9/ | ledger provenance |
| 118 | https://www.instagram.com/pure_atheologist/reel/DgM8DjcMkyT/ | ledger provenance |
| 119 | https://www.instagram.com/pure_atheologist/reel/DgM9IKWs3pQ/ | ledger provenance |
| 120 | https://www.instagram.com/pure_atheologist/reel/DgM92izsig9/ | ledger provenance |
| 121 | https://www.instagram.com/pure_atheologist/reel/DgM-7emsWYu/ | ledger provenance |
| 122 | https://www.instagram.com/pure_atheologist/reel/DgNACJWsTTM/ | ledger provenance |
| 123 | https://www.instagram.com/pure_atheologist/reel/DgNA4HYsDMu/ | ledger provenance |
| 124 | https://www.instagram.com/pure_atheologist/reel/DgNBsqtMap0/ | ledger provenance |
| 125 | https://www.instagram.com/pure_atheologist/reel/DgNC3qtsf2T/ | ledger provenance |
| 126 | https://www.instagram.com/pure_atheologist/reel/DgND0-9Mgmf/ | ledger provenance |
| 127 | https://www.instagram.com/pure_atheologist/reel/DgNEkkkszpI/ | ledger provenance |
| 128 | https://www.instagram.com/pure_atheologist/reel/DgNFlcKsDue/ | ledger provenance |
| 129 | https://www.instagram.com/pure_atheologist/reel/DgNG6EcMCeK/ | ledger provenance |
| 130 | https://www.instagram.com/pure_atheologist/reel/DgNH8NesuJ1/ | ledger provenance |
| 131 | https://www.instagram.com/pure_atheologist/reel/DgNJY90M4qP/ | ledger provenance |
| 132 | https://www.instagram.com/pure_atheologist/reel/DgNMIBUM4C2/ | ledger provenance |
| 133 | https://www.instagram.com/pure_atheologist/reel/DgNNO9DMLs2/ | ledger provenance |
| 134 | https://www.instagram.com/pure_atheologist/reel/DgNR8irsKcl/ | ledger provenance · Thu Nov 26, 9:11 AM ET |
| 135 | https://www.instagram.com/p/DgNT0uKMGlb/ | ledger provenance · Thu Nov 26, 9:28 AM ET |
| 136 | https://www.instagram.com/reel/DgNV5boscis/ | ledger provenance · Thu Nov 26, 9:46 AM ET |
| 137 | https://www.instagram.com/reel/DgNX8KuMTAq/ | ledger provenance · Thu Nov 26, 10:00 AM ET |
| 138 | https://www.instagram.com/reel/DgNZiAtMaON/ | ledger provenance · Thu Nov 26, 10:13 AM ET |
| 139 | https://www.instagram.com/reel/DgNbBDbM6rG/ | ledger provenance · Thu Nov 26, 10:26 AM ET |
| 140 | https://www.instagram.com/reels/DgNcfRDswUz/ | ledger provenance · Thu Nov 26, 10:39 AM ET |
| 142 | https://www.instagram.com/reel/DgNeBjYMNDR/ | ledger provenance · Thu Nov 26, 10:58 AM ET |
| 143 | https://www.instagram.com/reel/DgNgu4_seYM/ | ledger provenance · Thu Nov 26, 11:17 AM ET |
| 144 | https://www.instagram.com/reel/DgNiSVwMjyr/ | ledger provenance · Thu Nov 26, 11:30 AM ET |
| 145 | https://www.instagram.com/pure_atheologist/reel/DgNjvPEMLRO/ | ledger provenance · Thu Nov 26, 11:43 AM ET |
| 146 | https://www.instagram.com/p/DgNlSnTMldw/ | ledger provenance · Thu Nov 26, 11:56 AM ET |
| 147 | https://www.instagram.com/pure_atheologist/reel/DgNmx92syyC/ | ledger provenance · Thu Nov 26, 12:09 PM ET |
| 148 | https://www.instagram.com/pure_atheologist/reel/DgNoMYosh5q/ | ledger provenance · Thu Nov 26, 12:22 PM ET |
| 149 | https://www.instagram.com/pure_atheologist/reel/DgNokEYMc_g/ | ledger provenance · Thu Nov 26, 12:25 PM ET |
| 150 | https://www.instagram.com/pure_atheologist/reel/DgNqFOcsQHz/ | ledger provenance · Thu Nov 26, 12:38 PM ET |
| 151 | https://www.instagram.com/pure_atheologist/reel/DgNrjFEsaKT/ | ledger provenance · Thu Nov 26, 12:52 PM ET |
| 152 | https://www.instagram.com/pure_atheologist/reel/DgNtMMkMDeq/ | ledger provenance · Thu Nov 26, 1:05 PM ET |
| 153 | https://www.instagram.com/pure_atheologist/reel/DgNuuc8Mqxc/ | ledger provenance · Thu Nov 26, 1:19 PM ET |
| 154 | https://www.instagram.com/p/DgNwMvMMx_k/ | ledger provenance · Thu Nov 26, 1:31 PM ET |
| 156 | https://www.instagram.com/p/DgNxpjps-wY/ | ledger provenance · Thu Nov 26, 1:44 PM ET |
| 157 | https://www.instagram.com/pure_atheologist/reel/DgNzGCgsp8v/ | ledger provenance · Thu Nov 26, 1:57 PM ET |
| 158 | https://www.instagram.com/p/DgN0vKIsXyD/ | ledger provenance · Thu Nov 26, 2:13 PM ET |
| 159 | https://www.instagram.com/pure_atheologist/reel/DgjLzM8Mkmn/ | ledger posted · 2026-12-04 9:27 PM ET |
| 160 | https://www.instagram.com/pure_atheologist/reel/DgjUrxGMuAO/ | ledger posted · 2026-12-04 10:36 PM ET |
| 161 | https://www.instagram.com/pure_atheologist/reel/DgjV4J6M6FJ/ | ledger posted · 2026-12-04 10:53 PM ET |
| 162 | https://www.instagram.com/pure_atheologist/reel/DgjXtMZMlj3/ | ledger posted · 2026-12-04 11:01 PM ET |
| 163 | https://www.instagram.com/pure_atheologist/reel/Dgj4qUBMXnv/ | ledger posted · 2026-12-05 4:06 AM ET |
| 164 | https://www.instagram.com/pure_atheologist/reel/Dgj7NjxscJL/ | ledger posted · 2026-12-05 4:11 AM ET |
| 165 | https://www.instagram.com/pure_atheologist/reel/Dgkr2fvs6Yt/ | ledger posted · 2026-12-05 11:16 AM ET |
| 167 | https://www.instagram.com/pure_atheologist/reel/DgktqAzssVZ/ | ledger posted · 2026-12-05 11:32 AM ET |
| 168 | https://www.instagram.com/pure_atheologist/reel/DgkuoLAsh9r/ | ledger posted · 2026-12-05 11:41 AM ET |
| 171 | https://www.instagram.com/pure_atheologist/reel/Dgkvj4CstUr/ | ledger posted · 2026-12-05 11:48 AM ET |
| 172 | https://www.instagram.com/pure_atheologist/reel/DgkwfR1saGb/ | ledger posted · 2026-12-05 11:57 AM ET |
| 173 | https://www.instagram.com/pure_atheologist/reel/Dgk1nGYsTBx/ | ledger posted · 2026-12-05 12:41 PM ET |
| 174 | https://www.instagram.com/pure_atheologist/reel/Dgk2pjlsJlx/ | ledger posted · 2026-12-05 12:51 PM ET |
| 175 | https://www.instagram.com/pure_atheologist/reel/Dgk3qXgM6sz/ | ledger posted · 2026-12-05 1:00 PM ET |
| 177 | https://www.instagram.com/pure_atheologist/reel/Dgk4u7GsXIU/ | ledger posted · 2026-12-05 1:08 PM ET |
| 178 | https://www.instagram.com/pure_atheologist/reel/Dgk6rv1s-DA/ | ledger posted · 2026-12-05 3:45 PM ET |
| 179 | https://www.instagram.com/pure_atheologist/reel/DglMZ_YsC7B/ | ledger posted · 2026-12-05 4:01 PM ET |
| 181 | https://www.instagram.com/pure_atheologist/reel/DglN0Ytsayq/ | ledger posted · 2026-12-05 4:12 PM ET |
| 182 | https://www.instagram.com/pure_atheologist/reel/DglX-J4sCw1/ | ledger posted · 2026-12-05 5:42 PM ET |
| 183 | https://www.instagram.com/pure_atheologist/reel/Dgl1IPlsmAR/ | ledger posted · 2026-12-05 9:56 PM ET |
| 184 | https://www.instagram.com/pure_atheologist/reel/Dgm8gWysuB9/ | ledger posted · 2026-12-06 8:21 AM ET |
| 185 | https://www.instagram.com/pure_atheologist/reel/Dgm-SSlsWWT/ | ledger posted · 2026-12-06 8:36 AM ET |
| 186 | https://www.instagram.com/pure_atheologist/reel/DgnCkWEMSvS/ | ledger posted · 2026-12-06 9:13 AM ET |
| 188 | https://www.instagram.com/pure_atheologist/reel/DgnEB9mM-af/ | ledger posted · 2026-12-06 9:27 AM ET |
| 189 | https://www.instagram.com/pure_atheologist/reel/DgnHPrUsn57/ | ledger posted · 2026-12-06 9:55 AM ET |
| 190 | https://www.instagram.com/pure_atheologist/reel/DgnIp8SscUl/ | ledger posted · 2026-12-06 10:06 AM ET |
| 191 | https://www.instagram.com/pure_atheologist/reel/DgnJ1QssR2x/ | ledger posted · 2026-12-06 10:16 AM ET |
| 192 | https://www.instagram.com/pure_atheologist/reel/DgnLHkIsJnp/ | ledger posted · 2026-12-06 10:28 AM ET |
| 193 | https://www.instagram.com/pure_atheologist/reel/DgnMRUdsedd/ | ledger posted · 2026-12-06 10:39 AM ET |
| 194 | https://www.instagram.com/pure_atheologist/reel/DgnNo08sdub/ | ledger posted · 2026-12-06 10:50 AM ET |
| 195 | https://www.instagram.com/pure_atheologist/reel/DgLfWo-MKtF/ | ledger provenance |
| 196 | https://www.instagram.com/pure_atheologist/reel/DgnOz-RMhaa/ | ledger posted · 2026-12-06 11:00 AM ET |
| 197 | https://www.instagram.com/pure_atheologist/reel/DgnQD3Vst0e/ | ledger posted · 2026-12-06 11:11 AM ET |
| 198 | https://www.instagram.com/pure_atheologist/reel/DgnRTIesGQ9/ | ledger posted · 2026-12-06 11:22 AM ET |
| 199 | https://www.instagram.com/pure_atheologist/reel/DgnSnMTsUNy/ | ledger posted · 2026-12-06 11:35 AM ET |
| 200 | https://www.instagram.com/pure_atheologist/reel/DgplCv3Mzw2/ | ledger posted · 2026-12-07 8:56 AM ET |
| 201 | https://www.instagram.com/reel/DgpneOSsTlX/ | ledger posted · 2026-12-07 9:14 AM ET |
| 203 | https://www.instagram.com/reel/Dgponj1MMCI/ | ledger posted · 2026-12-07 9:25 AM ET |
| 204 | https://www.instagram.com/pure_atheologist/reel/Dgpru2eMnDn/ | ledger posted · 2026-12-07 9:51 AM ET |
| 205 | https://www.instagram.com/pure_atheologist/reel/DgptyqUsvvu/ | ledger posted · 2026-12-07 10:12 AM ET |
| 206 | https://www.instagram.com/pure_atheologist/reel/Dgpu4hNsSaY/ | ledger posted · 2026-12-07 10:19 AM ET |
| 207 | https://www.instagram.com/pure_atheologist/reel/DgpwFeTsnHp/ | ledger posted · 2026-12-07 10:29 AM ET |
| 208 | https://www.instagram.com/pure_atheologist/reel/DgpxfuJsXH8/ | ledger posted · 2026-12-07 10:44 AM ET |
| 209 | https://www.instagram.com/pure_atheologist/reel/Dgpy8SJsl5V/ | ledger posted · 2026-12-07 10:54 AM ET |
| 210 | https://www.instagram.com/pure_atheologist/reel/DgkykvQsa3n/ | ledger posted · 2026-12-05 12:38 PM ET |
| 211 | https://www.instagram.com/pure_atheologist/reel/Dgp0o2csp4M/ | ledger posted · 2026-12-07 11:09 AM ET |
| 212 | https://www.instagram.com/pure_atheologist/reel/Dgp1u4ksl8i/ | ledger posted · 2026-12-07 11:19 AM ET |
| 213 | https://www.instagram.com/pure_atheologist/reel/DgqAnE2Ms7F/ | ledger posted · 2026-12-07 12:55 PM ET |
| 214 | https://www.instagram.com/pure_atheologist/reel/DgqFPxGBF9l/ | ledger posted · 2026-12-07 1:38 PM ET |
| 215 | https://www.instagram.com/pure_atheologist/reel/DgqIFNqRJOi/ | ledger posted · 2026-12-07 1:59 PM ET |
| 216 | https://www.instagram.com/pure_atheologist/reel/DgqLGC0hUY9/ | ledger posted · 2026-12-07 2:25 PM ET |
| 218 | https://www.instagram.com/reel/Dgq2ZEmMYRa/ | ledger posted · 2026-12-08 7:00 AM ET |
| 221 | https://www.instagram.com/reel/Dgr-mGlMf-y/ | ledger posted · 2026-12-08 7:14 AM ET |
| 224 | https://www.instagram.com/reel/Dgshv51M_IZ/ | ledger posted · 2026-12-08 12:23 PM ET |
| 226 | https://www.instagram.com/reel/DgsmF9Hs6xT/ | ledger posted · 2026-12-08 1:03 PM ET |
| 227 | https://www.instagram.com/reel/Dgsn_BVsIv_/ | ledger posted · 2026-12-08 1:19 PM ET |
| 228 | https://www.instagram.com/reel/DgsqB23s44J/ | ledger posted · 2026-12-08 1:35 PM ET |
| 229 | https://www.instagram.com/reel/Dgsrg8usE5i/ | ledger posted · 2026-12-08 1:49 PM ET |
| 230 | https://www.instagram.com/reel/Dgss6qFMET6/ | ledger posted · 2026-12-08 2:00 PM ET |
| 232 | https://www.instagram.com/reel/DgsuCwZsPle/ | ledger posted · 2026-12-08 2:09 PM ET |
| 233 | https://www.instagram.com/reel/DgsvTr9MQHK/ | ledger posted · 2026-12-08 2:21 PM ET |
| 235 | https://www.instagram.com/reel/Dgsw83_M5Gp/ | ledger posted · 2026-12-08 2:35 PM ET |
| 252 | https://www.instagram.com/pure_atheologist/reel/DgLxwuiskSY/ | ledger provenance |
| 254 | https://www.instagram.com/pure_atheologist/reel/DgLwzI0M4d8/ | ledger provenance |

## Instagram — @edgar.dela.cruz

- Memos posted: **130**
- Memo numbers: 1–15, 17–90, 92–98, 100–118, 120–130, 195, 210, 252, 254
- Series link: Profile: https://www.instagram.com/edgar.dela.cruz/ (platforms.json).
- Second published copies found during reconciliation (Dec 10 ledger_correction rows); the ledger URL is listed in the table:
  - memo 116: ledger https://www.instagram.com/edgar.dela.cruz/reel/DgNUdedNYSD/ · also found https://www.instagram.com/reel/DgL6eluxChw/
  - memo 117: ledger https://www.instagram.com/edgar.dela.cruz/reel/DgNSg6nxEr8/ · also found https://www.instagram.com/reel/DgL6lbrsmy0/
  - memo 118: ledger https://www.instagram.com/p/DgNWU8iB0zp/ · also found https://www.instagram.com/reel/DgL6rIAhp-S/

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://www.instagram.com/reel/DgJbPzzh93i/ | ledger provenance |
| 2 | https://www.instagram.com/reel/DgJbfwrBToL/ | ledger provenance |
| 3 | https://www.instagram.com/reel/DgJbq1RBK8n/ | ledger provenance |
| 4 | https://www.instagram.com/reel/DgJceG5uNj6/ | ledger provenance |
| 5 | https://www.instagram.com/reel/DgJcuguhsSR/ | ledger provenance |
| 6 | https://www.instagram.com/reel/DgJdHCJN1EG/ | ledger provenance |
| 7 | https://www.instagram.com/reel/DgJdVDWBNU1/ | ledger provenance |
| 8 | https://www.instagram.com/edgar.dela.cruz/reel/DgKjUXouBqo/ | ledger provenance |
| 9 | https://www.instagram.com/reel/DgJdca0hyNS/ | ledger provenance |
| 10 | https://www.instagram.com/reel/DgJdlidBB9D/ | ledger provenance |
| 11 | https://www.instagram.com/reel/DgJeDNhBoCG/ | ledger provenance |
| 12 | https://www.instagram.com/edgar.dela.cruz/reel/DgKjfhLyzaj/ | ledger provenance |
| 13 | https://www.instagram.com/reel/DgJeWcaNeYM/ | ledger provenance |
| 14 | https://www.instagram.com/edgar.dela.cruz/reel/DgKjpI-sIKG/ | ledger provenance |
| 15 | https://www.instagram.com/reel/DgJeeOhPrtI/ | ledger provenance |
| 17 | https://www.instagram.com/edgar.dela.cruz/reel/DgKkHLqBiPL/ | ledger provenance |
| 18 | https://www.instagram.com/edgar.dela.cruz/reel/DgKkSZUhDmP/ | ledger provenance |
| 19 | https://www.instagram.com/edgar.dela.cruz/reel/DgKkdXJAtIh/ | ledger provenance |
| 20 | https://www.instagram.com/edgar.dela.cruz/reel/DgKkjybhaax/ | ledger provenance |
| 21 | https://www.instagram.com/edgar.dela.cruz/reel/DgKkqIZsZ7p/ | ledger provenance |
| 22 | https://www.instagram.com/edgar.dela.cruz/reel/DgKlO2cBhGU/ | ledger provenance |
| 23 | https://www.instagram.com/edgar.dela.cruz/reel/DgKlckFsK4P/ | ledger provenance |
| 24 | https://www.instagram.com/edgar.dela.cruz/reel/DgKlulrPHVk/ | ledger provenance |
| 25 | https://www.instagram.com/reel/DgJevLDMajw/ | ledger provenance |
| 26 | https://www.instagram.com/edgar.dela.cruz/reel/DgKlz2vOKMs/ | ledger provenance |
| 27 | https://www.instagram.com/edgar.dela.cruz/reel/DgKl58OM9EB/ | ledger provenance |
| 28 | https://www.instagram.com/reel/DgJe1uAhW3g/ | ledger provenance |
| 29 | https://www.instagram.com/reel/DgJe-nshugk/ | ledger provenance |
| 30 | https://www.instagram.com/reel/DgJfJ60hYbP/ | ledger provenance |
| 31 | https://www.instagram.com/reel/DgJfVRPBcc1/ | ledger provenance |
| 32 | https://www.instagram.com/edgar.dela.cruz/reel/DgJj4W4uJM-/ | ledger provenance |
| 33 | https://www.instagram.com/edgar.dela.cruz/reel/DgKmIQ9vncg/ | ledger provenance |
| 34 | https://www.instagram.com/edgar.dela.cruz/reel/DgKmZdwvBTn/ | ledger provenance |
| 35 | https://www.instagram.com/edgar.dela.cruz/reel/DgJkK5khj28/ | ledger provenance |
| 36 | https://www.instagram.com/edgar.dela.cruz/reel/DgJklyrNWAa/ | ledger provenance |
| 37 | https://www.instagram.com/edgar.dela.cruz/reel/DgKmgxtBC7Z/ | ledger provenance |
| 38 | https://www.instagram.com/edgar.dela.cruz/reel/DgJk-oqRfQt/ | ledger provenance |
| 39 | https://www.instagram.com/edgar.dela.cruz/reel/DgJlN3tBbwY/ | ledger provenance |
| 40 | https://www.instagram.com/edgar.dela.cruz/reel/DgJldWwp9ns/ | ledger provenance |
| 41 | https://www.instagram.com/edgar.dela.cruz/reel/DgKmnU5vDBY/ | ledger provenance |
| 42 | https://www.instagram.com/edgar.dela.cruz/reel/DgKmvfIPARe/ | ledger provenance |
| 43 | https://www.instagram.com/edgar.dela.cruz/reel/DgKm5P5h8pn/ | ledger provenance |
| 44 | https://www.instagram.com/edgar.dela.cruz/reel/DgKnGsEyKeJ/ | ledger provenance |
| 45 | https://www.instagram.com/edgar.dela.cruz/reel/DgKnOTVSHrC/ | ledger provenance |
| 46 | https://www.instagram.com/edgar.dela.cruz/reel/DgKnZOPBiXV/ | ledger provenance |
| 47 | https://www.instagram.com/edgar.dela.cruz/reel/DgKnsS4gZNC/ | ledger provenance |
| 48 | https://www.instagram.com/edgar.dela.cruz/reel/DgKn0cCpiWs/ | ledger provenance |
| 49 | https://www.instagram.com/edgar.dela.cruz/reel/DgKn_8FPGfh/ | ledger provenance |
| 50 | https://www.instagram.com/edgar.dela.cruz/reel/DgKoG9YPX9j/ | ledger provenance |
| 51 | https://www.instagram.com/edgar.dela.cruz/reel/DgKoQz3PMJP/ | ledger provenance |
| 52 | https://www.instagram.com/edgar.dela.cruz/reel/DgKof8puJ5m/ | ledger provenance |
| 53 | https://www.instagram.com/edgar.dela.cruz/reel/DgKoo9DuGqC/ | ledger provenance |
| 54 | https://www.instagram.com/edgar.dela.cruz/reel/DgKo_PtMOhY/ | ledger provenance |
| 55 | https://www.instagram.com/edgar.dela.cruz/reel/DgKpH1ItCvC/ | ledger provenance |
| 56 | https://www.instagram.com/edgar.dela.cruz/reel/DgKpdg3hGUL/ | ledger provenance |
| 57 | https://www.instagram.com/edgar.dela.cruz/reel/DgKpopByqxc/ | ledger provenance |
| 58 | https://www.instagram.com/edgar.dela.cruz/reel/DgKpu-7B66i/ | ledger provenance |
| 59 | https://www.instagram.com/edgar.dela.cruz/reel/DgKp2IpSqt7/ | ledger provenance |
| 60 | https://www.instagram.com/edgar.dela.cruz/reel/DgKqAibg9DP/ | ledger provenance |
| 61 | https://www.instagram.com/edgar.dela.cruz/reel/DgKqGLXRy9v/ | ledger provenance |
| 62 | https://www.instagram.com/edgar.dela.cruz/reel/DgKqNC1OeiD/ | ledger provenance |
| 63 | https://www.instagram.com/edgar.dela.cruz/reel/DgKqYIWNAEj/ | ledger provenance |
| 64 | https://www.instagram.com/edgar.dela.cruz/reel/DgKqh0BBGT-/ | ledger provenance |
| 65 | https://www.instagram.com/edgar.dela.cruz/reel/DgKq1w0N40n/ | ledger provenance |
| 66 | https://www.instagram.com/edgar.dela.cruz/reel/DgKrHUhtF2R/ | ledger provenance |
| 67 | https://www.instagram.com/edgar.dela.cruz/reel/DgKrOdlN9QN/ | ledger provenance |
| 68 | https://www.instagram.com/edgar.dela.cruz/reel/DgKrmoISOvg/ | ledger provenance |
| 69 | https://www.instagram.com/edgar.dela.cruz/reel/DgKwvPTBGiM/ | ledger provenance |
| 70 | https://www.instagram.com/edgar.dela.cruz/reel/DgKxfsMsneu/ | ledger provenance |
| 71 | https://www.instagram.com/edgar.dela.cruz/reel/DgK0aojOTn3/ | ledger provenance |
| 72 | https://www.instagram.com/edgar.dela.cruz/reel/DgKr4TnAU70/ | ledger provenance |
| 73 | https://www.instagram.com/edgar.dela.cruz/reel/DgK0m_TM7Gk/ | ledger provenance |
| 74 | https://www.instagram.com/edgar.dela.cruz/reel/DgKsQDLhLPK/ | ledger provenance |
| 75 | https://www.instagram.com/edgar.dela.cruz/reel/DgK5j0eMVcr/ | ledger provenance |
| 76 | https://www.instagram.com/edgar.dela.cruz/reel/DgK5w6xMSpL/ | ledger provenance |
| 77 | https://www.instagram.com/edgar.dela.cruz/reel/DgK581_B1M0/ | ledger provenance |
| 78 | https://www.instagram.com/edgar.dela.cruz/reel/DgKtmWtBpXc/ | ledger provenance |
| 79 | https://www.instagram.com/edgar.dela.cruz/reel/DgKvU_qMOum/ | ledger provenance |
| 80 | https://www.instagram.com/edgar.dela.cruz/reel/DgKukrmhc70/ | ledger provenance |
| 81 | https://www.instagram.com/edgar.dela.cruz/reel/DgK6I_nhwei/ | ledger provenance |
| 82 | https://www.instagram.com/edgar.dela.cruz/reel/DgK6SKYsSX9/ | ledger provenance |
| 83 | https://www.instagram.com/edgar.dela.cruz/reel/DgK6n1POzfb/ | ledger provenance |
| 84 | https://www.instagram.com/edgar.dela.cruz/reel/DgK6ya5BMas/ | ledger provenance |
| 85 | https://www.instagram.com/edgar.dela.cruz/reel/DgK7pKbRQIO/ | ledger provenance |
| 86 | https://www.instagram.com/edgar.dela.cruz/reel/DgLQgL3NY6g/ | ledger provenance |
| 87 | https://www.instagram.com/edgar.dela.cruz/reel/DgLQqIAh7E_/ | ledger provenance |
| 88 | https://www.instagram.com/edgar.dela.cruz/reel/DgLQwGUJOjA/ | ledger provenance |
| 89 | https://www.instagram.com/edgar.dela.cruz/reel/DgLQ4i2yBPr/ | ledger provenance |
| 90 | https://www.instagram.com/edgar.dela.cruz/reel/DgLQ-DmNcRG/ | ledger provenance |
| 92 | https://www.instagram.com/edgar.dela.cruz/reel/DgLRH87BWpN/ | ledger provenance |
| 93 | https://www.instagram.com/edgar.dela.cruz/reel/DgLRQBhtvIn/ | ledger provenance |
| 94 | https://www.instagram.com/edgar.dela.cruz/reel/DgLRWU4howN/ | ledger provenance |
| 95 | https://www.instagram.com/edgar.dela.cruz/reel/DgLRc4ABjtP/ | ledger provenance |
| 96 | https://www.instagram.com/edgar.dela.cruz/reel/DgLRlw5BvHd/ | ledger provenance |
| 97 | https://www.instagram.com/edgar.dela.cruz/reel/DgLRumABlHL/ | ledger provenance |
| 98 | https://www.instagram.com/edgar.dela.cruz/reel/DgLR4a5hwCj/ | ledger provenance |
| 100 | https://www.instagram.com/edgar.dela.cruz/reel/DgLSAiipnQc/ | ledger provenance |
| 101 | https://www.instagram.com/edgar.dela.cruz/reel/DgLSOBEyJp0/ | ledger provenance |
| 102 | https://www.instagram.com/edgar.dela.cruz/reel/DgLSU2shPIV/ | ledger provenance |
| 103 | https://www.instagram.com/edgar.dela.cruz/reel/DgLSgdWhsmT/ | ledger provenance |
| 104 | https://www.instagram.com/edgar.dela.cruz/reel/DgLSoqfAhct/ | ledger provenance |
| 105 | https://www.instagram.com/edgar.dela.cruz/reel/DgLSvRlRoEd/ | ledger provenance |
| 106 | https://www.instagram.com/edgar.dela.cruz/reel/DgLS2gKuhJ_/ | ledger provenance |
| 107 | https://www.instagram.com/edgar.dela.cruz/reel/DgLTAFxpq6a/ | ledger provenance |
| 108 | https://www.instagram.com/edgar.dela.cruz/reel/DgLU6mDhA-r/ | ledger provenance |
| 109 | https://www.instagram.com/reel/DgL1gMkMv9N/ | ledger provenance |
| 110 | https://www.instagram.com/reel/DgL13JEB335/ | ledger provenance |
| 111 | https://www.instagram.com/reel/DgL1_xMtBoI/ | ledger provenance |
| 112 | https://www.instagram.com/reel/DgL2FnRBnwJ/ | ledger provenance |
| 113 | https://www.instagram.com/reel/DgL2P-RSF8V/ | ledger provenance |
| 114 | https://www.instagram.com/reel/DgL6IDlBfya/ | ledger ledger_correction (PUBLISHED_RECEIPT_PLAYBACK_UNVERIFIED) · 2026-12-10 02:47 PM ET |
| 115 | https://www.instagram.com/reel/DgL6UxehtWJ/ | ledger ledger_correction (PUBLISHED_RECEIPT_PLAYBACK_UNVERIFIED) · 2026-12-10 02:47 PM ET |
| 116 | https://www.instagram.com/edgar.dela.cruz/reel/DgNUdedNYSD/ | ledger provenance |
| 117 | https://www.instagram.com/edgar.dela.cruz/reel/DgNSg6nxEr8/ | ledger provenance |
| 118 | https://www.instagram.com/p/DgNWU8iB0zp/ | ledger provenance |
| 120 | https://www.instagram.com/reel/DgNc4ACvgTl/ | ledger provenance |
| 121 | https://www.instagram.com/edgar.dela.cruz/reel/DgNayQ_B9Gf/ | ledger provenance |
| 122 | https://www.instagram.com/reel/DgNfAgRPV2k/ | ledger provenance |
| 123 | https://www.instagram.com/reel/DgNhDvSBwR8/ | ledger provenance |
| 124 | https://www.instagram.com/reel/DgNi0VZuxdh/ | ledger provenance |
| 125 | https://www.instagram.com/reel/DgNtBO1yNrb/ | ledger provenance |
| 126 | https://www.instagram.com/edgar.dela.cruz/reel/DgNurxmRWbm/ | ledger provenance |
| 127 | https://www.instagram.com/edgar.dela.cruz/reel/DgNwGiBNh4U/ | ledger provenance |
| 128 | https://www.instagram.com/p/DgNxWcrhNsn/ | ledger provenance |
| 129 | https://www.instagram.com/p/DgNyqXUhRyl/ | ledger provenance |
| 130 | https://www.instagram.com/edgar.dela.cruz/reel/DgN0brChsWS/ | ledger provenance |
| 195 | https://www.instagram.com/reel/DgLe_abtr-T/ | ledger provenance |
| 210 | https://www.instagram.com/reel/DgkyolmSwTi/ | ledger ledger_correction (PUBLISHED_RECEIPT_PLAYBACK_UNVERIFIED) · 2026-12-10 02:47 PM ET |
| 252 | https://www.instagram.com/reel/DgL1RrIJ3KJ/ | ledger provenance |
| 254 | https://www.instagram.com/reel/DgLfo_HSac4/ | ledger provenance |

## X — @pornotheologist

- Memos posted: **224**
- Memo numbers: 2–15, 17–90, 92–98, 100–140, 142–154, 156–175, 177–179, 181–186, 188–201, 203–216, 218, 221, 224, 226–230, 232–239, 252, 254
- Series link: Profile: https://x.com/pornotheologist (platforms.json).

| Memo | URL | Recorded |
|---|---|---|
| 2 | https://x.com/pornotheologist/status/2125393654235775355 | ledger provenance |
| 3 | https://x.com/pornotheologist/status/2125402209953190027 | ledger provenance |
| 4 | https://x.com/pornotheologist/status/2125404625884831963 | ledger provenance |
| 5 | https://x.com/pornotheologist/status/2125405051334144196 | ledger provenance |
| 6 | https://x.com/pornotheologist/status/2125410420529803321 | ledger provenance |
| 7 | https://x.com/pornotheologist/status/2125410759261683844 | ledger provenance |
| 8 | https://x.com/pornotheologist/status/2125492032864985270 | ledger provenance |
| 9 | https://x.com/pornotheologist/status/2125411414902739186 | ledger provenance |
| 10 | https://x.com/pornotheologist/status/2125418308359045308 | ledger provenance |
| 11 | https://x.com/pornotheologist/status/2125420335407218923 | ledger provenance |
| 12 | https://x.com/pornotheologist/status/2125493373851046323 | ledger provenance |
| 13 | https://x.com/pornotheologist/status/2125411771104039311 | ledger provenance |
| 14 | https://x.com/pornotheologist/status/2125495406674968900 | ledger provenance |
| 15 | https://x.com/pornotheologist/status/2125422767449203093 | ledger provenance |
| 17 | https://x.com/pornotheologist/status/2125498538238837008 | ledger provenance |
| 18 | https://x.com/pornotheologist/status/2125500918711844994 | ledger provenance |
| 19 | https://x.com/pornotheologist/status/2125502790180983066 | ledger provenance |
| 20 | https://x.com/pornotheologist/status/2125504539931652506 | ledger provenance |
| 21 | https://x.com/pornotheologist/status/2125506326537085246 | ledger provenance |
| 22 | https://x.com/pornotheologist/status/2125508653012693387 | ledger provenance |
| 23 | https://x.com/pornotheologist/status/2125513547954225303 | ledger provenance |
| 24 | https://x.com/pornotheologist/status/2125553285209682352 | ledger provenance |
| 25 | https://x.com/pornotheologist/status/2125425263336886594 | ledger provenance |
| 26 | https://x.com/pornotheologist/status/2125516955243172198 | ledger provenance |
| 27 | https://x.com/pornotheologist/status/2125519120858800424 | ledger provenance |
| 28 | https://x.com/pornotheologist/status/2125427132880814512 | ledger provenance |
| 29 | https://x.com/pornotheologist/status/2125429217299251386 | ledger provenance |
| 30 | https://x.com/pornotheologist/status/2125431430503121094 | ledger provenance |
| 31 | https://x.com/pornotheologist/status/2125433970888245615 | ledger provenance |
| 32 | https://x.com/pornotheologist/status/2125436617909268654 | ledger provenance |
| 33 | https://x.com/pornotheologist/status/2125522202732683530 | ledger provenance |
| 34 | https://x.com/pornotheologist/status/2125524152236818888 | ledger provenance |
| 35 | https://x.com/pornotheologist/status/2125439541746024511 | ledger provenance |
| 36 | https://x.com/pornotheologist/status/2125442029500907804 | ledger provenance |
| 37 | https://x.com/pornotheologist/status/2125525884253733133 | ledger provenance |
| 38 | https://x.com/pornotheologist/status/2125445687819046983 | ledger provenance |
| 39 | https://x.com/pornotheologist/status/2125466521740652796 | ledger provenance |
| 40 | https://x.com/pornotheologist/status/2125468469386719354 | ledger provenance |
| 41 | https://x.com/pornotheologist/status/2125470066812538939 | ledger provenance |
| 42 | https://x.com/pornotheologist/status/2125527549312704988 | ledger provenance |
| 43 | https://x.com/pornotheologist/status/2125471975522873657 | ledger provenance |
| 44 | https://x.com/pornotheologist/status/2125474259958960237 | ledger provenance |
| 45 | https://x.com/pornotheologist/status/2125475760341172343 | ledger provenance |
| 46 | https://x.com/pornotheologist/status/2125529979739906365 | ledger provenance |
| 47 | https://x.com/pornotheologist/status/2125555154283888843 | ledger provenance |
| 48 | https://x.com/pornotheologist/status/2125531914714935371 | ledger provenance |
| 49 | https://x.com/pornotheologist/status/2125557464066089012 | ledger provenance |
| 50 | https://x.com/pornotheologist/status/2125534358811312203 | ledger provenance |
| 51 | https://x.com/pornotheologist/status/2125559675642876396 | ledger provenance |
| 52 | https://x.com/pornotheologist/status/2125563071653409150 | ledger provenance |
| 53 | https://x.com/pornotheologist/status/2125477923209547853 | ledger provenance |
| 54 | https://x.com/pornotheologist/status/2125479857739956425 | ledger provenance |
| 55 | https://x.com/pornotheologist/status/2125481780476047806 | ledger provenance |
| 56 | https://x.com/pornotheologist/status/2125536203759907247 | ledger provenance |
| 57 | https://x.com/pornotheologist/status/2125484269409595466 | ledger provenance |
| 58 | https://x.com/pornotheologist/status/2125486315768537296 | ledger provenance |
| 59 | https://x.com/pornotheologist/status/2125488464078451186 | ledger provenance |
| 60 | https://x.com/pornotheologist/status/2125490564867231864 | ledger provenance |
| 61 | https://x.com/pornotheologist/status/2125565075473752401 | ledger provenance |
| 62 | https://x.com/pornotheologist/status/2125538554554028474 | ledger provenance |
| 63 | https://x.com/pornotheologist/status/2125567483109167228 | ledger provenance |
| 64 | https://x.com/pornotheologist/status/2125540554544955776 | ledger provenance |
| 65 | https://x.com/pornotheologist/status/2125570137759568017 | ledger provenance |
| 66 | https://x.com/pornotheologist/status/2125574905110425788 | ledger provenance |
| 67 | https://x.com/pornotheologist/status/2125577088400769201 | ledger provenance |
| 68 | https://x.com/pornotheologist/status/2125579350229520406 | ledger provenance |
| 69 | https://x.com/pornotheologist/status/2125597004835291294 | ledger provenance |
| 70 | https://x.com/pornotheologist/status/2125599248896913410 | ledger provenance |
| 71 | https://x.com/pornotheologist/status/2125601470527541568 | ledger provenance |
| 72 | https://x.com/pornotheologist/status/2125582279334314495 | ledger provenance |
| 73 | https://x.com/pornotheologist/status/2125603701427478920 | ledger provenance |
| 74 | https://x.com/pornotheologist/status/2125585416799596785 | ledger provenance |
| 75 | https://x.com/pornotheologist/status/2125606240206123094 | ledger provenance |
| 76 | https://x.com/pornotheologist/status/2125608403338752452 | ledger provenance |
| 77 | https://x.com/pornotheologist/status/2125610702576537843 | ledger provenance |
| 78 | https://x.com/pornotheologist/status/2125589967577518231 | ledger provenance |
| 79 | https://x.com/pornotheologist/status/2125594932597477823 | ledger provenance |
| 80 | https://x.com/pornotheologist/status/2125592570923237679 | ledger provenance |
| 81 | https://x.com/pornotheologist/status/2125613055879127521 | ledger provenance |
| 82 | https://x.com/pornotheologist/status/2125614700545093881 | ledger provenance |
| 83 | https://x.com/pornotheologist/status/2125616572886585580 | ledger provenance |
| 84 | https://x.com/pornotheologist/status/2125618557463433603 | ledger provenance |
| 85 | https://x.com/pornotheologist/status/2125620780234928495 | ledger provenance |
| 86 | https://x.com/pornotheologist/status/2125622849377362279 | ledger provenance |
| 87 | https://x.com/pornotheologist/status/2125624609311523186 | ledger provenance |
| 88 | https://x.com/pornotheologist/status/2125626390120931512 | ledger provenance |
| 89 | https://x.com/pornotheologist/status/2125628365079982477 | ledger provenance |
| 90 | https://x.com/pornotheologist/status/2125630976030134686 | ledger provenance |
| 92 | https://x.com/pornotheologist/status/2125633072561328574 | ledger provenance |
| 93 | https://x.com/pornotheologist/status/2125635655594131587 | ledger provenance |
| 94 | https://x.com/pornotheologist/status/2125638330641436858 | ledger provenance |
| 95 | https://x.com/pornotheologist/status/2125640438560297434 | ledger provenance |
| 96 | https://x.com/pornotheologist/status/2125642396968833070 | ledger provenance |
| 97 | https://x.com/pornotheologist/status/2125650538314309794 | ledger provenance |
| 98 | https://x.com/pornotheologist/status/2125652273065795714 | ledger provenance |
| 100 | https://x.com/pornotheologist/status/2125654120379896097 | ledger provenance |
| 101 | https://x.com/pornotheologist/status/2125656227199832145 | ledger provenance |
| 102 | https://x.com/pornotheologist/status/2125658883259609437 | ledger provenance |
| 103 | https://x.com/pornotheologist/status/2125661148762476898 | ledger provenance |
| 104 | https://x.com/pornotheologist/status/2125662566169129154 | ledger provenance |
| 105 | https://x.com/pornotheologist/status/2125664717242839392 | ledger provenance |
| 106 | https://x.com/pornotheologist/status/2125666382666752111 | ledger provenance |
| 107 | https://x.com/pornotheologist/status/2125668293524455869 | ledger provenance |
| 108 | https://x.com/pornotheologist/status/2125674636931121655 | ledger provenance |
| 109 | https://x.com/pornotheologist/status/2125748520946692236 | ledger provenance |
| 110 | https://x.com/pornotheologist/status/2125750316993831357 | ledger provenance |
| 111 | https://x.com/pornotheologist/status/2125751804944351668 | ledger provenance |
| 112 | https://x.com/pornotheologist/status/2125753649640911066 | ledger provenance |
| 113 | https://x.com/pornotheologist/status/2125755669504532966 | ledger provenance |
| 114 | https://x.com/pornotheologist/status/2125757763821203970 | ledger provenance |
| 115 | https://x.com/pornotheologist/status/2125759860486586856 | ledger provenance |
| 116 | https://x.com/pornotheologist/status/2125901108119814349 | ledger provenance |
| 117 | https://x.com/pornotheologist/status/2125903605261611433 | ledger provenance |
| 118 | https://x.com/pornotheologist/status/2125905617323729238 | ledger provenance |
| 119 | https://x.com/pornotheologist/status/2125907907778637933 | ledger provenance |
| 120 | https://x.com/pornotheologist/status/2125909611467129149 | ledger provenance |
| 121 | https://x.com/pornotheologist/status/2125911816643428377 | ledger provenance |
| 122 | https://x.com/pornotheologist/status/2125914361663254686 | ledger provenance |
| 123 | https://x.com/pornotheologist/status/2125916410224222579 | ledger provenance |
| 124 | https://x.com/pornotheologist/status/2125917942462226481 | ledger provenance |
| 125 | https://x.com/pornotheologist/status/2125920354119905636 | ledger provenance |
| 126 | https://x.com/pornotheologist/status/2125922497795424423 | ledger provenance |
| 127 | https://x.com/pornotheologist/status/2125924387337441498 | ledger provenance |
| 128 | https://x.com/pornotheologist/status/2125926399391265094 | ledger provenance |
| 129 | https://x.com/pornotheologist/status/2125929181020139890 | ledger provenance |
| 130 | https://x.com/pornotheologist/status/2125931560171909268 | ledger provenance |
| 131 | https://x.com/pornotheologist/status/2125933983686967567 | ledger provenance |
| 132 | https://x.com/pornotheologist/status/2125940769240322096 | ledger provenance |
| 133 | https://x.com/pornotheologist/status/2125943439799832684 | ledger provenance |
| 134 | https://x.com/pornotheologist/status/2125950379271569700 | ledger provenance |
| 135 | https://x.com/pornotheologist/status/2125953341033230759 | ledger provenance |
| 136 | https://x.com/pornotheologist/status/2125961484454736031 | ledger provenance |
| 137 | https://x.com/pornotheologist/status/2125958861852909705 | ledger provenance |
| 138 | https://x.com/pornotheologist/status/2125977245906817258 | ledger provenance |
| 139 | https://x.com/pornotheologist/status/2125981323349074093 | ledger provenance |
| 140 | https://x.com/pornotheologist/status/2125986396816945423 | ledger provenance |
| 142 | https://x.com/pornotheologist/status/2125989936922816973 | ledger provenance |
| 143 | https://x.com/pornotheologist/status/2126016334685262151 | ledger provenance |
| 144 | https://x.com/pornotheologist/status/2126019916742705271 | ledger provenance |
| 145 | https://x.com/pornotheologist/status/2126024309919371510 | ledger provenance |
| 146 | https://x.com/pornotheologist/status/2126027539588264407 | ledger provenance |
| 147 | https://x.com/pornotheologist/status/2126031223529373978 | ledger provenance |
| 148 | https://x.com/pornotheologist/status/2126033172429144230 | ledger provenance · Thu Nov 26, 2:20 PM ET |
| 149 | https://x.com/pornotheologist/status/2126036105224925204 | ledger provenance · Thu Nov 26, 2:32 PM ET |
| 150 | https://x.com/pornotheologist/status/2126038416907218946 | ledger provenance · Thu Nov 26, 2:41 PM ET |
| 151 | https://x.com/pornotheologist/status/2126040664635056246 | ledger provenance · Thu Nov 26, 2:50 PM ET |
| 152 | https://x.com/pornotheologist/status/2126043364210684216 | ledger provenance · Thu Nov 26, 3:00 PM ET |
| 153 | https://x.com/pornotheologist/status/2126045516790170075 | ledger provenance · Thu Nov 26, 3:10 PM ET |
| 154 | https://x.com/pornotheologist/status/2126047776496578586 | ledger provenance · Thu Nov 26, 3:18 PM ET |
| 156 | https://x.com/pornotheologist/status/2126049778849218846 | ledger provenance · Thu Nov 26, 3:26 PM ET |
| 157 | https://x.com/pornotheologist/status/2126051994271883616 | ledger provenance · Thu Nov 26, 3:35 PM ET |
| 158 | https://x.com/pornotheologist/status/2126054343409598531 | ledger provenance · Thu Nov 26, 3:44 PM ET |
| 159 | https://x.com/pornotheologist/status/2129031589543788852 | ledger posted · 2026-12-04 8:54 PM ET |
| 160 | https://x.com/pornotheologist/status/2129034444317036545 | ledger posted · 2026-12-04 9:06 PM ET |
| 161 | https://x.com/pornotheologist/status/2129035975188005210 | ledger posted · 2026-12-04 9:19 PM ET |
| 162 | https://x.com/pornotheologist/status/2129039004372709868 | ledger posted · 2026-12-04 9:25 PM ET |
| 163 | https://x.com/pornotheologist/status/2129040274080817470 | ledger posted · 2026-12-04 9:33 PM ET |
| 164 | https://x.com/pornotheologist/status/2129042438840848653 | ledger posted · 2026-12-04 9:38 PM ET |
| 165 | https://x.com/pornotheologist/status/2129043570686353769 | ledger posted · 2026-12-04 9:43 PM ET |
| 166 | https://x.com/pornotheologist/status/2129146980794237439 | ledger posted · 2026-12-05 4:33 AM ET |
| 167 | https://x.com/pornotheologist/status/2129155751901839831 | ledger posted · 2026-12-05 5:08 AM ET |
| 168 | https://x.com/pornotheologist/status/2129160144567075250 | ledger posted · 2026-12-05 5:26 AM ET |
| 169 | https://x.com/pornotheologist/status/2129165192114176245 | ledger posted · 2026-12-05 5:46 AM ET |
| 170 | https://x.com/pornotheologist/status/2129169006431006780 | ledger posted · 2026-12-05 6:02 AM ET |
| 171 | https://x.com/pornotheologist/status/2129174486016479347 | ledger posted · 2026-12-05 6:24 AM ET |
| 172 | https://x.com/pornotheologist/status/2129247043642138900 | ledger posted · 2026-12-05 11:10 AM ET |
| 173 | https://x.com/pornotheologist/status/2129249290744721862 | ledger posted · 2026-12-05 11:19 AM ET |
| 174 | https://x.com/pornotheologist/status/2129251746006409235 | ledger posted · 2026-12-05 11:29 AM ET |
| 175 | https://x.com/pornotheologist/status/2129253714095456677 | ledger posted · 2026-12-05 11:37 AM ET |
| 177 | https://x.com/pornotheologist/status/2129255762933469222 | ledger posted · 2026-12-05 11:45 AM ET |
| 178 | https://x.com/pornotheologist/status/2129257812308140333 | ledger posted · 2026-12-05 11:54 AM ET |
| 179 | https://x.com/pornotheologist/status/2129267384292659663 | ledger posted · 2026-12-05 12:35 PM ET |
| 181 | https://x.com/pornotheologist/status/2129270161999888520 | ledger posted · 2026-12-05 12:42 PM ET |
| 182 | https://x.com/pornotheologist/status/2129272767107473459 | ledger posted · 2026-12-05 12:53 PM ET |
| 183 | https://x.com/pornotheologist/status/2129275212805845067 | ledger posted · 2026-12-05 1:03 PM ET |
| 184 | https://x.com/pornotheologist/status/2129277281117884531 | ledger posted · 2026-12-05 1:11 PM ET |
| 185 | https://x.com/pornotheologist/status/2129318663958208695 | ledger posted · 2026-12-05 3:55 PM ET |
| 186 | https://x.com/pornotheologist/status/2129321135628075320 | ledger posted · 2026-12-05 4:05 PM ET |
| 188 | https://x.com/pornotheologist/status/2129342093914943948 | ledger posted · 2026-12-05 5:33 PM ET |
| 189 | https://x.com/pornotheologist/status/2129407220295024797 | ledger posted · 2026-12-05 9:47 PM ET |
| 190 | https://x.com/pornotheologist/status/2129565246922666402 | ledger posted · 2026-12-06 8:15 AM ET |
| 191 | https://x.com/pornotheologist/status/2129569232140779929 | ledger posted · 2026-12-06 8:31 AM ET |
| 192 | https://x.com/pornotheologist/status/2129578345130074249 | ledger posted · 2026-12-06 9:07 AM ET |
| 193 | https://x.com/pornotheologist/status/2129581835730440430 | ledger posted · 2026-12-06 9:21 AM ET |
| 194 | https://x.com/pornotheologist/status/2129588744181153886 | ledger posted · 2026-12-06 9:48 AM ET |
| 195 | https://x.com/pornotheologist/status/2125701669421785376 | ledger provenance |
| 196 | https://x.com/pornotheologist/status/2129591805461332260 | ledger posted · 2026-12-06 10:00 AM ET |
| 197 | https://x.com/pornotheologist/status/2129593748804051402 | ledger posted · 2026-12-06 10:08 AM ET |
| 198 | https://x.com/pornotheologist/status/2129596349809136125 | ledger posted · 2026-12-06 10:19 AM ET |
| 199 | https://x.com/pornotheologist/status/2129599285758931405 | ledger posted · 2026-12-06 10:30 AM ET |
| 200 | https://x.com/pornotheologist/status/2129602461513953767 | ledger posted · 2026-12-06 10:43 AM ET |
| 201 | https://x.com/pornotheologist/status/2129604704422265256 | ledger posted · 2026-12-06 10:52 AM ET |
| 203 | https://x.com/pornotheologist/status/2129607570834735545 | ledger posted · 2026-12-06 11:03 AM ET |
| 204 | https://x.com/pornotheologist/status/2129610173077491863 | ledger posted · 2026-12-06 11:14 AM ET |
| 205 | https://x.com/pornotheologist/status/2129613263272825105 | ledger posted · 2026-12-06 11:26 AM ET |
| 206 | https://x.com/pornotheologist/status/2129616054913466810 | ledger posted · 2026-12-07 8:46 AM ET |
| 207 | https://x.com/pornotheologist/status/2129942994115502552 | ledger posted · 2026-12-07 9:16 AM ET |
| 208 | https://x.com/pornotheologist/status/2129945826176668143 | ledger posted · 2026-12-07 9:27 AM ET |
| 209 | https://x.com/pornotheologist/status/2129949499627897015 | ledger posted · 2026-12-07 9:42 AM ET |
| 210 | https://x.com/pornotheologist/status/2129955178639954349 | ledger posted · 2026-12-07 10:05 AM ET |
| 211 | https://x.com/pornotheologist/status/2129957906934112526 | ledger posted · 2026-12-07 10:15 AM ET |
| 212 | https://x.com/pornotheologist/status/2129960108402618795 | ledger posted · 2026-12-07 10:24 AM ET |
| 213 | https://x.com/pornotheologist/status/2129962286529831378 | ledger posted · 2026-12-07 10:32 AM ET |
| 214 | https://x.com/pornotheologist/status/2129965915986923932 | ledger posted · 2026-12-07 10:47 AM ET |
| 215 | https://x.com/pornotheologist/status/2129969146947342553 | ledger posted · 2026-12-07 11:00 AM ET |
| 216 | https://x.com/pornotheologist/status/2129972481574191169 | ledger posted · 2026-12-07 11:13 AM ET |
| 218 | https://x.com/pornotheologist/status/2129997193050255830 | ledger posted · 2026-12-07 12:51 PM ET |
| 221 | https://x.com/pornotheologist/status/2130005313872863248 | ledger posted · 2026-12-07 1:26 PM ET |
| 224 | https://x.com/pornotheologist/status/2130012569960100121 | ledger posted · 2026-12-07 1:53 PM ET |
| 226 | https://x.com/pornotheologist/status/2130017933221118234 | ledger posted · 2026-12-07 2:14 PM ET |
| 227 | https://x.com/pornotheologist/status/2130110822869295477 | ledger posted · 2026-12-07 8:23 PM ET |
| 228 | https://x.com/pornotheologist/status/2130273199317295532 | ledger posted · 2026-12-08 7:08 AM ET |
| 229 | https://x.com/pornotheologist/status/2130275423523074254 | ledger posted · 2026-12-08 7:17 AM ET |
| 230 | https://x.com/pornotheologist/status/2130359763586162788 | ledger posted · 2026-12-08 12:52 PM ET |
| 232 | https://x.com/pornotheologist/status/2130362086538822143 | ledger posted · 2026-12-08 1:02 PM ET |
| 233 | https://x.com/pornotheologist/status/2130366220029317242 | ledger posted · 2026-12-08 1:19 PM ET |
| 234 | https://x.com/pornotheologist/status/2130370534940578161 | ledger posted · 2026-12-08 1:35 PM ET |
| 235 | https://x.com/pornotheologist/status/2130374030930661741 | ledger posted · 2026-12-08 1:50 PM ET |
| 236 | https://x.com/pornotheologist/status/2130377207612690795 | ledger posted · 2026-12-08 2:01 PM ET |
| 237 | https://x.com/pornotheologist/status/2130380117549490181 | ledger posted · 2026-12-08 2:13 PM ET |
| 238 | https://x.com/pornotheologist/status/2130382711076298798 | ledger posted · 2026-12-08 2:24 PM ET |
| 239 | https://x.com/pornotheologist/status/2130386118180765716 | ledger posted · 2026-12-08 2:37 PM ET |
| 252 | https://x.com/pornotheologist/status/2125742495455736093 | ledger provenance |
| 254 | https://x.com/pornotheologist/status/2125740317047443669 | ledger provenance |

## Bluesky — edgarinthemoment.bsky.social

- Memos posted: **175**
- Memo numbers: 1–15, 17–45, 47–53, 109–140, 142–154, 156–175, 177–204, 206–216, 218, 221, 224, 226–230, 232–239, 241, 243, 245–246
- Series link: Profile: https://bsky.app/profile/edgarinthemoment.bsky.social (platforms.json).
- Memo 1 is the early Nov 24 post marked POSTED_BROKEN; it counts as present and must not be reposted.

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n33wqhoxdl26 | ledger ledger_correction (POSTED_BROKEN) · 2026-12-05 10:40 AM ET |
| 2 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ffyipzw25 | ledger provenance |
| 3 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36fqbd5rr2d | ledger provenance |
| 4 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36fzkvfpw25 | ledger provenance |
| 5 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36gd2x6b625 | ledger provenance |
| 6 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36geidewv23 | ledger provenance |
| 7 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36gfa5vdf23 | ledger provenance |
| 8 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ghr7en62s | ledger provenance |
| 9 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36gndphqo2s | ledger provenance |
| 10 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36golqlvj2d | ledger provenance |
| 11 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36gpvrb2m2k | ledger provenance |
| 12 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36gqp5k7i27 | ledger provenance |
| 13 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36gr4cdzp2w | ledger provenance |
| 14 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36gtky4fa27 | ledger provenance |
| 15 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36h257mq72r | ledger provenance |
| 17 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36h5k5lgr2d | ledger provenance |
| 18 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36h6xvsvx2w | ledger provenance |
| 19 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36h7h6weo2s | ledger provenance |
| 20 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36h7saiq52q | ledger provenance |
| 21 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hb3ryoh2w | ledger provenance |
| 22 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hbtzh4x2w | ledger provenance |
| 23 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hdgipma27 | ledger provenance |
| 24 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hfj44oz26 | ledger provenance |
| 25 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hfvhi2f2d | ledger provenance |
| 26 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hghe4eg2s | ledger provenance |
| 27 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hig7fmb26 | ledger provenance |
| 28 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hjm2fmd2g | ledger provenance |
| 29 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hkl7npt2g | ledger provenance |
| 30 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hoajwf32f | ledger provenance |
| 31 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hpxbl6p2r | ledger provenance |
| 32 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36htj635m2k | ledger provenance |
| 33 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hux2ob42f | ledger provenance |
| 34 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hvjmuw42k | ledger provenance |
| 35 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36hz7wkkt2g | ledger provenance |
| 36 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36i2vqwqi25 | ledger provenance |
| 37 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36i63x57a27 | ledger provenance |
| 38 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ic3ljfb2d | ledger provenance |
| 39 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36idaxylw2s | ledger provenance |
| 40 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ieoygol2a | ledger provenance |
| 41 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ifos7yy27 | ledger provenance |
| 42 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36igo4fei25 | ledger provenance |
| 43 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36iigbfau2f | ledger provenance |
| 44 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ijldyyr2r | ledger provenance |
| 45 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ikshftv2q | ledger provenance |
| 47 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ilpvs3y27 | ledger provenance |
| 48 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36int73jl2d | ledger provenance |
| 49 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ioqoslj2d | ledger provenance |
| 50 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36ipjvabe2k | ledger provenance |
| 51 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36iuxt5mv23 | ledger provenance |
| 52 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36iwkxpr72x | ledger provenance |
| 53 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n36j2dulkh2s | ledger provenance |
| 109 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v6czgmyg2c | ledger posted · 2026-12-04 8:40 PM ET |
| 110 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v6gcaj7m2l | ledger posted · 2026-12-04 8:41 PM ET |
| 111 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v6l72hgg2c | ledger posted · 2026-12-04 8:44 PM ET |
| 112 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v6qtpmdg2u | ledger posted · 2026-12-04 8:47 PM ET |
| 113 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v6w2uigk2e | ledger posted · 2026-12-04 8:50 PM ET |
| 114 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v72osjoe2b | ledger posted · 2026-12-04 8:53 PM ET |
| 115 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v7acl5sm2l | ledger posted · 2026-12-04 8:56 PM ET |
| 116 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37iq2zksv27 | ledger provenance |
| 117 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37iqwwstm2r | ledger provenance |
| 118 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37irg2jbz2k | ledger provenance |
| 119 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37iry64a42r | ledger provenance |
| 120 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37isujo5k2d | ledger provenance |
| 121 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37itpo55v2q | ledger provenance |
| 122 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37iu7ny4527 | ledger provenance |
| 123 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v7ewluwr2f | ledger posted · 2026-12-04 8:58 PM ET |
| 124 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v7kvatdk2e | ledger posted · 2026-12-04 9:02 PM ET |
| 125 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3v7pfck7m2l | ledger posted · 2026-12-04 9:04 PM ET |
| 126 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3va3o6azj2b | ledger posted · 2026-12-04 9:11 PM ET |
| 127 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vaa7udih2u | ledger posted · 2026-12-04 9:14 PM ET |
| 128 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vaesrxsm2l | ledger posted · 2026-12-04 9:16 PM ET |
| 129 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vakncqob2b | ledger posted · 2026-12-04 9:20 PM ET |
| 130 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vaqmakb22d | ledger posted · 2026-12-04 9:23 PM ET |
| 131 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vaxhjbim2g | ledger posted · 2026-12-04 9:27 PM ET |
| 132 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vb5b6ogx2u | ledger posted · 2026-12-04 9:30 PM ET |
| 133 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vbbvqyaj2f | ledger posted · 2026-12-04 9:33 PM ET |
| 134 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vcjztgpz2b | ledger posted · 2026-12-04 9:58 PM ET |
| 135 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vcr3e6f42l | ledger posted · 2026-12-04 9:59 PM ET |
| 136 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vcvtozet2b | ledger posted · 2026-12-04 10:02 PM ET |
| 137 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vd2weco72o | ledger posted · 2026-12-04 10:04 PM ET |
| 138 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vd7y75bz2i | ledger posted · 2026-12-04 10:07 PM ET |
| 139 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vdf6woor2b | ledger posted · 2026-12-04 10:10 PM ET |
| 140 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vdjk4qyz2f | ledger posted · 2026-12-04 10:13 PM ET |
| 142 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vez4kesw2b | ledger posted · 2026-12-04 10:39 PM ET |
| 143 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vf77hfts2f | ledger posted · 2026-12-04 10:43 PM ET |
| 144 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vfewtd532i | ledger posted · 2026-12-04 10:46 PM ET |
| 145 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vfjobs552g | ledger posted · 2026-12-04 10:48 PM ET |
| 146 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vfnxcvin2l | ledger posted · 2026-12-04 10:51 PM ET |
| 147 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vfs3op6v2i | ledger posted · 2026-12-04 10:53 PM ET |
| 148 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vfx5to3z2o | ledger posted · 2026-12-04 10:56 PM ET |
| 149 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vg4c3fuf2l | ledger posted · 2026-12-04 10:59 PM ET |
| 150 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vgat4w342b | ledger posted · 2026-12-04 11:01 PM ET |
| 151 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vggxi6ho2q | ledger posted · 2026-12-04 11:05 PM ET |
| 152 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vglklpb72l | ledger posted · 2026-12-04 11:07 PM ET |
| 153 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vgqktmvm2g | ledger posted · 2026-12-04 11:10 PM ET |
| 154 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vgvcaa7p2h | ledger posted · 2026-12-04 11:13 PM ET |
| 156 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vgzv5dp62i | ledger posted · 2026-12-04 11:15 PM ET |
| 157 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vh7yelup2h | ledger posted · 2026-12-04 11:19 PM ET |
| 158 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vhfz4mr62i | ledger posted · 2026-12-04 11:22 PM ET |
| 159 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vi2h6pke2g | ledger posted · 2026-12-04 11:34 PM ET |
| 160 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3viapaork2q | ledger posted · 2026-12-04 11:37 PM ET |
| 161 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vigyoeny2l | ledger posted · 2026-12-04 11:41 PM ET |
| 162 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vinqx2gg2b | ledger posted · 2026-12-04 11:44 PM ET |
| 163 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3viugkixu2c | ledger posted · 2026-12-04 11:48 PM ET |
| 164 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vizxlvwv2c | ledger posted · 2026-12-04 11:51 PM ET |
| 165 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vj7n5su62f | ledger posted · 2026-12-04 11:55 PM ET |
| 166 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vje6bakl2i | ledger posted · 2026-12-04 11:57 PM ET |
| 167 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vjklmd5j2s | ledger posted · 2026-12-05 12:01 AM ET |
| 168 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vjqwmd6o2f | ledger posted · 2026-12-05 12:04 AM ET |
| 169 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vkvsbnlr2u | ledger posted · 2026-12-05 12:25 AM ET |
| 170 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vl3h4fhh2i | ledger posted · 2026-12-05 12:28 AM ET |
| 171 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vlax5k4y2b | ledger posted · 2026-12-05 12:31 AM ET |
| 172 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vlhah7xf2b | ledger posted · 2026-12-05 12:35 AM ET |
| 173 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vllsrd452b | ledger posted · 2026-12-05 12:37 AM ET |
| 174 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vltoygmy2c | ledger posted · 2026-12-05 12:42 AM ET |
| 175 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vlzyrikr2s | ledger posted · 2026-12-05 12:45 AM ET |
| 177 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vmq4rfr72i | ledger posted · 2026-12-05 12:57 AM ET |
| 178 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vmuog6ev2l | ledger posted · 2026-12-05 1:00 AM ET |
| 179 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vn2emqde2q | ledger posted · 2026-12-05 1:03 AM ET |
| 180 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vn753t7r2h | ledger posted · 2026-12-05 1:06 AM ET |
| 181 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vndhpcsa2g | ledger posted · 2026-12-05 1:08 AM ET |
| 182 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vnhtzo752b | ledger posted · 2026-12-05 1:11 AM ET |
| 183 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vnmk3u6i2f | ledger posted · 2026-12-05 1:13 AM ET |
| 184 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vnt37kyv2l | ledger posted · 2026-12-05 1:17 AM ET |
| 185 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vnyb5jsu2e | ledger posted · 2026-12-05 1:20 AM ET |
| 186 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3vo4y4udr2h | ledger posted · 2026-12-05 1:22 AM ET |
| 187 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3w2tlax242c | ledger posted · 2026-12-05 5:10 AM ET |
| 188 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3w4hed2rz2o | ledger posted · 2026-12-05 5:39 AM ET |
| 189 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3w4yphyjf2c | ledger posted · 2026-12-05 5:49 AM ET |
| 190 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3w65vq5nx2b | ledger posted · 2026-12-05 6:10 AM ET |
| 191 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3w72du6dk2i | ledger posted · 2026-12-05 6:25 AM ET |
| 192 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wmta3w6r2i | ledger posted · 2026-12-05 10:32 AM ET |
| 193 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wmyawol32b | ledger posted · 2026-12-05 10:35 AM ET |
| 194 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wnaiiq6x2e | ledger posted · 2026-12-05 10:39 AM ET |
| 195 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wngv7w2a2c | ledger posted · 2026-12-05 10:43 AM ET |
| 196 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wnlif47c2b | ledger posted · 2026-12-05 10:45 AM ET |
| 197 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wpv6stgq2d | ledger posted · 2026-12-05 11:27 AM ET |
| 198 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wnuqclni2h | ledger posted · 2026-12-05 10:51 AM ET |
| 199 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wo2nqruf2u | ledger posted · 2026-12-05 10:54 AM ET |
| 200 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wobwwr7d2s | ledger posted · 2026-12-05 10:58 AM ET |
| 201 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3woibeccs2q | ledger posted · 2026-12-05 11:01 AM ET |
| 202 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wonikcnl2s | ledger posted · 2026-12-05 11:04 AM ET |
| 203 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wotlnc232s | ledger posted · 2026-12-05 11:08 AM ET |
| 204 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3woztcwop2e | ledger posted · 2026-12-05 11:11 AM ET |
| 206 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wq23xleg2u | ledger posted · 2026-12-05 11:29 AM ET |
| 207 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wq7bddhp2l | ledger posted · 2026-12-05 11:32 AM ET |
| 208 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wqf3ksff2i | ledger posted · 2026-12-05 11:36 AM ET |
| 209 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wqknkuti2d | ledger posted · 2026-12-05 11:39 AM ET |
| 210 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wqpbm7kq2d | ledger posted · 2026-12-05 11:41 AM ET |
| 211 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wqubzkdh2l | ledger posted · 2026-12-05 11:44 AM ET |
| 212 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wqyrnz7u2s | ledger posted · 2026-12-05 11:46 AM ET |
| 213 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wr5ajwth2o | ledger posted · 2026-12-05 11:49 AM ET |
| 214 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wrcsfiv72l | ledger posted · 2026-12-05 11:52 AM ET |
| 215 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wrhssohk2h | ledger posted · 2026-12-05 11:55 AM ET |
| 216 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wrmhdffa2e | ledger posted · 2026-12-05 11:57 AM ET |
| 218 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wrtlg4wz2b | ledger posted · 2026-12-05 12:01 PM ET |
| 221 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3wrypoaal2u | ledger posted · 2026-12-05 12:04 PM ET |
| 224 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xp7y7rcv2b | ledger posted · 2026-12-05 8:47 PM ET |
| 226 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xpgpxn562g | ledger posted · 2026-12-05 8:51 PM ET |
| 227 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xplnkfb22o | ledger posted · 2026-12-05 8:54 PM ET |
| 228 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xprngtjo2s | ledger posted · 2026-12-05 8:57 PM ET |
| 229 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xpxfyh3f2c | ledger posted · 2026-12-05 9:00 PM ET |
| 230 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xq4oaiwb2q | ledger posted · 2026-12-05 9:03 PM ET |
| 232 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xqbdxx4i2b | ledger posted · 2026-12-05 9:06 PM ET |
| 233 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xqhommtm2i | ledger posted · 2026-12-05 9:10 PM ET |
| 234 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xqobf2d72l | ledger posted · 2026-12-05 9:13 PM ET |
| 235 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xqt7dp5m2i | ledger posted · 2026-12-05 9:16 PM ET |
| 236 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xqypyvkx2g | ledger posted · 2026-12-05 9:19 PM ET |
| 237 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xr5qhebc2u | ledger posted · 2026-12-05 9:22 PM ET |
| 238 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xrcizis22h | ledger posted · 2026-12-05 9:25 PM ET |
| 239 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xrhbwc7l2f | ledger posted · 2026-12-05 9:27 PM ET |
| 241 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xrlt7x6h2o | ledger posted · 2026-12-05 9:30 PM ET |
| 243 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xrqejleu2i | ledger posted · 2026-12-05 9:32 PM ET |
| 245 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xrwe6q672l | ledger posted · 2026-12-05 9:36 PM ET |
| 246 | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n3xs4g3nqf2i | ledger posted · 2026-12-05 9:39 PM ET |

## Threads — @pure_atheologist

- Memos posted: **151**
- Memo numbers: 1–15, 17–90, 92–98, 100–108, 110–118, 120–129, 132–140, 142–154, 156–158, 252, 254
- Series link: Profile: https://www.threads.com/@pure_atheologist (platforms.json).

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://www.threads.com/@pure_atheologist/post/DgKYDW5EV1E | ledger provenance |
| 2 | https://www.threads.com/@pure_atheologist/post/DgKYLjvERQk | ledger provenance |
| 3 | https://www.threads.com/@pure_atheologist/post/DgJXJiCEfqa | ledger provenance |
| 4 | https://www.threads.com/@pure_atheologist/post/DgJcnq2kX5K | ledger provenance |
| 5 | https://www.threads.com/@pure_atheologist/post/DgJc1bFETGR | ledger provenance |
| 6 | https://www.threads.com/@pure_atheologist/post/DgJdHgYkfzy | ledger provenance |
| 7 | https://www.threads.com/@pure_atheologist/post/DgJdZIpkbcC | ledger provenance |
| 8 | https://www.threads.com/@pure_atheologist/post/DgKADE5kSNn | ledger provenance |
| 9 | https://www.threads.com/@pure_atheologist/post/DgJdpLbkfKb | ledger provenance |
| 10 | https://www.threads.com/@pure_atheologist/post/DgJepmMEUIO | ledger provenance |
| 11 | https://www.threads.com/@pure_atheologist/post/DgJfkwAkY0X | ledger provenance |
| 12 | https://www.threads.com/@pure_atheologist/post/DgKA1fFkacc | ledger provenance |
| 13 | https://www.threads.com/@pure_atheologist/post/DgJd0scEaE_ | ledger provenance |
| 14 | https://www.threads.com/@pure_atheologist/post/DgKB4X4kaTR | ledger provenance |
| 15 | https://www.threads.com/@pure_atheologist/post/DgJguRvEcc9 | ledger provenance |
| 17 | https://www.threads.com/@pure_atheologist/post/DgKDMkWkQNt | ledger provenance |
| 18 | https://www.threads.com/@pure_atheologist/post/DgKESSqEWTr | ledger provenance |
| 19 | https://www.threads.com/@pure_atheologist/post/DgKFEwBET8y | ledger provenance |
| 20 | https://www.threads.com/@pure_atheologist/post/DgKF2XlkdNt | ledger provenance |
| 21 | https://www.threads.com/@pure_atheologist/post/DgKGzHPkVd8 | ledger provenance |
| 22 | https://www.threads.com/@pure_atheologist/post/DgKHw7jkfLF | ledger provenance |
| 23 | https://www.threads.com/@pure_atheologist/post/DgKKWFpERob | ledger provenance |
| 24 | https://www.threads.com/@pure_atheologist/post/DgKcAlFkc80 | ledger provenance |
| 25 | https://www.threads.com/@pure_atheologist/post/DgJh3o7kRH0 | ledger provenance |
| 26 | https://www.threads.com/@pure_atheologist/post/DgKLjwakfHW | ledger provenance |
| 27 | https://www.threads.com/@pure_atheologist/post/DgKMp3DkTqM | ledger provenance |
| 28 | https://www.threads.com/@pure_atheologist/post/DgJirzYkWFm | ledger provenance |
| 29 | https://www.threads.com/@pure_atheologist/post/DgJjn9VEftD | ledger provenance |
| 30 | https://www.threads.com/@pure_atheologist/post/DgJkvuQEUq9 | ledger provenance |
| 31 | https://www.threads.com/@pure_atheologist/post/DgJl0l3kZVw | ledger provenance |
| 32 | https://www.threads.com/@pure_atheologist/post/DgJnCdpkft7 | ledger provenance |
| 33 | https://www.threads.com/@pure_atheologist/post/DgKN8mCERig | ledger provenance |
| 34 | https://www.threads.com/@pure_atheologist/post/DgKOsIvkfHp | ledger provenance |
| 35 | https://www.threads.com/@pure_atheologist/post/DgJoZcGEW4u | ledger provenance |
| 36 | https://www.threads.com/@pure_atheologist/post/DgJqA8PkcLB | ledger provenance |
| 37 | https://www.threads.com/@pure_atheologist/post/DgKPf2TEToN | ledger provenance |
| 38 | https://www.threads.com/@pure_atheologist/post/DgJrWAZkXFR | ledger provenance |
| 39 | https://www.threads.com/@pure_atheologist/post/DgJ0oM5kei6 | ledger provenance |
| 40 | https://www.threads.com/@pure_atheologist/post/DgJ1YuekdmA | ledger provenance |
| 41 | https://www.threads.com/@pure_atheologist/post/DgJ2KMtEQJs | ledger provenance |
| 42 | https://www.threads.com/@pure_atheologist/post/DgKQYjSkRmh | ledger provenance |
| 43 | https://www.threads.com/@pure_atheologist/post/DgJ3FI3EWQB | ledger provenance |
| 44 | https://www.threads.com/@pure_atheologist/post/DgJ4AqLkRvC | ledger provenance |
| 45 | https://www.threads.com/@pure_atheologist/post/DgJ4y8Xkeat | ledger provenance |
| 46 | https://www.threads.com/@pure_atheologist/post/DgKRcc4EY4X | ledger provenance |
| 47 | https://www.threads.com/@pure_atheologist/post/DgKdCf_kUq- | ledger provenance |
| 48 | https://www.threads.com/@pure_atheologist/post/DgKSW8kEdZX | ledger provenance |
| 49 | https://www.threads.com/@pure_atheologist/post/DgKeDNNEe2m | ledger provenance |
| 50 | https://www.threads.com/@pure_atheologist/post/DgKTZhuEdFc | ledger provenance |
| 51 | https://www.threads.com/@pure_atheologist/post/DgKfEp4kX80 | ledger provenance |
| 52 | https://www.threads.com/@pure_atheologist/post/DgKggcpkZXY | ledger provenance |
| 53 | https://www.threads.com/@pure_atheologist/post/DgKYlTBkYzY | ledger provenance |
| 54 | https://www.threads.com/@pure_atheologist/post/DgJ6mavkVhL | ledger provenance |
| 55 | https://www.threads.com/@pure_atheologist/post/DgJ7oG4kei0 | ledger provenance |
| 56 | https://www.threads.com/@pure_atheologist/post/DgKUR1uEeHg | ledger provenance |
| 57 | https://www.threads.com/@pure_atheologist/post/DgJ8wKIEcdo | ledger provenance |
| 58 | https://www.threads.com/@pure_atheologist/post/DgJ9pZWkRK- | ledger provenance |
| 59 | https://www.threads.com/@pure_atheologist/post/DgJ-qAhEUJB | ledger provenance |
| 60 | https://www.threads.com/@pure_atheologist/post/DgJ_dkjEVHt | ledger provenance |
| 61 | https://www.threads.com/@pure_atheologist/post/DgKhm1yEQFe | ledger provenance |
| 62 | https://www.threads.com/@pure_atheologist/post/DgKVWrDEdXZ | ledger provenance |
| 63 | https://www.threads.com/@pure_atheologist/post/DgKis6OEaGf | ledger provenance |
| 64 | https://www.threads.com/@pure_atheologist/post/DgKWWe6Ebr7 | ledger provenance |
| 65 | https://www.threads.com/@pure_atheologist/post/DgKj8eUEdmB | ledger provenance |
| 66 | https://www.threads.com/@pure_atheologist/post/DgKl5uOEVk0 | ledger provenance |
| 67 | https://www.threads.com/@pure_atheologist/post/DgKv-KokSag | ledger provenance |
| 68 | https://www.threads.com/@pure_atheologist/post/DgKoMeIEZsE | ledger provenance |
| 69 | https://www.threads.com/@pure_atheologist/post/DgKwESPkdnI | ledger provenance |
| 70 | https://www.threads.com/@pure_atheologist/post/DgKw_NBkYPa | ledger provenance |
| 71 | https://www.threads.com/@pure_atheologist/post/DgKyAytkRX0 | ledger provenance |
| 72 | https://www.threads.com/@pure_atheologist/post/DgKpgowEZy5 | ledger provenance |
| 73 | https://www.threads.com/@pure_atheologist/post/DgKzDJMkSJW | ledger provenance |
| 74 | https://www.threads.com/@pure_atheologist/post/DgKqtwSkUu- | ledger provenance |
| 75 | https://www.threads.com/@pure_atheologist/post/DgK0O_-kS0O | ledger provenance |
| 76 | https://www.threads.com/@pure_atheologist/post/DgK1RQzEe_l | ledger provenance |
| 77 | https://www.threads.com/@pure_atheologist/post/DgK2X8dkUDV | ledger provenance |
| 78 | https://www.threads.com/@pure_atheologist/post/DgKs-wKEQz_ | ledger provenance |
| 79 | https://www.threads.com/@pure_atheologist/post/DgKvD2bESjm | ledger provenance |
| 80 | https://www.threads.com/@pure_atheologist/post/DgKuCimkbvp | ledger provenance |
| 81 | https://www.threads.com/@pure_atheologist/post/DgK3PHLEbh2 | ledger provenance |
| 82 | https://www.threads.com/@pure_atheologist/post/DgK4B9nkQrj | ledger provenance |
| 83 | https://www.threads.com/@pure_atheologist/post/DgK422tkW0q | ledger provenance |
| 84 | https://www.threads.com/@pure_atheologist/post/DgK5zTkEbym | ledger provenance |
| 85 | https://www.threads.com/@pure_atheologist/post/DgK6uZ1kT9- | ledger provenance |
| 86 | https://www.threads.com/@pure_atheologist/post/DgK7pRwEXso | ledger provenance |
| 87 | https://www.threads.com/@pure_atheologist/post/DgK8eSNEdAp | ledger provenance |
| 88 | https://www.threads.com/@pure_atheologist/post/DgK9UeIEQ7H | ledger provenance |
| 89 | https://www.threads.com/@pure_atheologist/post/DgK-cV9kQ3j | ledger provenance |
| 90 | https://www.threads.com/@pure_atheologist/post/DgK_XteEQxb | ledger provenance |
| 92 | https://www.threads.com/@pure_atheologist/post/DgLAmyeEc1U | ledger provenance |
| 93 | https://www.threads.com/@pure_atheologist/post/DgLBpQWkcGc | ledger provenance |
| 94 | https://www.threads.com/@pure_atheologist/post/DgLCuNMkVIm | ledger provenance |
| 95 | https://www.threads.com/@pure_atheologist/post/DgLDnu8kdOo | ledger provenance |
| 96 | https://www.threads.com/@pure_atheologist/post/DgLFNHikY-5 | ledger provenance |
| 97 | https://www.threads.com/@pure_atheologist/post/DgLIPu-ERxM | ledger provenance |
| 98 | https://www.threads.com/@pure_atheologist/post/DgLJBMpkfNM | ledger provenance |
| 100 | https://www.threads.com/@pure_atheologist/post/DgLKAKREXCS | ledger provenance |
| 101 | https://www.threads.com/@pure_atheologist/post/DgLK7bVEb8U | ledger provenance |
| 102 | https://www.threads.com/@pure_atheologist/post/DgLMOxnEWKm | ledger provenance |
| 103 | https://www.threads.com/@pure_atheologist/post/DgLM17pkb4L | ledger provenance |
| 104 | https://www.threads.com/@pure_atheologist/post/DgLN481ETNM | ledger provenance |
| 105 | https://www.threads.com/@pure_atheologist/post/DgLOnXGjxmS | ledger provenance |
| 106 | https://www.threads.com/@pure_atheologist/post/DgLPfW_EdWc | ledger provenance |
| 107 | https://www.threads.com/@pure_atheologist/post/DgLQPxhEX2d | ledger provenance |
| 108 | https://www.threads.com/@pure_atheologist/post/DgLTcMGEW6b | ledger provenance |
| 110 | https://www.threads.com/@pure_atheologist/post/DgL1jH-EQKU | ledger provenance |
| 111 | https://www.threads.com/@pure_atheologist/post/DgL2LdCESF5 | ledger provenance |
| 112 | https://www.threads.com/@pure_atheologist/post/DgL3M9lkbYp | ledger provenance |
| 113 | https://www.threads.com/@pure_atheologist/post/DgL4Lj6kd-_ | ledger provenance |
| 114 | https://www.threads.com/@pure_atheologist/post/DgL5JKpERdX | ledger provenance |
| 115 | https://www.threads.com/@pure_atheologist/post/DgL6Bc4EVR5 | ledger provenance |
| 116 | https://www.threads.com/@pure_atheologist/post/DgM6VYxkVQw | ledger provenance |
| 117 | https://www.threads.com/@pure_atheologist/post/DgM7c8fER5T | ledger provenance |
| 118 | https://www.threads.com/@pure_atheologist/post/DgM8aDzEVaW | ledger provenance |
| 120 | https://www.threads.com/@pure_atheologist/post/DgM-QlmEcTS | ledger provenance |
| 121 | https://www.threads.com/@pure_atheologist/post/DgM_VuckYI0 | ledger provenance |
| 122 | https://www.threads.com/@pure_atheologist/post/DgNAXcnkaaw | ledger provenance |
| 123 | https://www.threads.com/@pure_atheologist/post/DgNBBcNkUgd | ledger provenance |
| 124 | https://www.threads.com/@pure_atheologist/post/DgNCDbWkRWJ | ledger provenance |
| 125 | https://www.threads.com/@pure_atheologist/post/DgNDGdokRMM | ledger provenance |
| 126 | https://www.threads.com/@pure_atheologist/post/DgND-E-EXVb | ledger provenance |
| 127 | https://www.threads.com/@pure_atheologist/post/DgNE4vkET9P | ledger provenance |
| 128 | https://www.threads.com/@pure_atheologist/post/DgNF_tQkcNe | ledger provenance |
| 129 | https://www.threads.com/@pure_atheologist/post/DgNKpKClh9T | ledger provenance |
| 132 | https://www.threads.com/@pure_atheologist/post/DgNMdERkWX_ | ledger provenance |
| 133 | https://www.threads.com/@pure_atheologist/post/DgNNcIrka5v | ledger provenance |
| 134 | https://www.threads.com/@pure_atheologist/post/DgNQ9QmFvJ0 | ledger provenance |
| 135 | https://www.threads.com/@pure_atheologist/post/DgNTWR_kTlM | ledger provenance |
| 136 | https://www.threads.com/@pure_atheologist/post/DgNXzV5ER9c | ledger provenance |
| 137 | https://www.threads.com/@pure_atheologist/post/DgNb5O-EdXh | ledger provenance |
| 138 | https://www.threads.com/@pure_atheologist/post/DgNdvEkESG8 | ledger provenance |
| 139 | https://www.threads.com/@pure_atheologist/post/DgNgE6VEYge | ledger provenance |
| 140 | https://www.threads.com/@pure_atheologist/post/DgNhtGYEUde | ledger provenance |
| 142 | https://www.threads.com/@pure_atheologist/post/DgNscN9Fk1i | ledger provenance |
| 143 | https://www.threads.com/@pure_atheologist/post/DgNvAoikYkd | ledger provenance |
| 144 | https://www.threads.com/@pure_atheologist/post/DgNwc8-EZEi | ledger provenance |
| 145 | https://www.threads.com/@pure_atheologist/post/DgNyAcZkaN- | ledger provenance |
| 146 | https://www.threads.com/@pure_atheologist/post/DgNzgrbEWQv | ledger provenance |
| 147 | https://www.threads.com/@pure_atheologist/post/DgN1I47kSf5 | ledger provenance |
| 148 | https://www.threads.com/@pure_atheologist/post/DgN2J0GEcQM | ledger provenance · Thu Nov 26, 2:24 PM ET |
| 149 | https://www.threads.com/@pure_atheologist/post/DgN3cSKkZ1u | ledger provenance · Thu Nov 26, 2:36 PM ET |
| 150 | https://www.threads.com/@pure_atheologist/post/DgN4bKIkbvD | ledger provenance · Thu Nov 26, 2:43 PM ET |
| 151 | https://www.threads.com/@pure_atheologist/post/DgN5k9dEcqH | ledger provenance · Thu Nov 26, 2:55 PM ET |
| 152 | https://www.threads.com/@pure_atheologist/post/DgN6qEHkVD0 | ledger provenance · Thu Nov 26, 3:02 PM ET |
| 153 | https://www.threads.com/@pure_atheologist/post/DgN7xnIkfMz | ledger provenance · Thu Nov 26, 3:12 PM ET |
| 154 | https://www.threads.com/@pure_atheologist/post/DgN8rZrEVyT | ledger provenance · Thu Nov 26, 3:20 PM ET |
| 156 | https://www.threads.com/@pure_atheologist/post/DgN9mMAEYZT | ledger provenance · Thu Nov 26, 3:28 PM ET |
| 157 | https://www.threads.com/@pure_atheologist/post/DgN-lphEctl | ledger provenance · Thu Nov 26, 3:38 PM ET |
| 158 | https://www.threads.com/@pure_atheologist/post/DgN_4D2llf3 | ledger provenance · Thu Nov 26, 3:48 PM ET |
| 252 | https://www.threads.com/@pure_atheologist/post/DgLx-9XEYaK | ledger provenance |
| 254 | https://www.threads.com/@pure_atheologist/post/DgLxGGxEeFn | ledger provenance |

## Truth Social — @daidalos

- Memos posted: **105**
- Memo numbers: 1–15, 17–44, 107, 109–140, 142–154, 156–171
- Series link: Profile: https://truthsocial.com/@daidalos (platforms.json).

| Memo | URL | Recorded |
|---|---|---|
| 1 | https://truthsocial.com/@daidalos/posts/117674376104821672 | ledger provenance |
| 2 | https://truthsocial.com/@daidalos/posts/117674398884407653 | ledger provenance |
| 3 | https://truthsocial.com/@daidalos/posts/117674802363696568 | ledger provenance |
| 4 | https://truthsocial.com/@daidalos/posts/117674822236376588 | ledger provenance |
| 5 | https://truthsocial.com/@daidalos/posts/117674827391871645 | ledger provenance |
| 6 | https://truthsocial.com/@daidalos/posts/117674844000600750 | ledger provenance |
| 7 | https://truthsocial.com/@daidalos/posts/117674854296030696 | ledger provenance |
| 8 | https://truthsocial.com/@daidalos/posts/117678825293849142 | ledger provenance |
| 9 | https://truthsocial.com/@daidalos/posts/117674860272187196 | ledger provenance |
| 10 | https://truthsocial.com/@daidalos/posts/117674867772982465 | ledger provenance |
| 11 | https://truthsocial.com/@daidalos/posts/117674877863508106 | ledger provenance |
| 12 | https://truthsocial.com/@daidalos/posts/117678830280748726 | ledger provenance |
| 13 | https://truthsocial.com/@daidalos/posts/117674894004428619 | ledger provenance |
| 14 | https://truthsocial.com/@daidalos/posts/117678840438249612 | ledger provenance |
| 15 | https://truthsocial.com/@daidalos/posts/117674905992631286 | ledger provenance |
| 17 | https://truthsocial.com/@daidalos/posts/117678894852168657 | ledger provenance |
| 18 | https://truthsocial.com/@daidalos/posts/117678901165305900 | ledger provenance |
| 19 | https://truthsocial.com/@daidalos/posts/117678907077581104 | ledger provenance |
| 20 | https://truthsocial.com/@daidalos/posts/117678913211526046 | ledger provenance |
| 21 | https://truthsocial.com/@daidalos/posts/117678920847535465 | ledger provenance |
| 22 | https://truthsocial.com/@daidalos/posts/117678928091171056 | ledger provenance |
| 23 | https://truthsocial.com/@daidalos/posts/117678935901345395 | ledger provenance |
| 24 | https://truthsocial.com/@daidalos/posts/117678972553343485 | ledger provenance |
| 25 | https://truthsocial.com/@daidalos/posts/117678978086664764 | ledger provenance |
| 26 | https://truthsocial.com/@daidalos/posts/117678983235591963 | ledger provenance |
| 27 | https://truthsocial.com/@daidalos/posts/117679011594034233 | ledger provenance |
| 28 | https://truthsocial.com/@daidalos/posts/117679047288316909 | ledger provenance |
| 29 | https://truthsocial.com/@daidalos/posts/117679251180665991 | ledger provenance |
| 30 | https://truthsocial.com/@daidalos/posts/117679115079571981 | ledger provenance |
| 31 | https://truthsocial.com/@daidalos/posts/117679146481174373 | ledger provenance |
| 32 | https://truthsocial.com/@daidalos/posts/117679357726228558 | ledger provenance |
| 33 | https://truthsocial.com/@daidalos/posts/117679397687022339 | ledger provenance |
| 34 | https://truthsocial.com/@daidalos/posts/117679411645440686 | ledger provenance |
| 35 | https://truthsocial.com/@daidalos/posts/117679446549311281 | ledger provenance |
| 36 | https://truthsocial.com/@daidalos/posts/117679463769411408 | ledger provenance |
| 37 | https://truthsocial.com/@daidalos/posts/117679483692357601 | ledger provenance |
| 38 | https://truthsocial.com/@daidalos/posts/117679498809169590 | ledger provenance |
| 39 | https://truthsocial.com/@daidalos/posts/117679519272082597 | ledger provenance |
| 40 | https://truthsocial.com/@daidalos/posts/117679534276062630 | ledger provenance |
| 41 | https://truthsocial.com/@daidalos/posts/117679549491190313 | ledger provenance |
| 42 | https://truthsocial.com/@daidalos/posts/117679563072067377 | ledger provenance |
| 43 | https://truthsocial.com/@daidalos/posts/117679602098374381 | ledger provenance |
| 44 | https://truthsocial.com/@daidalos/posts/117679641853736813 | ledger provenance |
| 107 | https://truthsocial.com/@daidalos/posts/117678814735426292 | ledger provenance |
| 109 | https://truthsocial.com/@daidalos/posts/117731353622551694 | ledger posted · 2026-12-04 9:31 PM ET |
| 110 | https://truthsocial.com/@daidalos/posts/117731440803083447 | ledger posted · 2026-12-04 9:54 PM ET |
| 111 | https://truthsocial.com/@daidalos/posts/117731469443873964 | ledger posted · 2026-12-04 10:02 PM ET |
| 112 | https://truthsocial.com/@daidalos/posts/117731493102984183 | ledger posted · 2026-12-04 10:08 PM ET |
| 113 | https://truthsocial.com/@daidalos/posts/117731515822341596 | ledger posted · 2026-12-04 10:14 PM ET |
| 114 | https://truthsocial.com/@daidalos/posts/117731538631730192 | ledger posted · 2026-12-04 10:19 PM ET |
| 115 | https://truthsocial.com/@daidalos/posts/117731565688188553 | ledger posted · 2026-12-04 10:26 PM ET |
| 116 | https://truthsocial.com/@daidalos/posts/117682359207071233 | ledger provenance |
| 117 | https://truthsocial.com/@daidalos/posts/117682367532590206 | ledger provenance |
| 118 | https://truthsocial.com/@daidalos/posts/117682376878942129 | ledger provenance |
| 119 | https://truthsocial.com/@daidalos/posts/117682384713929884 | ledger provenance |
| 120 | https://truthsocial.com/@daidalos/posts/117682395683721774 | ledger provenance |
| 121 | https://truthsocial.com/@daidalos/posts/117682405271783892 | ledger provenance |
| 122 | https://truthsocial.com/@daidalos/posts/117682412531244922 | ledger provenance |
| 123 | https://truthsocial.com/@daidalos/posts/117682421032268660 | ledger provenance |
| 124 | https://truthsocial.com/@daidalos/posts/117682428939981866 | ledger provenance |
| 125 | https://truthsocial.com/@daidalos/posts/117682437494241264 | ledger provenance |
| 126 | https://truthsocial.com/@daidalos/posts/117682679288335897 | ledger provenance |
| 127 | https://truthsocial.com/@daidalos/posts/117682687406593608 | ledger provenance |
| 128 | https://truthsocial.com/@daidalos/posts/117682695923194352 | ledger provenance |
| 129 | https://truthsocial.com/@daidalos/posts/117682704938190725 | ledger provenance |
| 130 | https://truthsocial.com/@daidalos/posts/117682715278137079 | ledger provenance |
| 131 | https://truthsocial.com/@daidalos/posts/117682724624371067 | ledger provenance |
| 132 | https://truthsocial.com/@daidalos/posts/117682991121165544 | ledger provenance |
| 133 | https://truthsocial.com/@daidalos/posts/117683013382212308 | ledger provenance |
| 134 | https://truthsocial.com/@daidalos/posts/117683126852727241 | ledger provenance |
| 135 | https://truthsocial.com/@daidalos/posts/117683294283324033 | ledger provenance |
| 136 | https://truthsocial.com/@daidalos/posts/117683456089247143 | ledger provenance |
| 137 | https://truthsocial.com/@daidalos/posts/117683517449937931 | ledger provenance |
| 138 | https://truthsocial.com/@daidalos/posts/117683599531599210 | ledger provenance |
| 139 | https://truthsocial.com/@daidalos/posts/117683657135456304 | ledger provenance |
| 140 | https://truthsocial.com/@daidalos/posts/117684021960049433 | ledger provenance |
| 142 | https://truthsocial.com/@daidalos/posts/117684078577909234 | ledger provenance |
| 143 | https://truthsocial.com/@daidalos/posts/117684137351798375 | ledger provenance |
| 144 | https://truthsocial.com/@daidalos/posts/117684192339014554 | ledger provenance |
| 145 | https://truthsocial.com/@daidalos/posts/117684236493519003 | ledger provenance |
| 146 | https://truthsocial.com/@daidalos/posts/117684290747966059 | ledger provenance |
| 147 | https://truthsocial.com/@daidalos/posts/117684342566389824 | ledger provenance |
| 148 | https://truthsocial.com/@daidalos/posts/117684387366540722 | ledger provenance · Thu Nov 26, 2:28 PM ET |
| 149 | https://truthsocial.com/@daidalos/posts/117684429497439976 | ledger provenance · Thu Nov 26, 2:38 PM ET |
| 150 | https://truthsocial.com/@daidalos/posts/117684461526127988 | ledger provenance · Thu Nov 26, 2:47 PM ET |
| 151 | https://truthsocial.com/@daidalos/posts/117684504588665190 | ledger provenance · Thu Nov 26, 2:58 PM ET |
| 152 | https://truthsocial.com/@daidalos/posts/117684540905144125 | ledger provenance · Thu Nov 26, 3:07 PM ET |
| 153 | https://truthsocial.com/@daidalos/posts/117684573188963959 | ledger provenance · Thu Nov 26, 3:15 PM ET |
| 154 | https://truthsocial.com/@daidalos/posts/117684607315180630 | ledger provenance · Thu Nov 26, 3:24 PM ET |
| 156 | https://truthsocial.com/@daidalos/posts/117684642359840137 | ledger provenance · Thu Nov 26, 3:32 PM ET |
| 157 | https://truthsocial.com/@daidalos/posts/117684675699577004 | ledger provenance · Thu Nov 26, 3:41 PM ET |
| 158 | https://truthsocial.com/@daidalos/posts/117684714060338536 | ledger provenance · Thu Nov 26, 3:51 PM ET |
| 159 | https://truthsocial.com/@daidalos/posts/117732046207534072 | ledger posted · 2026-12-05 12:29 AM ET |
| 160 | https://truthsocial.com/@daidalos/posts/117732066672898901 | ledger posted · 2026-12-05 12:34 AM ET |
| 161 | https://truthsocial.com/@daidalos/posts/117732089753680129 | ledger posted · 2026-12-05 12:39 AM ET |
| 162 | https://truthsocial.com/@daidalos/posts/117732115946356615 | ledger posted · 2026-12-05 12:46 AM ET |
| 163 | https://truthsocial.com/@daidalos/posts/117732140624064024 | ledger posted · 2026-12-05 12:53 AM ET |
| 164 | https://truthsocial.com/@daidalos/posts/117732896252214103 | ledger posted · 2026-12-05 4:04 AM ET |
| 165 | https://truthsocial.com/@daidalos/posts/117732964102942517 | ledger posted · 2026-12-05 4:22 AM ET |
| 166 | https://truthsocial.com/@daidalos/posts/117733000055307890 | ledger posted · 2026-12-05 4:31 AM ET |
| 167 | https://truthsocial.com/@daidalos/posts/117733131478647537 | ledger posted · 2026-12-05 5:05 AM ET |
| 168 | https://truthsocial.com/@daidalos/posts/117733189697193604 | ledger posted · 2026-12-05 5:19 AM ET |
| 169 | https://truthsocial.com/@daidalos/posts/117733279848541039 | ledger posted · 2026-12-05 5:42 AM ET |
| 170 | https://truthsocial.com/@daidalos/posts/117733333618181287 | ledger posted · 2026-12-05 5:56 AM ET |
| 171 | https://truthsocial.com/@daidalos/posts/117733422315125142 | ledger posted · 2026-12-05 6:19 AM ET |

## YouTube podcast — Edgar's Life playlist

- Playlist: https://www.youtube.com/playlist?list=PLRFPerr2wmFQ
- Per MASTER-TASK-LIST.md (Dec 11 checkpoint): the Podcasts tab lists 155 episodes; memo 159 was added at 8:47 AM ET from its existing regular video, bringing the playlist to 157 entries (ledger `playlist_membership_verified`). Per-episode playlist membership for the other videos is not listed row by row in the ledger.
- Edgar (Dec 11, 9:53 AM ET): existing YouTube videos count as the podcast episodes; no second full-length copies.

