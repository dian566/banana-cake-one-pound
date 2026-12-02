# One Pound, One Perfect Banana Cake

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/dian566/banana-cake-one-pound/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/dian566/banana-cake-one-pound/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

This repo holds an entry for the make.fun bounty **One Pound, One Perfect Banana Cake**: one complete classic banana cake recipe built on one pound each of flour, butter, sugar, eggs and very ripe bananas, with every amount repeated in grams, mixing and baking steps with times and temperatures, two variation ideas and three fail-proof tips — in at most 1000 characters. Full brief at [make.fun](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5).

## The entry

> ONE-POUND BANANA CAKE — 1 lb (454 g) flour, 1 lb (454 g) soft butter, 1 lb (454 g) caster sugar, 1 lb (454 g) eggs (about 8, beaten), 1 lb (454 g) very ripe bananas (about 4, mashed), plus 2 tsp baking powder, 1 tsp vanilla, pinch of salt. Heat oven to 180°C (160°C fan/350°F). Grease and line a 23cm round tin. 1. Beat butter and sugar 4 minutes until pale and fluffy. 2. Beat in eggs a little at a time, then vanilla. 3. Fold in banana, then flour, baking powder and salt in two batches — stop when no flour shows. 4. Pour in, level, bake 55–65 min until a skewer comes out clean. Cool 15 min in tin, then turn out onto a rack. VARIATIONS: 100 g dark chocolate chips; or 1 tsp cinnamon + 80 g chopped walnuts. TIPS: (1) Moist crumb — black-spotted bananas; never overmix once flour is in. (2) Even rise — ingredients at room temperature; oven fully hot first. (3) Banana flavour — mash bananas until almost liquid; add a spoonful of brown sugar.

947 characters. One pound of everything means no scales maths for a first-time baker: the same weight five times, then the oven does the rest. The tips are the three ways this cake usually fails — dry crumb, lopsided rise, faint banana — each answered in one line.

## How it runs

`main.py` is a small deterministic script. It validates the recipe first (1–1000 characters, all five 1 lb / 454 g amounts, times and temperatures, two variations, three tips) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [One Pound, One Perfect Banana Cake](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
- **Prize:** $2 total, 1st place only
- **Entry fee:** free
- **Deadline:** 3 Dec 2026, 21:00 WIB (2026-12-03T14:00:00Z)
- **License:** MIT
