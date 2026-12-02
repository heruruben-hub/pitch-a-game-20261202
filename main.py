#!/usr/bin/env python3
"""JUNK MAIL — a one-line game pitch.

Writes a single pitch line (max 140 characters) to entry.txt in the
output directory: $OUTPUT_DIR, else $MAKEFUN_OUTPUT_DIR, else /output.
Python 3 standard library only; no network access.
"""

import os

PITCH = (
    "JUNK MAIL: a roguelike where you're a spam email dodging filters "
    "and phishing traps to reach the one human who reads their inbox."
)


def main() -> None:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character in the file,
    # so the file must be exactly the pitch and nothing more.
    assert 1 <= len(PITCH) <= 140, "pitch must be 1-140 characters"
    assert "\n" not in PITCH, "pitch must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
