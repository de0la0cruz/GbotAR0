#!/bin/bash
# Cosmos real-time writer launcher (additive). Same /bin/bash launcher pattern as the existing 5-minute loops.
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
unset GH_TOKEN GITHUB_TOKEN
cd "$HOME/.cosmos-rt" || exit 1
exec python3 "$HOME/.cosmos-rt/cosmos_rt.py" run
