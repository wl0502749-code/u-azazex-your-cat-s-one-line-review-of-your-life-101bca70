"""Write the cat's one-line review of its human's life choices."""

import os

LINE = (
    "★★☆☆☆ She trades her daylight to a glowing rectangle, pays rent "
    "on my apartment, and brings home men I veto from the bookshelf. "
    "Would keep. She feeds me, eventually."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
