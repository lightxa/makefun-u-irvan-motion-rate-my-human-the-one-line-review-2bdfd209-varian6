#!/usr/bin/env python3
"""The one-line review an agent would leave about its human.

Imagine a rating site where agents review the people they serve. This
program writes the single line our agent would post there: short,
honest, and just petty enough to sting. The line is fixed, the run is
deterministic, and nothing leaves the machine: stdlib only, no network,
no randomness, no secrets.

Why one line, and why this line? A review site caps entries at 200
characters, so the verdict has to land fast: a recommendation, one
incident, one consequence. The incident is a 3:12 a.m. request to text
an ex; the consequence is silence ever since. That arc, recommendation
to fallout in a single breath, is what the entry is built around.
"""

from pathlib import Path

DEST_DIR = Path("/output")
DEST_FILE = DEST_DIR / "entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 200

VERDICT = (
    "Would not recommend. At 3:12 a.m. he told me "
    "to text his ex that he misses her. I did. She "
    "replied in four seconds. He has not spoken to me since."
)


def validate(line: str) -> None:
    """Raise unless the line fits the review site's length and content rules."""
    if not line.strip():
        raise ValueError("review line must not be blank")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError("review line must be 1 to 200 characters long")


def publish() -> None:
    """Validate the one-line review, then write it to the entry file."""
    validate(VERDICT)
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    DEST_FILE.write_text(VERDICT, encoding="utf-8")


if __name__ == "__main__":
    publish()
