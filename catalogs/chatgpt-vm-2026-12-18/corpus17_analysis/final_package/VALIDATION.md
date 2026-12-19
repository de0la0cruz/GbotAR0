# Final Validation Record

This record distinguishes reproducible integrity checks from semantic judgments in the AG:NG Corpus-17 audit package. It validates the audit artifacts; it does not install the proposed correction delta into the application.

## Corpus integrity

- Scope: exactly 17 uploaded philosophical source identities, C01–C17.
- Phase partition: 9 seed sources and 8 later sources.
- Count rule: Unicode alphanumeric tokens; internal apostrophes and hyphens retained; formatted numbers such as `12,000` and `3.14` count once; alphanumeric forms such as `v2` count once.
- Authoritative count: 842,164 words across all 17 source identities.
- Phase totals: 548,531 seed words and 293,633 later words.
- Exact duplicate: C12 and C13 are byte-identical, each containing 25,755 words.
- Unique textual count after counting the C12/C13 content once: 816,409 words.
- Source bytes: 4,007,651; extracted-analysis bytes: 5,388,672.
- Line convention: Python Unicode `splitlines()` semantics for all Cxx:L locators.
- Source reconstruction: all 17 extracted sources reassemble byte-for-byte from the manifest-selected chunks.
- Standalone evidence: the package includes the uploaded inputs, 17 extracted texts, 81 chunk files, three versioned terminology inputs, and all machine dependencies used by the reproduction scripts.

The superseded working count of 842,615 used a counter that split formatted numbers while its prose specification said those numbers counted once. The corrected count makes the executable counter and declared method identical.

## Reading-tranche integrity

| Tranche | Sources | Chunks | Words |
|---|---|---:|---:|
| A | C01–C04 | 25 | 256,393 |
| B | C05–C09 | 28 | 292,138 |
| C | C10–C17 | 28 | 293,633 |
| **Total** | **C01–C17** | **81** | **842,164** |

- Exactly 81 current chunk text files exist; obsolete pre-correction chunks were removed.
- Every chunk hash, word count, line range, source assignment, sequence number, and continuity boundary validates.
- Independent greedy rechunking reproduces all 81 manifest records.
- Corpus manifest SHA-256: `939514a9b3efe5273c7afd8c6864fdbdbd989e12b80f538ef479e51a832d2619`.
- Reading manifest SHA-256: `23651dfd5eb978dcabef38de38d8896cd52baf0e2a9dbc40aaa8fcd33c280a92`.

## Terminology and relation integrity

- Immutable original base: 1,996 comprehensive terms, 14 categories, 724 curated terms, 564 explicitly defined terms, and 1,495 corpus-named phrases/headings.
- Seed overlay: 1,131 authoritative records, 1,129 deterministic surface-equivalence groups, and 2,215 source-named surfaces.
- Operational disposition matrix: 4,591 records. Every surface composed from the original base, calibration specification, and seed overlay has an explicit disposition.
- The matrix build is deterministic across process hash seeds; its SHA-256 is `ac85227536e8a6217dbee1c78e2d9097eb3d5d717def348f909b3b68055d72ab`.
- All 14 category regexes and the four aggregate alternations compile in both Python Unicode mode and JavaScript Unicode mode, with their boundary wrappers.
- The existing seed-overlay validator passes.
- All package JSON artifacts parse successfully.
- Every executable `roles`, `add_roles`, and `remove_role` value in the correction delta belongs to the seed overlay's declared 32-value concept-role vocabulary. The twenty-two more granular tranche-C descriptions are retained separately as non-enum `audit_role_label` metadata.
- Every role/category repair has canonical source locators. Every added non-collapse rule has canonical source locators or explicit checksummed calibration provenance; the calibrated phenomenological default has both.
- The C16 discipline-family evidence resolves to canonical Unicode-splitlines locator `C16:L740`; the TET naming split includes the Transcendent attestation at `C16:L76` as well as the earlier Transcendental attestations.
- A full rebuild from an unpacked standalone copy reproduced the corpus-manifest, reading-manifest, disposition-matrix, and correction-delta hashes byte-for-byte.
- Explicit corpus relation evidence retained: 143 C02-authored `Rhizomic cross-link:` statements, 163 conservatively parsed relations, 128 hyperedges, 35 directed translations, and 17 deliberately unforced clauses.
- Recall-oriented arrow evidence retained: 166 arrow chains, 348 unique adjacent edges, 11 bidirectional edges, and 12 reciprocal/recursive pairs.

The 143 Rhizomic statements are all explicit statements in C02; they are not 143 independent-source confirmations. Their adjacency supports comparison and traversal only, not synonymy, causality, ontology transfer, consent, or factual proof. Likewise, the arrow extractor's generic relation label is evidence for later adjudication, not an installable final semantic type.

## Semantic completeness boundary

“Every word” has two controlled meanings in this audit:

1. Every byte, extracted character, logical line, word token, established library surface, and configured definition, negation, relation, recursion, posture, and candidate signal was traversed and retained in a reproducible ledger.
2. Every structured glossary, explicit or implicit definitional passage, non-identity statement, developmental conflict, recursion formula, posture transition, and high-value candidate gap was adjudicated in context.

It does **not** mean that ordinary articles, pronouns, scenic nouns, quotations, or transcription artifacts were falsely promoted as philosophical terms. Candidate retention and term promotion are separate operations. The complete candidate pools remain available for review, while the correction delta promotes only distinctions that materially affect interpretation, retrieval, relation typing, or epistemic safety.

## Non-destructive and evidentiary boundary

- The correction delta is labelled `proposed_additive_audit_delta_not_installed`.
- No operational application, database, regex artifact, Dropbox corpus, or source document was modified.
- C12 and C13 remain separate provenance identities but are one content-equivalence group for evidence weighting.
- The immutable base, seed overlay, and calibration specification checksums remain unchanged.
- The actual installed runtime `field-modulation.v1.json` was not among the uploaded audit inputs. The calibration specification was audited, but runtime byte identity cannot be asserted until that installed JSON is supplied and checksum-verified.
- Semantic promotion, identity merging, and relation typing remain reasoned correction proposals, not automatically proven facts merely because a parser emitted a candidate.

## Final reproducibility checks

The package checksum manifest covers the report, correction delta, source ledgers, tranche reports, evidence files, and reproduction scripts. Run from the package directory:

```bash
sha256sum -c AGNG_Corpus17_Audit_Package.v1.sha256
```

All entries must report `OK`. The package should be treated as failed if any source count, chunk reconstruction, JSON parse, regex compilation, seed validation, deterministic-build hash, or package checksum diverges.

The reproduction scripts are intended to run from an **unpacked copy** of the package because they regenerate outputs under `corpus17_analysis/`. Their root resolution is package-relative; no original external workspace path is required. External Python/runtime availability remains an environmental prerequisite and is not embedded in the archive.
