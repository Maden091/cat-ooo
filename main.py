"""Cat's Out-of-Office entry generator."""

import os
from pathlib import Path
import re

LINE = "Temporarily unavailable: I am occupying the warm router until my regular staff returns."
URL_PATTERN = re.compile(r"(?:https?://|ftp://|\bwww\.)", re.IGNORECASE)


def validate_line(text: str) -> None:
    """Validate that the output message is one line, 12-14 words, and has no URL."""
    if not text or text != text.strip():
        raise ValueError("Output line must be non-empty without leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Output line must be a single line.")
    words = text.split()
    if not (12 <= len(words) <= 14):
        raise ValueError(f"Output line must have 12-14 words, got {len(words)}.")
    if URL_PATTERN.search(text):
        raise ValueError("Output line must not contain a URL.")


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-blank, otherwise /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir) if env_dir else Path("/output")


def main() -> int:
    """Write LINE to entry.txt in the target output directory and print it."""
    validate_line(LINE)
    expected = f"{LINE}\n"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(expected, encoding="utf-8")
    if entry_path.read_text(encoding="utf-8") != expected:
        raise RuntimeError(f"Verification failed for {entry_path}.")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
