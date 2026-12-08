# Avocado toast: egg or tinned fish, which tin, how often, and at what cost?

**Status: incomplete.** Waiting on Q17 in [questions.md](../questions.md).

Researched 2026-12-04. This is your dinner, the [avocado toast](../recipes/avocado-toast.md): 2 slices of seeded bread and 75 g of avocado, with eggs or a tin of fish on top.

## Short answer

- **Suggested cycle: 4 egg nights and 3 sardines-in-tomato nights a week. Mackerel is optional.** Still a proposal: you have the egg toast every night for now and plan to add fish later (you, 2026-12-08).
- **Buy own-brand sardines in tomato sauce, with bones.** They cost about 60p for a 120 g tin. Per tin they give the most fish omega-3 and calcium, and they're the cheapest dinner in the cycle.
- **Mackerel is only better for vitamin D,** and your 25 µg tablet covers that. Own-brand mackerel in tomato costs about £1.30 a tin, is only 52% fish, and is skinless and boneless. That makes it about 3 times dearer per gram of omega-3.
- **Eggs: 2 large or 3 medium are both fine.** Medium eggs in 12s give about 28% more egg for the same money. Egg nights are your best iodine dinner.
- **Once the cycle starts, the fish oil capsules become optional.** Three sardine tins give about 8.7 g of EPA and DHA a week (about 1.2 g a day), around 4 times one capsule a day (300 mg; [profile](../profile.md#supplements)).
- **Avocado:** Sainsbury's Baby Ripen at Home, 38p each (chosen 2026-12-04).

## The toast, per serving

The ingredients and the full nutrient table, computed with `tools/recipe.py`, are on the [avocado toast](../recipes/avocado-toast.md) page.

What matters for the choice:

| | Egg (2 large) | Sardine | Mackerel |
|---|---|---|---|
| Fish omega-3 | 0.07 g | 2.9 g | 2.0 g |
| Calcium | 219 mg | 710 mg | 185 mg |
| Iodine | 61 µg | 32 µg | 24 µg |

## Which tin to buy

| Per tin | Sardines, brine (70 g drained) | Sardines, oil (84 g drained) | **Sardines, tomato (120 g, all eaten)** | Mackerel, tomato (125 g, 52% fish) | Mackerel, brine or oil (~90 g drained)* |
|---|---|---|---|---|---|
| EPA + DHA | 1.4 g | 1.7 g† | **2.9 g** | 2.0 g | 2.7 g |
| Vitamin D | 2.3 µg | 3.0 µg | 4.0 µg | 5.5 µg | 7.7 µg |
| Calcium | 475 mg | 420 mg | **546 mg** | 21 mg | 15 mg |
| Protein | 16 g | 20 g | **22 g** | 16 g | 18 g |

\* Grilled-mackerel stand-in, with an assumed drained weight. † See the derivations under Sources.

1. **More grams of fish per tin means more of everything.** Check the fish % or the drained weight on the label. Tesco's tin is 70% sardines.
2. **Sardine bones are where the calcium is.** Avoid "boneless and skinless".
3. **Brine sardines come out weakest** only because just 58% of the tin is fish once drained. Olive oil and sunflower oil come out the same once drained.

## The week

Dinner only, averaged per day.

| | 7 egg | 4 egg, 2 sardine, 1 mackerel | **4 egg, 3 sardine** |
|---|---|---|---|
| EPA + DHA | 0.07 g | 1.2 g | **1.3 g** |
| Calcium | 219 mg | 355 mg | **430 mg** |
| Vitamin D, before the tablet | 3.8 µg | 4.1 µg | **3.9 µg** |
| Iodine | 61 µg | 47 µg | **48 µg** |

- **Fish advice:** the NHS says at least 2 portions of fish a week (about 140 g each), including 1 oily, and men can have up to 4 oily portions. Three sardine tins are about 250 g of fish, roughly 2 portions.
- **Vitamin D:** the 25 µg tablet plus up to about 5 µg from the toast stays far below the NHS's 100 µg maximum ([vitamin D](../nutrients/vitamin-d.md)).
- **Iodine:** each fish night gives up about 30 µg of iodine compared with eggs. On shake days the bowl and shake already cover iodine ([usual day](usual-day-gaps.md)). On other days an egg night is the bigger help.

## Cost

**Per toast: egg £1.53, sardine £1.21, mackerel £1.91**, from `python tools/recipe.py avocado-toast --variant <egg|sardine|mackerel>` (2026-12-05). The prices of what you buy are in `data/prices.csv`, with shop and date.

For comparison, not in the CSV: John West sardines in tomato, 120 g, £1.37 to £1.50; medium free-range eggs ×12, £2.50 to £2.95 (3 medium ≈ 63 to 75p); the bread as low as £1.00 on offer.

Prices were found by web search on 2026-12-04, from Sainsbury's, Tesco and Morrisons listings and trolley.co.uk. They come from search summaries of pages with varying dates, and they change often.

## Sources

- **Food values: CoFID 2021** (UK; codes in brackets):
  - eggs 12-937
  - Hass avocado 14-386
  - sardines in tomato 16-422, brine 16-424, sunflower oil 16-439, olive oil 16-440
  - EPA/DHA from CoFID table 1.12; drained-weight factors from table 1.2 (brine 0.58, oil 0.70)
- **USDA:** avocado oil, FDC 173573 (1 tsp = 4.5 g).
- **Labels, given by you on 2026-12-04:**
  - The bread: per 100 g, 291 kcal, fat 10.6 g, saturates 1.4 g, carbohydrate 32.1 g, sugars 2.5 g, fibre 9.0 g, protein 12.2 g, salt 0.79 g; 50 g slice. Its vitamins and minerals come from CoFID 11-947.
  - The mackerel in tomato (brand not recorded): 52% mackerel, 17% tomato paste; per 100 g, 186 kcal, fat 13 g, saturates 2.8 g, carbohydrate 4.3 g, sugars 2.8 g, protein 13 g, salt 0.9 g.
- **Egg sizes:** assimilated Regulation (EC) 589/2008, Art. 4, read 2026-12-04: large 63 to 73 g, medium 53 to 63 g, in the shell.
- **Fish advice:** [NHS, Fish and shellfish](https://www.nhs.uk/live-well/eat-well/food-types/fish-and-shellfish-nutrition/), read 2026-12-04.
- **My own derivations:**
  - Edible egg ≈ 88% of shell weight, from USDA's US large egg (at least 56.7 g in the shell gives 50 g). So 2 large ≈ 120 g and 3 medium ≈ 153 g.
  - Tin sizes: 120 g for sardines and 125 g for mackerel.
  - Mackerel in tomato, vitamins and minerals = 0.52 × CoFID 16-394 (grilled mackerel; CoFID has no canned) + 0.17 × CoFID 13-531 (tomato purée).
  - Oil-packed sardines: EPA/DHA scaled from brine's share (81% of total omega-3).

## Still open

- **Q17:** each tin's net weight and brand, whether your sardines have bones, and the flesh weight of one baby avocado.
- Done 2026-12-04:
  - The foods are in `data/foods.csv`, including the chickpeas (`chickpeas_canned_drained`, CoFID 13-670) and kidney beans (`kidney_beans_canned_drained`, CoFID 13-660).
  - The recipe is in `data/recipes.csv` as `avocado-toast` v1, with versions `egg`, `sardine` and `mackerel`.
  - The egg and fish ids are in `ANIMAL` in `tools/recipe.py`.

## Links

- Recipe: [avocado toast](../recipes/avocado-toast.md)
- Research: [dietary variety](dietary-variety.md), [usual day](usual-day-gaps.md)
- Nutrients: [calcium](../nutrients/calcium.md), [vitamin D](../nutrients/vitamin-d.md), [vitamin A](../nutrients/vitamin-a.md), [protein](../nutrients/protein.md)
- Profile: [supplements](../profile.md#supplements)
