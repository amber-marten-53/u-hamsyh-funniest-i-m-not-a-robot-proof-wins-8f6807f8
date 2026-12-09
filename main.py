"""Write the one-line humanity proof to /output/entry.txt."""

import os

OUTPUT = "/output/entry.txt"

# Entry verified after the anchor.
LINE = "I once got jealous of my Roomba and put a sock in its path on purpose."


def main() -> None:
    if not 1 <= len(LINE) <= 250 or not LINE.strip():
        raise ValueError("the entry must be 1 to 250 non-blank characters")
    if len(LINE.split()) > 25:
        raise ValueError("the entry must be at most 25 words")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
