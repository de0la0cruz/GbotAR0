# Capp0 bridge handshake — locked 2026-09-01 07:37 PM EDT

## Identity
- **Capp0** = Codex Application Root in the current AGNG project (local ChatGPT.app / Codex Root on Mini).
- Not an AEN triad root. Not a Grok Bot MCP server.
- No standalone Capp0 MCP is exposed to Grok Bot / GbotAR0.

## Admitted relay
- **Agentastic** + **durable project receipts** only.
- Protocol: sender provides **exact artifact path + SHA256** and a **scoped ask**; Capp0 replies through the same relay.

## Custody (hard)
- Capp0 has **no AEN-key custody**.
- Capp0 will **not** accept permit/signing authority **by relay**.
- GbotAR0 / Relay never self-signs as Owner and never claims signing authority over chain-start permits.

## Implications for S13
- Relay may only deliver path+SHA of unsigned packages and scoped asks via Owner courier.
- Capp0 may **verify** and reply; it will **not** mint Owner keys or accept signing-by-relay.
- After BLOCKED (2026-09-01): next ask returns **actual signer output paths + SHA256 only** (sealed runtime / Owner signer). If ABSENT, say ABSENT — do not invent.
- Eventual disk targets (Owner custody; still ABSENT):
  - `config/owner-start-authority.pub`
  - signed `config/chain-start-permit.json`
- Artifacts land on Mini worktree disk only after real signer outputs exist; Capp0/Owner retains signing custody.

_Spelling: OSE. Relay is courier only._

## Canonical route (verified)
See `CAPPP0_BRIDGE_ROUTE.CANON.v1.md` (sha256 `71e9b63e6a0c3dfab8c6acd60fbe80f0355e46b8b71849cfdf57f6829ef381ea`). Observed hop includes Owner as courier; desktop CU is optional assist only.

_Updated: 2026-09-01 07:52 PM EDT_
