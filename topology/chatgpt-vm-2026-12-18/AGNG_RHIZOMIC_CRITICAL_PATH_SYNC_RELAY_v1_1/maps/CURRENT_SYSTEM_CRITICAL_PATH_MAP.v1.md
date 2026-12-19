# Current system critical-path map

Snapshot basis: Owner-supplied A0, C0, G0, and A1 reports dated 2026-08-12. This is a planning map, not a live authority receipt.

```text
TRIAD SPINE

A0 Wave-1 audit CONFIRMED
        |
        v
G0 archive-bound successor head
        |
        +--------------------+--------------------+
        v                    v                    v
  A0-C0 pair             A0-G0 pair            C0-G0 pair
  parties A0,C0          parties A0,G0          parties C0,G0
  verifier G0            verifier C0            verifier A0
        +--------------------+--------------------+
                             v
             3 roots + 3 pairs CURRENT, one fence
                             |
                             v
                 C0 PEACH semantic ACTIVE
                             |
                             v
                Triad Waves 4-9 convergence

FORK-A SPINE

C0 W5 liveness REPAIR_REQUIRED -> A0 independent re-check
        -> W5 GREEN -> W6 custody -> W7 lineage -> W8 validators

PRODUCTION SPINE (only after triad + PEACH semantics + W5-W8)

Step 6 chain -> Step 7 Supabase -> Step 8 local bridge
 -> Step 9 Netlify preview -> Step 10 production canary
 -> Step 11 stabilization + Owner terminal acceptance

A1 NON-GATING LANE

A1-03 build -> (A1-04 palette || A1-05 dashboard || A1-06 suite)
 -> A1-07 mechanism -> A1-08 isolate -> A1-09 offer to A0
 -> A1-10 preview support only after E1-E7

A1-T1 transport hygiene || A1-T2 delegation watch (continuous)
```

## Synchronization joins

| Join | Required components | Node-relative consumer | Prework |
|---|---|---|---|
| `J_TRIAD_SUCCESSOR_HEAD` | A0 Wave-1/co-bind audit | G0 | Drafting allowed; publish only after exact audit bind |
| `J_PAIR_A0_C0` | A0 party row, C0 party row | G0 verifier | Evidence validation allowed |
| `J_PAIR_A0_G0` | A0 party row, G0 party row | C0 verifier | Evidence validation allowed |
| `J_PAIR_C0_G0` | C0 party row, G0 party row | A0 verifier | Evidence validation allowed |
| `J_TRIAD_CURRENT` | 3 verified pair rows + 3 root receipts | G0 successor-head publisher | Incremental validation allowed; final currentness requires all six |
| `J_W5_RECHECK` | C0 repaired candidate + two separated live observations | A0 | Static validation allowed; green requires the live observations |
| `J_A1_UI_PARALLEL` | palette, dashboard, suite | A1 | All three run in parallel after build |

The machine-readable map carries exact dependency IDs and anti-gates. Every abbreviated digest in the reports must be upgraded to an exact local path, file SHA-256, and sidecar verification before it can authorize an effect.

