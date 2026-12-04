"""Sell a Comb to a Bald Man in One Line.

A deterministic, standard-library-only program that writes a single
original sales line to /output/entry.txt: a pitch selling something
absurd to the person who needs it least.

The pitch sells a polished mirror to a ghost, dead straight: it names
the thing, gives a price, and lands its laugh in the last few words.
The pitch is fixed text. No input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The pitch: one line, a real offer a buyer could act on. A ghost has
# no reflection, so a mirror that shows exactly what the living see is
# the closest thing to a selfie money can buy.
PITCH = (
    "One polished mirror, only $9.99 \u2014 it shows you exactly what "
    "the living see, and for a ghost, that is the closest thing to a "
    "selfie money can buy."
)

# The gate for this bounty: 1 to 199 characters.
GATE_MAX = 199


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = PITCH
    assert 1 <= len(text) <= GATE_MAX, f"pitch is {len(text)} chars"
    assert text.strip(), "pitch must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
