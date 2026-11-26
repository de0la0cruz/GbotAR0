# SOP — Capp0 bridge (v1)

Refreshed: 2026-09-01 07:52 PM EDT  
Owner voice: Relay is courier only (no Owner keys). Capp0 never mints Owner keys via bridge. Owner may paste manually OR authorize Relay playable `gbotar0 capp0 send --act` (2026-09-12).

## When
Any ask to Capp0 (Codex Application Root), especially S13 chain-start / Owner-key / signer-output asks.

## Canonical route (point here first)
- **Canon:** `docs/identity/CAPPP0_BRIDGE_ROUTE.CANON.v1.md`
- **Route sha256:** `71e9b63e6a0c3dfab8c6acd60fbe80f0355e46b8b71849cfdf57f6829ef381ea`
- **Handshake:** `docs/identity/CAPPP0_BRIDGE_HANDSHAKE.md`
- **Identity:** `docs/identity/CAPPP0.md`

Do not invent a second route. If hop evidence changes, update ROUTE.CANON first, then this SOP.

## Verified hop diagram (observed 2026-09-01)

```
GbotAR0 (chat + Mini Desktop/GbotAR0 receipts)
    │  write durable receipt (path + SHA256 + scoped ask)
    ▼
Owner (human courier / focus)
    │  confirm "message to Capp0 sent"
    ▼
Capp0 = Codex Application Root (local ChatGPT.app / Codex Root on Mini)
    │  verify package; reply BLOCKED —or— paths+SHA
    ▼
Owner
    │  paste Capp0 reply into GbotAR0 chat
    ▼
GbotAR0 (file reply receipt; update app / OSE; refresh MANIFEST)
```

| Hop | Surface | Role |
|---|---|---|
| 1 | GbotAR0 chat | Compose scoped ask; receive reply |
| 2 | `~/Desktop/GbotAR0/receipts/` (+ mirror `.context/relay/` when project-relevant) | Canonical bytes + SHA256 |
| 3 | Owner | Only courier who can enter Capp0 UI / confirm send |
| 4 | Capp0 | Verify; answer; **no signing-by-relay** |

Desktop CU may assist focus/paste. It is **not** required for canonicity and is **not** signing authority.

## Steps
1. Write durable receipt under `GbotAR0/receipts/` with **exact path + SHA256** of every input artifact and a **scoped ask**.
2. Mirror copy under worktree `.context/relay/` when project-relevant.
3. Deliver to Capp0 via Owner paste **or** Owner-authorized `gbotar0 capp0 send --file … --act`. Wait for confirm: bubble landed / "message to Capp0 sent."
4. File Capp0's reply as a new receipt (`paths+SHA` success, or `BLOCKED` + reason).
5. Update `state/blockers/S13_CHAIN_START.md`, `state/NOW.md`, and OSE note if S13-relevant. Refresh `MANIFEST.sha256`.
6. Never ask Capp0 to mint Owner keys or accept signing-by-relay.

## BLOCKED handling (standing)
When Capp0 replies **BLOCKED** (as on 2026-09-01 S13):
1. File the BLOCKED receipt (example: `receipts/CAPP0_BLOCKED_S13.20260901T1950ET.v1.md`).
2. Do **not** re-ask Capp0 to create `owner-start-authority.pub`, signed permit, or any bridge key.
3. Correct next ask shape: return **actual signer output paths + SHA256 only** from sealed runtime / Owner signer.
4. If those outputs are missing on disk: report **ABSENT**. Do not invent signer files. Do not substitute worktree config for sealed runtime.
5. Keep S13 blocker OPEN until real artifacts land and M-A0 can stamp LIVE.

## Forbidden
- Capp0 MCP (does not exist; do not invent)
- Signing / permit authority through Relay / GbotAR0
- Asking Capp0 to mint Owner keys or use a bridge key
- Treating worktree paths as sealed runtime config
- Inventing signer files, pubkey, or signed permit bytes
- Claiming S13 LIVE before M-A0 stamp after real artifacts land
- Treating desktop CU as the canonical message hop or as signing authority
- Equating Capp0 with an AEN attest/approve seat
- Equating GbotAR0 with Capp0 or with M-G0

## S13 status pointer (live)
- Blocker: `state/blockers/S13_CHAIN_START.md`
- BLOCKED receipt: `receipts/CAPP0_BLOCKED_S13.20260901T1950ET.v1.md`
- Unsigned package (verified sha): `.context/g0/M_G0_PATH1_CHAIN_START_PERMIT_UNSIGNED.20260831T015455Z.v1.json` → `9a042f15c31e2eb0d977120fc39cf9a2eeb198cc42148f3df912137e0e9d08ca`
- Expected eventual disk targets (still ABSENT until Owner signer lands them):
  - `config/owner-start-authority.pub`
  - signed `config/chain-start-permit.json`

_Spelling: OSE (not OSC). Ad-hoc fan-in may update app anytime; EOD close still required._


## Automated courier (Owner-authorized playable)

Refreshed: 2026-09-12 (t1951u). Owner asked for playable scripts so Capp0 send is as easy as Agentastic tty-inject.

When Owner says **courier to Capp0** (or equivalent), Relay MAY drive Mini Accessibility paste into the pinned Codex Desktop conversation **Capp0**. This does **not** replace Owner authority for signing; it only delivers text.

### Playable commands

```bash
gbotar0 capp0 send --file PATH           # LOOK / dry
gbotar0 capp0 send --file PATH --act     # paste + send + verify bubble + receipt + shot
gbotar0 capp0 fire --file PATH           # alias → send --act (Owner t2083u)
gbotar0 capp0 verify --needle "…" [--shot PATH]
gbotar0-capp0-send --file PATH --act     # bin alias (peer of gbotar0-dev-send)
gbotar0 capp0 focus                      # activate ChatGPT.app
```

Implementation: `scripts/capp0/send.sh` · runbook `runbooks/CAPP0_SEND.md`.

### Verified hop (2026-09-12)

`pbcopy` → activate `ChatGPT` → `Cmd+V` → **click send chevron** (`cliclick`; bare Return often insufficient) → `screencapture` → receipt under `receipts/RELAY_CAPP0_SEND.*` / `.context/relay/`.

Law unchanged: **PASTE_LANDED ≠ SIGNED**. Relay never holds Owner private key. Desktop CU / Accessibility is a delivery tool, not signing authority.

The classic hop *GbotAR0 → Owner (human) → Capp0* remains valid when Owner prefers to paste manually.


## FALSE_PASTE_LANDED law (Owner t2084u / RCA b6ff89ad…)

Composer cleared of needle is **not** bubble landed.

| lifecycle | ok | meaning |
|---|---|---|
| `COMPOSER_STAGED` | false | paste still in message bar |
| `PASTE_LANDED` | intermediate | composer clear only — do not claim success |
| `FALSE_PASTE_LANDED` | false | composer clear, needle **not** evidenced in chat thread |
| `VERIFIED_BUBBLE` | true | shot/OCR/AX shows needle (or distinctive tokens) in chat — still ≠ SIGNED |

Playable: `gbotar0 capp0 verify --needle "…" [--shot PATH]`.  
`gbotar0 capp0 send --act` / `gbotar0 capp0 fire` call verify after paste; fail closed on FALSE_PASTE_LANDED.

Peer Face law: `GBOTAR0_FIRST_THEN_SCRIPT.SOP.v1.md` — prefer gbotar0 playables; gap → script into package.
