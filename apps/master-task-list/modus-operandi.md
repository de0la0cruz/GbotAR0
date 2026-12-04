# Modus Operandi

Standing operating style for GbotAR0 (updated 2026-12-04T00:59:21.472Z). Newest dated instruction wins. Source: standing-instruction archive, SOP files, live-call instructions of Dec 2, 2026.

1. **Write-forward only, no undo.** Move forward; never destroy the path behind. No overwrites of unrelated files; changes append. _(source: archive §0, SOP-Parallelism)_
2. **Zero deletions until verified and approved.** Nothing is deleted until the forward copy is verified and Edgar explicitly approves cleanup. Originals stay until proof lands. _(source: archive preamble)_
3. **Four-host topology and maximization.** Studio (heavy, canonical), Mini (source/live, tight disk), Air (light), Linux box (coordination, canonical for cloud). Use all four; no host idles; one writer per path. _(source: SOP-Four-Host-Maximization)_
4. **Per-prompt governance.** Every prompt or significant action updates the git tree, master task list, SOPs and modus operandi; commit by explicit path; push without force after verification. _(source: QUEUE_STATE.md, SOP-GitArchitecture)_
5. **Rhizomic separation of GbotAR0 and AGNG2.** Separate repos, histories and working dirs; AGNG2 referenced by URL/path only (EXTERNAL-REPOS.md). AGNG2 quarantined secrets (32 tokens / 62 keys, counts only) never touched from GbotAR0. _(source: SOP-GitArchitecture)_
6. **Native MCP first, browser fallback.** Route to a host with a native app/MCP; otherwise Chrome/Safari on the signed-in host; otherwise ask Edgar. Never bypass sign-in or copy session tokens. _(source: SOP-NativeMCP-BrowserFallback)_
7. **Zero fabrication.** Never invent GREEN or LIVE. Report only observed counts, hashes and statuses; say what was not verified. _(source: archive preamble ("proof, not vibes"))_
8. **Real concurrency cap.** 4-6 active workstreams; 45 is aspirational; 1,000 is not possible. Parallel only on disjoint paths/hosts/read-only work; sequential for shared paths and verification gates. _(source: SOP-Parallelism, SOP-Sequentialism)_
9. **Approval gates for outward actions.** Posting, purchases, payments, public repos, chain writes and deletions need Edgar explicit approval. Proposals are emitted instead. _(source: SOP-NativeMCP-BrowserFallback, live-call instructions Dec 2)_
10. **Isolation of rooms.** AI activity (ai-activity/) and Edgar messages (edgar-messages/) are stored separately; no secrets or verbatim private text in the repo. _(source: live-call instruction Dec 2 7:22 PM ET)_
11. **Double-ledger Cosmos recording.** Every action in and out is two linked entries (action + documentation) sharing one actionId; written only after Edgar approval. _(source: live-call instruction Dec 2 7:26 PM ET)_
12. **ElevenLabs Chrome narration v1.** All new video/podcast narration uses natural synthetic ElevenLabs voices through Chrome; French/English as requested, both female and male for duets. Creator tier user-reported pending UI verification; quota unknown. No local/unapproved substitution or API engine. Preserve approved cuts (French Anna + Richie), browser ownership and existing publication evidence. Record production metadata and distinguish specification from generation; local guidance does not prove remote adoption. _(source: Owner 2026-12-03; docs/NARRATION_POLICY.v1.md)_
13. **ElevenLabs Creator evidence update.** Creator is VERIFIED_UI based on owner direct UI observation, not sidecar browser inspection. Approximately 2026-12-04T00:55Z: total 131000, remaining 121721 credits; snapshot requires refresh before each generation. No new terms/signup, generation, credit use, upgrade, API or clone in the reported sign-in. Remote host adoption stays unverified until trusted transport and exact bytes verify. _(source: Owner direct UI report; docs/narration-account-observation.20261204T0055Z.json)_

_Part of the [Master Task List](MASTER-TASK-LIST.md)._

## ElevenLabs Creator Voice Standard (2026-12-03)
- **Provider & Tier:** ElevenLabs AI (**Creator** subscription), operated through **Chrome**.
- **Voices:** Female or male voices in **French** or **English**, as specified per video or podcast episode.
- **Scope:** Applies to all videos and podcasts moving forward across all `GbotAR0` apps, sub-apps, standalone bot repos, and all 4 hosts (Studio, Mini, Air, box).
- **Canonical SOP:** `SOP-ElevenLabs-Voice-Standard.md` and `00-Olympus/sops/SOP-ElevenLabs-Voice-Standard.md`.

