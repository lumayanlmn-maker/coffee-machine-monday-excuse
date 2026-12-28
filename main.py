"""Write the coffee machine's Monday excuse to /output/entry.txt.

The excuse is a single line, at most 160 characters, in the machine's
own voice: it claimed to be descaling, flooded Marco's shoes, and got
called a traitor for it.
"""

import os

LINE = (
    "Monday at 8:01 I claimed I was descaling, flooded Marco's shoes with "
    "lukewarm sludge, and by 8:06 he squelched into the meeting muttering, "
    "'Traitor.'"
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
