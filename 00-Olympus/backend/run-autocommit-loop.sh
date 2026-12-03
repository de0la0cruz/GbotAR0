#!/bin/bash
# GAR-78 fallback runner: loops auto-commit-push-5m.sh every 300 s from a process that already holds macOS
# Desktop/iCloud (TCC) access. launchd-spawned jobs are denied ~/Desktop until Full Disk Access is granted
# to /bin/bash + node (user action in System Settings). Single-instance via the script's own lock.
while true; do /bin/bash "$(dirname "$0")/auto-commit-push-5m.sh"; sleep 300; done
