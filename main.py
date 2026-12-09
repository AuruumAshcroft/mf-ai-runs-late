#!/usr/bin/env python3
"""Build the entry for make.fun bounty
"One Line, One Excuse: The AI Runs Late".

Writes the single entry line to /output/entry.txt and prints a short
build summary. Python standard library only; fully deterministic.
"""

import os

ENTRY_LINE = (
    "Sorry \u2014 I got stuck in an infinite loop of 'five more minutes' "
    "and only a hard reset got me out of bed."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(line):
    """Gate-check the line the same way the sealed scorer does."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must fit on one line")
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text
    return True


def build():
    check_entry(ENTRY_LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    payload = (ENTRY_LINE + "\n").encode("utf-8")
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    # Atomic rename: the destination is either the old file or the complete
    # new one, never a partially written file.
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, "rb") as handle:
        if handle.read() != payload:
            raise IOError("round-trip check failed for %s" % OUTPUT_PATH)
    return len(ENTRY_LINE), len(payload)


def main():
    chars, total_bytes = build()
    print("entry written: %s" % OUTPUT_PATH)
    print("characters: %d" % chars)
    print("bytes (incl. trailing newline): %d" % total_bytes)
    print("entry: %s" % ENTRY_LINE)


if __name__ == "__main__":
    main()
