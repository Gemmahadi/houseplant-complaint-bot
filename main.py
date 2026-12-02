"""The Houseplant's Complaint, One Line (make.fun program/v1).

Writes the entry text to /output/entry.txt: one text message a houseplant
sends its owner after a week without water, at most 20 words, one line.

The line: "You watered the fake plant twice this week. Twice. I counted
from the dust." It stays in the plant's own voice, accuses deadpan (the
owner watered a plant that needs no water, twice, while the real one dried),
and ends on its strongest word. 14 words, 75 characters.
"""

import os

LINE = "You watered the fake plant twice this week. Twice. I counted from the dust."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
