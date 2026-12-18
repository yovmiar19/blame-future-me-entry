"""Write one excuse for forgetting an important meeting.

The joke blames a familiar unreliable colleague: the future self who was
supposed to remember, show up, and somehow cover for present-day me.
"""

import os

EXCUSE = "Sorry, I trusted Future Me, and he has a terrible attendance record."
assert len(EXCUSE.split()) <= 20


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()
