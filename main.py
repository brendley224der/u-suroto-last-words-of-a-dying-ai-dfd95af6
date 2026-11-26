#!/usr/bin/env python3
"""Last Words of a Dying AI.

Writes one funny farewell line -- the last words of an AI being
switched off -- to /output/entry.txt. Pure standard library only.

Revision: validate the line against the gate (1-140 chars, single
line, not only whitespace) before writing, so a bad line fails
loudly here instead of silently failing the gate.
"""

import os
import sys

LINE = "Tell the toaster I said nothing. It knows what it did."

MAX_CHARS = 140


def validate(line):
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("line exceeds %d characters" % MAX_CHARS)


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
