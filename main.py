"""Print one shameless excuse, spoken by a retired umbrella."""

from pathlib import Path

EXCUSE = (
    "I covered your head, your laptop, and once a sandwich through a "
    "hundred drizzles, but sideways rain before your 9am meeting "
    "was not in my contract, so I flipped and took my accrued leave."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
