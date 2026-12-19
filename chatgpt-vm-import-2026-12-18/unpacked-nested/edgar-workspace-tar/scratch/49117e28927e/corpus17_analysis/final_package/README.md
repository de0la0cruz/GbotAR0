# AG:NG Corpus-17 Audit Package

This package is a non-destructive evaluation of the original and updated regular-exchange terminology library against all seventeen uploaded philosophical source identities.

## Authoritative coverage

- 17 uploaded identities: 9 seed and 8 later editions
- 842,164 words under the declared Unicode/alphanumeric rule
- 816,409 unique textual words after the exact C12/C13 duplicate is counted once
- 81 contiguous reading chunks
- all 81 manifest chunk hashes and counts verified
- concatenated chunks reconstruct all 17 extracted analysis sources byte-for-byte
- canonical source locators use Unicode logical lines (`splitlines()` semantics)

The earlier working count of 842,615 is superseded. It split formatted numbers such as `12,000` while claiming they counted as one token. The corrected manifest makes the executable rule agree with its definition.

## Start here

1. `AGNG_Corpus17_Critical_Library_Audit.v1.md` — unified critical evaluation with a source-by-source treatment of C01–C17.
2. `AGNG_Corpus17_Critical_Correction_Delta.v1.json` — machine-readable, additive correction proposal. It is explicitly not installed into the application.
3. `OpenAI_Codex_Prompt_AGNG_Corpus17_Critical_Terminology_Integration.v2.md` — final terminology-only implementation prompt for the same operational local application.
4. `VALIDATION.md` — final integrity record, semantic-completeness boundary, and reproducibility conditions.
5. `source_ledgers/` — exact source and reading-tranche manifests.
6. `tranche_reports/` — independent reports for C01–C04, C05–C09, and C10–C17.
7. `evidence/corpus17_term_disposition_matrix.json` — one disposition record for every operational surface in the base, calibration specification, and seed overlay.
8. `evidence/corpus17_rhizomic_crosslinks.json` — all 143 C02-explicit Rhizomic cross-link statements, conservatively parsed into hyperedges and translations.
9. `evidence/corpus17_explicit_relation_graph.json` — recall-oriented arrow evidence; its generic edge types require semantic adjudication before integration.
10. `evidence/tranche_*_machine_inventory.json` — complete traversal ledgers.
11. `repro/` — scripts used to rebuild and verify the ledgers.
12. `upload/` — the uploaded inputs needed for a fresh extraction and manifest rebuild.
13. `corpus17_analysis/` — the 17 extracted texts, exactly 81 authoritative reading chunks, and the machine inputs required by the reproduction scripts.

## Standalone reproduction layout

The extracted package is a self-contained audit workspace. The three versioned terminology inputs are at its root; uploaded inputs are under `upload/`; extracted sources and machine evidence are under `corpus17_analysis/`. The scripts in `repro/` resolve that extracted package root from their own location.

Run rebuilds from an unpacked copy, because the scripts intentionally rewrite generated audit outputs. A conservative validation order is:

```bash
python3 repro/build_corpus_manifest.py
python3 repro/build_reading_tranches.py
python3 repro/extract_corpus17_candidates.py
python3 repro/extract_rhizomic_crosslinks.py
python3 repro/extract_explicit_relation_graph.py
python3 repro/analyze_document_overlap.py
python3 repro/audit_library_structure.py
python3 repro/build_term_disposition_matrix.py
python3 repro/build_final_correction_delta.py
```

Then compare generated counts and hashes with `VALIDATION.md`. `repro/build_package_checksums.py` is package-relative and should be run only when intentionally resealing a modified audit package.

## Interpretation boundary

Complete traversal does not mean every ordinary word is promoted into philosophy. Every source token was processed; every operational library surface received a disposition; definition, negation, relation, recursion, posture, and candidate signals remain auditable. Human semantic adjudication determines promotion, sense, authority, and relation type.

The recommended result is a versioned additive layer. Preserve the immutable base, retain the fourteen categories, deduplicate content evidence, correct unsafe aliases and duplicate identities, add source-located senses and typed relations, and keep para-real or speculative material phenomenological/hypothetical unless independent fact supports a stronger posture.
