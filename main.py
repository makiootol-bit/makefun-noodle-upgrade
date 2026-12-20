#!/usr/bin/env python3
"""Write the one-packet noodle upgrade sentence to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Fry the seasoning packet in 20g brown butter with 1 tsp chili crisp "
    "for 30 seconds until brick-red and hazelnut-sweet, then toss the "
    "noodles glossy, nutty, crackling-hot."
)


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 180, "entry must be 1-180 characters"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.endswith("."), "entry must be one complete sentence"
    assert entry.count(".") == 1, "entry must contain exactly one sentence"


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
