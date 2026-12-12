"""Funniest Excuse for Being Late (200-char edition) — make.fun entry.

Writes one line (max 200 chars) to /output/entry.txt.
"""

import os

LINE = (
    "I left on time, then my navigation rerouted me down my childhood "
    "street, and I had to drive past the old house twice like a normal, "
    "well-adjusted adult."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
