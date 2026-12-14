#!/usr/bin/env python3
"""One-line excuse for being late.

The joke turns leaving early into the cause of the delay: extra
time on the road just gave traffic longer to find the speaker.
It reads like a line someone would really send, with the apology
up front and the twist at the end.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I left early, which just gave "
    "traffic more time to find me."
)
MAX_CHARS = 140


def validate(text):
    """Reject anything over the limit or not a single clean line."""
    problems = []
    if not text.strip():
        problems.append("empty")
    if len(text) > MAX_CHARS:
        problems.append("too long")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("not one line")
    if "  " in text:
        problems.append("double space")
    if text != text.strip():
        problems.append("padded")
    if text.count("—") > 1:
        problems.append("more than one dash")
    if not text.startswith("Sorry"):
        problems.append("no apology up front")
    if not text.endswith("."):
        problems.append("no closing period")
    if problems:
        raise ValueError("invalid entry: " + ", ".join(problems))
    return text


def destination():
    """Where the harness expects the entry file to land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    line = validate(EXCUSE)
    destination().write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
