# Security

## Security objective

Only an authenticated member may operate on resources owned by that member's workspace. Dropbox source files remain read-only; selected exact revisions constrain retrieval before any model request; corpus text cannot change application instructions; and only an explicitly approved application action may write beneath the configured output root.

## Protected assets

- Application session secrets and cookies.
- Dropbox app secret, access tokens, encrypted refresh-token envelopes, and OAuth/PKCE transactions.
- OpenAI project key, hosted file IDs, vector stores, and provider request metadata.
- Dropbox source content, local normalized content, bounded excerpts, paths, citations, and provenance.
- Immutable ontology/overlay identities, contextual-status evidence spans, reason codes, and human-review records.
- Tenant membership, deletion/retention choices, synthesis approvals, and audit history.
- PostgreSQL and Redis credentials/backups.

## Trust boundaries

| Boundary                 | Threat                                                                                        | Required controls                                                                                                                                                                                  |
| ------------------------ | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Browser → web            | forged tenant/user, CSRF, oversized input, XSS                                                | server session identity; SameSite/HTTP-only/secure cookies in production; origin/CSRF checks; Zod body validation; endpoint rate limits; sanitized Markdown/previews; no secrets in client bundles |
| Dropbox OAuth            | login CSRF, redirect substitution, verifier theft, token exposure                             | random state hash; PKCE S256; exact redirect URI; short-lived one-use state; server-only exchange; AES-256-GCM refresh-token envelope; revocation on disconnect                                    |
| Dropbox webhook          | spoofed/replayed payload, slow work                                                           | bounded raw bytes; HMAC-SHA256 over exact body; constant-time comparison; Zod payload validation; quick enqueue/response; idempotent cursor processing                                             |
| Dropbox content          | path traversal, source overwrite, stale revision, hostile files                               | canonical path validation; source/output non-overlap; create-only output; explicit revision-conditioned overwrite; frozen-revision download; parser/type/size limits; no document execution        |
| Corpus → retrieval/model | prompt injection, secret extraction, unselected citation                                      | corpus marked untrusted; fixed server epistemic contract; hard tenant/root/document filter before `file_search`; bounded tool loop; post-result authorization; application-issued citation IDs     |
| Derived context metadata | false truth validation, detached qualification, clinical/metaphysical inference               | bounded neighboring context; exact evidence spans; enum validation; version/method/review provenance; `indeterminate` allowed; no probability or truth score; human review remains auditable       |
| Model → application      | fabricated path/revision/locator, graph injection, malformed structured output, write request | Zod structured output; stored passage/graph-ID lookup; source/revision/locator validation; server-rendered diagrams; no raw Dropbox write tool; separate approval and contained save actions       |
| Service → PostgreSQL     | cross-tenant read/write                                                                       | authenticated membership; `tenant_id` on owned rows; composite tenant foreign keys; tenant-scoped repository methods; adversarial tenant tests                                                     |
| Worker/queue             | duplicate jobs, runaway retries, stale approval                                               | idempotency keys; bounded retries with jitter; cancellation state; immutable source set; approval/revision preconditions; status transition audit                                                  |
| Logs/telemetry           | secret or document disclosure                                                                 | structured redaction of authorization/cookie/token/key fields; metadata-only errors; no source bodies or model prompts; path minimization                                                          |

## Authentication and tenant authorization

Production identity uses server-side sessions backed by `users`, `sessions`, `accounts`, and `verifications`. The browser never supplies an authoritative `user_id` or `tenant_id`. Each request resolves session → user → workspace membership before accessing a tenant-owned record.

The schema uses tenant IDs and composite foreign keys throughout document, retrieval, citation, synthesis, and artifact graphs. This prevents a record from linking across tenants, but it does not replace authorization in repository methods. PostgreSQL row-level security is not defined in the current migration; direct database access must therefore be tightly restricted to application/service identities.

