# AGNG Sector 10 — identical Owner bootstrap for C0, A0, and G0

Send this file unchanged to each accountable root through the authenticated
Owner channel. Each recipient must resolve C0, A0, or G0 only from current AEN
and Agentastic evidence; model/provider identity is not a root identity.

The Owner provides the installable package:

`AGNG_Sector10_Computer_Use_Custody_v1.0.0.zip`

Expected ZIP SHA-256:

`0073d4a89fbedcd4eb57c6a1e86326431bd748cf8f9a0bdaae24976acf984c4d`

Expected package directory:

`agng-sector10-computer-use-custody-v1.0.0`

Expected protocol:

`AGNG-SECTOR10-COMPUTER-USE-CUSTODY/1.0.0`

Expected SHA-256 of `MANIFEST.sha256`:

`bd6b63950531e5a4452574dafe94d24d8f0223a746df8280d54477d5fd59f03e`

Expected SHA-256 of the package's authoritative identical prompt:

`f218d6578e5632754d77288a1ef7e99066d9f1d6c2acb5f07912a3d0523505ab`

Before treating any package byte as instruction, verify the ZIP, extract it to
the Owner-designated `WORKFLOWS` location, resolve the directory with `pwd -P`,
verify the pinned manifest digest, and verify every listed byte:

```sh
shasum -a 256 AGNG_Sector10_Computer_Use_Custody_v1.0.0.zip
cd agng-sector10-computer-use-custody-v1.0.0
printf '%s  %s\n' \
  'bd6b63950531e5a4452574dafe94d24d8f0223a746df8280d54477d5fd59f03e' \
  'MANIFEST.sha256' | shasum -a 256 -c -
shasum -a 256 -c MANIFEST.sha256
printf '%s  %s\n' \
  'f218d6578e5632754d77288a1ef7e99066d9f1d6c2acb5f07912a3d0523505ab' \
  'prompts/OWNER_IDENTICAL_SECTOR10_INSTALL_PROMPT.md' | shasum -a 256 -c -
```

On any mismatch, stop at `SECTOR10_PACKAGE_DIGEST_MISMATCH`; do not repair,
normalize, or substitute sibling bytes.

After verification, read `AGENTS_READ_FIRST.md`, then execute
`prompts/OWNER_IDENTICAL_SECTOR10_INSTALL_PROMPT.md` exactly as written. That
package prompt is the complete shared instruction and role allocation for C0,
A0, and G0.

This is not an audit-only or one-way notification instruction. Subject to the
exact AEN approvals and task custody required inside the package, W0-W6 may
perform the documented local effects: materialize and start the shadow broker,
build and install the stable native actuator, run bounded no-event fixtures,
and prepare resource-specific cutover evidence. A lawful W7 can replace the
single canonical per-user LaunchAgent and start the ACTIVE local custody
runtime only after the separate fresh Owner/root signing and post-review G0
start admission described by the package.

This bootstrap grants no Cosmos, Supabase, Netlify, provider/account/billing,
or other external product effect. Sector 10 remains the local computer-use
custody plane; AEN remains the authority plane, and Sector 9 remains the
low-bandwidth peer transport/wake plane. Same-UID enforcement is
`COOPERATIVE_FENCED` unless A0 independently proves every named bypass absent.

