# Every act summons GbotAR0 (Owner 2026-09-02 ~09:12 ET)

**Status:** CANON · MANDATORY  
**Aligned:** 2026-09-03 measure-friction (TTL / inbox plane)

## Law
Every action (essentially every external act) must **first summon/engage the GbotAR0 application**. Measure or otherwise bring full app context current **before** acting. Additional acts thereafter also summon the app. A sub-agent may be spawned to bring the application up to date before the act.

Do **not** act without the application engaged.

## Parallelism
May run in parallel with other in-flight work. Do **not** interrupt or stop an in-flight fan/WO to satisfy this — layer the summon alongside or immediately after the current beat.

## Minimum summon
```text
gbotar0 measure    # always a fresh sample (reuse=false). Not a 900s cache hit.
gbotar0 inboxes    # or read state/inbox/LATEST.json written by measure
```
Then act. Capsules quote LATEST or say UNMEASURED.

`gbotar0 sectors` / `now` / `status` / `doctor` may reuse LATEST within TTL. Those print `reuse=true age_s=N`. Relay “look now” is **`measure`**, not a bare render.

Lane inboxes (`{worktree}/.agng/inbox/{a0,a1,a3,c0,c1,c2,g0,g1,g4,gx,ax,…}`) are a **separate plane**. Measure is the sector/hold/predicate glance. Relay still reads lane counts + newest + `.ready` before inject/reach-out. Relay has no own inbox requirement; glance is read-only.

## HOLDs
Do not invent a GENERATE or other HOLD lift from chat. SoT is `state/HOLDS.json`. Scoped 057+ GENERATE exception is already authored there.

## Mirror
Box `/home/box/GbotAR0` is a one-way Mini pull. If Mini is offline, last pulled measure + `state/mirror/PULL_RECEIPT.json` / `EXPORT_RECEIPT.json` tell age/version. `MIRROR_STALE` means do not treat box `app.json` as current product.
