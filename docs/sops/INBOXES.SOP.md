# SOP — lane inbox plane

**DO NOW:** `gbotar0 measure` (writes sidecar) or `gbotar0 inboxes`.  
**REFER:** `state/inbox/LATEST.json` · `state/inbox/INBOXES.md`

1. Object is `{worktree}/.agng/inbox/{a0,a1,a3,c0,c1,c2,g0,g1,g4,gx,ax,…}` — not tower `inbox-outbox/`.
2. `gbotar0 inject-queue` lists the tower **outbox** (authorship). Wrong object for Agentastic lanes. pending/sent/acked stay empty.
3. Per lane: visible = `<lane>/incoming/` ∪ `<lane>/` (skip `.sha256` / `.ready` / dotfiles). A glance that only reads `incoming/` reports a silent mesh while the mesh is talking.
4. Owner inject = `*OWNER_INJECT*.ready` **only**. A chase `.ready` (e.g. `M_G0_CRITICAL_PATH_CHASE_…`) is not an Owner packet. The `.ready` counter is not an Owner inject counter.
5. ABSENT lanes carry `search_scope`. Relay has **no own inbox** requirement; glance is read-only across others.
6. **DO NOW pin** = Owner inject ∪ `LAST_SEND` ∪ fresh incoming (24h). Never lead with historical `incoming_total`.
7. Desktop/`gbotar0` ≡ Desktop/`GbotAR0` — one directory (same inode), two spellings, not two towers.
8. AG:NG-2 derived inbox index (`.agng/cards/INBOX.md` · `.agng/bin/inbox`) is **worktree-local artifact retrieval** by `to[]` — not this tower inbox plane. Do not port it here.
