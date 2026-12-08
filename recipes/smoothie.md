# Daily smoothie

**Status: incomplete.** Waiting on Q19 in [questions.md](../questions.md).

Had daily and on the daily checklist. It's blended with water and taken as a shot. All the fruit is from Lidl, assumed frozen, unsweetened and pitted. There are two versions, which differ only in the 40 g mix. Recorded 2026-12-01.

**Either version: about 80 kcal, 1 g protein and 24 to 28 mg vitamin C**, which is 60 to 70% of the 40 mg daily target. The berry version has slightly more vitamin C because of the blackcurrants.

**Cost: not known yet.** No UK price for Lidl's frozen fruit packs could be found online (Q19).

## Ingredients

| Ingredient | Grams | `food_id` |
|---|---|---|
| Sweet cherries | 50 | `cherries_sweet_raw` (USDA FDC 171719, raw; no unsweetened frozen entry exists) |
| Blueberries | 50 | `blueberries_frozen` (USDA FDC 173950) |
| **Berry version:** dark forest fruits (30% blackberry, 25% raspberry, 25% blackcurrant, 20% redcurrant, from the pack) | 40 | `dark_forest_fruit_mix` |
| **Exotic version:** papaya, pineapple and mango | 40 | `exotic_fruit_mix` (papaya 32%, pineapple 34%, mango 34%, from the pack, given by you 2026-12-08) |
| Water | any | no nutrients |

Lidl's website and Open Food Facts don't list these packs, so the values come from the USDA entries for each fruit. For plain frozen fruit with no added sugar, that is close to what a label would say.

## Nutrients per smoothie

Computed on 2026-12-01 from `data/foods.csv`; the exotic version recomputed on 2026-12-08 with the pack's proportions.

| | Cherries + blueberries | **Berry version** | **Exotic version** |
|---|---|---|---|
| Energy | 57 kcal | **81 kcal** | **77 kcal** |
| Protein | 0.7 g | **1.2 g** | **1.0 g** |
| Carbohydrate | 14.1 g | **19.9 g** | **19.3 g** |
| Sugars | 10.6 g | **at least 13.1 g** | **14.8 g** |
| Fibre | 2.4 g | **at least 3.8 g** | **3.0 g** |
| Vitamin C | 4.8 mg | **28.3 mg** | **24.0 mg** |
| Potassium | 138 mg | **227 mg** | **199 mg** |
| Iron | 0.3 mg | **0.7 mg** | **0.4 mg** |

USDA has no sugar or fibre values for blackcurrants, so the berry-version figures for those two count only the other berries. The mix's folate and vitamin K are not totalled for the same reason.

## Berry mix vs exotic mix (40 g)

| | Dark forest berries | Exotic mix |
|---|---|---|
| Energy | 24 kcal | 20 kcal |
| Vitamin C | 23.5 mg | 19.2 mg |
| Fibre | at least 1.4 g | 0.6 g |
| Sugars | at least 2.5 g | 4.2 g |
| Calcium | 14 mg | 6 mg |
| Iron | 0.4 mg | 0.1 mg |
| Potassium | 89 mg | 61 mg |
| Magnesium | 8.4 mg | 5.7 mg |
| Vitamin E | 0.3 mg | 0.2 mg |
| Vitamin A (carotene) | 2 µg RAE | 14 µg RAE |
| Folate | at least 7.5 µg | 13 µg |

The berry mix is ahead on vitamin C, fibre, calcium, iron and potassium. The exotic mix is ahead on carotene and probably folate. All the differences are small. USDA has no sugar, fibre or folate values for blackcurrants, so the berry figures for those three leave out the blackcurrant quarter of the mix.

## Suggestions

- **How you take it:** as a quick shot, then you rinse your mouth and drink water several times (told 2026-12-01). That's a sensible habit. The NHS's advice is to have smoothies with meals, because blending releases sugars that can damage teeth. I haven't researched how much rinsing protects compared with that. If it's easy, taking the shot at breakfast also puts its vitamin C alongside the bowl's plant iron, though that effect is small ([iron absorption](../research/iron-absorption.md)).
- **Which mix:** the berry mix is slightly better, but use whichever you prefer.
- **Otherwise keep it as it is.** It's a cheap, low-calorie habit that supplies most of a day's vitamin C.

## NHS note on smoothies

A smoothie counts as one of your 5 a day at most, however much fruit goes in. The NHS says to keep juice and smoothies to 150 ml a day combined, with meals. Source: [NHS 5 A Day: what counts](https://www.nhs.uk/live-well/eat-well/5-a-day/5-a-day-what-counts/), read 2026-12-01.

## Logging

Log one row per ingredient in `data/food_log.csv`, with `recipe` = `smoothie` and `precision` = `weighed`. Log the 40 g under whichever mix was used that day (the daily checklist note says which).

## Links

- [Vitamin C](../nutrients/vitamin-c.md), [iron](../nutrients/iron.md)
- [Iron absorption research](../research/iron-absorption.md)
- [Meal timing](../research/meal-timing.md): with the bowl at breakfast, plus the creatine; optionally the collagen on finger-training days.
