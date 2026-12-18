"""Cat's Out-of-Office auto-reply entry."""

OOO_LINE = (
    "Temporarily unavailable: I am occupying the warm router until my regular staff returns."
)


def validate_line(line: str) -> None:
    """Validate that the OOO line is single-line, 12-14 words, and contains no URL."""
    if "\n" in line or "\r" in line:
        raise ValueError("OOO line must be a single line.")
    words = line.split()
    if not 12 <= len(words) <= 14:
        raise ValueError(f"OOO line must be 12-14 words, got {len(words)}.")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("OOO line must not contain a URL.")


def main() -> None:
    """Validate and print the one-line out-of-office auto-reply."""
    validate_line(OOO_LINE)
    print(OOO_LINE)


if __name__ == "__main__":
    main()
