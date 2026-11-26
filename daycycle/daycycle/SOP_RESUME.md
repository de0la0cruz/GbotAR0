# SOP — Resume anytime (cold reopen)

Replaces mandatory morning wake when Owner is on a **close-only** rhythm.  
Use the face that already exists. Do not re-derive the field in chat. Do not re-wave work already moving or joined.

## Ordered checklist

1. **Read** `daycycle/handoff/LATEST.md` + `RESUME_ANYTIME.md` — note First look, First verb, day delta, debt, CP / pulse / HOLDs at close.
2. Skim `state/NOW.md`. Open blocker files only if the day delta names them.
3. **First look** — always:
   ```
   gbotar0 resume-check
   ```
   Fuller read-only triad after a long absence: `gbotar0 sequence gap` (`resume` / `preview` alias).  
   LOOK only. Never auto-approve. Never `lane-wave`.
4. **Honor `next` / flags** from that look:

   | Finding | Do |
   |---|---|
   | `NO_OWNER_ACTION` / `already_running` | Stop. Do not re-wave. |
   | `already_joinable` | routine `join` — Owner marks **one** child |
   | `measure_stale` / `next=measure_tree` | `gbotar0 look measure` |
   | `triad_holdout` / `next=triad_status` | First verb: `mcp-pane-reload` dry → `--act` if needed → `triad-status`. Relay does not attest. |
   | `next=stop` / `unsent_or_failed` | Do not blind-resend. `receipt-gap` / `land` the named id. |
   | `no_close_receipt` | Stop. Run [SOP_CLOSE.md](SOP_CLOSE.md) before inventing a day. |

5. Run the **First verb** from the handoff **only** when step 4 says so.  
   Triad GREEN at close → `gbotar0 look summon`, then only BLOCKED/ASK.  
   `mcp-pane-reload` is a face **act**, not a `NEXT_VERBS` member. Dry first.
6. Act only on BLOCKED / ACTION / ASK. Do not re-derive the field in chat.
7. Optional: `gbotar0 ose` for a fresh Owner-asks vector — **not** a boot gate.
8. Optional: routine `morning` — **only** if you intend triad-fire + lane-wave. Not implied by close.
9. CU rotation — honor next-to-run from handoff / `sessions/DESKTOP_CU_SESSION_REGISTRY.md`.

## CLI
- `gbotar0 resume-check` — the look (close vs live).
- `gbotar0 sequence gap` — strongest read-only composition after absence.
- `gbotar0 wake` / `wake-check` — prints this card + last receipt + one `resume-check` (compat name).

_Spelling: OSE. Never OSC. Mini GREEN ≠ product GREEN. RECEIVED ≠ DONE._

_Refreshed: 2026-09-09 9:30 PM EDT_
