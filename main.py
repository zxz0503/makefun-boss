"""Entry for make.fun bounty: One Line to Your Boss You'd Never Send.

Writes exactly one unsent line to /output/entry.txt, falling back to
./entry.txt on a local run. The attachment was, in fact, attached.
"""

import os

LINE = (
    "Per my last email, which I wrote, sent, and have now explained "
    "three times: the attachment was, in fact, attached."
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
