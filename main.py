"""One line: the worst advice I ever actually followed.

Design notes (why this angle, not the obvious one):
- The saturated angles in this field are proverb-shaped advice ("fake it
  till you make it", "sweat it out", "trust me, I can cut hair") and
  kitchen slapstick. A proverb is vague by construction, and the judge's
  brief explicitly punishes vague sentiment in favour of a concrete piece
  of advice plus a hint of the damage.
- The derived, repeated pain chosen instead is modern and self-inflicted:
  the advice sounds like a productivity hack -- never read the group chat,
  just thumbs-up it -- and it works perfectly until the one week the chat
  is quietly organising your own surprise party. Following it does not
  cause one accident; it silently signs you up for a rolling list of
  obligations you discover only when they come due.
- The damage is therefore an escalating, measurable list (L25/L42): first
  the cleanup of a party that was supposed to surprise *me*, then a $300
  gift I never agreed to in words, and finally a 6 AM airport run, the
  obligation nobody would volunteer for awake. Each item is worse than
  the last, the numbers are concrete, and the final item is the punchline
  because it is the one that hurts on a schedule, not just in the wallet.
- The advice is quoted verbatim at the front so the line is unmistakably
  "advice I followed", and the whole thing stays inside the
  140-character gate with room to spare.
"""

LINE = (
    "'Don't read the group chat, just thumbs-up it' \u2014 I approved "
    "my own surprise-party cleanup, a $300 gift, and a 6 AM airport run."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Fail loudly rather than ship a line the gate would reject."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    if not line.startswith("'"):
        raise ValueError("entry must open with the quoted advice")
    return line


def write_entry(line: str) -> str:
    """Write the validated line where the grader reads it.

    The competition harness runs this program and then reads
    /output/entry.txt, so that path is tried first and created if the
    harness has not made it yet. When the program is run by hand on a
    machine where /output is not writable (a local dry run before
    submitting), it falls back to ./output/entry.txt instead of crashing,
    which keeps the local check identical to the graded one: same bytes,
    same single trailing newline, only the folder differs. The validator
    above runs on every execution, so a future edit that pushes the line
    past 140 characters fails here instead of failing the sealed gate.
    """
    import os

    payload = validate(line) + "\n"
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(payload)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
