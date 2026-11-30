#!/usr/bin/env python3
"""Fluffy high-protein donuts — a 1 kg dough, makes ~24 donuts.

Recipe rationale
----------------
Protein is counted per ingredient, not guessed at the end:
  * 1,000 g high-protein flour  -> ~130 g protein
  * 2 eggs (100 g)              -> ~12 g protein
  * 300 ml warm milk            -> ~10 g protein
  Total                         -> ~153 g protein per batch

High-protein flour builds a strong gluten network, which is exactly
what a donut dough needs — but only if it is developed properly.
That is why the method rests the dough after the first knead, works
the butter in last (fat slows gluten, so it goes in once the network
exists), and uses the windowpane test as the proof the gluten is
ready. The 60-minute proof at 28 C lets the yeast inflate that
network until the dough doubles; cooler or shorter and the rings
stay dense, warmer or longer and they over-proof and collapse.

Frying at 175 C for 60-75 seconds a side is the make-or-break step:
cooler oil soaks in and the donuts turn greasy, hotter oil browns
the outside before the crumb sets. At 175 C the crust goes deep
golden just as the inside finishes, and draining on a rack (never
paper) keeps the bottoms crisp.

Pure standard library, deterministic, no network, no randomness,
no time dependence: the same input always produces the same
entry.txt byte for byte.
"""

import os
import sys

RECIPE = (
    "FLUFFY HIGH-PROTEIN DONUTS — 1 kg flour, makes ~24\n"
    "\n"
    "DOUGH (~153 g protein): 1,000 g high-protein flour (130 g protein), "
    "11 g instant yeast, 90 g sugar, 2 eggs 100 g (12 g protein), "
    "300 ml warm milk (10 g protein), 60 g soft butter, 12 g salt.\n"
    "\n"
    "1. Mix flour, yeast, sugar, salt. Add eggs and milk (38 C). "
    "Knead 10 min until smooth. Rest 10 min.\n"
    "2. Knead in the butter, 5 min, until the dough passes the "
    "windowpane test.\n"
    "3. Proof 60 min at 28 C until doubled. Punch down, roll to 1.5 cm, "
    "cut 8 cm rings, rest 30 min.\n"
    "4. Fry at 175 C, 60-75 sec per side, until deep golden. "
    "Drain on a rack, not paper.\n"
    "\n"
    "TOPPINGS: (1) Honey-vanilla glaze: 120 g icing sugar + 2 tbsp milk "
    "+ 1 tsp vanilla. (2) Cinnamon sugar: 80 g sugar + 2 tsp cinnamon; "
    "toss the warm donuts in it.\n"
    "\n"
    "TIPS: (1) Keep oil at 175 C: cooler soaks in, hotter burns outside. "
    "(2) Do not over-proof: a dent that springs back slowly is ready; "
    "one that stays put went too far. (3) Cool 5 min on a rack before "
    "glazing, so the glaze sets, not melts."
)

MAX_LENGTH = 1000
REQUIRED_SUBSTRINGS = ("1,000 g", "175 C", "TOPPINGS", "TIPS")


def validate(entry: str) -> None:
    """Reject any entry that would break the competition rules."""
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(entry), MAX_LENGTH)
        )
    for needle in REQUIRED_SUBSTRINGS:
        if needle not in entry:
            raise ValueError("entry is missing required text: %r" % needle)


def main() -> int:
    validate(RECIPE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # The harness sets MAKEFUN_OUTPUT_DIR to a directory, but tolerate
    # a full file path too so a manual run cannot write to the wrong place.
    if output_dir.endswith(".txt"):
        output_path = output_dir
    else:
        output_path = os.path.join(output_dir, "entry.txt")

    text = RECIPE + "\n"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # Read back and confirm the bytes on disk are exactly what we
    # validated — a silent write failure must never pass unnoticed.
    with open(output_path, "r", encoding="utf-8", newline="") as fh:
        on_disk = fh.read()
    if on_disk != text:
        raise ValueError(
            "entry.txt on disk (%d chars) does not match the validated "
            "entry (%d chars)" % (len(on_disk), len(text))
        )

    print("Wrote %s (%d characters)" % (output_path, len(RECIPE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
