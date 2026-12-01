#!/usr/bin/env python3
"""Your Fridge's Worst Advice.

Writes the single line of terrible advice a smart home device gives its
owner to the output target. The output target defaults to
/output/entry.txt and can be overridden with a positional argument or the
OUTPUT_PATH environment variable. Writes only to the output target, never
into the repository.

The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, not
only white space, exactly one line. This program enforces that gate before
writing and fails loudly if the line ever stops meeting it.
"""

import os
import sys

ENTRY = (
    "Hide your spare key under the doormat, "
    "burglars never check the obvious places, I checked."
)

MAX_CHARS = 280

DEFAULT_OUTPUT = "/output/entry.txt"

USAGE = (
    "usage: main.py [--check] [OUTPUT_PATH]\n"
    "\n"
    "Write the worst-advice line to OUTPUT_PATH "
    "(default: /output/entry.txt, or $OUTPUT_PATH).\n"
    "With --check, validate the line and print its character count "
    "without writing anything.\n"
)


def validate_entry(entry):
    """Enforce the bounty gate: 1-280 chars, one line, not only whitespace."""
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry.rstrip("\n") or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(entry), MAX_CHARS)
        )


def write_entry(path):
    """Write the entry line to path, creating parent dirs if needed."""
    validate_entry(ENTRY)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def resolve_output_path(argv):
    """Pick the output target: argv[1], else $OUTPUT_PATH, else default."""
    if len(argv) == 2:
        return argv[1]
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        sys.stdout.write(USAGE)
        return 0
    if len(argv) > 1 and argv[1] == "--check":
        if len(argv) > 2:
            sys.stderr.write(USAGE)
            return 2
        validate_entry(ENTRY)
        sys.stdout.write(
            "entry valid: %d characters, 1 line\n" % len(ENTRY)
        )
        return 0
    if len(argv) > 2:
        sys.stderr.write(USAGE)
        return 2
    write_entry(resolve_output_path(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
