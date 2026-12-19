# EDGAR / AGNG portfolio — Git import candidate

Prepared 31 October 2026. This is the existing version 0.1 portfolio isolated for repository review. It is not a live website, a Shopify installation, a complete AGNG corpus, or a backup of any Mac or iCloud account.

## Contents

- `preview/`: thirteen static HTML pages and RSS/Atom sample feeds.
- `theme/`: 37 Shopify theme source files.
- `content/`: six draft articles, About/Projects content and empty product definitions.
- `records/content_provenance.json`: excerpt sources and generated-editorial status.
- `tests/`: the original bounded test harness and source excerpt fixture.

The source code, content and selected provenance files are copied without modification from `EDGAR_AGNG_PORTFOLIO_v0_1.zip`. Newly added packaging documents do not promote the writing to canonical status.

## Preview on an authorized computer

With Python 3.10 or later:

```sh
python3 preview.py
```

The launcher binds to loopback and opens the local preview. Control-C stops it. Existing Studio-only app-playback restrictions remain in force: copying to the Mini does not authorize launching there.

## Tests

With the dependencies in `tests/requirements-test.txt` and an installed Chromium at `/usr/bin/chromium`, the original test harness is:

```sh
python3 tests/test_site_record.py
```

This Linux-oriented harness is not a Mac/Safari acceptance test. It writes result JSON and screenshots into `tests/`. Keep generated test outputs separate from reviewed source. Native Shopify Theme Check, native Liquid rendering, checkout, payments, domain/DNS, and Mac acceptance require their own verified environments.

## Repository application

No GitHub repository was identified as the approved destination for this portfolio. Do not push this candidate to another project merely because it is connected. The accompanying local bundle and root commit patch are transfer formats, not proof of a remote push. Choose and verify the target repository and review branch; inspect its current instructions and workflow triggers; perform an add-only import under a new application namespace outside immutable SOURCE. Do not replace the root of an existing application, merge, deploy, or change CI without a separate reviewed decision. Do not use `git add .` on a desktop or iCloud directory.

## Delivery boundaries

This candidate excludes device backups, personal journals, full source corpora, recovery keys, wallet seeds, API credentials and billing records. It includes only the selected public-facing portfolio drafts, their source notes and application code. Generated drafts remain labeled as such. No crypto payment, BTC transfer, Ledger purchase, domain purchase, subscription or live hosting is enacted. `EDGAR` is the brand, not a new token.

A Git copy is not a canonical-admission receipt, remote iCloud-sync receipt, or complete device backup. No model was trained or invoked to process the corpus in this packaging step.
