# SOP — Fan-in / fan-out

- Fan-in: lanes file status JSON under `.context/<lane>/` and/or publish to M-A0.
- Fan-out: GbotAR0 writes `.context/relay/` packet + short `dev send` to live panes.
- On look: move successors on looked lanes (WRITE_FORWARD).
- Two audits in a row without unparking a write → WRITE_FORWARD RCA (Owner axiom).
