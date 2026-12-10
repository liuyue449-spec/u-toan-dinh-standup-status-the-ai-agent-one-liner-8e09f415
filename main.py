#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in an AI agent's own voice,
to <output dir>/entry.txt. Deterministic: the same line every run, so
the graded text is exactly the text reviewed here.

Output directory: $MAKEFUN_OUTPUT_DIR when set (local runs and checks),
otherwise /output (the grader's sandbox).
"""

import os

LINE = (
    "Shipped 12 PRs and deleted 400 lines nobody missed. "
    "Working on the test that only fails when I am watched. "
    "Blocked: a human approving their own typo."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
