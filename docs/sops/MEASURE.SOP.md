# SOP — measure plane

**DO NOW:** `gbotar0 measure` then `gbotar0 inboxes` (or read the sidecar) then `gbotar0 play`. Play names the next move from LATEST; it does not execute it.  
**REFER:** `state/measure/LATEST.json` · `state/inbox/LATEST.json` · `state/jumps/PLAY.md` · `axioms/MIXED_REGISTER.md`

1. **`gbotar0 measure` always re-samples.** It is not a TTL cache hit. CLI prints `reuse=false`.
2. Cheap renders (`sectors` / `now` / `blockers` / `status` / `doctor` / default no-args) may reuse LATEST within `measure_ttl_seconds` (900). CLI prints `reuse=true age_s=N ttl=900`. Pass `--fresh` / `--force` on those commands to re-sample. Bare measure `--reuse` is the explicit cache path.
3. Writes `state/measure/LATEST.json` and dated `state/measure/runs/`. Also writes inbox sidecar `state/inbox/LATEST.json` (not in the measure digest).
4. Renders MAP, NOW, blockers, sector cards. Markdown is never the source. Default MAP **omits parked** sectors (`PARKED_NO_PROBE`). `gbotar0 sectors --all` to show them.
5. S02 GREEN law is Mini roots only: `M-A0` / `M-C0` / `M-G0` `current_at_audit_time=true` from parsed AEN JSON. AEN `triad.state` is surfaced as `triad_state`. `next_act` only when Mini triad is not current.
6. HOLDs SoT is `state/HOLDS.json`. See HOLDS.SOP.md.
7. Fan-in must measure first. It must not reprint ABSENT.
8. Capsules quote LATEST or say UNMEASURED.
9. Tower does not attest, remint S12A, start Path-1, or lift HOLDs.
10. After write, refresh the leverage mirror (`state/mirror/LATEST.json`) and jump cards. That inventory is not canon.
11. Write-forward watch (`gbotar0 watch`) may also call measure when probe-relevant paths change. M06 may defer. Deferred ≠ ABSENT. See WRITE_FORWARD.SOP.md.
12. UNMEASURED means a **configured** probe failed to run. Empty probes are parked (`PARKED_NO_PROBE`), not UNMEASURED. ABSENT requires `search_scope`.
