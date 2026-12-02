#!/usr/bin/env python3
"""Drama Queen Houseplant — one-line entry for make.fun.

Writes the houseplant's most dramatic complaint to /output/entry.txt.

Chosen entry (picked from 3 candidates by the judging order:
on-topic complaint first, then drama, humor, voice, freshness):
  "Fourteen days without water and I've started photosynthesizing pure
  spite — my last leaf just filed for emancipation."
Rejected candidates:
  A. "You watered me once in March, called it self-care, and now my
     leaves are dropping like I'm auditioning for a tragedy — somebody
     fetch my lawyer." (lawyer/will imagery too close to the earlier
     "Houseplant's Complaint" entry)
  C. "You promised me a rainforest and gave me a desert with a view.
     I'm wilting on principle now — dramatically, in 4K, for an
     audience of dust." (good drama, but longer and "in 4K" is tired)
"""

import os

ENTRY = "Fourteen days without water and I've started photosynthesizing pure spite \u2014 my last leaf just filed for emancipation."

MAX_CHARS = 160
MAX_WORDS = 25

def main():
    # The competition wants exactly one line: a single sentence, in the
    # plant's own voice, complaining about being neglected.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_CHARS, f"entry too long: {len(ENTRY)} chars"
    assert len(ENTRY.split()) <= MAX_WORDS, "entry too wordy"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, {len(ENTRY.split())} words)")

if __name__ == "__main__":
    main()
