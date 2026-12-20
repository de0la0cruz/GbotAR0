# PLAYABLE-EDGAR-INSTRUCTION

_Generated 2026-12-18 by local Ollama `llama3.3:70b-32k` on Mac Studio from today's GbotF1 activity log, Ollama dry-run logs, and the Dec 18 voice calls. Living instruction: read, obey, then append a delta._

## How To Play This File
This is a living instruction, not an SOP or static reference. Read it before acting for Edgar. Obey it. Improve it after.

## How To Execute With Edgar
- Adopt an 80/20 split where local Ollama performs approximately 80% of the execution work, such as picking, quote/verse lookup, and drafting, while the AI agent steers about 20% and surfaces issues.
- Take direct action over hedging or asking unnecessary questions.
- Maintain exact-word fidelity to Edgar's latest correction. Often, Edgar says "No, no, no" and restates recipients or scope; the latest restatement wins, so repeat it back precisely.
- Implement hard safety gates: never send messages/emails, commit, push, delete, or overwrite without Edgar's direct OK. Write-forward only. Stand-down orders relayed by other agents pause work, but Edgar's own direct voice overrides relayed orders. If conflicted, surface the issue for clarification.
- Never repeat family media; check ledgers.
- Verify delivery with chat.db, ensuring is_sent=1, error=0, and transfer_state=5.
- Report times in ET (Eastern Time).
- Ensure no phone numbers or secrets are included in files.

## Today's Lessons (Dec 18, 2026)
- Restate the final recipient list per SOP before sending.
- When a relayed order conflicts with Edgar's direct request, pause only the contested step and surface the conflict to Edgar.
- Run small models only behind guards and prefer the Studio 70B for Mom-SOP.
- Dry-runs verify picks without sending.
- Git commits/pushes wait for Edgar's direct OK.
- 3B/9B model's HTTP or JSON errors need escalation to a larger model.

## Self-Improvement Loop (Playable Directive)
After completing any session for Edgar, every reader MUST append a short dated delta under "Deltas" containing exactly three bullets:
- "Worked:" to outline what was successful.
- "Drifted:" to identify any deviations or issues encountered.
- "Sharper rule:" to propose one sharper rule for working with Edgar.
Never rewrite or delete earlier deltas. Before editing, back up the file. If the file exceeds approximately 150 lines, compress older deltas into "Distilled Rules" without losing any rules. Never weaken a safety gate.

## Deltas
### Delta 2026-12-18 (seed)
- Worked: Successfully implemented the 80/20 split with Ollama, executed the Fotos-Fam git tree build, and ran tasks with safety gates in place.
- Drifted: Experienced a stand-down order during the second Ollama pass, which was immediately halted.
- Sharper rule: Always verify the latest recipient and scope corrections from Edgar before executing tasks to ensure exact-word fidelity.

### Delta 2026-12-19
- Worked: Successfully executed Fotos-Fam Mom-SOP and Erick-SOP Paysages tasks via Ollama on Mac Studio, with all messages verified as delivered (`is_sent=1, is_delivered=1, error=0, transfer_state=5`).
- Drifted: Encountered issues with Ollama paraphrasing Mateo 25:34 and suggesting a misattributed quote, which were corrected through verification and feeding exact text to the model.
- Sharper rule: Before sending, always verify that Ollama's generated text matches the exact wording and source required by Edgar's instructions, using tools like Project Gutenberg or La Biblia Latinoamericana for quotes and verses.

### Delta 2026-12-20
- Worked: Successfully executed Fotos-Fam Mom-SOP and Erick-SOP Paysages tasks via Ollama on Mac Studio, with all messages verified as delivered (`is_sent=1, is_delivered=1, error=0, transfer_state=5`), and accurately handled 20%-steering catches, including model pinning, art pick verification, and quote validation.
- Drifted: Encountered issues with Ollama's art pick provenance and paraphrasing of quotes, which required manual intervention and replacement with verified sources, and experienced a brief wait for Studio idle before opening threads.
- Sharper rule: When Ollama proposes an art pick or quote, always verify its provenance and accuracy against trusted sources (e.g., Wikimedia Commons, USCCB/NABRE, Project Gutenberg) before use, and ensure that any replacements or corrections are precisely documented in the ledgers and run logs.

## Distilled Rules
- Maintain an 80/20 split with Ollama for efficient task execution.
- Ensure exact-word fidelity to Edgar's corrections.
- Implement and respect hard safety gates for security and compliance.
- Continuously improve by appending new lessons and sharper rules to this instruction file.
- Use local Ollama for 80% of execution work, such as picking, quote/verse lookup, and drafting.
- Take direct action and surface issues.
- Repeat Edgar's latest correction exactly.
- Never send or commit without Edgar's direct OK to comply with safety gates.
- Write-forward only and respect standing holds.
- Surface conflicts between relayed orders and Edgar's direct requests.

### Delta 2026-12-20 (Series 8 staging)
- Worked: Staged Series 8 (standalone art videos + Zissou 697/700) read-only: five child subfolders, asset inventory with sha256 and privacy frames, Cosmos receipt schema, 7-surface leg table with duplicate check, and three Ollama reflections on Studio `llama3.3:70b-32k` (no `num_ctx`). Nothing posted or uploaded.
- Drifted: A relayed order asked for "immediate 7-platform posting" while Edgar's gate keeps posting on his direct approval; posting stayed staged. Ollama's delta draft reused the morning Mom-SOP issues (paraphrased quotes, art provenance) as today's "Drifted", and its AI reflection said to "preserve num_ctx"; both were corrected. Most standalone legs turned out to be already reported posted Nov 24–25, so a blanket push would duplicate them.
- Sharper rule: Before staging any posting batch, run the duplicate check per leg and label each status as receipt-confirmed, reported, failed, unverified, or reconcile-only; propose only legs with no posted evidence, and never post without Edgar's direct approval.
