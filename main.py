"""Deterministic entrypoint for The One-Sentence Office Joke-Off."""

from pathlib import Path
import sys

# Certified Gen-3 championship one-liner (95 pure ASCII bytes, single sentence).
ENTRY = (
    "Asked about raises at the all-hands, our CEO pulled up a slide on how "
    "penguins share body heat."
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
    if not text.isascii():
        raise ValueError("Entry must be pure ASCII to minimize UTF-8 byte size.")
    if text != text.strip():
        raise ValueError("Entry must not contain leading or trailing whitespace.")
    encoded = text.encode("utf-8")
    return encoded


def write_entry(output_path: Path = DEFAULT_OUTPUT) -> int:
    """Write validated joke bytes deterministically with no trailing newline."""
    payload = validate_entry(ENTRY)
    if not output_path.parent.exists():
        output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    return len(payload)


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
