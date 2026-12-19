"""One-line entry: the worst advice ever actually followed.

Design notes
------------
The judge brief rewards, in order: a line that is unmistakably about
advice the writer followed, a real laugh or wince on first read,
specificity (a concrete piece of advice plus a hint of the damage),
originality, and punch with very few words. The gate is strict and
simple: UTF-8 text of 1 to 140 characters in /output/entry.txt.

Angle choice: the previous entry used blind approval of an unread
group chat, an angle the field has saturated. This replacement takes
a different, derivative angle: wholesome cooking advice ("taste as
you go") obeyed literally in the one setting where it is catastrophic,
a wedding cake that is not yours to sample. The damage arrives as a
sequential, concrete cost rather than a vague regret: a named time
for the sampling, a dollar figure for the replacement cake, and a
second deadline (the photos) that makes the scramble embarrassing
instead of merely expensive. Every clause earns its place: the quoted
advice proves it was followed, "bride's top tier" names the victim
and the object, and the grocery-cake downgrade is the wince.

The program itself is deliberately boring and stdlib-only: it holds
the single line, validates it against the gate before writing, and
writes exactly that line (no trailing second line) to the output
path the harness reads. Validation lives in the program so a future
edit that breaks the 140-character cap or smuggles in a newline
fails loudly here instead of scoring zero at the gate.
"""

from pathlib import Path

# The entry: one line, advice quoted verbatim, damage itemised.
LINE = (
    "Mom said 'taste as you go,' so I sampled the bride's top tier "
    "at 6:40 \u2014 then paid $180 for a grocery cake before the 7 PM photos."
)

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def write_entry(line: str) -> Path:
    """Write the validated line to /output/entry.txt.

    The harness mounts /output and reads entry.txt from there. When
    the program runs on a plain workstation without that mount (for
    example a local grader simulation), writing there can fail with a
    permission error; in that case fall back to ./output/entry.txt so
    the same bytes can still be inspected. The fallback never changes
    the content, only where the identical file lands. No trailing
    newline is added: the file is the line and nothing else, so its
    character count is exactly the line's character count.
    """
    text = validate(line)
    for path in (OUTPUT_PATH, FALLBACK_PATH):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    """Entry point: write the one line and report where it went."""
    written = write_entry(LINE)
    print(f"wrote {len(LINE)} chars to {written}")


if __name__ == "__main__":
    main()
