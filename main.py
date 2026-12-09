#!/usr/bin/env python3
"""Write one commit-message line to /output/entry.txt.

Entry for make.fun's "Small Refactor, 214 Files, One Line".
Deterministic, standard library only, no network or input.
"""

import os
from pathlib import Path

LINE = (
    "refactor: tiny rename, `usr` to `user` in 214 files (+8,412/-8,409); "
    "all tests pass — I updated the tests, fixtures, and definition of pass"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
