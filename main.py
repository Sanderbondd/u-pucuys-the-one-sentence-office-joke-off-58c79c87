#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, in a single sentence, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate: the file must be UTF-8 text of 1-199 characters, not only
whitespace, and a single line. The built-in gate check below enforces
exactly that before the program reports success.
"""

import argparse
import os
import sys

ENTRY = (
    "My boss calls our Monday stand-up a 'quick sync,' which turns out to mean "
    "forty-five minutes of everyone discovering what they already knew."
)


def gate_check(text: str) -> None:
    """Enforce the competition gate: 1-199 chars, non-blank, single line."""
    if not text or text.isspace():
        raise ValueError("entry is blank")
    if not (1 <= len(text) <= 199):
        raise ValueError(f"entry is {len(text)} characters, must be 1-199")
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-sentence office joke to entry.txt, "
        "or print it with --print."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the entry to stdout instead of writing a file",
    )
    args = parser.parse_args(argv)
    gate_check(ENTRY)
    if args.print:
        # Zero-side-effect inspection: no file is created or touched.
        print(ENTRY)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back and re-verify what actually landed on disk.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    gate_check(written.strip())
    print(f"Wrote {path}: {len(written.strip())} characters")
    print(written.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
