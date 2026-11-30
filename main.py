#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete, beginner-friendly donut recipe for 1 kg of
high-protein flour to /output/entry.txt. The recipe uses an overnight
cold proof plus a tangzhong milk roux, so the strong high-protein
dough stays cloud-soft instead of turning tough, and finishes with a
brown-butter miso glaze. Deterministic: the same text every run.
"""

import os

RECIPE = """CLOUD-SOFT 1 KG HIGH-PROTEIN DONUTS — OVERNIGHT METHOD

TANGZHONG: Whisk 50g flour + 250ml milk; cook on low 3 min until thick; cool 30 min.

DOUGH: 950g high-protein flour, 11g instant yeast, 120g sugar, 12g salt, 2 eggs (100g), 230ml warm milk (35C), the tangzhong, 80g soft butter. Knead 12 min until smooth and stretchy. Cover; cold-proof in the fridge 12-16 hours overnight — the slow rise keeps strong dough soft.

SHAPE: Roll 1.5cm thick, cut 8cm rings, rest 45 min at 28C until doubled.

FRY: Oil at 175C, 60-75 sec per side until deep golden; drain 2 min.

GLAZE 1 — BROWN-BUTTER MISO: 60g brown butter, 1 tbsp white miso, 120g icing sugar, 2 tbsp milk; dip warm donuts.
GLAZE 2 — VANILLA SUGAR: Toss hot donuts in 150g caster sugar + 1 tsp vanilla.

TIPS: (1) Hold oil at 175C — cooler oil soaks in greasy, hotter burns outside raw inside. (2) Never skip the cold proof: it relaxes strong gluten so donuts rise fully. (3) Eat within 6 hours, or microwave 10 sec to restore softness."""


def main():
    # The sealed gate only accepts 1-1000 characters: fail loudly here
    # rather than shipping an entry the judge never sees.
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader collects outputs as another user (uid 65534), so the
    # file itself must be world-readable. Never chmod /output itself:
    # it is root-owned and merely writable, and chmod on it fails.
    os.chmod(path, 0o644)
    print(f"Wrote {len(RECIPE) + 1} characters to {path}")


if __name__ == "__main__":
    main()
