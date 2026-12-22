"""One line spoken by the Christmas tree itself on Christmas morning.

The program writes exactly that line to /output/entry.txt. The line is a
single concrete grievance from a tree that has held ornaments, lights and a
star for weeks, with the twist saved for the last words.
"""

import os

LINE = (
    "I have held your crooked star, forty glass balls and a string of "
    "lights since December 1st, so this morning the only present I want "
    "is to finally sit down."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, limit is 200")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
