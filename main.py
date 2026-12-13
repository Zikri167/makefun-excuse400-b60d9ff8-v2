"""Produce the contest entry: a single excuse, saved as plain text.

The whole program is deliberately tiny. It builds the excuse,
makes sure the output folder exists, and drops the sentence
into entry.txt with exactly one trailing newline.
"""

from pathlib import Path

# The excuse itself, kept in two readable halves.
FIRST_HALF = "The other 399 lines are load-bearing comments"
SECOND_HALF = "explaining why we don't touch the first line."
EXCUSE = FIRST_HALF + " " + SECOND_HALF

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def write_entry():
    """Write the excuse to disk, one line, UTF-8, newline at the end."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    payload = EXCUSE + "\n"
    OUTPUT_FILE.write_text(payload, encoding="utf-8")


# Run only when executed directly, not when imported.
if __name__ == "__main__":
    write_entry()
