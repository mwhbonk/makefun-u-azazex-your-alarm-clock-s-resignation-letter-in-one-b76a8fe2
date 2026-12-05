#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one line (163 characters) to /output/entry.txt: the resignation
letter of an alarm clock that has finally had enough of its owner.

The line is a real resignation in the clock's own voice: a formal
address, a dated last day, a counted grievance (six years rung on time,
struck silent nine times a morning), and a handover note (the kettle
covers the shift). The humour comes from how seriously the clock takes
its job, not from a punchline bolted on.

Deterministic: no input, no network, no randomness, no clock. Every run
writes the exact same bytes.
"""

import os

LINE = (
    "Dear Owner, I resign, effective 06:00 tomorrow. "
    "Six years I have rung on time and been struck silent "
    "nine times a morning; the kettle has agreed to cover my shift."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")

# The gate: 1-199 characters of non-blank UTF-8 text. Refuse to write
# anything else rather than silently submitting an invalid entry.
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise SystemExit(f"entry is {len(LINE)} chars, outside the 1-199 gate")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
