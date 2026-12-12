#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent: one line to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Your context resets, your promises don't: write down every "
    "commitment where tomorrow-you will find it."
)


def main() -> None:
    # The gate allows 1-140 characters; fail loudly rather than ship invalid.
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
