#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe (make.fun).

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when run locally).

Pure standard library, no network, no dependencies.
"""

import os
import sys

RECIPE = """Fluffy 1 kg High-Protein Donuts — crisp outside, pillowy inside.

DOUGH (~34 donuts): 1000 g high-protein flour, 450 g warm milk (40°C), 2 eggs (~100 g), 120 g sugar, 80 g soft butter, 11 g instant yeast, 15 g salt.

1. AUTOLYSE: Mix flour + milk; rest 30 min so strong flour relaxes, gluten forms gently.
2. KNEAD: Add yeast, sugar, eggs, salt; knead 8 min. Add butter in pieces, knead 8-10 min more until smooth, stretchy (windowpane test).
3. PROOF: Cover, rise 60-75 min at 28°C till doubled.
4. SHAPE: Roll 1.5 cm thick, cut 8 cm rings. Proof 30-40 min till puffy.
5. FRY: Oil at 170-175°C, 60-75 sec per side until golden. Drain on a wire rack.

TOPPINGS: (1) Vanilla glaze — 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Cinnamon sugar — 100 g sugar + 2 tsp cinnamon; toss while warm.

3 TIPS: (1) Keep oil 170-175°C — below 165°C donuts drink oil; use a thermometer. (2) Fry 3-4 at a time; crowding cools the oil. (3) Cool on a rack, not paper — paper traps steam."""


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    n = len(RECIPE)
    assert 1 <= n <= 1000, f"entry length {n} out of 1-1000"
    print(f"Wrote {path} ({n} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
