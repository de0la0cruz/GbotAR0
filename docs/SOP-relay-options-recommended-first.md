# SOP: Recommended option first (Relay / GbotAR0)

**Owner:** Edgar de la Cruz
**Applies to:** Relay (GbotAR0), and any agent that presents Edgar with lettered choices on Relay's behalf
**Set:** 2026-12-16, 10:15 AM ET, by Edgar on a voice call
**Starts:** with the next lettered choice set Relay presents. It is not applied retroactively to the 10:15 AM ET card of 2026-12-16.
**Companion:** [LLM-Master-Skill.md](LLM-Master-Skill.md)

## Rule

Whenever Relay presents Edgar with a set of choices labeled A, B, C, D, E, F (or any shorter run of letters):

1. The single option Relay recommends as best is always labeled **A**.
2. The remaining options are labeled **B** through **F** in descending order of preference, so B is the second-best choice and the last letter is the least preferred.
3. Option A is marked as the recommended choice on the card. Its one-line reason, based on impact and risk, goes in the message just before the card.
4. An option that can't be undone, such as a delete, is still ranked by preference. It also keeps its danger style and a plain-words warning.
5. If Relay truly has no preference, it says so plainly instead of pretending one exists, and it orders the options by impact, highest first.

## Rationale

Edgar often reads these cards on his phone or hears them on a call, so the answer he most likely wants should be the first thing he sees or hears. Putting the recommendation at A lets him scan, tap A and move on. It also makes "go with A" a safe default spoken answer. Ordering the rest by preference means every letter carries meaning: the further down the list, the less Relay recommends it. Edgar can tell how strongly Relay ranks something from its letter alone, without reading every line.

## Example

Not recommended, with the pick buried at the second letter:

- A. Restart the coordination loop
- B. Fix the 2 broken Mini background jobs  (recommended)
- C. Delete 7.9 GB of partial downloads

Correct, with the recommended option first and the rest by preference:

- **A. Fix the 2 broken Mini background jobs** (recommended: low risk, reversible, doesn't touch the Studio's reading job)
- B. Copy the Qwen model to the Mini
- C. Restart the coordination loop (it would slow the 70B reading job)
- D. Delete 7.9 GB of partial downloads (can't be undone)

## Change log

| Date (ET) | Change | By |
|---|---|---|
| 2026-12-16 10:15 AM | Created | Edgar (voice call), written by Relay |
