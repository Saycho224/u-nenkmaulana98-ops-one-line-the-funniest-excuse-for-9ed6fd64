#!/usr/bin/env python3
"""Write the one-line entry for The Houseplant Held My Keys."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 my houseplant staged an intervention and "
    "wouldn't release my keys until I watered it and apologized."
)


def validate(text: str) -> None:
    """Raise ValueError unless text satisfies the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} is outside 1-200")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # Round-trip through UTF-8 to reject unencodable characters.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside.is_file():
        on_disk = beside.read_text(encoding="utf-8")
        try:
            validate(on_disk)
        except ValueError as exc:
            print(f"entry.txt beside main.py is invalid: {exc}", file=sys.stderr)
            return 1
        if on_disk != ENTRY:
            print("entry.txt beside main.py does not match ENTRY", file=sys.stderr)
            return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
