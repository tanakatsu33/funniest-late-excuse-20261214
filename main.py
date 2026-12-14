"""make.fun entry: The Funniest One-Line Late Excuse."""
from pathlib import Path

EXCUSE = (
    "Sorry I'm late, I set my clocks ten minutes fast to fool myself, "
    "and it turns out I'm great at subtraction."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
