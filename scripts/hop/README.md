# scripts/hop — Tailscale box↔Mini logistics

Owner **t2046u**. See `docs/operations/TAILSCALE_BOX_MINI_HOP.SOP.v1.md`.

| Script | Role |
|---|---|
| `tailscale-box-status.sh` | status → ping → mode JSON (`WRITE_HOP=1` writes `state/minilink/HOP.json`) |
| `scp-from-mini.sh` | BatchMode pull |
| `scp-to-mini.sh` | BatchMode push |
| `dayclose-pull-via-ssh.sh` | dayclose fallback → apply → receipt `via=tailscale-scp` |
| `land-owner-stamp.sh` | courier stamp+sha+LATEST into Mini owner + GbotAR0 courier |

Laws: Mini SoT · box mirror-only · never invent GREEN · hop ≠ inject ALLOW.
