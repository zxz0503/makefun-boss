"""A single excuse, delivered with a straight face.

The program stores one sentence in the output file the judges read,
then echoes it to the terminal so the run is easy to eyeball.
"""

import os

EXCUSE = (
    "Sorry I'm late — a goose took my parking spot, stared me down "
    "for ten minutes, and honestly, it had seniority."
)


def drop_the_line() -> str:
    """Write the excuse where it belongs; return the path used."""
    preferred = os.path.join("/output", "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        with open(preferred, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE)
        return preferred
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE)
        return "entry.txt"


if __name__ == "__main__":
    drop_the_line()
    print(EXCUSE)
