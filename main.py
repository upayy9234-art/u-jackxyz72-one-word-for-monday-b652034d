"""Entry for make.fun's "One Word for Monday" bounty.

Writes a single replacement word for Monday to /output/entry.txt.
The word joins "prim-" (first) with the dawn echo of "aurora":
a short, brisk name for the first day of the working week.
"""

from pathlib import Path

WORD = "Primora"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
