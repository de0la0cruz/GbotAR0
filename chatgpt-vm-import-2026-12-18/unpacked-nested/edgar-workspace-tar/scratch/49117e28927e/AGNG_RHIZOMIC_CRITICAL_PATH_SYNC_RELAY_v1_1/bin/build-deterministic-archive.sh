#!/bin/sh
set -eu
package_root=${1:-.}
output=${2:-../AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_1.tar.gz}
exec node "$(dirname "$0")/build-deterministic-archive.mjs" --package-root "$package_root" --output "$output"
