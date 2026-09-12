# Pointer

Canonical copy: `state/sectors/SECTOR_LANE_CRITICAL_MAP.SOURCE.md` (sha256 `7ff9e619…` on worktree original).

# SECTOR LANE CRITICAL MAP — one lane per sector

**M-A0, 2026-08-31T21:3xZ, attested seq 6009.** Answering
`.context/relay/A0_SECTOR_LANE_CRITICAL_MAP.INJECT.v1.md` (`b0744f6f369da24b`, 1,625 B).

**Ten sectors, ten lanes, 1:1, no lane used twice, M-A0 assigned to none.** All ten panes verified
live on instance 51518 before assignment — not recalled.

**M-A0 executes nothing here. M-A0 approves the assigned lane's publish and stamps the sector
live.** No remint of S12A. No Path-1 start. Relay does not attest.

| Sector | Lane | Pane | Critical path — ordered, all on that lane | A0 live-gate | Current blocker |
|---|---|---|---|---|---|
| **S10 EXEC_TRUTH** | **M-C0** | `6C4A3432-B257-4EF3-AFBC-7F3731AC5AFD` | 1 rule the F-1 sidecar so `npm run verify` stops exiting 1 · 2 renumber the addendum migration `002`→`004` and rewrite `src/ledger.js:49-66` to scan `migrations/` · 3 author the four `integrate-*` (they are labels, not work) · 4 add the missing backup + rollback task · 5 pause the six live MCP servers · 6 dry-run · 7 seal | stamp `EXACT_ADOPTION_CANDIDATE_SEAL`, then `LOCAL_ADDENDUM_ACTIVE` | adoption effect is **not** among the 11 authorized nodes; `verify` exit 1; package untracked in git |
| **S11 MIRROR_FABRIC** | **M-G1** | `1D7F30B9-D4E6-4A5B-AF47-FB5AD7DDC474` | 1 consume M-G0's fresh Mini binding `20ba91d3` · 2 re-measure Air, write AIR binding `DISPOSABLE_REPLICA` · 3 `bind` → first real `SECTOR11_BOUND_TOPOLOGY` · 4 `keygen` + `trust-build` · 5 `trust-admit` · 6 `activation-init` + 3 signs + assemble | stamp `ROOTS_ONLY_ACTIVATION_RECORD` | 3 of 4 contract objects absent; `ownerAuthorizationSha256` **null**; `req_62ea98e0` disputed |
| **S12 REGEX_ASTSP_SSE** | **M-A3** | `88B7AE21-610C-45C1-8F73-71DCAFF1B132` | 1 bridge R4 `d8eba1d2` to the bound `ebdbac16` · 2 post-date the assignment pin 13:23:05Z · 3 carry the three UNDETERMINEDs (278e1a51 absent, no 8483 harness on the bound projection, `indexer.mjs:97` line unresolvable) · 4 file the successor differential | stamp step 9 `INDEPENDENT_AUDIT_AND_AEN_ACTIVATION` | binding `BOUND_LOCAL_AUDIT_PENDING` |
| **S12A** | **M-AX** | `72A9C8B4-D61D-4BEB-BBE8-D67A51556F63` | 1 **hold the GREEN, no remint** · 2 file the missing machine definition as a NEW artifact — 0 JSON exist today · 3 record the two carried deficits with every count | none — already GREEN; stamp only the new machine-definition artifact | **0 machine artifacts**; S13 gate 3 and S14.2 both require it |
| **S13 RLDLOMLAN** | **M-G0** | `456D2584-5720-45BD-950D-460C9CDF98C4` | 1 hold gate-23 candidate `00547acf` for the Owner bind · 2 close gate 4's local fields · 3 P9 `LOCAL_CONSTITUTIONAL_ACTIVATION` under the writer lease | stamp `LIVE_SECTOR13_G_RAG_OP_CONSTITUTIONAL_CORE` | gate 4 needs chain start; gate 23 needs the Owner bind |
| **S14 LOCAL_TEE** | **M-C2** | `FEF3133A-F8AF-48A5-8691-9163500BF8F7` | 1 W1 discovery · 2 W2 build + shadow · 3 fix the launchd test 151/152 at the fixture · 4 correct the 16 GB gate to measured 24 GiB · 5 W4 canaries + 3600 s interval | stamp `S14-W5-OWNER-ADOPT` prerequisites, then the final activation record | 2 Owner authorizations with finite future expiry; 3 root approvals; template `DRAFT_UNBOUND` |
| **S14.2 APORIA** | **M-A1** | `5A86AB5E-7E54-4F2B-AAA2-1D5E124ADE2B` | 1 P0–P3 re-close · 2 P4 integration review · 3 P5 independent audit — adopt the standing draft · 4 hand P6 to the roots | stamp `SECTOR14_2_ADOPTED_WITH_OPEN_CANONIZATION_REQUESTS` | none — **it may green with open requests**; P1 will report S12A unresolved, which is a typed negative, not a failure |
| **S15A Agent-peer-fabric** | **M-G4** | `1F64D332-A5BF-49D3-827E-FB2CCDA663CF` | 1 repoint the 3 stale bindings — dead worktree, `98C04EC8`, `~/.agng/s9` · 2 submit the wave-1 work package · 3 fresh v1.0.12 install (v1.0.1 is what is on disk) · 4 wave 4 launch redis + three peers · 5 wave 5 pre-lease health | stamp wave-9 `OWNER_CUTOVER` prerequisites | AEN admission never ran; installed tree is 11 versions stale |
| **S15B Computer-use-custody** | **M-C1** | `2F92BD3D-B8FC-4CFB-81B3-09570B064ACD` | 1 consume verdict `cf07aa59` · 2 author v1.0.7 from **fresh readback**, never from a URI component · 3 record `livePaneId` and `terminalResource` as UNDETERMINED with the blocker cited · 4 publish the verdict id + digest into `prerequisite-binding` | stamp the v1.0.7 rebind after my first-audit of changed bytes | `livePaneId`/`terminalResource` structurally unobtainable; `agentasticInstanceId` is outside `allowedDelta` |
| **S13B CERG** | **M-GX** | `312F8EB7-4894-4563-B5DF-38515E541BC3` | 1 verify archive `fd83c55d` SHA **before** extraction · 2 `mktemp -d` staging, inspect member list for absolute paths, `..`, symlink escapes · 3 extract to staging only · 4 `verify-package.mjs` from the extracted root · 5 diff extraction against the installed tree `f28c13d8` | stamp the upgraded provenance footing on Mode A | parent S13 not live; phases 5–9 need the G0 lease |

---

## One named exception, stated rather than hidden

**S11, S13 and S13B each end in a durable write that is machine-bound to `MINI/G0`** — S13 P9, S13B-10 (`tests/contracts.test.mjs:112` asserts it), and S11's AEN adoption. That write is **the A0 live-gate step**, not a second lane. The assigned lane drives and delivers everything up to it; I stamp; G0 performs the bound write. **This is not a sector split** — inventing an assignment that contradicts a machine-asserted writer would be worse than naming the constraint.

## Concurrency

**All ten rows run in parallel from now.** No lane appears twice, so nothing serializes on a shared
pen. The four real writer resources — `W-G13`, `W-IDX`, `W-AEN`, `W-SRC` — are all inside single
rows except the exception above.

## HOLDs, all binding

purchase · validator-start · net broadcast · Supabase · Series 4 · Phase 7.
Chain-start was lifted 01:16Z but **`P2` measures red, so the one-shot permit stays unspent.**
S12A is **not** reminted. Path-1 is **not** started. Relay does **not** attest.
