# SOP-GitTreeArchitecture (Effective 2026-12-02, America/Detroit)

**Authority.** Standing instruction from Edgar de la Cruz, relayed 2026-12-02 9:38 AM ET. Companions: SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-GitArchitecture, SOP-Four-Host-Maximization, SOP-NativeMCP-BrowserFallback. Newest dated entry wins. Operating mode: write-forward only, zero deletions on any host until verified. `SOP-GitArchitecture` (strict rhizomic separation from AGNG2, no raw secrets, no merged history) is binding on everything below.

## 1. Allocation Rules (Dec 2, 2026)

1. **Main agents are always Active and visible.** Each chat's main agent is marked Active in its chat with its own visible task list, plus its active lanes, idle capacity, and SOP-WorkStealing availability:
   - `GbotQ1 · Queue Manager` (`#7 Porygon2`)
   - `GbotAR0 · Agentastic Relay` (`#6 Togetic`)
   - `GbotS1 · Status Monitor` (`#8 Elekid`)
2. **Main-agent-first.** Before any work is delegated to other agents, the main agent of each chat does that work itself first.
3. **Four universal sub-agents.** Extraneous work that backlogs a main agent routes to four shared universal sub-agents that serve across all chats and are not tied to any one chat.
4. **Global cross-chat maximal allocation.** All incoming tasks from every chat are allocated across the maximal allowed pool: the enforced cap of **4–6 concurrent workstreams**, with **45** as the aspirational pool. Allocation never bypasses single-writer sequencing, verification gates, or the Drive quota.

## 2. Every Git Tree & Connection (8 distinct trees/apps)

| # | Tree / app | Own git tree | Connection |
|---|---|---|---|
| 1 | `GbotAR0` | yes (hub, `de0la0cruz/GbotAR0`) | Parent reference-and-instruction playable app. |
| 2 | `GbotQ1` | yes, under `GbotAR0` | Linked to `GbotAR0` (this app: `apps/gbotq1-queue-manager/`). |
| 3 | `GbotS1` | yes, under `GbotAR0` | Linked to `GbotAR0`. |
| 4 | `Fotos - Fam` (Photos Fam) | yes, on all hosts | Quality-checked for size, then quarantined and moved to Google Drive, or zipped if Drive has no space. Starts only after `GbotAR0` finishes its current Gallery Drive task (Lane A / GAR-37), because it shares the 70 GB Drive budget. |
| 5 | `Latest in AI` | yes, plus its own application | The application is linked to and inside the `GbotAR0` playable app, on all hosts. |
| 6 | `AGNG2 Maintainer` | yes | Bound to `GbotAR0`. |
| 7 | `REGEX` | yes | Bound to `GbotAR0`. |
| 8 | `pornotheologist` | yes | Bound to `GbotAR0`. |

**Rhizomic connection.** All trees connect rhizomically to `AGNG2` (on Mac Studio and iCloud) by external link/manifest only, per `SOP-GitArchitecture`: zero merged history, no vendored AGNG2 files, no shared working directory or `.git`, no symlink between working trees. The 32 leaked tokens and 62 private keys stay inside AGNG2 and are never touched, referenced, or rotated from any of these trees. Counts only may be documented.

## 3. Operating SOP & Host Topology

1. **Real-time connection.** All git trees and apps are connected in real time. Anything with a git tree gets an autonomous, AI-playable app (Ollama-style) inside whatever reference it connects to.
2. **Hosts.**
   - **Ollama runs on the Linux box.**
   - Independent apps live canonically on **Mac Studio** and the **Linux box**, and are mirrored to **Mac Mini** and **MacBook Air**. Mirrors are read-mostly; edit canonical.
   - Mac Mini is below its 5 GB free-disk floor: never stage or buffer there; check `df -h` before any git write.
3. **Sequencing.**
   - `SOP-Sequentialism` governs shared paths and repos, and Drive-quota gates (for example `Fotos - Fam` waits behind Lane A).
   - `SOP-Parallelism` governs work on disjoint hosts and paths.
   - `SOP-WorkStealing` governs idle lanes (log task, source agent, destination agent).
   - **Zero deletions on any host until verified** and approved.
4. **Git hygiene.** One git writer per repo at a time; check for `.git/index.lock` before any write; stage by explicit path; no force-push; secret-pattern scan clean before commit; no media in git.

---

*End of SOP-GitTreeArchitecture. Effective 2026-12-02.*
