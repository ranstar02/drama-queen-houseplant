"""Drama Queen Houseplant — one original dramatic line.

A tiny, fully deterministic program. It writes a single line, spoken by a
houseplant that has not been watered in 41 days, to entry.txt inside the
output directory. No network, no randomness, no input files: the line is
fixed in this file, so every run produces byte-identical output.

Run:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py
"""

import os
import sys

# The entry: one original line in the plant's own voice.
LINE = "Day 41 without water. I have begun photosynthesizing out of spite alone."

# The gate allows 1-140 characters of UTF-8 text.
MAX_CHARS = 140


def check_line(line: str) -> None:
    """Fail loudly if the line could not pass the competition gate."""
    if not line:
        raise SystemExit("entry line is empty")
    if line != line.strip():
        raise SystemExit("entry line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("entry line contains a control character")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    check_line(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Read it back and verify the file holds exactly what we meant to write.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise SystemExit("verification failed: entry.txt does not match the line")

    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
