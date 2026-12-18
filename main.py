"""One Line: The Fridge at Midnight — make.fun entry.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "Opening the fridge at midnight is just doomscrolling with a door — "
    "same three condiments, same wilting spinach, yet I refresh every "
    "ten minutes in case the leftovers have posted something new."
)


def main() -> None:
    assert len(LINE) <= 280, "entry line exceeds the 280-character limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
