# 00-Olympus · Agent allocation (Chaucer-first 80/20)

Generated 2026-12-02 7:40 PM ET. Mode: **Chaucer-first 80/20** until GAR-62 reaches 100% or is closed.

| Lane | Task | Host | Share | Status |
|---|---|---|---|---|
| Chaucer write-forward completion executor | GAR-62 | Mac Studio | **80%** | in progress (~35% at 7:27 PM ET) |
| Master Task List Git-tree build executor | GAR-61 | Linux box → GitHub API | 8% | in progress (~85% at 7:27 PM ET) |
| 00-Olympus Pantheon Annex executor | GAR-63 | Linux box + Mac Studio | 8% | in progress |
| In-flight jobs 5-minute progress card routine | routine | cloud | 4% | running every 5 min |

**Honesty:** these 4 lanes are the real worker lanes. Shares are scheduling weights (host slots, orchestration attention, retry priority), not measured CPU. The real cap is 4–6 active workstreams. No hundreds of agents exist or are claimed.

**Not staffed yet:** GAR-55 and GAR-54 were named in the 80/20 instruction, but neither has a ref in `apps/master-task-list/master-task-list.json` (checked 7:30 PM ET). No worker is assigned to them. They get a slot from the 20% pool once they are defined. Other queued, for-review, and blocked items also wait in the 20% pool.

**Transition rule:** when GAR-62 hits 100% or is closed, switch to priority-based allocation: P0 50%, P1 30%, P2 15%, P3 5%, split evenly inside a tier among items that have a live worker. Blocked, held, and awaiting-approval items get 0% until they are unblocked. Max 4–6 active workstreams. The switch is recorded write-forward as a `type=allocation-transition` event plus a new dated allocation file.
