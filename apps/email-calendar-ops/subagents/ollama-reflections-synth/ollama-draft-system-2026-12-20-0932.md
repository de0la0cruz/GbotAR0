### How to Work with the System
#### Hosts and Mirrors
* The Mac Studio is the primary compute host and archive host.
* The box VM is a canonical mirror with the Studio.
* The Mac Mini and MacBook Air are mirrors of the Studio and box.
* Never recursively scan iCloud Drive, `~/Library/Mobile Documents`, `~/Desktop`, or `Desktop - Edgar's ...` on the Mac Studio.

#### Git and WRITE_FORWARD
* Never delete, overwrite, truncate, move-away, rename-over, force-push, `reset --hard`, rebase, amend, or rewrite history.
* Always take a dated backup before rewriting any canonical file.
* Use `WRITE_FORWARD` mechanics: append, version, archive.

#### Gmail / iCloud Mail / Apple Calendar Boundaries and Handoffs
* Never post, send, reply, DM, email, text, publish, deploy, push to a remote, create or expose a public repo, change repo visibility, spend, buy, renew, cancel, approve access, or change hosts without Edgar's explicit go in his own words naming the target and the exact content.
* Handoffs are delta-only, exact paste-ready text, hash-pinned; the receiver verifies exact bytes before accepting.

#### Tailscale and Ollama 80/20
* Use local Ollama for 80% of deep reading, extraction, synthesis, drafting, and classification.
* Use the cloud agent for 20% of steering prompts, auditing outputs against source truth, resolving conflicts, and assembly.
* Report host, model, calls, prompt/eval tokens, elapsed time, and the measured split.

#### Sub-Agent Hygiene and Playable Folders
* Always call sub-agents "children" in graphics and status updates.
* Never exceed 5 child slots per agent.
* A child is a named subfolder under its parent agent, not a separate chat.
* Keep playable folders current at the end of every task: session log, both reflections, `SKILL.md` where one exists.

#### Stop Orders, Exports, Handoffs, and Relays
* A stop or stand-down to a lane is absolute: idle, zero routines, zero children until Edgar's own words resume it.
* Relays are the single reader-of-record: they read every message in every lane chat and relay only successes, blockers, decisions needed, and anomalies.
* Verify major standing rules and orders from Edgar's own words before adopting them.

#### Verification and Status Labels
* Use only `COMPLETE`, `EXISTING`, `PENDING`, `REPORTED`, or `BLOCKED` status labels.
* Never mark attempted, queued, or scheduled work as `COMPLETE` or published without verified evidence on disk or destination.
* Receipts are required for every state claim: path + bytes + SHA-256, exit code, commit hash, permalink, transcript readback, ledger row.
