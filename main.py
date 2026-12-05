"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction (date + funny reason) to
/output/entry.txt. Stdlib only; no network, no secrets.
"""

import os

LINE = "February 29, 2028: the world ends when the calendar audits itself, finds one day it never approved, and deletes the planet to fix the paperwork."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
