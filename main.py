"""Entry for "The Christmas Tree's Complaint on Christmas Morning" on make.fun.

The tree reports a whole night's work, heaviest load last, and then the thanks it got.
The sentence is built to stop dead: its shortest word is also its last one.

The first draft of this script wrote the sentence without looking at it. This one counts
what the contest counts (characters, lines) and checks what the joke depends on (the load
comes before the morning, and nothing follows the last word) before a file is made.
"""

import os
import sys

LIMIT = 200
LOAD = ("214 ornaments", "a crooked star", "the cat")
LINE = (
    "I held 214 ornaments, a crooked star and the cat all night without a sound,"
    " and the first thing anybody said to me this morning was \"move.\""
)


def faults(line):
    """Every reason not to send the line, as text."""
    found = []
    if len(line) > LIMIT:
        found.append(f"{len(line) - LIMIT} characters too many")
    if "\n" in line or line != line.strip():
        found.append("more than one bare line")
    spots = [line.find(thing) for thing in LOAD] + [line.find("this morning")]
    if -1 in spots or spots != sorted(spots):
        found.append("the load is missing or told out of order")
    if not line.endswith(' "move."'):
        found.append("something follows the last word")
    return found


def save(line, folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = line.encode("ascii")
    with open(path, "wb") as out:
        out.write(data)
    with open(path, "rb") as again:
        return again.read() == data


if __name__ == "__main__":
    trouble = faults(LINE)
    if trouble:
        sys.exit("not written: " + ", ".join(trouble))
    if not save(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")):
        sys.exit("entry.txt came back different")
