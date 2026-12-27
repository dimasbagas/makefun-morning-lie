"""The lie you tell yourself every morning - a one-sentence entry."""

import os

ENTRY = "Tonight I'll sleep early, I whisper at 7 a.m. to the same ceiling that watched me scroll until 2."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
