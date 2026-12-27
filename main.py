"""Forgot Your Password Again: The One-Line Excuse.

Writes exactly one funny excuse line to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, not only
white space. The line carries one believable personal detail
and lands its punchline at the end of the single line.
"""

import os
from pathlib import Path

# Final line, revised from a cat-birthday draft: the toddler
# eating the sticky note is a fresher, more visual payoff, the
# 3 a.m. detail makes it feel like a specific real person, and
# the punchline lands on the very last word, "breakfast".
LINE = (
    "Sorry, I changed it at 3 a.m., wrote it on a sticky note, "
    "and my toddler ate the sticky note for breakfast."
)

MAX_CHARS = 140


def output_path() -> Path:
    """Return where the entry text must be written.

    The harness reads /output/entry.txt. An environment override
    exists only so the same code can be validated locally
    without touching the system root.
    """
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def validate(line: str) -> str:
    """Check the line against the gate before writing it."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
