# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 1).

Bounty: The 3-Ingredient Home Recipe That Tastes Expensive
(make.fun slug: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

Writes the exact approved one-line entry to /output/entry.txt.
The entry text is the draft presented to the account owner on 2026-12-11
19:39 CST and verified at 157 characters (limit 160). No trailing newline
is added, so the file is byte-identical to the approved line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of 1-160 characters. This program asserts that bound before
writing, so a miscounted draft fails loudly here instead of at grading.
"""
import os

# The approved entry line, verbatim. Never edit this string: it is the
# owner's exact draft (157 chars). Any change here changes the judged text.
ENTRY = "Potato, egg, flour: shred, ice-water 10 min, coat in egg and flour, fry low and slow till golden. Crisp outside, custardy inside \u2014 a $2 dish plated like $20."
MAX_CHARS = 160  # bounty gate: 1-160 characters

def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the write byte-exact: no platform newline translation,
    # and no trailing newline is appended, so the file holds exactly ENTRY.
    # Note the \u2014 escape in ENTRY is the em dash in the approved draft;
    # writing with encoding="utf-8" reproduces its 3-byte form (159 bytes total).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
