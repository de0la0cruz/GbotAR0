# Owner Sector Expeditor — 18 points

Correspondence lens. **Not** the 20-sector × 10-lane vector.

The vector is rendered from `state/measure/LATEST.json` and printed in each OSE report as **Sector vector**.

| # | Key | Cmd | Meaning of OK |
|---|---|---|---|
| 1 | field_calibration | horizon+planes | sources present **and** LATEST exists |
| 2 | sectors_20 | measure | LATEST inside TTL; 20 rows computed |
| 3 | blockers | blockers | open predicates (Gate4 provision ≠ signer files) |
| 4 | critical_path | status | HOLD vs next act from LATEST |
| 5 | triad | triad | live CLI + expiry; expired GREEN is ACTION |
| 6 | owner_stamp | stamp-check | does not stamp LIVE |
| 7 | inject | inject-queue | packets on disk |
| 8 | desktop_cu | next-cu | rotation |
| 9 | capp0_ask | capp0-ask | ACTION if remaining Capp0-owned predicate |
| 10 | fanin_fanout | fanin | capsules ≠ state |
| 11 | namespace | namespace-check | Map A ≠ Map B |
| 12 | regex_rails | measure | HOLD file, not a frozen slogan |
| 13 | hosts_bridge | hosts | — |
| 14 | search_proof | axioms | ABSENT_REQUIRES_SCOPE |
| 15 | plane_constitutions | planes | copies on disk |
| 16 | doctor_mirror | doctor | LATEST TTL |
| 17 | receipts | receipts-index | INDEX.json current |
| 18 | anti_perspectival | — | Relay≠G0; tower≠attest |

Owner asks only on BLOCKED / ACTION / ASK / GAP.
