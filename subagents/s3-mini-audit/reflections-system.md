# Reflections — How to Work with the System — s3-mini-audit

## 2026-12-18 (backfilled)
- The Mini holds little git history of its own; most activity must be inferred from folder contents and the box-side records.
- The Mini's live GbotAR0 tree is on iCloud Drive and must not be scanned; the Dec 18 mirror export stopped for exactly that reason.
- Backward-pass progress must be read on the Mini itself (`~/relay-work/final-500p-mini-out/`); box `mini-out/` lags because staging is manual.
- Watch `done_reason "length"` in `backward.log` — capped windows may be cut off and need review at assembly.
- Observe launchd with `launchctl list` only; never restart failing jobs (aen-attest exit 127) without Edgar's word.

## 2026-12-18 ~3:48 PM ET (reverse slice 3)
- A child's `ReadTranscript(in="session")` reads the child's own session, not the parent's. Parent positions (e.g. 50660–59110) come back as this child's own messages or as empty text. Check `total` and a position read before claiming coverage.
- Do not route around that limit through the raw transcript store on disk or sibling raw extracts; report the gap and ask Relay to extract or export the range.
- Other slices used the same relayed excerpt as a fallback, so merge steps must de-duplicate rows across slices.
- Disk checks help status calls: no `.git` in `500p-summary-playable/` means the Git genesis and Cosmos anchor are not live yet.
