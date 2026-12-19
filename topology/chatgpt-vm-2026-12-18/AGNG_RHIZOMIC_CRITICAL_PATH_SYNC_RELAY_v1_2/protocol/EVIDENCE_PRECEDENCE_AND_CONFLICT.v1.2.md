# Evidence precedence and conflict law

“Newest evidence wins” is forbidden. A later timestamp cannot override a stronger or differently scoped record.

For one exact subject and fence, evidence is admitted in this order:

1. exact create-once terminal or not-applicable receipt with verified subject bytes, authority, fence, and readback;
2. exact committed contribution/integration receipt with the same bindings;
3. exact action-start or blocker/RCA receipt;
4. ROOT awareness;
5. transport publication/acceptance;
6. an unverified narrative, filename hit, or chat statement.

The order is not a license to compare unrelated artifacts. Two candidates are comparable only when document class, subject identity, map digest, epoch/fence, accountable role, and supersession lineage are compatible. Explicit lawful supersession is required across versions or epochs.

If two otherwise comparable authoritative artifacts disagree, the state is `QUARANTINED_EVIDENCE_CONFLICT`. No timestamp tie-break, majority guess, or silent replacement is allowed. Emit an exact conflict receipt, preserve both digests, open RCA, and select a successor strategy. The coordination obligation remains open.

Historical provenance is immutable evidence of what was observed then. It is not current truth merely because it is present, and current truth does not erase historical provenance.
