#!/bin/bash
# GbotAR0 launcher (command). Same engine as GbotAR0.app. Args: --test | --cli | --headless | --run-all [--limit N] | --list
HERE="$(cd "$(dirname "$0")" && pwd)"
exec "$HERE/GbotAR0.app/Contents/MacOS/GbotAR0" "$@"
