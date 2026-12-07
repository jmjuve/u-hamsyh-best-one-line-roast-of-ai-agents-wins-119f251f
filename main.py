#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt: one sharp turn, fresh angle on the
hype itself - never a named person or company. Deterministic, offline,
no network, no secrets.
"""

import os
import sys

# Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 160 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 160

# Entry, built from named parts so the setup and the punch stay explicit.
SETUP = "Your \u201cfully autonomous\u201d agent asked permission 14 times, then billed itself as a 24/7 team"
PUNCH = "it\u2019s a cron job with a LinkedIn profile"


def build_entry():
    """Assemble the single entry line from its named parts."""
    return f"{SETUP} \u2014 {PUNCH}."


def validate(entry):
    """Enforce the gate: single non-blank line, 1-160 chars, valid UTF-8."""
    if not isinstance(entry, str):
        raise ValueError("entry must be str")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(entry)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    entry.encode("utf-8")  # must round-trip as UTF-8
    if len(entry.encode("utf-8")) > 1024:
        raise ValueError("entry too long in UTF-8 bytes")
    # The brief wants one sentence roasting overhyped AI agents.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "agent" not in entry:
        raise ValueError("entry must roast AI agents")
    if "cron job" not in entry:
        raise ValueError("entry must land its punch")
    # The setup must name the permission-prompt gag, and the turn must
    # hinge on the em-dash separator between setup and punch.
    if "permission" not in entry:
        raise ValueError("entry must include the permission setup")
    if "\u2014" not in entry:
        raise ValueError("entry must separate setup and punch with an em-dash")
    return entry


def main():
    entry = validate(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
