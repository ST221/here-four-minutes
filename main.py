"""Entry for "The Christmas Tree's Complaint on Christmas Morning" on make.fun.

The tree is a tired co-worker. It names the one ornament it is proud of, counts its
shift from December 1st, and only in the last words says whose shift was shorter.

Revised once against the brief: the first version wrote the sentence unchecked. The
contest takes one line of at most 200 characters, told on Christmas morning with a
concrete ornament and a date, so those are tested before entry.txt is written.
"""

import os
import sys

MOST = 200  # characters the gate accepts
LINE = (
    "I've held up this macaroni angel since December 1st, and this morning"
    " the thank-yous all went to a man who was here four minutes."
)


def problems(line):
    """Yield each term of the contest that the line would break."""
    if not 0 < len(line.strip()) <= len(line) <= MOST:
        yield f"length {len(line)} is outside 1 to {MOST}"
    if len(line.splitlines()) != 1:
        yield "it is not a single line"
    if not line.endswith("four minutes."):
        yield "the turn is no longer in the last words"
    for detail in ("macaroni angel", "December 1st", "this morning"):
        if detail not in line:
            yield f"the detail '{detail}' is missing"


def main():
    wrong = list(problems(LINE))
    if wrong:
        sys.exit("entry.txt not written: " + "; ".join(wrong))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "wb") as out:
        out.write(LINE.encode("utf-8"))
    with open(target, "rb") as back:
        if back.read().decode("utf-8") != LINE:
            sys.exit("entry.txt does not hold the line that was written")


if __name__ == "__main__":
    main()
