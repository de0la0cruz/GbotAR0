# Spool is not a move

A spool is an inbox write. `lane-send` / `triad-fire` land a card (`INJECTED`).
`dev send` is buried machinery, not the face land path. Delivery is not a type.
The agent does not execute from a spool.

`tty-inject` is the type hop. Same `message_id`. `also_inbox=false`. Tail must
prove the card, or the lane stays spool. typed ≠ ExecutionReceipt.

## Law

1. Spool delivers. Inject types. ExecutionReceipt proves.
2. After a committed spool, Mac types the same outbox TTY (`tty-inject --act`
   for that lane and `message_id`). Do not mint a card.
3. Leftover spool (`lane-pulse`, `lane-pulse --act`, `tty-inject --spooled --act`,
   chase, mandated follow) types each corresponding standing land. Do not `lane_send` again.
4. After a confirmed type: `write-inject --act` (WRITE_RECEIPT / RUN).
   Mini does not write the ExecutionReceipt. Do not tight-resend the work card.
5. After an unconfirmed type: stay spool. Do not tight-resend in the same beat.
6. WF `--unpark` is a different plane. Inbox spool is not a kernel packet.
7. Bot / MCP may name `tty_inject`. They do not type. Mac fires.

## Never

- Treat `INJECTED` as in-flight.
- Treat typed as done.
- Resend a spool as a new card.
- `--unpark` because a lane is spooled.
