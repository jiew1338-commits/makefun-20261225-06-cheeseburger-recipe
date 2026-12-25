#!/usr/bin/env python3
"""Cheeseburger recipe entry: publish the recipe text as entry.txt.

Running the script writes the recipe into the output directory chosen by
the ``ENTRY_OUT_DIR`` environment variable (falling back to ``/output``),
creating that directory first if needed, and echoes the same text to
stdout so a caller can see exactly what was published.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "Smash a salted beef patty on a screaming-hot pan, melt cheddar on "
    "top, stack on a toasted brioche bun with pickles, onion, lettuce, "
    "tomato and secret sauce, then eat immediately."
)


def main() -> int:
    if not TEXT.strip():
        print("recipe text is empty", file=sys.stderr)
        return 1

    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)

    destination = out / "entry.txt"
    destination.write_text(TEXT, encoding="utf-8")
    if destination.read_text(encoding="utf-8") != TEXT:
        print(f"written text does not match: {destination}", file=sys.stderr)
        return 1

    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
