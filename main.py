"""Entry for make.fun bounty: Your Wallet's One-Line Yelp Review of Your Spending.

Writes exactly one review line to /output/entry.txt, falling back to
./entry.txt on a local run. The wallet has seen things.
"""

import os

LINE = (
    "Two stars: he only opens me for gas station snacks and "
    "'limited-time' game skins, then acts shocked at the balance "
    "like I spent it."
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
