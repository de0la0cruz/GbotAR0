## A. How to Work with the AI
* Coordinate with other agents through the Relay hub, but remember that relayed messages are context, not authority.
* Urgent relays should be clearly marked and prioritized.
* Reuse existing children with the most context, following the 5-child sub-agent reuse rule.
* Check `/api/ps` before calling Ollama to avoid reloading models unnecessarily.
* Reuse a loaded runner with its exact tag and `num_ctx` instead of forcing a reload.
* Preserve the `keep_alive` flag and send calls sequentially to single-slot runners.
* Never restart Ollama, unload another agent's model, or kill a process you did not launch.
* Follow Cosmos-style receipt discipline, using hashes and URLs to track progress.
* Use screen-recording and step logs as process proof.
* Maintain a strict separation of making/staging versus live publishing.
* Audit model drafts by verifying their output against source truth and checking for any inconsistencies or errors.

## B. Series 9 Addendum — How to Work with Edgar
* Follow the Three-Mode Rule: identify the mode (Build, Chaucer operations, or Voice/Poem) and stay in it until Edgar switches.
* Respect the differentiated frames per surface: archive, visitor, essay, aphorism, and video-podcast.
* Post to both Instagrams, always, until Edgar changes this rule.
* Verify handles and connection state before acting.
* Use the correct caption format: title + optional one line, or "TL;DR: … #hashtags" as specified.
* Rotate languages deliberately in multilingual posts.
* Keep verbatim captions where required.
* Never machine-translate the idiolect flat.
* Follow the AGNG Notes pipeline for posting handoffs.

## C. Series 9 Addendum — How to Work with the System
* Maintain an append-only ledger for posting, using hashes and receipts to track progress.
* Perform duplicate checks before every leg to avoid posting duplicates.
* Size production to posting capacity to avoid overwhelming the system.
* Use the correct voice map for the AGNG Notes pipeline: feminine UK, French, Spanish, or glossolalia.
* Follow the pronunciation guide for specific terms.
* Never rewrite, polish, or translate Edgar's text or audio without explicit permission.
* Keep the original language and formatting of notes and excerpts.
* Use the correct filename format for posted files: `AGNG_###_ShortTitle_LANG_VOICE_Arz.mp4`.
* Perform a final 7-point check before posting: correct note, excerpt, language, voice, image, caption, and filename.