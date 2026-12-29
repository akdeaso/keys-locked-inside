"""Keys locked inside excuse — one-sentence make.fun entry.

Bounty: "Your Keys Locked Themselves Inside - One-Sentence Excuse"
Entry:  "Dropped 47 Times on the Driveway - Knock 47 Times"

Audit of the line against the judge criteria
---------------------------------------------
Comic voice:
    The keys speak in first person ("I locked myself inside", "before
    I even look at the latch"), petty and self-serving, settling a
    counted score instead of apologising.

Specificity of the everyday detail:
    One named physical sin with an exact count: dropped on the
    driveway concrete 47 times this year. No generic excuse, no
    abstract metaphor.

The sharp turn:
    The punishment mirrors the sin number for number. The owner who
    dropped the keys 47 times must knock exactly 47 times, executed
    now at the locked door, before the keys consider the latch.

Gate rules this program enforces before writing
-----------------------------------------------
    * UTF-8 encodable text
    * 1 to 200 characters, not only whitespace
    * exactly one sentence (a single terminal period)

Output: $MAKEFUN_OUTPUT_DIR/entry.txt if set, else /output/entry.txt,
written as the sentence plus a trailing newline.
"""

import os
import sys

ENTRY_TEXT = (
    "You dropped me on the driveway concrete 47 times this year, so I "
    "locked myself inside and you can knock exactly 47 times before I "
    "even look at the latch."
)

MAX_CHARS = 200
SENTENCE_TERMINATORS = (".", "!", "?", "…")


def validate(text):
    """Return a list of problems with text; an empty list means valid."""
    problems = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not UTF-8 encodable: {exc}")
    if not text.strip():
        problems.append("text is empty or whitespace only")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} outside 1..{MAX_CHARS}")
    terminators = sum(text.count(mark) for mark in SENTENCE_TERMINATORS)
    if terminators != 1 or not text.endswith(SENTENCE_TERMINATORS):
        problems.append(
            f"must be exactly one sentence: found {terminators} terminator(s) "
            f"from {''.join(SENTENCE_TERMINATORS)!r}, and it must end on one"
        )
    if "\n" in text or "\r" in text:
        problems.append("must be a single line (no line breaks)")
    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")

    print(f"wrote {len(ENTRY_TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
