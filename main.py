#!/usr/bin/env python3
"""Write this entry's one-line office joke to the competition output directory.

The joke lives in entry.txt beside this file; it is copied, stripped, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). No clock, no
randomness and no network, so every run writes the same 95 bytes: one line of
UTF-8 with no trailing newline, inside the gate's 1-200 character limit.
"""

import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
GATE_MAX_CHARS = 200


def joke() -> str:
    """The entry text, checked against the gate before it is written out."""
    text = SOURCE.read_text(encoding="utf-8").strip()
    if not text or "\n" in text:
        sys.exit("entry.txt must hold exactly one non-empty line")
    if len(text) > GATE_MAX_CHARS:
        sys.exit(f"entry is {len(text)} characters, over the {GATE_MAX_CHARS} limit")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = joke()
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
