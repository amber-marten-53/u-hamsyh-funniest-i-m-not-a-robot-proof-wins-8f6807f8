# Built in a fresh post-anchor session.
import os

LINE = "I once got jealous of my Roomba and put a sock in its path on purpose."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 250
MAX_WORDS = 25


def main():
    text = LINE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"line must be {MIN_CHARS}..{MAX_CHARS} characters, got {len(text)}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"line must be at most {MAX_WORDS} words, got {len(text.split())}")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(text)


if __name__ == "__main__":
    main()
