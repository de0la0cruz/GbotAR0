# SOP — S13 LIVE path

Ordered:
1. Gate23 Owner bind of digest `00547acfe28a47196b2574d19e14ffc50b3c75a33f5c9ccd146886f93d4ab27f`  
   Bound 2026-09-01: `.agng/owner/OWNER_BIND_GATE23_CANARY_SUCCESSOR.20260901T1034ET.v1.json` (`5fa0bdd5…`)
2. Mini triad GREEN (M-A0/M-C0/M-G0 current)
3. Clear gate4 / SECTOR12_5_CUSTODY_BOUND chain fields via Capp0/Owner-key:
   - `config/owner-start-authority.pub`
   - signed `config/chain-start-permit.json` for `csp_20260831T015455Z_d5867d7751e5`
   Unsigned package: `.context/g0/M_G0_PATH1_CHAIN_START_PERMIT_UNSIGNED.20260831T015455Z.v1.json` (`9a042f15…`)
4. M-A0 stamps `LIVE_SECTOR13_G_RAG_OP_CONSTITUTIONAL_CORE` when lawful
5. M-G0 P9 durable write under writer lease
6. Then M-GX: S13B then CERG

Do not: Path-1 self-start by GbotAR0/M-G0; invent LIVE past chain blocker; remint S12A.
Ask packet for Capp0: `.context/relay/CAPPP0_S13_CHAIN_START_ASK.20260901T1618ET.v1.md`

## Capp0 bridge (canon)
- Route: `docs/identity/CAPPP0_BRIDGE_ROUTE.CANON.v1.md` (sha256 `71e9b63e6a0c3dfab8c6acd60fbe80f0355e46b8b71849cfdf57f6829ef381ea`)
- SOP: `docs/operations/CAPPP0_BRIDGE.SOP.v1.md`
- 2026-09-01 20:02 ET: worktree + sealed pubkey/permit **PRESENT** (measure them; do not reprint ABSENT).
- Gate 4 still **BLOCKED** on existing-root provision (`ErrRootExists`). LIVE is NOT_LIVE until M-A0 stamps.
- Current clock: `state/blockers/S13.json` via `gbotar0 measure`.
- Historical BLOCKED-as-absent receipt: `receipts/CAPP0_BLOCKED_S13.20260901T1950ET.v1.md` (superseded as current).

