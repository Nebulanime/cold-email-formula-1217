"""Bounty entry writer for The Cold-Email Subject Line Formula."""

from pathlib import Path


ENTRY = """Formula: [Name], [specific observation] — intentional?
Example: Chris, your pricing page hides annual plans — intentional?"""

CHARACTER_LIMIT = 280
WORD_LIMIT = 39
LINE_LIMIT = 2
OUTPUT_DIR = "/output"
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def validate_entry(entry: str) -> None:
    """Validate the entry against the bounty formatting limits."""
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > CHARACTER_LIMIT:
        raise ValueError(f"entry must be at most {CHARACTER_LIMIT} characters")
    if len(entry.split()) > WORD_LIMIT:
        raise ValueError(f"entry must be at most {WORD_LIMIT} words")
    if len(entry.splitlines()) != LINE_LIMIT:
        raise ValueError(f"entry must contain exactly {LINE_LIMIT} lines")


def write_entry(entry: str) -> None:
    """Create the output directory and write the entry verbatim."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as output:
        output.write(entry)


def main() -> None:
    """Validate and persist the bounty entry."""
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
