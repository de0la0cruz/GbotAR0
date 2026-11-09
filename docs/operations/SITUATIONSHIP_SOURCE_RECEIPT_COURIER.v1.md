# Exact source-publication receipt follow-ups

Owner reply `es` accepted the follow-up decision for the existing publication
`pub_6700bf56a3f747c4879f471af40b9cf6`, payload SHA
`331cd8dcf0c235a64bbc3e582c391e66706785a0042900793fb42b845bbfe312`.
The source-task lease has expired. No recovery, renewal or eviction is granted.

The separate create-once consent at
`state/owner/SITUATIONSHIP_SOURCE_RECEIPT_COURIER_CONSENT.20261011.v1.json`
pins exactly two new cards, A0/G0 `20261011T171706Z.SITUATIONSHIP_SOURCE_RECEIPT`.
The exact-scope validator retains all earlier pins and replay protection; it
selects the matching consent by a closed set of message IDs, not a wildcard.
Only the aggregate `GATE4_BLOCKED: tool ≠ GREEN` transport warning is exempted.
ANDON, live identity, currentness, receipt debt and unknown effects still bind.

One send per card, then tail-only confirmation. No second type or replacement ID.
Recipients reconcile their own prior PEACH receipts before effects and must use
their own current legal AEN identity. Capp0's C2 bridge cannot act for A0/G0.
Actual receipt quorum and authoritative source-task state are measured after.
Transport acceptance is not semantic audit, custody transfer or runtime admission.
Do not replay the preceding admission/designation requests or change their files.
