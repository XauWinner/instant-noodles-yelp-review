"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style line, in the voice of a single pack of instant
noodles rating its owner's 2 a.m. life choices, to /output/entry.txt.
Sealed gate: UTF-8 text of 1 to 199 characters, not only white space.
"""

import os

ENTRY = (
    "★★☆☆☆ Wordle streak: 214 days. Sleep streak: zero. "
    "He boiled me at 2:14 a.m. and ate me standing over the sink, "
    "playing through my steam. He guessed TIRED in four. "
    "The answer was AWAKE."
)

MAX_CHARS = 199


def validate(entry):
    """Refuse anything the sealed gate would reject."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty or only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(entry), MAX_CHARS)
        )
    return entry


def output_path():
    """The harness reads /output/entry.txt; ENTRY_OUTPUT/ENTRY_OUT may
    redirect it (used for local verification runs)."""
    return (
        os.environ.get("ENTRY_OUTPUT")
        or os.environ.get("ENTRY_OUT")
        or "/output/entry.txt"
    )


def main():
    validate(ENTRY)
    out = output_path()
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
