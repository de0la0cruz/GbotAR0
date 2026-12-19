#!/bin/sh
set -eu

PACKAGE_ROOT=${1:-"$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"}
PARENT=$(dirname -- "$PACKAGE_ROOT")
BASE=$(basename -- "$PACKAGE_ROOT")
ARCHIVE=${2:-"$PARENT/$BASE.tar.gz"}

find "$PACKAGE_ROOT" -type d -exec chmod 0755 {} +
find "$PACKAGE_ROOT" -type f -exec chmod 0644 {} +

TMP="$ARCHIVE.tmp.$$"
trap 'rm -f "$TMP"' EXIT HUP INT TERM
LC_ALL=C tar --sort=name --format=ustar --owner=0 --group=0 --numeric-owner --mtime='@0' --mode='u+rwX,go+rX,go-w' -C "$PARENT" -cf - "$BASE" | gzip -n -9 > "$TMP"
chmod 0644 "$TMP"
mv "$TMP" "$ARCHIVE"
trap - EXIT HUP INT TERM
SHA=$(sha256sum "$ARCHIVE" | awk '{print $1}')
printf '%s  %s\n' "$SHA" "$(basename -- "$ARCHIVE")" > "$ARCHIVE.sha256"
chmod 0644 "$ARCHIVE.sha256"
printf '{"status":"DETERMINISTIC_ARCHIVE_BUILT","archive":"%s","sha256":"%s"}\n' "$ARCHIVE" "$SHA"
