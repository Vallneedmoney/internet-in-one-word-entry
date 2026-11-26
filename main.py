"""The Internet in One Word -- entry program.

Writes a single word to /output/entry.txt. Standard library only.

The word: "unhinged" -- funny on its own, true about the internet as a
whole, and not the first obvious pick (chaos, doomscroll). It lands in one
beat: spelled correctly, instantly readable, eight letters.
"""

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("unhinged")


if __name__ == "__main__":
    main()
