#!/usr/bin/env python3
"""Write the One Pound, One Perfect Banana Cake recipe to entry.txt.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR from the environment and writes
one complete classic banana cake recipe (1 lb each of flour, butter,
sugar, eggs and very ripe bananas, amounts in pounds and grams, with
mixing and baking steps, two variations and three fail-proof tips),
capped at 1000 characters as RULES.txt requires.
"""

import os

ENTRY = (
    "ONE POUND, ONE PERFECT BANANA CAKE - Heat oven to 350F (175C); "
    "butter and flour a 9x5in loaf pan. Mash 1 lb (454g) very ripe "
    "black-spotted bananas with 1 tsp vanilla. Cream 1 lb (454g) soft "
    "butter with 1 lb (454g) sugar for 4 minutes until pale and fluffy, "
    "then beat in 1 lb (454g) eggs (about 9) one at a time. Fold in "
    "1 lb (454g) flour sifted with 2 tsp baking powder and 1/2 tsp "
    "salt, alternating with the bananas, just until no dry streaks "
    "remain. Bake 60-70 minutes until a skewer comes out clean and the "
    "top springs back; cool 15 minutes in the pan.\n"
    "Variations: swirl through 100g dark chocolate chunks; or add "
    "1 tsp cinnamon and a handful of toasted walnuts.\n"
    "Tips: (1) Use bananas with black skins - underripe fruit bakes "
    "dry and bland. (2) Stop mixing the moment the flour disappears, "
    "or the cake rises then sinks. (3) If the top browns fast, tent "
    "with foil after 45 minutes so the centre sets. Slice it warm: "
    "buttery, tender, and unmistakably banana."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
