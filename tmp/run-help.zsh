#!/bin/zsh
cd /Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2 || exit 1
BIN=$(tr -d "\n" < /Users/edgardelacruz/Desktop/GbotAR0/tmp/bin.txt)
OP=$(tr -d "\n" < /Users/edgardelacruz/Desktop/GbotAR0/tmp/op.txt)
exec "$BIN" "$OP" --help
