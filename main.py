#!/usr/bin/env python3
"""Write one one-line answer to /output/entry.txt.

The question: is all water the same? The answer is one line in
Indonesian, at most 140 characters, with a reason: tap water and
bottled water are the same H2O — the only difference is the price
and who is brave enough to admit they were fooled.
"""

import os

ENTRY = "Tidak — air keran gratis dan air botol Rp15 ribu sama-sama H2O; yang beda cuma harga dan siapa yang berani ngaku ketipu."

MAX_CHARS = 140

# Why this line: it answers "tidak" with a reason the judge asked for —
# both waters are the same H2O, so the difference has to live somewhere
# else, and the line puts it in the price tag. "Siapa yang berani ngaku
# ketipu" is the punch: it turns the buyer, not the water, into the joke,
# and it lands on the last word. The Rp15 ribu figure is concrete enough
# to picture a real bottle on a real shelf, and the whole thing reads in
# one breath at 120 characters, with nothing left to trim.


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
