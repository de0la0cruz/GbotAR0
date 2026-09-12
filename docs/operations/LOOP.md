# Interstitial loop

No command is complete until its deliverable is inspected and the authorized next hop is named.

`→` means inspect the preceding result, then continue or stop. Never read `A → B → C` as “run A, B, and C.”

## Law

Relay rouses. Roots attest. Mini-only GREEN (`M-A0` / `M-C0` / `M-G0`).  
INJECTED ≠ DONE. Same-text broadcast is a hard fail.  
Mini GREEN ≠ product GREEN. S13 still NOT_LIVE.

Speak only: `stall | gate | green-claim | auth | holdout | land-fail | spooled | the STOP line`.  
Silence if moving. `addressed` is a LOOK facet — it annotates, it does not escalate, and it never fires.  
`typed` (TTY confirmed, ExecutionReceipt missing) is silence — not spool, not moving, not unsent.

## Four classes — do not collapse

Command · Sequence · Routine · Coupling.

`attest` exists in two classes. `wave` exists in three names (`gbotar0 wave` table · routine `wave` · command `lane-wave`).

## What the loop does

1. Fire one atomic command.
2. Classify the deliverable (`lib/loop/classify.py`).
3. Look up that command’s follow table (`lib/loop/after.py`).
4. Continue only if the result warrants it.
5. Stop on owner, act-needed, silence, or forbidden hop.

Mandated look-safe follows (always, no `--act`):

- `triad_fire` → `triad_status`
- `lane_send` → `lane_receipt`
- `state_delta` → `receipt_gap`

`tty-inject` types the same card after a spool. Mac fires it. After it: STOP (typed → wait ExecutionReceipt · still spool → do not tight-resend). Never `lane_wave`.

Never autonomous: `wf inject` · `wf forward` · `wf seed` · `--unpark` · Bot yes · `lane_wave` from a sequence · repeat `triad_fire` on holdout. Mac `tty-inject` on spool is the type hop, not a Bot act.

## Routine mid-flight cuts

A named routine does not inherit standalone FOLLOW STOP (`no follow table`, `play`, drain silence, triad skip). Those hops stay on the routine list. Cuts are only the rows below.

| Routine | Inspect | Cut |
|---|---|---|
| morning | triad-fire land-fail | do not `lane-wave` → `attest` |
| morning | dirty hop | triad-fire still runs; wave packaged only |
| attest | triad-status GREEN | do not `triad-fire` |
| attest | expired idle | not in-flight. triad-fire --act (skips current) |
| attest | pulse moving | in-flight. do not triad-fire |
| steer | pulse classes | stall→pulse · gate→decide · successor→join |
| decide | any look | Owner yes/no |
| wave | land-fail | pulse |
| pulse | moving | silence |
| join | fan-in | Owner marks one child |
| close | pulse | Owner `close-day` |

## Mac

```
gbotar0 follow
gbotar0 after triad-fire
gbotar0 triad-status
```

`--bare` on IR levers skips the envelope.

## Relay MCP

Every tool returns `{ result, after, hops, speak }`.  
`follow_through` names the interstitial hop. Reload the Relay plugin.
