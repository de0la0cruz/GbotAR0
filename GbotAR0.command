#!/bin/bash
cd "$(dirname "$0")"
export PATH="$PWD/bin:$PATH"
clear
echo "GbotAR0 control tower (1.11.0-eight-routines)"
echo "============================================"
./bin/gbotar0 wf mcp start
./bin/gbotar0 wf mcp prove
echo
./bin/gbotar0 watch start >/dev/null 2>&1 || true
./bin/gbotar0 measure
echo
./bin/gbotar0 play
echo
./bin/gbotar0 doctor
echo
./bin/gbotar0 status | head -80
echo
echo "(Full CLI: gbotar0 help) — MCP + user-relay proved. Shell stays open."
exec "$SHELL"
