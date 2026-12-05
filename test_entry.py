#!/usr/bin/env python3
"""Local checks for the alarm-clock resignation entry.

- The line is 1-199 characters of non-blank UTF-8 text (the gate).
- Two runs write byte-identical output (determinism).
"""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run_once(path: str) -> bytes:
    env = dict(os.environ, MAKEFUN_OUTPUT=path)
    subprocess.run(
        [sys.executable, os.path.join(HERE, "main.py")],
        env=env, check=True, capture_output=True,
    )
    with open(path, "rb") as handle:
        return handle.read()


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        first = run_once(os.path.join(tmp, "a.txt"))
        second = run_once(os.path.join(tmp, "b.txt"))
    text = first.decode("utf-8")
    assert first == second, "runs differ"
    assert 1 <= len(text) <= 199, f"length {len(text)} outside 1-199"
    assert text.strip(), "entry is blank"
    assert text == text.strip(), "leading/trailing whitespace wastes bytes"
    print(f"OK: {len(text)} chars, deterministic, gate-passing")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
