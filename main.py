"""Deterministic entrypoint for The One-Sentence Office Joke-Off."""

from pathlib import Path
import sys

# Draft candidate pending Round 1 & Round 2 evolutionary tournament selection.
ENTRY = (
    "Eight of us still attend a weekly sync scheduled by a manager who quit in "
    "2023, and last Tuesday we voted to make it an hour."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 199


def validate_entry(text: str) -> bytes:
    """Validate gate requirements and return exact UTF-8 bytes."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line without line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} exceeds {MAX_CHARS} characters.")
    encoded = text.encode("utf-8")
    return encoded


def write_entry(output_path: Path = DEFAULT_OUTPUT) -> int:
    """Write validated joke bytes deterministically with no trailing newline."""
    payload = validate_entry(ENTRY)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    return len(payload)


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
