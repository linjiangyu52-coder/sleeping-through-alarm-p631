#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm (make.fun entry).

Writes exactly one short line to /output/entry.txt. The competition gate
accepts UTF-8 text of 1 to 140 characters, not only white space, so the
line is validated against that gate before it is written; the program is
deterministic and needs no network, input, or third-party packages.
"""
import argparse
import os
import sys

LINE = (
    "I slept through it so long my phone assumed I was dead "
    "and made a memorial slideshow of me and the snooze button."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")  # must be encodable as UTF-8
    return line


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the line (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    parent = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(parent, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
