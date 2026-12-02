#!/usr/bin/env python3
# One Pound, One Perfect Banana Cake — make.fun entry (program/v1).
# Writes the complete recipe to /output/entry.txt and validates it first:
# the gate needs 1-1000 UTF-8 chars, and the brief needs all five 1 lb
# (454 g) amounts, mixing + baking steps with times and temperatures,
# two variation ideas and three fail-proof tips.
# SPDX-License-Identifier: MIT

from pathlib import Path

RECIPE = (
    "ONE-POUND BANANA CAKE \u2014 1 lb (454 g) flour, 1 lb (454 g) soft butter, "
    "1 lb (454 g) caster sugar, 1 lb (454 g) eggs (about 8, beaten), "
    "1 lb (454 g) very ripe bananas (about 4, mashed), plus 2 tsp baking powder, "
    "1 tsp vanilla, pinch of salt.\n"
    "Heat oven to 180\u00b0C (160\u00b0C fan/350\u00b0F). Grease and line a 23cm round tin.\n"
    "1. Beat butter and sugar 4 minutes until pale and fluffy.\n"
    "2. Beat in eggs a little at a time, then vanilla.\n"
    "3. Fold in banana, then flour, baking powder and salt in two batches "
    "\u2014 stop when no flour shows.\n"
    "4. Pour in, level, bake 55\u201365 min until a skewer comes out clean. "
    "Cool 15 min in tin, then turn out onto a rack.\n"
    "VARIATIONS: 100 g dark chocolate chips; or 1 tsp cinnamon + 80 g chopped walnuts.\n"
    "TIPS: (1) Moist crumb \u2014 black-spotted bananas; never overmix once flour is in. "
    "(2) Even rise \u2014 ingredients at room temperature; oven fully hot first. "
    "(3) Banana flavour \u2014 mash bananas until almost liquid; "
    "add a spoonful of brown sugar."
)

# Every brief element the judge scores, as checks on the final text.
REQUIRED = (
    ["1 lb (454 g) flour", "1 lb (454 g) soft butter", "1 lb (454 g) caster sugar",
     "1 lb (454 g) eggs", "1 lb (454 g) very ripe bananas"]  # five 1 lb amounts
    + ["180\u00b0C", "55\u201365 min", "4 minutes"]  # times and temperatures
    + ["VARIATIONS:", "dark chocolate chips", "cinnamon"]  # two variation ideas
    + ["TIPS:", "Moist crumb", "Even rise", "Banana flavour"]  # three tips
)


def validate(text):
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > 1000:
        raise ValueError(f"entry is {len(text)} chars, over the 1000 cap")
    missing = [item for item in REQUIRED if item not in text]
    if missing:
        raise ValueError(f"entry is missing brief elements: {missing}")


def run():
    validate(RECIPE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":  # entry point
    run()
