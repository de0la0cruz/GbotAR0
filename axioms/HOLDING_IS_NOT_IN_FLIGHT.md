# Holdout is not in-flight

Mini GREEN `current=false` is **EXPIRED / STALE**. It is not motion.

`in-flight` is true only when `lane-pulse` proves `moving` or a lane `in_flight=true`.
A missing pulse does not invent flight.

| Measurement | Report | Next |
|---|---|---|
| Mini current | GREEN | silence |
| pulse moving / `in_flight=true` | in-flight | STOP · do not triad-fire |
| holdout + idle pulse, fire < 120s ago | EXPIRED · awaiting attest | look `triad-status` · do not tight-refire |
| holdout + idle pulse, otherwise | EXPIRED | `triad-fire --act` (skips current; `--lanes` if a subset) |

Never print `STOP — in-flight · do not triad-fire` unless pulse motion is proven.
Expired GREEN changed Owner action: it hid a due fire behind a false busy signal.
