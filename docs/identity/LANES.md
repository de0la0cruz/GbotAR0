# Lanes (Mini / Air)

## Prefix law
Always identify Mini vs Air: `M-*` vs `A-*`. Never bare A0/C0 when both hosts in play.

## Mini vocal (registry-known)
Roots: M-A0, M-C0, M-G0  
Children: M-A1, M-A3, M-C1, M-C2, M-G1, M-G4  
Also: M-AX (RASe / S12A), M-GX (10x / S13B CERG)

## Silent / off-registry
A2, C3, G2, G3 (and Mini equivalents if present) — do not put unbounded AEN work lacking fan-in.

## Approves
- Children publish; roots approve children (A0→A1/A3, C0→C1/C2, G0→G1/G4).
- No root approves itself; reciprocal ring for root work.
- Relay/GbotAR0 does not attest.

## Sector lane critical map (Owner-approved)
One Mini lane per sector; M-A0 only approves + stamps live.

| Sector | Lane |
|---|---|
| S10 | M-C0 |
| S11 | M-G1 |
| S12 | M-A3 |
| S12A | M-AX |
| S13 | M-G0 |
| S14 | M-C2 |
| S14.2 | M-G4 | S14.2 
| S15A | M-G4 |
| S15B | M-C1 |
| S13B | M-GX |

Map file (worktree): `.context/a0/SECTOR_LANE_CRITICAL_MAP.v1.md` sha256 `7ff9e619…`
