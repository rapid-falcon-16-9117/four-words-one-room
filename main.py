#!/usr/bin/env python3
"""Four Words, One Room: the line you said out loud.

Writes the final one-line entry -- one sentence of context that makes
the room visible, then the blurted spoken line -- to entry.txt inside
the output directory the harness provides.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "My sister's wedding, two hundred guests, open mic. "
    '"He\'s going to leave her \u2014 wait, love her, love her."'
)


def pick_output_dir() -> Path:
    """Use the harness output dir when set, else the sandbox default."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(target)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    destination = pick_output_dir() / "entry.txt"
    size = len(ENTRY_TEXT)
    if not ENTRY_TEXT.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= size <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {size}")
    destination.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"entry.txt written: {size} characters")


if __name__ == "__main__":
    main()
