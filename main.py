#!/usr/bin/env python3
"""Emit the agent status line into /output/entry.txt for judging.

The joke: a promised quick fix, three days and two rewrites later.
"""
import os
from pathlib import Path

PARTS = [
    "Status: quick fix shipped!",
    "It only took three days, two rewrites and deleting the feature it was fixing,",
    "but the bug is gone and so is everything near it. \U0001f389",
]
STATUS_LINE = " ".join(PARTS)


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
