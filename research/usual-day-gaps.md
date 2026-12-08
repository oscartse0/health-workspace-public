# What is my usual day short of?

**Status: incomplete.** Waiting on Q24 in [questions.md](../questions.md).

Researched 2026-12-04; updated 2026-12-08, once lunch and dinner were known. This covers your usual recipes:
- every day: the [breakfast bowl](../recipes/breakfast-bowl.md) (version 2) and the berry [smoothie](../recipes/smoothie.md);
- every day, for lunch: the [ragu](../recipes/beef-ragu.md) meal (sauce, 85 g each of wholemeal and tricolour pasta, and 80 g of spinach);
- every night: the egg [avocado toast](../recipes/avocado-toast.md);
- at least 3 days a week: the [protein shake](../recipes/protein-shake.md) (350 g milk, a scoop each of whey and collagen).

Your snacks, nuts and seeds, aren't counted yet (Q24), so every figure here is a minimum.

## Short answer

1. **Your usual recipes meet every target in the table except vitamin D,** averaged over the week and before snacks. Long-chain omega-3, which has no target in the table, is the other gap.
2. **Vitamin D: little from food.** About 4 µg a day, almost all from the eggs. Your tablet (Vitabiotics Ultra, 25 µg) covers it with one a day, taken with the breakfast bowl. See [vitamin D](../nutrients/vitamin-d.md).
3. **Long-chain omega-3: none while you eat no fish.**
   - The NHS recommends at least 2 portions of fish a week, one of them oily, at about 140 g a portion.
   - Chia gives the plant form (ALA, 2.7 g a day), which is not the same thing.
   - Until fish is on the menu, your fish oil fills the gap: 300 mg of EPA and DHA per capsule, no vitamin A, one capsule a day with a meal (details in your [profile](../profile.md#supplements)).
   - About 3 sardine nights a week would give about 1.2 g of EPA and DHA a day and make the capsule optional ([toast rotation](toast-rotation.md)).
4. **Preformed vitamin A averages about 1,600 µg a day,** a little over the NHS's 1.5 mg long-term figure, mostly from the liver in the ragu. About 200 g of liver per batch instead of 225 g brings it under. See [vitamin A](../nutrients/vitamin-a.md).
5. **Protein averages about 146 g a day** (135 g without the collagen), above the 90 to 130 g range. Without the shake it is about 120 g, still over the 105 g target ([protein](../nutrients/protein.md)).
6. **The shake is no longer needed for anything in the table.** Without it, a day still gives at least 141 µg of iodine (target 140) and about 800 mg of absorbable calcium (target 700), now that the eggs and the daily ragu add to the bowl.
7. **Energy: about 2,400 kcal a day before snacks,** a little above your provisional maintenance estimate of 2,250 to 2,300 kcal ([profile](../profile.md)). Both are estimates; your weight over the next few weeks will show which is closer.

## Your usual recipes against the targets

Computed on 2026-12-08 from `data/foods.csv`, with a script that adds up each recipe at how often you have it. The weekly average counts the shake 3 times a week, the fewest you mentioned. Targets are the NHS figures for men aged 19 to 64.

| | Every day: bowl + smoothie | Egg toast adds | Ragu meal adds | Shake adds | Weekly average, per day | Target |
|---|---|---|---|---|---|---|
| Energy | 630 kcal | 656 kcal | 953 kcal | 384 kcal | 2,403 kcal | 2,250 to 2,300 kcal, provisional ([profile](../profile.md)) |
| Protein | 25 g | 29 g | 67 g | 62 g (26 g of it collagen) | 146 g (135 g without collagen) | 105 g |
| Fibre | 15 g | 11 g | 19 g | 0 g | at least 45 g | 30 g |
| Calcium | 397 mg | 219 mg | 187 mg, plus 79 mg in the spinach that is barely absorbed | 420 mg | 984 mg without the spinach | 700 mg |
| Iron | 4.7 mg | 4.7 mg | 11.2 mg | 0.1 mg | 20.6 mg | 8.7 mg |
| Magnesium | 215 mg | 116 mg | 277 mg | 39 mg | 625 mg | 300 mg |
| Potassium | 1,005 mg | 837 mg | 2,530 mg | 546 mg | 4,606 mg | 3,500 mg |
| Zinc | 4.4 mg | 3.3 mg | 9.9 mg | 1.4 mg | 18.3 mg | 9.5 mg |
| Selenium | 26 µg | 41 µg | at least 68 µg | 3.5 µg | at least 135 µg | 75 µg |
| Iodine | at least 60 µg | at least 61 µg | at least 20 µg | 105 µg | at least 186 µg | 140 µg |
| Vitamin A | 45 µg | 152 µg | 2,311 µg (1,385 µg preformed) | 69 µg | 2,538 µg (1,606 µg preformed) | 700 µg; preformed no more than 1,500 µg on average (NHS) |
| Vitamin C | 33 mg | 1 mg | 51 mg | 7 mg | 87 mg | 40 mg |
| Vitamin D | 0 | 3.8 µg | 0.4 µg | 0 | 4.2 µg, plus the 25 µg tablet | 10 µg |
| Vitamin K | 10 µg | no values for the bread or avocado | 410 µg | 0 | at least 421 µg | 65 µg |
| Folate | 64 µg | at least 80 µg | 413 µg | 32 µg | at least 570 µg | 200 µg |
| Vitamin B12 | 1.8 µg | at least 3.2 µg | 6.9 µg | 3.1 µg | at least 13.3 µg | 1.5 µg |
| Saturated fat | 7.3 g | 8.6 g | 4.5 g | 4.3 g | 22 g (25 g on a shake day) | no more than 30 g |

"At least" means some ingredients have no value in the databases. The whey and collagen labels list no vitamins or minerals, so the shake's come from its milk. The spinach's calcium is left out of the average because it is barely absorbed ([calcium in spinach](spinach-calcium.md)). Preformed vitamin A is explained on [vitamin A](../nutrients/vitamin-a.md).

## Sources for the targets

These are reference intakes from the NHS, not individual studies.

- **NHS. Others (vitamins and minerals).** https://www.nhs.uk/conditions/vitamins-and-minerals/others/ . Read on 2026-12-04. It was last reviewed on 3 August 2020 and is past its review date. It gives "75μg a day for men (19 to 64 years)" of selenium and "300mg a day for men (19 to 64 years)" of magnesium, and says "Adults (19 to 64 years) need 3,500mg of potassium a day."
- **NHS. Iodine.** https://www.nhs.uk/conditions/vitamins-and-minerals/iodine/ . Read on 2026-12-04. It was last reviewed on 3 August 2020 and is past its review date. It says "Adults need 140 micrograms (μg) of iodine a day." Its good sources are "cows' milk and dairy products", "eggs", "sea fish" and "shellfish".
- **NHS. Fish and shellfish.** https://www.nhs.uk/live-well/eat-well/food-types/fish-and-shellfish-nutrition/ . Read on 2026-12-04, last reviewed 26 June 2026. It says "A healthy, balanced diet should include at least 2 portions of fish a week, including 1 of oily fish", "A portion is around 140g", and "Oily fish are the richest source of long-chain omega-3." It also says that fresh and canned tuna don't count as oily fish.
- **Fish oil:** the Holland & Barrett product page, read 2026-12-04 (see [profile](../profile.md#supplements)). It is a supplement label, not evidence of benefit.
- **Other targets:** the calcium, iron and vitamin A, C, D and K figures, with their sources, are on the [nutrient pages](../nutrients/). The fibre, zinc, B12 and folate targets were checked against the NHS on 2026-12-01, and the saturated fat limit is cited on [daily ragu limits](daily-ragu-limits.md).

## How confident

- **Vitamin D and omega-3 are low:** `moderate`. The recipes are measured, and the targets come from the NHS. Few foods contain vitamin D, and nuts and seeds give only the plant form of omega-3.
- **The other targets are met:** `moderate`. Lunch and dinner are now known and most margins are wide, but the figures are database averages, not your exact foods, and snacks aren't counted (Q24). Iodine is the closest without the shake. UK milk's iodine varies with the season, and CoFID's 30 µg per 100 g is an average.
- **Vitamin A is over the NHS figure:** `moderate` for the direction. How far over depends on the liver: CoFID and USDA disagree threefold ([vitamin A](../nutrients/vitamin-a.md)).
- **Energy against maintenance:** `weak`. Both sides are estimates, and snacks aren't counted.

## How big the effect is

Vitamin D and long-chain omega-3 are worth acting on, and both are cheap to fix with tablets you already own or oily fish. The vitamin A excess is small and about a long-term average, so a small cut in liver per batch is enough. Everything else is met with room to spare.

## What it means for you

1. **Take one vitamin D tablet (25 µg) every day until about April,** with the breakfast bowl. That's well under the NHS's maximum of 100 µg a day.
2. **Cover omega-3 until fish is on the menu:** one fish oil capsule a day with a meal, as its label says, for example with the breakfast bowl alongside the vitamin D. Oily fish (sardines, mackerel, salmon or trout) once or twice a week does more, because it also brings vitamin D, iodine and selenium.
3. **Next ragu batch: about 200 g of liver instead of 225 g,** for the vitamin A.
4. **The shake is optional now.** Keep it if you like it; if you do, half a scoop of collagen is enough ([protein shake](../recipes/protein-shake.md)).

**Tricolour pasta:** half tricolour gives the ragu meal about 3 g less fibre, 1.3 mg less iron, 45 mg less magnesium and 1.4 mg less zinc than all wholemeal. A ragu day still meets all four targets, so the swap is fine.

**Peanut butter:** it adds about 190 kcal and 4 g of saturated fat to the bowl. Saturated fat averages about 22 g a day, under the 30 g limit.

## Links

- Nutrients: [vitamin D](../nutrients/vitamin-d.md), [vitamin A](../nutrients/vitamin-a.md), [calcium](../nutrients/calcium.md), [iron](../nutrients/iron.md), [protein](../nutrients/protein.md)
- Recipes: [breakfast bowl](../recipes/breakfast-bowl.md), [smoothie](../recipes/smoothie.md), [protein shake](../recipes/protein-shake.md), [ragu](../recipes/beef-ragu.md), [avocado toast](../recipes/avocado-toast.md)
- Research: [meal timing](meal-timing.md), [daily ragu limits](daily-ragu-limits.md), [calcium in spinach](spinach-calcium.md), [toast rotation](toast-rotation.md), [dietary variety](dietary-variety.md)
