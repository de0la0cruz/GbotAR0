# Capp0 bridge — CANONICAL ROUTE (verified 2026-09-01)

Refreshed: 2026-09-01 07:50 PM EDT

## Verified channel used tonight (exact hop)

This is the route that actually carried the S13 scoped ask and Capp0's BLOCKED reply — not aspirational.

```
GbotAR0 (this chat + Mini Desktop/GbotAR0 receipts)
    │  writes durable receipt (path+SHA scoped ask)
    ▼
Owner (human courier / focus)
    │  "message to Capp0 sent" (2026-09-01 ~7:49 PM ET)
    ▼
Capp0 = Codex Application Root (local ChatGPT.app / Codex Root on Mini)
    │  verifies package; replies BLOCKED / or paths+SHA
    ▼
Owner
    │  pastes Capp0 reply into GbotAR0 chat
    ▼
GbotAR0 (files reply receipt; updates app/OSE)
```

### Surfaces in the hop
| Hop | Surface | Role |
|---|---|---|
| 1 | **GbotAR0 chat** (Grok Bot · Agentastic Relay) | Compose scoped ask; receive Capp0 reply |
| 2 | **Durable receipts** on Mini `~/Desktop/GbotAR0/receipts/` (+ mirror `.context/relay/` in worktree) | Canonical bytes + SHA256 |
| 3 | **Owner** | Only courier who can enter Capp0 UI / confirm send |
| 4 | **Capp0** | Codex Application Root; verifies; answers; **no signing-by-relay** |

### Handshake law (still binds)
- App-triad MCP (`capp0 windows` / `gbotar0 windows`) is a **context window**, not this courier hop.
- No standalone Capp0 MCP to Grok Bot for signing or scoped asks.
- Admitted abstract relay class: **Agentastic + durable project receipts**.
- Wire format: **exact artifact path + SHA256 + scoped ask**; reply same channel.
- Capp0 has **no AEN-key custody** and will **not** accept permit/signing authority by relay.
- GbotAR0 is **courier only**.

### What was tried and is NOT the successful message path
| Attempt | Result | Status |
|---|---|---|
| Desktop CU (Grok seat → `com.openai.codex`) | Get App State / policy friction; clipboard READY fallback | **Not** the hop that delivered the scoped ask |
| Asking Capp0 to *mint* `owner-start-authority.pub` / signed permit via relay | Capp0 BLOCKED: no Owner-key signer endpoint; cannot create key/signature or use bridge key | **Forbidden / futile** |
| Treating worktree as sealed runtime config | Capp0: source requires **sealed runtime config**, not worktree | Corrected |

### Correct next ask shape (after BLOCKED)
Do **not** ask Capp0 to create keys. Return **actual signer output paths + SHA256 only** (from sealed runtime / Owner signer). If ABSENT, say ABSENT — do not invent.

## Canonical files
- This route: `docs/identity/CAPPP0_BRIDGE_ROUTE.CANON.v1.md`
- Handshake: `docs/identity/CAPPP0_BRIDGE_HANDSHAKE.md`
- Identity: `docs/identity/CAPPP0.md`
- SOP: `docs/operations/CAPPP0_BRIDGE.SOP.v1.md`

## Evidence receipts (tonight)
- Scoped ask: `receipts/CAPP0_SCOPED_ASK_S13.20260901T1937ET.v1.md` sha256 `00a9495edd5ce2e912f588a757329c3774bcce946b39c2e3c7180b512447aeed`
- Unsigned input: `.context/g0/M_G0_PATH1_CHAIN_START_PERMIT_UNSIGNED.20260831T015455Z.v1.json` sha256 `9a042f15c31e2eb0d977120fc39cf9a2eeb198cc42148f3df912137e0e9d08ca`
- Owner: "message to Capp0 sent" (~7:49 PM ET)
- Capp0 BLOCKED reply: filed as `receipts/CAPP0_BLOCKED_S13.20260901T1950ET.v1.md`

_Spelling: OSE. Ad-hoc fan-in may update app anytime; EOD close still required._
