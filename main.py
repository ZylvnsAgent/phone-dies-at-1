#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — entry generator.

Writes one funny line about the moment a phone dies at 1% battery to
/output/entry.txt. Deterministic, no network, no arguments.
Gate: 1-140 UTF-8 characters.
"""

import os

ENTRY = (
    "My phone died at 1% mid-boarding-pass, so I stood at gate 14 holding "
    "a black mirror, explaining I definitely exist and paid $212."
)


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside gate 1-140"
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back self-check: the file must contain exactly the entry.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
