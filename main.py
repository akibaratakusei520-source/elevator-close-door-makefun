"""Excuse from an elevator that stopped between floors."""

import os

LINE = (
    "I parked between 7 and 8 so the man who pounds my Close Door "
    "button every morning could finally enjoy being the one who waits."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
