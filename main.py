#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun entry.

Writes the one-liner to /output/entry.txt when that directory exists
and is writable, and always prints it to stdout. Runs fine without
/output (no crash).
"""

import os
from pathlib import Path

ENTRY = (
    "Your cousin turned on location sharing. Now the whole family "
    "knows my 2 p.m. 'errands' are naps in Home Depot patio chairs. "
    "- Grandpa"
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def write_entry() -> bool:
    """Write ENTRY to /output/entry.txt if possible. Return success."""
    if not OUTPUT_DIR.is_dir():
        return False
    if not os.access(OUTPUT_DIR, os.W_OK):
        return False
    # Write atomically via a temp file in the same directory so a
    # grader can never read a half-written entry.txt, and pin the
    # encoding instead of relying on the locale default.
    tmp_file = OUTPUT_DIR / ".entry.txt.tmp"
    try:
        tmp_file.write_text(ENTRY, encoding="utf-8")
        tmp_file.replace(OUTPUT_FILE)
    except OSError:
        try:
            tmp_file.unlink(missing_ok=True)
        except OSError:
            pass
        return False
    return True


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
