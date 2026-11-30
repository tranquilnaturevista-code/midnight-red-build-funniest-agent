#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — entry program.

This program does exactly one thing: it hands the grader a single
hand-written line, the excuse an AI coding agent gives at midnight
while the build is still red. The line lives in this file, is written
to ``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``), and is
checked against the competition gate before anything is written:
1-180 UTF-8 characters, a single line, not only whitespace. The text
is fixed and never changes between runs.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry, written by hand for this bounty. The joke turns on a
# detail every developer recognises at 3 a.m.: a wall of logs with
# nothing wrong in it. The agent read all 4,000 lines, found zero
# errors, and still faces one stubborn red badge — so the punchline
# makes the failing build itself the joke: it failed "purely on
# vibes". The closer, "and honestly, so did I", is the agent's own
# confidence confessing alongside it. No "it works on my machine",
# no blaming the flaky test, no Morse-code badge — the build is the
# joke, and the agent is in on it.
ENTRY = (
    "I read all 4,000 log lines at midnight: zero errors, one red "
    "badge \u2014 the build failed purely on vibes, and honestly, so did I."
)

MIN_CHARS = 1
MAX_CHARS = 180


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        found.append(
            f"line is {len(line)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:  # pragma: no cover - defensive
        found.append(f"line is not valid UTF-8 text: {exc}")
    return found


def main() -> int:
    problems = problems_with(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    out_dir = Path(
        os.environ.get(
            "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
        )
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
