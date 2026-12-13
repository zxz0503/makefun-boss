"""Entry for make.fun bounty: One Line: The Funniest Excuse for Being Late.

Writes exactly one excuse line to /output/entry.txt, falling back to
./entry.txt on a local run. The tortoise had the right of way.
"""

import os

LINE = (
    "Sorry I'm late, I got stuck behind a man walking a tortoise on a "
    "leash and overtaking him felt like a hate crime."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