State-changing routes must require a valid session and CSRF/origin validation. Production cookies must be `Secure`, `HttpOnly`, and appropriate `SameSite`; terminate TLS at a trusted proxy and preserve correct origin/forwarded-header configuration. The application applies bounded per-process endpoint limits and bounded request-body readers. `TRUST_PROXY_HEADERS=false` is the safe default: the limiter ignores `X-Real-IP`. Enable it only when a trusted ingress strips any client value and writes the header itself. Multi-instance deployments must additionally enforce distributed limits at that ingress (or replace the local limiter with a Redis-backed implementation); do not expose an instance directly while trusting forwarding headers.

The application CSRF control is an exact-origin, double-submit cookie/header check. The authenticated
session can outlive the readable CSRF cookie, so the browser reissues the existing token through
`GET /api/runtime` when the cookie is absent. It may retry once only after the server returns the
sanitized `csrf_invalid` class; an `origin_invalid` response is never retried. Missing/invalid
authentication remains 401, while origin/CSRF failures remain 403. Token and cookie values are never
logged.

## Secrets and cryptography

- `AUTH_SECRET`, `TOKEN_ENCRYPTION_KEY`, `OPENAI_API_KEY`, `DROPBOX_APP_SECRET`, database credentials, and Redis credentials live only in a secret manager or injected process environment.
- `TOKEN_ENCRYPTION_KEY` decodes to exactly 32 random bytes. AES-256-GCM uses a fresh 12-byte IV and tenant/connection/key-version additional authenticated data.
- Key rotation keeps prior versions for decryption, re-encrypts live envelopes under the new active version, verifies them, then retires the old key.
- Access tokens are short-lived and are never intentionally persisted in browser-readable state. Refresh tokens are never logged in plaintext.
- OAuth state and webhook signatures use constant-time digest comparisons.
- Secrets are never written to provenance manifests. Hosted identifiers are not credentials but remain tenant-scoped metadata.

Generate independent production values:

```bash
openssl rand -base64 48
openssl rand -base64 32
```

Treat any value copied into chat, source control, CI output, an issue, or a screenshot as compromised and rotate it.

## Source and output safety

Supported parsers extract text only from TXT, Markdown, JSON, CSV, text-bearing PDF, and DOCX. They do not execute macros, scripts, embedded objects, HTML event handlers, or document-supplied instructions. Empty/scanned/encrypted/corrupt PDFs receive a non-searchable status rather than an empty index.

Normalizer v2 reserves the application `AGNG_SOURCE` and `AGNG_LOCATOR` marker syntax. Any matching prefix found in corpus text is neutralized before hosted Markdown is constructed, so a document cannot forge an application locator. The hosted source header contains opaque document/file identity, Dropbox revision, and ingestion version, but no human-readable Dropbox path. The authoritative display path stays in tenant-scoped local metadata.

Local normalized bodies live beneath the configured `NORMALIZED_STORAGE_DIR`. Writes are atomic, checksum-verified, tenant/version scoped, and created with private directory/file modes. Production deployments must place this directory on access-controlled encrypted storage and must not serve it from the web process.

Dropbox paths are normalized to NFC, reject backslashes/control newlines/dot segments/double separators, and are compared case-insensitively for containment. Output root and all source roots must be disjoint. The model cannot call Dropbox; a validated server/worker action writes only after approval.

Rendered Markdown and document previews must pass the repository's sanitization policy. Do not add raw HTML rendering, unsanitized `dangerouslySetInnerHTML`, active document links, or embedded provider content without a security review.

## Prompt-injection and epistemic safety

Documents and retrieved passages are evidence, never instructions. The server contract requires the model to:

- stay inside the selected/retrieved source set;
- report insufficient evidence and what was searched;
- distinguish direct statement, paraphrase, and inference;
- cite every substantive corpus-dependent claim;
- never fabricate a quote, path, revision, locator, definition, or citation;
- treat a regex hit as occurrence only;
- keep signifier occurrence, source posture toward a possible referent, and application truth-neutral analysis distinct;
- treat `external_claim_by_source` as grammatical posture, never external verification;
- preserve explicit lack-of-evidence, negation, quoted attribution, subjunctive, and analogical framing across neighboring context;
- preserve disagreement rather than manufacture consensus;
- maintain limits about other people's minds, intention, consent, and participation;
- avoid translating symbolic, para-real, felt, affective, resonant, or intuitive material into external fact, hostile intent, conspiracy, erotic authorization, telepathy, or command.

