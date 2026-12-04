# ElevenLabs Chrome narration policy v1.0.0

Owner directive: December 3, 2026. WRITE_FORWARD for all **new narration** in videos
and podcasts across app families. This governs future production; it does not change
publication orders, approvals, existing assets, receipts, account state or pointers.

## Required workflow

1. Pin the exact source script bytes with SHA-256 and record the explicitly requested
   language: French (`fr`) or English (`en`). Do not translate or choose a language silently.
2. Use **ElevenLabs through Google Chrome**, with Edgar's existing subscription.
   **Creator is user-reported, not UI-verified. Quota is unknown** until the main
   browser-owning agent observes the existing account. No purchases, upgrades or new accounts.
3. Choose natural synthetic AI narration. In a two-voice episode, use **both female
   and male voices**, with distinct approved voice IDs/names. Single-voice formats
   use the requested approved female or male voice. Do not claim a cloned human voice.
   Record the voice approval reference and synthetic-voice consent basis/reference.
4. In Chrome record the exact model ID/name, version and settings that the UI exposes.
   If version/settings are unavailable, retain those keys as null and name them in
   `model.unavailableFields`; never invent values. Do not store credentials, cookies,
   payment details or secrets in a specification or evidence file.
5. Generate only when the browser-owning production agent is ready and authorized.
   Respect included quota and provider limits; hold on unavailable access/quota.
   **Never silently switch to local TTS, another provider or unapproved voices.**
6. Download and review the actual audio for naturalness, language, pronunciation and
   both voices where applicable. Record output SHA-256 and a generation evidence
   reference. Keep AI disclosure with the production record and intended captions.
7. Validate hashes/metadata before importing a new prepared episode. A plan is
   `SPECIFICATION`; a downloaded recording pending review is
   `GENERATED_REVIEW_REQUIRED`. Metadata validation alone is not provider attestation,
   a listening review, an approval, or publication evidence.

## Protected existing work

The approved French edition `french-two-voice-20261203` uses Anna Audiobook Narrator
and Richie Tekan. Preserve those cuts and their provenance exactly. Do not relabel
their provider as ElevenLabs, rerender, replace, invalidate or interrupt them.
Preservation applies to other already approved media too. A new narration/revoice
is future production and follows this policy. Existing portrait copies that reuse
approved audio are not newly synthesized narration.

The main publishing agent owns browser UI. A documentation/configuration sidecar
does not open Chrome, generate audio, touch active media/publication records, or
restart services. This policy itself grants no posting authority.

## Production metadata contract

`data/narration-policy.v1.json` is Capp0's app-facing policy. `app/narration.py`
defines and validates `narration-production/v1`:

| Field | Required meaning |
|---|---|
| `policyId`, `schemaVersion`, `state` | Exact policy/version and specification versus generated state |
| `provider`, `workflow` | `elevenlabs`, `chrome_manual` |
| `language`, `format` | `fr`/`en`; `duet`/`single_female`/`single_male` |
| `voices[]` | Role, actual voice ID/name, `synthetic_ai`, approval reference |
| `model` | Actual ID/name, version, settings, explicit unavailable fields |
| `sourceScriptSha256`, `outputAudioSha256` | SHA-256 of exact original script bytes and actual downloaded audio |
| `consent` | Basis, reference and `humanVoiceCloning: false` |
| `disclosure` | `aiGenerated: true` plus nonempty disclosure text |
| `subscription` | Creator; `user_reported` or evidenced `ui_verified` |
| `quota` | `unknown` with null values, or `known` with remaining units and observation time |
| `generationEvidenceReference` | Nonsecret reference to actual generation observation |

Values awaiting Chrome inspection remain null in a specification. Validation must
reject a specification presented as generated audio. A UI-observed tier different
from the user-reported Creator tier requires reconciliation; do not silently change it.

## Capp0 integration

The **Prepare Chrome ElevenLabs workflow** action hashes the selected script in the
local frontend and requests a specification from the authenticated, same-origin
local `/api/narration-plan`. Only the hash/language/format are sent to that local
route. No provider request, source upload, browser launch or audio generation occurs.
The action shows the explicit Chrome URL and manual steps. It does not launch a
default browser or attempt to control the main agent's browser session.

The optional API is **disabled**. No API client is wired; no credential is loaded.
Separate owner authorization and implementation would be required to enable it.

```sh
python3 app/capp0.py narration-plan --language fr --format duet --script /local/script.txt
python3 app/capp0.py validate-narration --metadata /local/narration.json --script /local/script.txt --audio /local/audio.mp3
```

Commands print metadata/validation only and do not generate audio. A new `add --spec`
episode includes `language`, `sourceScript` (local file), and a completed `narration`
object in addition to the existing media pins, source, rights and voice-review fields.
The imported script is retained with its hash. Invalid metadata is rejected before
creating an entry. A detected copy-time drift leaves isolated files for review and
does not create a catalog entry. Already cataloged approved media remains valid.

## Rollout honesty

Source/config adoption, local file mirror equality, Git commits, a running app,
Chrome generation and remote host/cloud adoption are distinct facts. Record each
separately. A copied playbook is guidance adoption, not enforcement in every renderer.
Keep gaps for unattached hosts and legacy engines until their owners integrate and
verify them. Do not scan credentials or change connection settings to claim coverage.


## WRITE_FORWARD — Creator account evidence, 2026-12-04 ~00:55 UTC

Creator plan is now **VERIFIED_UI**, based on Edgar's direct observation reported
in this chat of the existing ElevenLabs Chrome `/app/home` profile menu:
**My Workspace; total 131,000 credits; remaining 121,721 credits**. This supersedes
the earlier user-reported plan status above. [Dated evidence](narration-account-observation.20261204T0055Z.json) records
the attribution; this sidecar did not inspect or control the browser. No email,
OAuth URL/token or credential is retained. The credit count is a snapshot only:
**refresh the balance before every future generation**, never reuse it as a live
entitlement. No generation, credit use, upgrade, API call or voice cloning occurred
in the reported sign-in. Existing approved cuts, Chrome ownership and all production
guards remain unchanged. Blank per-production specifications still require a fresh
observation and actual generated audio; this evidence does not complete them.
