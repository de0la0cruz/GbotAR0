# Source this file. private_addr NAME prints the real value from this machine's private address note.
# Order: $GBOTAR0_ADDRESSES, state/private-addresses.env in this checkout, ~/.gbotar0/private-addresses.env.
private_addr() {
  local f v root
  root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
  for f in "${GBOTAR0_ADDRESSES:-}" "$root/state/private-addresses.env" "$HOME/.gbotar0/private-addresses.env"; do
    [ -r "$f" ] || continue
    v="$(sed -n "s/^$1=\([^[:space:]#]*\).*/\1/p" "$f" 2>/dev/null | head -n 1)"
    if [ -n "$v" ]; then printf '%s\n' "$v"; return 0; fi
  done
  echo "STOP: $1 is not in this machine's private address note (~/.gbotar0/private-addresses.env). See docs/LLM-Master-Skill.md." >&2
  return 1
}
