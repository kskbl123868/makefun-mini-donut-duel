"""Write the donut-duel entry text to /output/entry.txt.

Stdlib only. The recipe is embedded below; the program validates the
1..1000 character gate and verifies the file round-trips byte for byte.
"""

import hashlib
import os
import sys

ENTRY = """Brown-Butter Cardamom Donuts, Orange Glaze (8)
Dough: 250g bread flour, 35g sugar, 5g instant yeast, 4g fine salt, 2g ground cardamom, 120ml milk at 38C, 1 room-temperature egg (50g), 40g butter; 1L neutral oil.
1. Melt butter over medium heat 3 min until amber and nutty; cool 5 min. Whisk dry ingredients, add milk, egg, butter; mix to shaggy dough, rest 10 min.
2. Knead 8 min (10 by hand) until smooth, elastic, tacky not sticky. Cover, rise at 24C 60-75 min until doubled.
3. Roll 1.2cm thick on floured surface. Cut eight 8cm rings, 3cm holes; set on parchment squares. Cover, proof 30-40 min until puffy; a fingertip dent should spring back slowly. Reroll scraps once after a 10-min rest.
4. Heat oil in heavy pot to 175C/350F (thermometer). Fry 2 at a time, 60-75 sec per side, deep golden; hold oil 170-180C. Drain on rack 2 min.
Glaze: whisk 120g icing sugar, 30ml orange juice, 1 tsp zest, pinch salt: thick but pourable. Dip warm tops, let excess drip, set 10 min. Eat warm today.
"""


def main() -> int:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        print(f"entry length {len(ENTRY)} outside 1..1000 gate", file=sys.stderr)
        return 1
    # Completeness guard: amounts, a frying temperature, and the glaze
    # must all survive any future edit of the recipe text.
    for marker in ("250g bread flour", "175C/350F", "Glaze:", "120g icing sugar"):
        if marker not in ENTRY:
            print(f"entry missing required marker: {marker}", file=sys.stderr)
            return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)
    with open(out_path, "rb") as fh:
        back = fh.read()
    if back != data:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(ENTRY)} chars, sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
