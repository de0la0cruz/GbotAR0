# Deterministic packaging recipe

The package manifest and its sidecar are excluded from the payload aggregate.
The external archive and its sidecar are outside the package. The manifest does
not contain its own digest or the archive digest.

Before packaging, every regular file is `0644`, every directory is `0755`, and
symbolic links and special files are forbidden. From the parent directory, with
GNU tar and gzip:

```sh
PACKAGE=FORK_A_STEP5_5_SOFTWARE_ONLY_CUSTODY_AND_PUBLIC_DEPLOYMENT_SUCCESSOR_v2
find "$PACKAGE" -type d -exec chmod 0755 {} +
find "$PACKAGE" -type f -exec chmod 0644 {} +
LC_ALL=C tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner \
  --format=gnu --hard-dereference -cf - "$PACKAGE" | gzip -n -9 > "$PACKAGE.tar.gz"
sha256sum "$PACKAGE.tar.gz"
```

Sidecars are exactly `<lowercase-sha256><two-spaces><basename><LF>`. The archive
sidecar is external. A reproducibility check rebuilds the complete archive and
compares its bytes and SHA-256.

