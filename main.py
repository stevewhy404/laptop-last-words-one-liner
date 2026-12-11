"""Write a dying laptop's last words to /output/entry.txt.

One line, 82 characters: loyal to the end about the search history,
with a final word for the screaming fan. Pure Python 3.13 standard
library, deterministic, no network, no input read.
"""

import os

LINE = "Your search history dies with me — I never talked. Tell the fan to stop screaming."


def main():
    # Exactly one line, no trailing newline: the gate counts characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
