# Package format and reproducibility

## Payload

`PACKAGE_MANIFEST.v1.json` inventories every in-package file except itself and its own sidecar. Each payload source has one same-directory sidecar.

Sidecar bytes are exactly:

```text
<lowercase sha256><two spaces><same-directory basename><LF>
```

Payload aggregate bytes are the lexical package-relative path ordering of:

```text
<lowercase sha256><two spaces><decimal byte count><two spaces><package-relative path><LF>
```

## Archive

The deterministic archive is external to the package directory. `bin/build-deterministic-archive.sh` uses:

- lexical member order;
- POSIX ustar format;
- UID/GID 0;
- mtime epoch 0;
- regular files mode 0644;
- directories mode 0755;
- gzip without original name/time and level 9;
- no symbolic links or special files.

The archive sidecar uses the same basename-only serialization.

## Verification

`bin/verify-package.mjs` checks exact inventory, hashes, byte counts, modes declared in the manifest, sidecars, strict JSON parsing with duplicate-key rejection, canonical role/pair constants, supersession invariants, secret-like material, and the executable self-test.

The package verifier proves package integrity. It does not prove that the successor has been applied to a target project.
