"""make.fun entry: The Funniest One-Line Late Excuse."""
from pathlib import Path

OUTPUT_FILE = Path("/output/entry.txt")

EXCUSE = (
    "Sorry I'm late, I set my clocks ten minutes fast to fool myself, "
    "and it turns out I'm great at subtraction."
)


def main() -> None:
    # The entry is exactly the sentence: no trailing newline.
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
