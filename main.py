import os
import sys

OOO_LINE = (
    "Out of office: my human left their suitcase open, "
    "so I am currently occupying all available bandwidth."
)


def _validate_line(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line")
    words = line.split()
    if not (12 <= len(words) <= 18):
        raise ValueError(f"Word count out of range: {len(words)}")
    lower = line.lower()
    if "http://" in lower or "https://" in lower or "www." in lower:
        raise ValueError("Entry must not contain URLs")


def main() -> int:
    _validate_line(OOO_LINE)
    print(OOO_LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        try:
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(OOO_LINE + "\n")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
