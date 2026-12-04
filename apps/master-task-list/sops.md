# SOPs

Standing procedures referenced by the master task list (updated 2026-12-03 9:34 PM ET). Files marked "repo root" live at the root of `de0la0cruz/GbotAR0`; this app summarizes and links them and does not copy them.

1. **SOP-Parallelism** — `SOP-Parallelism.md (repo root)`
   When work may run concurrently: disjoint target paths, different hosts, read-only vs write-safe. Real cap 4-6 active workstreams.
2. **SOP-Sequentialism** — `SOP-Sequentialism.md (repo root)`
   When work must run in order: same path written, verification gate between steps, delete-after-upload dependency. Gate every handoff.
3. **SOP-WorkStealing** — `SOP-WorkStealing.md (repo root)`
   Idle agents may steal tail tasks after verifying target-path disjointness; never exceeds the 4-6 cap.
4. **SOP-Four-Host-Maximization** — `SOP-Four-Host-Maximization.md (repo root)`
   Use Studio, Mini, Air and box together as one mirrored GbotAR0 folder; canonical = Studio + box; mirrors read-mostly.
5. **SOP-GitArchitecture** — `SOP-GitArchitecture.md (repo root)`
   GbotAR0 and AGNG2 are separate repos; clean linear history, no force-push; secret scan before every commit; GbotAR0-only minimum-scope PATs; halt git writes if Mini has under 1 GiB free.
6. **SOP-NativeMCP-BrowserFallback** — `SOP-NativeMCP-BrowserFallback.md (repo root)`
   Native MCP/app first, signed-in Chrome/Safari fallback second, ask Edgar third; log the route used in the task receipt.
7. **70 GB Google Drive offload budget** — `GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md §0`
   All Drive landings fit 70 GB; confirm headroom after each large upload; no source deletion until Drive verification.
8. **5 GB Mac Mini free-disk floor** — `SOP-GitArchitecture.md + archive §0`
   Keep at least 5 GB free on the Mini; halt git writes under 1 GiB; tiny text/JSON only on the Mini until cleaned.
9. **8-platform sequential social posting and rundown** — `apps/social-posting/README.md`
   Post across platforms sequentially with a receipt per platform; AGNG posts publish only as videos; posting needs explicit approval.
10. **Voice-call live transcript and recap** — `apps/voice-live-transcript/README.md`
   Stream user and assistant deltas live; saved call files ingest at call end; recap posted to chat after the call ends.
11. **ElevenLabs Chrome narration v1** — `SOP-ElevenLabs-Voice-Standard.md (repo root)`
   WRITE_FORWARD v1 details in docs/NARRATION_POLICY.v1.md; required voice/model/language/script/audio hash, consent/disclosure and quota metadata; no API, silent fallback or rerender of approved assets.
12. **SOP-EdgarAIAppsWebsite-ModusOperandi** — `SOP-EdgarAIAppsWebsite-ModusOperandi.md (repo root)`
   Website modus operandi v2: DO topology with group facets, projection-only views, authoritative registry bundle, heartbeat resume stamp, one domain (edgaraiapps.com), one folder, Access next, iCloud account deploy target, tests before deploy.

_Part of the [Master Task List](MASTER-TASK-LIST.md)._
13. **Canonical locations for Edgar's AI Applications** — `docs/sops/SOP-CANONICAL-APP-LOCATIONS.md`
   One exact path per host plus iCloud. Every agent (GbotAR0, GbotE1, GbotS1) measures the same paths and the same 53-app manifest. The name Edgar's AI Apps is pending Edgar's word; any merge is a copy-in with zero deletions.

