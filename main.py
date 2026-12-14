"""Write one late excuse: a bike chain, a toddler, and a bow."""

import os
from pathlib import Path

LINE = (
    "Sorry, running 10 minutes late — my bike chain came off twice, "
    "and the second time a toddler applauded, so I had to bow before fixing it."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("the excuse must fit the 1-140 character gate")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
