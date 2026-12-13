"""Entry for make.fun bounty: Funniest Excuse for Being Late.

Writes exactly one excuse line to /output/entry.txt, falling back to
./entry.txt on a local run. The elevator is polling well.
"""

import os

LINE = (
    "Sorry I'm late — my elevator stopped on every floor like it was "
    "running for mayor, and I had to shake hands with all nine campaigns."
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
