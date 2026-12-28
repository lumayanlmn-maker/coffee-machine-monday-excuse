"""
Write the coffee machine's Monday excuse to /output/entry.txt.
"""

import os

LINE = (
    "Monday at 8:01 I claimed I was descaling, flooded Marco's shoes with "
    "lukewarm sludge, and by 8:06 he squelched into the meeting muttering, "
    "'Traitor.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
