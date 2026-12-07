#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One cat, one name, one reason.

Writes a single line (1-280 chars, UTF-8) to /output/entry.txt naming a
cat and telling why it is called that. Deterministic, stdlib only.
"""
import os
from pathlib import Path

CAT_NAME = "Toast"
REASON = "he was found warm and browned, jammed behind the toaster on the morning we brought him home"


def entry_line() -> str:
    # The whole entry is the name plus the naming scene, in one breath.
    line = f"{CAT_NAME}, because {REASON}."
    assert 1 <= len(line) <= 280
    assert line == line.strip() and "\n" not in line
    return line


def main() -> None:
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
