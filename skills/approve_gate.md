---
name: approve_gate
description: gated → ready after Owner. Drain writes. Bot does not.
---
Owner yes → `gbotar0 wf approve <wo_id>` then `gbotar0 wf drain`. No --unpark unless Owner cleared dirty.
SOP: docs/operations/WRITE_FORWARD.BOT.PACKET.md §3.4
