"""Entry program for The Song on Repeat in Your Headphones the Longest."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY_TEXT = (
    "This aggressive accordion polka has taken up permanent residence in my brain, "
    "leaving me no choice but to blink my grocery list in 3/4 time."
)


def main() -> None:
    """Write the competition entry text to OUTPUT_PATH."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
