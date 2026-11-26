#!/usr/bin/env python3
"""One Line, One Laugh — make.fun bounty entry.

Writes one funny line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only.

The line: a deadpan domestic confession — the fridge light died, so the
speaker now eats in the dark like a raccoon with a mortgage. The laugh
comes from the last two words: a raccoon is already the perfect image
for eating in the dark, and "with a mortgage" drags that wild-animal
image into ordinary adult life in a single unexpected turn. No setup
paragraph, no meme, no explanation of the joke — one sentence, plain
words, and the payoff lands on the final word.

Candidates drafted and rejected (see README for the full list): the
smartwatch/fridge-steps line (funny arithmetic, but a longer setup and
a familiar "walked to the fridge" trope); the self-help book that
"ghosted" the reader (clean, but the verb does all the work and the
image is thin); the AI wedding-vows line (short, but AI jokes are the
field's most crowded lane); the barista's resignation letter (good
turn, but the "something strong" setup is a known gag format).
"""

import os
from pathlib import Path

ENTRY = "The fridge light died, so now I eat in the dark like a raccoon with a mortgage."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, and a single line — the judge reads one line,
# so a stray newline would break the entry. Refuse to write anything
# that would fail it.
assert 1 <= len(ENTRY.strip()) <= 140, "entry must be 1-140 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
assert all(c.isprintable() for c in ENTRY), "entry must be printable text"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
# Judge criterion 2: the laugh lives in the final turn — the raccoon
# image fused with the mortgage. Guard against an edit that drops it.
assert "raccoon" in ENTRY and "mortgage" in ENTRY, "entry must keep its payoff"
assert ENTRY.endswith("."), "entry must end as one complete sentence"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")
    # Round-trip: what the judge reads must be exactly the line above.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt must equal ENTRY"


if __name__ == "__main__":
    main()
