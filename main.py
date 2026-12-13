"""The message that stays in the drafts folder forever.

One sentence, saved to the output file and printed. HR need not worry.
"""

import os

UNSENT = (
    "Great news: I finished the report you asked for yesterday, "
    "the one due tomorrow, and the one you'll remember asking for on Friday."
)


def save_sentence() -> None:
    """Persist the sentence, preferring the judges' output folder."""
    target = os.path.join("/output", "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as sink:
            sink.write(UNSENT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as sink:
            sink.write(UNSENT)


if __name__ == "__main__":
    save_sentence()
    print(UNSENT)
