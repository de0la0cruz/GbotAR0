# Mirror refresh repair — 1.20.26

Owner requested local GbotAR0 repair, box mirror apply, then one C0 IR for
AGNG 0.000001 Pi. This release covers the mirror prerequisites only.

## Measured failure and correction

The measurement process cached `render` as `lib/measure/render.py`. Leverage's
bare import then requested `render_bridges` from that wrong module. Reproduced
before repair; package-qualified leverage imports prevent the collision, also
when Python's unrelated `wave` module is already loaded. The historical
`state/mirror/REFRESH_ERROR.txt` remains preserved, not silently erased.

Face separately reported missing rsync on the cloud mirror. The Mini source of
the dayclose script now uses rsync when available, otherwise `cp -a source/.`
to merge including dotfiles without removing destination-only files. An embedded
shard failure stops before merges and before a success receipt. This is not an
authorization to use full-tree mirror archives for a routine code update.

One pre-existing release regression was a 17-line face help against its 16-line
contract. Removing a blank line restores that contract without changing commands.

Isolated installer tests also exposed a new test dependency on Mini-only Owner
consent files. Those tests now generate synthetic consent in disposable fixtures;
production authority checks are unchanged. The shard carries byte-identical
disabled launcher wrappers and the existing restrictive supervisor guiding bind
as static regression inputs, not a new grant or activation.

The r2 box preflight exposed two additional baseline differences. The r3 shard
includes the byte-identical existing situationship courier validator needed by
the test module; no consent artifacts or new exceptions are shipped. Isolated
installer fixtures omit every release-owned module, proving that this dependency
comes from the shard. Installer baseline traversal now excludes `.venv`, `venv`
and `__pycache__` before descent. Their files are not copied, relocated, removed
or executed. Ordinary code symlinks and runtime paths in a release remain refused.
Three dedicated tests cover nested runtime preservation and both refusal cases.
The failed r1/r2 archives remain preserved, not installation candidates.

R3 installed with all 23 hashes matching on the box. Its post-install Linux test
found a portability defect in the disposable test command set: GNU tar needs
the `gzip` executable, unlike the Mini's tar. R4 adds gzip to that test fixture
and requires the exact injected-applier exit code 9 in the failure case, so an
unpacking error cannot masquerade as a tested applier failure. Runtime behavior
is unchanged by this final test correction. R3 proof is preserved.

## Proof and installation

- `python3 -I -S -B scripts/check-mirror-refresh.py`: 3 regression tests.
- `python3 -I -S -B scripts/check-tower-hardening.py`: 405 tests, zero effects.
- `leverage.test_wave`: 3 tests.
- Shipping decision and version-surface gates must pass before packing.
- Ship only the explicit file list in the companion release manifest.
- Box uses hash-pinned SAFE_APPLY preflight and --act, retaining scoped backups.
- After apply: rehash every manifest payload file, verify version, and run the
  mirror regression script on the box; return receipt path and SHA-256.

An archive copied, unpacked or queued is not an applied update. A box failure or
offline Mini is reported exactly; no full-copy fallback or permission bypass.
The box remains a mirror, not a second Mini writer. No keys, corpus, config,
HOLDS, runtime state, provider effects, Path-1 actions or C0 mission execution
are in this code payload. Package GREEN and mission PASS are not asserted.
