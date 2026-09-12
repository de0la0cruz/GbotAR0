# Throughput — proof-clear hops, Owner still steers authority

**Policy**

`throughput = auto exact next when proof-clear and Owner-not-required; Owner+proof still gates authority and join-child selection.`

`parallel slack ≠ CP advance; chase is Mac clock; Bot stays silent on throughput and speaks stall once.`  
Chase looks incoming. Addressed / spool never auto-fire. C0 addressed ≠ TERMINAL_PASS.

HOLD intersect + **G1 never-auto** are packet law. G1 is S13.

No ninth routine. Kinds stay command · sequence · routine · coupling.

## Three lanes

| Lane | Who | Examples |
|---|---|---|
| Owner | You | HOLDs, `approve_gate`, mark-one CP child, close-day, Path-1 / LIVE / Gate 4, `decide`, `wf inject` / `--unpark` |
| Proof | Stop until evidence | Join only on ExecutionReceipt. Delivered + exec missing → `stop` |
| Throughput | Mac, face silent | `receipt_gap.next==lane_send` with catalog card + live pane + not dirty + not HOLD |

## Commands

```
gbotar0 wf drain --release-expired   # expired wf-kernel claim → ready, then one drain
                                     # not on WO-S13-RLDLOMLAN (done; expired LOCK is inert)
gbotar0 sequence repair              # auto --act when predicate holds
gbotar0 sequence dispatch
gbotar0 chase                        # Mac clock. --look for look-only
gbotar0 throughput last              # LAST_ACT.json
```

Chase plist: `config/launchd/com.gbotar0.throughput-chase.plist` (900s). Owner loads it. Do **not** load `com.gbotar0.wf-drain.plist` from this package.

## Follow vs fire

| next | Auto may | Must not |
|---|---|---|
| `lane_send` | Fire once | Wave, LAST_SEND, invent TTY |
| `lane_receipt` | Look (mandated) | Count as WIP |
| `triad_status` | Look | Treat as fire |
| `triad_fire` | Land-fail once | Holdout |
| `lane_join` | Look | Mark `cp=true` |
| `approve_gate` | Never | — |

Identity from `receipt_gap`, not pulse / LAST_SEND. Cards: `MOVE` / `ATTEST` / lane names. `UNKNOWN_INSTRUCTION` otherwise.

Dirty (`dirty_unrelated`, `.wf/` excluded): no auto MOVE/children. ATTEST still allowed.

Parallel: after C0 `TERMINAL_PASS`, max 2 of C1/C2/A1/(A3 if HOLD check passes) as `cp=false` slack. G1 never. Owner marks the one CP child.

## Receipts

- `state/wf/RELEASE_EXPIRED.json`
- `state/throughput/LAST_ACT.json`
- `state/throughput/LAST_CHASE.json`
