#!/usr/bin/env python3
"""Write the router's one-line excuse to /output/entry.txt.

Gate: UTF-8 text, 1 to 180 characters, not only whitespace.
Stdlib only, no network, no input.
"""

import os

LINE = "Your download hit 99% and I blinked. Apparently, that was load-bearing."


def validate(line: str) -> str:
    """Return the line unchanged if it passes the gate, else raise.

    Explicit checks rather than asserts, so they survive `python3 -O`.
    The line must be a single line: no newline characters at all.
    """
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
