"""Write a one-line Yelp review from a boxed starter Pokemon."""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Squirtle, level 12: he chose me, won one gym, then boxed me for "
    "214 hours beside 30 Pidgeys named 'trade' while my replacement ate Rare "
    "Candies. Starter? Storage."
)


def check(line: str) -> str:
    """Refuse anything that is not one review line inside the gate."""
    if not 1 <= len(line) <= 199 or "\n" in line or not line.strip():
        raise ValueError("review must be a single line of 1-199 characters")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
