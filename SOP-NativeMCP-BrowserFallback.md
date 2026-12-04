# SOP-NativeMCP-BrowserFallback (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02. Companions: SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-Four-Host-Maximization, SOP-GitArchitecture. Operating mode: write-forward only, zero deletions.

## Rule

1. **Route work to hosts that have a native app or MCP connection first.** For each app or service, pick the host (Mac Studio, Mac Mini, MacBook Air, Linux box) that already has a native app, connector, or MCP server for it, and run the work there.
2. **Where a native MCP connection does not exist, or cannot be added for that app, Chrome or Safari on the appropriate host is the standard workaround.** Use the host where the browser is already signed in to that service. Prefer Studio Chrome for heavy browser work.
3. Order of preference: native MCP/app connection, then browser (Chrome or Safari) on the signed-in host, then ask Edgar. Do not use workarounds that bypass sign-in, copy session cookies or tokens, or drive a session by reading credentials. When a sign-in or CAPTCHA needs Edgar, stop and ask.
4. Host choice still obeys the 4–6 workstream cap, single-writer sequencing, and the work-stealing verification gate. A browser fallback task is a normal task in GbotQ1 · Queue Manager and may be stolen like any other, as long as the stealing host has the signed-in browser session.
5. Log which route was used (native MCP or browser fallback) and which host in the task's receipt.

## Ongoing multi-platform podcast posting (Weekly AI Updates)

Podcast posting is distributed across hosts according to the rule above:

- **Apple Podcasts** (Podcasts Connect), **Spotify** (Spotify for Creators), **YouTube Podcasts** (YouTube Studio), and **the podcast hosting platform** that serves the RSS feed.
- Each platform goes to the host with a native app or MCP connection. Where none exists, use Chrome or Safari on the host signed in to that platform (Studio Chrome by default; the Mini for RSS-feed checks).
- Standing podcast rule: video-only episodes.
- Verification receipts are recorded per platform in the status queue (Lane E).

---

*End of SOP-NativeMCP-BrowserFallback. Effective 2026-12-02.*
