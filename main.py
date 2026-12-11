"""The honest 'Restart Required to Install Updates' popup, one line.

Writes the entry line to /output/entry.txt (falling back to ./entry.txt
when /output is not available, e.g. a local run).
"""

import os

LINE = (
    "Restart required to install updates. Your 47 unsaved edits in "
    "Q4_FINAL_v9_ACTUAL.xlsx close now or at midnight, whichever hurts "
    "more — and yes, I waited until you finally focused to ask."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