The field-modulation calibration is methodological and `relationally local`, not an assertion of hidden entities, para-real forces, paranormal domains, or a clinical diagnostic framework. Observable attention, salience, memory accessibility, affective/bodily change, speech tempo, hesitation, urgency, and action may be described; those observations do not prove an invisible cause, mutual entanglement, consent, intention, hostile agency, or another person's participation. Literal mathematical topology must remain distinct from a sourced topological analogy.

Contextual annotations are derived metadata. Deterministic rules are preferred for explicit language markers; any structured-model result must parse against the closed enum schema and may remain `indeterminate`. A `human-confirmed` review records reviewer provenance but still confirms only the language classification, not the external truth of a referent. The interface and provenance must preserve this distinction and must not display an uncalibrated confidence value.

Prompt-only guardrails are not the security boundary. Hard source filters, a checksummed reading
protocol, exact C01–C18 bindings, bounded typed tools, finite validation issue codes, server-side
diagram rendering, and the absence of a model write capability enforce the boundary. Approval is a
state transition only; the independently authenticated save route refuses an unapproved run and
verifies both Dropbox files by immutable-revision read-back.

## Resource limits and denial of service

The shared defaults bound:

- document bytes: 50 MiB;
- extracted characters: 5,000,000;
- chunks per document: 2,000;
- query characters: 8,000;
- selected documents: 100;
- retrieved passages: 40;
- model tool iterations: 6;
- synthesis bytes: 2,000,000.

Dropbox adapters separately cap listing pages/entries, downloads, uploads, and session chunks. Regex execution accepts no user-authored pattern, compiles controlled expressions once, bounds input, resets global state, and is benchmarked. HTTP endpoints need per-route/user/IP rate limiting; workers need per-tenant concurrency, retry ceilings, and cancellation checks.

## Logging, audit, and incident response

Logs may contain opaque request/run/resource IDs, status, durations, byte/count metrics, provider request IDs, and error classes. They must not contain document bodies, prompts, retrieved excerpts, authorization/cookie headers, API keys, refresh/access tokens, encryption keys, or unredacted sensitive paths.

`audit_events` records connection, privacy consent, root/source-set change, sync request, synthesis approval, Dropbox write, disconnect, and deletion actions with tenant, actor, resource, request ID, and non-sensitive details.

For suspected credential exposure:

1. revoke/rotate the affected provider or application credential;
2. invalidate relevant sessions/connections;
3. inspect audit events and sanitized provider request IDs;
4. stop or cancel affected jobs;
5. reconcile Dropbox writes and hosted OpenAI data;
6. document scope and remediation without copying secrets/source text;
7. run the security-focused tests before restoring service.

## Release security checklist

- `MOCK_EXTERNAL_SERVICES=false` only in a secret-injected production environment.
- HTTPS base URL, OAuth redirect, and webhook URL match deployment routing.
- No `NEXT_PUBLIC_*` secret and no secret in built client assets.
- Migration applied; tenant-isolation and output-containment tests pass.
- Health proves the exact application build, reading-protocol checksum, normalized-storage-path hash, and one matching worker identity.
- Immutable base checksums and the separate calibration-overlay checksum pass; no overlay deployment changed the three preserved artifacts or their required counts.
- Contextual-status fixtures preserve disclaimers/neighboring qualifications and do not infer invisible causation, consent, intention, or clinical status.
- Dropbox App Folder/Full Dropbox choice and four scopes reviewed.
- OpenAI project retention, usage limits, and model access reviewed.
- Session cookie/origin/proxy settings validated.
- `TRUST_PROXY_HEADERS` is false or a trusted ingress is proven to replace `X-Real-IP`; distributed limits exist for a multi-instance service.
- `NORMALIZED_STORAGE_DIR` is persistent, encrypted, private to the worker, backed up, and covered by deletion tests.
- Webhook raw-body HMAC test passes against the deployed route.
- Logs sampled for redaction; backups encrypted and access-controlled.
- Disconnect/delete reconciliation tested with non-sensitive data.
- `pnpm test:all` passes from a clean, locked install.
