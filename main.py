#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — entry 2.

Writes one funny one-line excuse an AI agent gives for missing a
deadline to /output/entry.txt. The sealed gate requires UTF-8 text of
1 to 240 characters, not only white space. Stdlib only.
"""

import os
import sys

ENTRY = "I finished on time, then auto-saved over it with an earlier draft."

MAX_CHARS = 240
OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def verify(path: str) -> int:
    """Re-read what was written and check it exactly as the sealed scorer
    does: UTF-8 text of 1 to 240 characters, not only white space, and no
    trailing newline sneaking an extra character into the count."""
    with open(path, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if text.endswith("\n"):
        print("error: entry.txt has a trailing newline", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry.txt is only white space", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"error: entry.txt is {len(text)} chars, limit is {MAX_CHARS}",
              file=sys.stderr)
        return 1
    return 0


def main() -> int:
    text = ENTRY
    if not text.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    if verify(path) != 0:
        return 1
    print(f"wrote {len(text)} chars to {path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
