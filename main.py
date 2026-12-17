#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Design notes (written before the line was locked):

The brief wants one line naming the worst advice the writer ever
actually followed, funny on first read, specific about both the
advice and the damage, original in angle, and punchy. The crowded
centre of this field is easy to predict: tattoos, texting an ex,
buying the dip, cutting your own hair, and "sleep is for the
weak". Each of those arrives with its punchline pre-installed, so
this entry deliberately goes elsewhere.

The chosen angle is good advice applied in the one place it turns
catastrophic. "Always taste as you go" is genuinely sound cooking
guidance, which is what makes following it literally — on your own
wedding cake, before the ceremony — a confession rather than a
complaint about whoever said it. The damage is concrete and
measurable (half the cake, gone before the ceremony), the evidence
is built into the scene (the wedding photos), and the only quantity
in the line is that half, so the arithmetic cannot contradict
itself.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
one line only. The line below fits with room to spare and needs no
second sentence to land.
"""

import os

LINE = (
    "Mom said 'always taste as you go,' so I did — half my own "
    "wedding cake was gone before the ceremony, and the photos "
    "prove it."
)

LIMIT = 140


def check(line: str) -> str:
    """Fail loudly rather than confess past the gate's limit.

    The sealed scorer accepts 1 to 140 UTF-8 characters that are not
    only white space, and the task text is stricter still: one line,
    no paragraphs, no lists, no second line. The check also protects
    the structure the brief rewards — a named piece of advice and a
    hint of the damage — by requiring both the quoted advice and the
    cake to survive any future edit. Trimming for length must come
    out of the connective tissue, never out of the confession.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters, limit is {LIMIT}")
    if "taste as you go" not in line:
        raise ValueError("the advice went missing")
    if "cake" not in line:
        raise ValueError("the damage went missing")
    line.encode("utf-8")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Echo the confession exactly as entered, so a local run shows
    # the single line the judge will compare, nothing beside it.
    print(line)


if __name__ == "__main__":
    main()
