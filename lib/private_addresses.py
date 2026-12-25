"""Read this machine's private address note. The real addresses are never in the repository.

Order: $GBOTAR0_ADDRESSES, state/private-addresses.env in this checkout, ~/.gbotar0/private-addresses.env.
"""
from __future__ import annotations

import os
import re
from pathlib import Path

NOTE = "private-addresses.env"
PLACEHOLDER = re.compile(r"\b(?:STUDIO|MINI|AIR)_(?:LAN_IP|TAILSCALE_IP|TAILNET_NAME|LOCAL_NAME)\b")
_LINE = re.compile(r"^([A-Z][A-Z0-9_]*)=([^\s#]+)")


class AddressMissing(SystemExit):
    """Stops a command with one plain line instead of a guess."""


def note_paths() -> list[Path]:
    home = Path(os.environ.get("GBOTAR0_HOME", Path(__file__).resolve().parents[1]))
    given = os.environ.get("GBOTAR0_ADDRESSES")
    return ([Path(given)] if given else []) + [home / "state" / NOTE, Path.home() / ".gbotar0" / NOTE]


def lookup(name: str) -> str:
    """The real value, or an empty string."""
    for path in note_paths():
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for line in lines:
            m = _LINE.match(line)
            if m and m[1] == name:
                return m[2]
    return ""


def address(name: str) -> str:
    value = lookup(name)
    if not value:
        raise AddressMissing(
            f"STOP: {name} is not in this machine's private address note (~/.gbotar0/{NOTE}). See docs/LLM-Master-Skill.md."
        )
    return value


def expand(text: str) -> str:
    """Fill in every placeholder the note knows. Unknown ones stay as they are."""
    return PLACEHOLDER.sub(lambda m: lookup(m[0]) or m[0], text)


def public_host() -> str:
    given = os.environ.get("WF_MCP_PUBLIC_HOST", "")
    return given if given and not PLACEHOLDER.search(given) else address("MINI_TAILNET_NAME")
