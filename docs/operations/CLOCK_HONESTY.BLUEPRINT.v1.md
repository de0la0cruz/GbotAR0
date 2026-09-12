# CLOCK_HONESTY.BLUEPRINT.v1

**Kind:** redress blueprint (not a LIVE stamp, not a WO, not GREEN)  
**From:** 2026-09-08 rating — GbotAR0 as measuring device for the AGNG2 spine  
**Clock law:** sample ≠ now. Stamp LIVE ≠ runtime. ATTESTED ≠ Mini GREEN ≠ product GREEN.

This closes **instrument** root causes immediately. It does **not** start S13 runtime, admit S13A, lift S13B holdout, remint S12A, or re-inject `WO-S13-RLDLOMLAN`.

---

## 0. What failed (typed)

| # | Symptom | Root cause | Not the cause |
|---|---|---|---|
| 1 | Slim said `TRIAD_HOLDOUT` off 13:02 while `triad-status` was a 21:51 glance | Summon projects S02 `current_at_audit_time` from `LATEST.json` and does not state sample age | Mini not attesting |
| 2 | 13:02 measure presented as now at 19:31 | `_measure_block` loads LATEST without `age_s` / TTL; slim cite omitted stale | Need to remint product |
| 3 | INDEX offered `wf drain --release-expired` | Front door not bound to kernel (`WO-S13-RLDLOMLAN` **done**) | Spine lag (`path_match` is true) |
| 4 | S13 row `LIVE` read as running G-RAG | Scoreboard leads with permit; Gate4 became `SEE_S13` | Missing stamp (stamp is present) |
| 5 | README greened the wrong whole | Corpus Architect README ≠ official-name spine | Warehouse dest |
| 6 | 67 addressed / 0 inject | Mail gravity; already alerted | Not a dest nest |
| 7 | S13 15/23 gates BLOCKED | Engine dark — Owner/Capp0 | Not an instrument lie |

Owner-gated (blueprint only, not this hop): S13A admit · SWAP_FENCE · S13B human holdout · existing-root provision · Gate 4. G1 never-auto.

---

## 1. Immediate implement (this hop)

Coordination plane only. LOOK. No Path-1. No remint of 001–056 / S12A.

1. **MEASURE_STALE** on summon when `age_s > ttl`. Cite `stale=` `age_s=` on slim. `may-act` HOLD on fire/inject until `gbotar0 measure` (re-sample, not product remint).
2. **TRIAD_LIVE / TRIAD_CLOCK_SPLIT** — glance live `triad-status` next to the sample holdout. Do not drop `TRIAD_HOLDOUT`. Do not invent GREEN.
3. **S13 `LIVE_PERMIT_NOT_RUNTIME`** on slim. Gate4 **BLOCKED** when provision is `EXISTING_ROOT_*NOT_S13*`.
4. **INDEX** — stop drain-on-done. Lead with slim → measure if stale → triad-status.
5. **AGNG2 README** — official-name spine pointer. Corpus-mock ≠ S13 GREEN.

---

## 2. Later (Owner mark — do not batch)

| Step | Who | Stop |
|---|---|---|
| Re-sample measure when acting | any LOOK | `MEASURE_STALE` gone; still not GREEN. 1.20.5 keeps sample holdout; live GREEN is a split, not a overwrite |
| Next WF child | Owner | New id. Do not replay `WO-S13-RLDLOMLAN` |
| S13A admit | Owner | `SWAP_FENCE` still HOLDS |
| S13B 07 | Owner holdout sha | park until then |
| Runtime letters | Owner/Capp0 | Neo4j/Spark/MLX stay fail-closed until named |
| OSE | hourly | must cite measure age; 18 points ≠ 20×10 GREEN |

---

## 3. Forbidden

Path-1 · remint S12A · remint 001–056 · invent GREEN · S13 LIVE-as-runtime · `wf drain` on the done WO · write SOURCE · second CERG dest · G1 auto.
