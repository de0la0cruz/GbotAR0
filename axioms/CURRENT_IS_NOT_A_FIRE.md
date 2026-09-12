# Current root is not a fire

A Mini root that is already `current` is not a default triad-fire target.

Default `triad-fire` scopes all three (`A0`, `C0`, `G0`) and **skips already-current**.
`--lanes` narrows that scope to one, two, or three triad roots.
`--force` / `--all` is the only way to re-attest a current root.

| Scope | Command | Fires |
|---|---|---|
| Open (default) | `triad-fire` | remaining holdout only |
| One | `triad-fire --lanes A0` | A0 if due (or `--force`) |
| Two | `triad-fire --lanes A0,C0` | those two if due |
| Three | `triad-fire --lanes A0,C0,G0` | same as default: skip current |
| Re-attest | `triad-fire --lanes G0 --force` | G0 even if current |

`A0|C0|G0` or `M-A0|M-C0|M-G0`. Refuse children (`A1`, `G4`, …).

Unique TTY is among the lanes **actually fired**, not a fixed three.
All in-scope already current → skip, `ok`, no escalate. Not an error.
GREEN still requires three current Mini attests. A partial fire does not invent GREEN.

Hourly and morning use the same skip-current default.
`lane-wave --lanes` is a nine-lane filter. This axiom is triad-only.
