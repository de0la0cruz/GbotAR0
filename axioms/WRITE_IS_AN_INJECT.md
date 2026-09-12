# WRITE is an inject

An ExecutionReceipt is a file. It does not appear because a work card
was typed. The lane writes it by running:

`gbotar0 route execution write <message_id> <lane> RECEIVED`

Mini does not write that file. Mini types the RUN line.

The work TTY already contains a THEN line. Tail already has the
`message_id`. `tty-inject` therefore reports already-on-TTY and STOPs.
That is not a WRITE. Distinct needle: `WRITE_RECEIPT`.

## Law

1. Spool delivers. Inject types the work card. WRITE inject types RUN.
   The lane writes the ExecutionReceipt.
2. After a confirmed work type with no ER: `write-inject --act` for that
   lane and `message_id`. Do not mint a card. Do not Mini-write the ER.
3. `write-inject --due` types every typed lane that still lacks an ER.
4. After WRITE is on TTY: STOP this beat. Wait the file. Do not
   tight-resend. A later look may WRITE again if the file is still missing.
5. Mini GREEN is `aen_attest` (triad-fire). It is not an ExecutionReceipt.
   Roots still need WRITE for the ATTEST card.
6. Bot / MCP may name `write_inject`. They do not type. Mac fires.

## Never

- Treat typed work as ExecutionReceipt.
- Call `write_execution_receipt` from Mini for lane work.
- Invent `TERMINAL_PASS` or GREEN.
- Re-type the work card as a substitute for WRITE.
- `--unpark` because an ER is missing.
