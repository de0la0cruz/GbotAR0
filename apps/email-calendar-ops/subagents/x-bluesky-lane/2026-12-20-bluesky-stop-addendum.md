# Addendum — Bluesky STOP file copies found on the box — 2026-12-20

Child 3 `x-bluesky-lane` · written ~10:33 AM ET · read-only finding · supplements `staging-runbook-2026-12-20.md` §5 item B1 (nothing in earlier files changed).

A late file search found `STOP_bluesky` still present in box copies of the posting apps' control folders. No `cleared-STOP_bluesky-*` file exists beside them, while X, Threads, Facebook, Truth Social and Instagram @edgar.dela.cruz each have a `cleared-STOP_*` file there.

| Path | Bytes | Content |
|---|---|---|
| `/workspace/edgars-ai-applications/apps/03-extraneous-desktop-and-icloud-apps/agng-posting/state/control/STOP_bluesky` | 48 | "Bluesky rate-limited until tonight (8:20 AM ET)" |
| `/workspace/gar72-voice-memo-bot/src/studio/state/control/STOP_bluesky` | 48 | same |
| `/workspace/voice-memo-posts/mini_results/studio_STOP_bluesky` | 48 | same |
| `/workspace/voice-memo-posts/mini_results/studio_agng_STOP_bluesky` | 48 | same |

- These are box copies (file mtimes are the Dec 19 mirror time), so the live state on the Studio/Mini was not checked.
- Together with the Dec 11 open decision ("Clear the Bluesky STOP file, or keep it?") and GbotV1's Dec 17 log, the Bluesky STOP stays **BLOCKED until Edgar rules**. Nothing was cleared, moved or archived.
- X: `cleared-STOP_x-1019` present; no `STOP_x` found.
