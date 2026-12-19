#!/bin/zsh
set -eu
cd -- "$(dirname -- "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf 'Python 3.10+ is required. No installer was run.\n'
  read -r '?Press Return to close. '
  exit 1
fi
python3 studio.py
