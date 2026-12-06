"""Drop It Like It's Prod entry runner.

Reads the one-line excuse from entry.txt and writes it, exactly as
written, to /output/entry.txt for the house judge to score.
"""

from pathlib import Path

ENTRY_NAME = "entry.txt"
OUTPUT_PATH = Path("/output/entry.txt")


def load_excuse() -> str:
    """Return the excuse text stored beside this script."""
    return (Path(__file__).resolve().parent / ENTRY_NAME).read_text(encoding="utf-8")


def publish(text: str) -> int:
    """Write the excuse to the judge's output path; return its length."""
    if not text.strip():
        raise ValueError("entry.txt is empty; nothing to publish")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    return len(text)


def main() -> int:
    excuse = load_excuse()
    count = publish(excuse)
    print(f"published {count} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
