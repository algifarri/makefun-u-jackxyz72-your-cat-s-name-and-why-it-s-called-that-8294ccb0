#!/usr/bin/env python3
"""Write one original line: a cat's name and why it's called that.

Entry contract: exactly one line of plain text (1-280 chars, UTF-8) at
/output/entry.txt. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "Toast, because he was found warm and browned, jammed behind the "
    "toaster on the morning we brought him home."
)


def main() -> None:
    # One cat, one name, one reason: Toast, found warm behind the toaster.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
