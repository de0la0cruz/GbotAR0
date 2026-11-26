# Exact-receipt monitoring SOP

Current revision: 1.20.19-face-loop; supersedes the AI-babysitter default in the
historical t2005u/t2034u implementation. Existing holds and host boundaries remain.

1. New named IR deliveries enroll a contract and future ER path automatically.
   Run/lane/IR/expected terminal class bind; receipt SHA stays unknown until read.
2. Existing obligations: preview `lean register --file WATCHSET --expect SHA`, then
   --act. Use one watch per owed ER, not one prose nextExact. No historical replay.
3. One Face clock look: STOP means `lean front-run --clock-stop`; otherwise use
   `scripts/lean/post-inject-front-run.sh` or `lean front-run` for one poll.
4. A producer's exact terminal JSON/Router ER closes only its named watch. Router
   TERMINAL_PASS requires a matching full-SHA evidence file. Absent/nonterminal quiet.
5. MATCH removes the ID from activeChaseIds, records exact SHA, emits once. No prose
   rewrite, canonical audit, admission or workflow effect is implied.
6. Advance only the next admitted predicate, never a gate inferred from a ping.

Start requires full matching pin. Poll detects pin and receipt drift.
`poll --look --verbose` is read-only and does not consume the cursor.
`poll` updates tower-local cursors; unchanged valid observations print nothing.
Malformed state remains an error, not silence pretending success.
`provider-watch --act` writes a brief only: PREPARED_NOT_STARTED.
It never launches/rotates a provider or creates a pane. A separate authorized
operator may escalate for judgment. Count that provider's usage in the run ledger.

No hardcoded task globs or pane UUIDs. No inferred currentness from old routes.
Repeated blockers do not append duplicate watch events. Cursor-before-output is
at-most-once; recover an unobserved event through read-only poll after a crash.
No automatic mirror deployment or running-service reload in this revision.

`lean run --act --max 600` is a bounded local CLI convenience, not a model clock.
Old pin+ping watches remain supported. No existing Grok cloud routine is edited by
installing this package; its post-inject body should invoke only the wrapper above.

Capp0 is a peer transport subject: exact courier JSON + verify/shot references,
VERIFIED_BUBBLE != task completion; FALSE_PASTE_LANDED never closes delivery.
`lean after-holds --expect SHA --act` is a separate one-sample measure, not polling.
`lean second-look --wave ID --ids ID,ID --act` proposes one Face topology hunt
after the named wave matches. It executes nothing; it must not repeat an audit.
`lean close`/dayclose read ledger reports; unknown usage stays unknown.

Pre-send health is a separate may-act predicate: live instance AND recorded pane
must match. E3 rebound stops the act; no box-to-Air fan, auto-rebind or retry.

See [guide](OWNER.MANUAL.md) and [usage contract](EFFICIENCY_ACCOUNTING.v1.md).
