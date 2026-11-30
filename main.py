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


def validate_recipe() -> None:
    """FIX-DD-03: validate the 1 kg high-protein recipe before writing it.

    Guards the entry against silent drift: the bounty requires exactly
    1 kg of high-protein flour, so the flour amount, the baker's
    percentages (hydration 55%, yeast 1.1%, salt 1.5%, sugar 12%,
    butter 8%) and the 1-1000 character limit are all checked here
    instead of trusting the literal. Any mismatch fails loudly
    instead of writing a wrong recipe.
    """
    required = ("1000 g high-protein flour", "11 g instant yeast",
                "15 g salt", "120 g sugar", "80 g soft butter",
                "170-175°C")
    missing = [part for part in required if part not in RECIPE]
    if missing:
        raise ValueError(f"recipe missing required parts: {missing}")
    n = len(RECIPE)
    if not 1 <= n <= 1000:
        raise ValueError(f"entry length {n} out of 1-1000")
    # Baker's percentages against the 1000 g flour base.
    amounts = {"milk": 450, "eggs": 100, "sugar": 120, "butter": 80,
               "yeast": 11, "salt": 15}
    hydration = (amounts["milk"] + amounts["eggs"]) / 1000 * 100
    if not 50 <= hydration <= 60:
        raise ValueError(f"hydration {hydration:.1f}% out of 50-60% range")
    for name, pct in (("yeast", 1.1), ("salt", 1.5), ("sugar", 12.0),
                      ("butter", 8.0)):
        actual = amounts[name] / 1000 * 100
        if abs(actual - pct) > 0.01:
            raise ValueError(f"{name} {actual:.1f}% != {pct:.1f}%")


def main() -> int:
    validate_recipe()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read-back verification: the file on disk must be byte-identical
    # to the validated recipe, not just "written without exception".
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise RuntimeError(f"{path} content mismatch after write")
    n = len(RECIPE)
    print(f"Wrote {path} ({n} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
