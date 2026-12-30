#!/usr/bin/env python3
"""make.fun entry: Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writes exactly one sentence (the keys' own excuse) to /output/entry.txt.
Standard library only, no network, deterministic.
"""
import os
import sys

ENTRY = (
    "You dropped me on the driveway concrete 47 times this year, "
    "so I locked myself inside and you can knock exactly 47 times "
    "before I even look at the latch."
)

DEFAULT_DIR = "/output"
LOCAL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, limit is %d" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_entry(directory):
    validate(ENTRY)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return path


def main():
    target = os.environ.get("ENTRY_DIR") or DEFAULT_DIR
    try:
        path = write_entry(target)
    except OSError as exc:
        # /output missing or read-only (e.g. local dev box): use ./output
        print("cannot write to %s (%s); using %s" % (target, exc, LOCAL_DIR),
              file=sys.stderr)
        path = write_entry(LOCAL_DIR)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
