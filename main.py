#!/usr/bin/env python3
"""Indonesia in One Line - make.fun entry.

Writes a single 1-280 char line promoting Indonesia to /output/entry.txt.
Standard library only. Deterministic. No network. No external file reads.
"""

import os

# Named constants the line is assembled from.
ISLAND = "Run"
SEA = "the Banda Sea"
TRADE_FACT = "once traded for Manhattan"
SPICE = "nutmeg"
SPICE_DETAIL = "split a ripe nutmeg with your thumb and scarlet mace peels off the seed like lace"
CLOSING_IMAGE = "outrigger canoes are pulling up on the white sand behind the grove"

def build_entry_line():
    """Assemble the entry line from the named constants."""
    return (
        "On " + ISLAND + ", a speck in " + SEA + " " + TRADE_FACT + ", "
        + SPICE_DETAIL + " — " + CLOSING_IMAGE + "."
    )


ENTRY_LINE = build_entry_line()


def validate_line(line):
    """Check the entry is one line of 1-280 chars; return it unchanged."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 chars, got %d" % len(line))
    return line


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    line = validate_line(ENTRY_LINE)
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
