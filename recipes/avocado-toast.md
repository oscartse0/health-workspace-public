# Avocado toast: egg or tinned fish

**Status: incomplete.** Waiting on Q17 in [questions.md](../questions.md).

**Version 1**, from 2026-12-04. Dinner, 1 serving, in three versions: egg, sardine, mackerel. You have the egg version every night for now and plan to add fish later (2026-12-08). The suggested week of 4 egg and 3 sardine nights, and which tin to buy, are in [toast rotation](../research/toast-rotation.md).

**Egg: 656 kcal and 29 g protein. Sardine: 629 kcal, 36 g protein, 710 mg calcium and 2.9 g of fish omega-3.**

**Cost: egg £1.53, sardine £1.21, mackerel £1.91.** The avocado's 38p assumes 75 g of flesh each (Q17). Prices from 2026-12-04 and 2026-12-05, in `data/prices.csv`.

## Ingredients

| Ingredient | Grams | How known | `food_id` |
|---|---|---|---|
| Sainsbury's Taste the Difference Sunflower & Pumpkin bread, 2 slices | 100 | estimated: the label's 50 g slice | `bread_ttd_sunflower_pumpkin` (label + CoFID 11-947) |
| Avocado flesh (Sainsbury's Baby Ripen at Home) | 75 | weighed | `avocado_hass` (CoFID 14-386) |
| **Egg:** 2 large eggs | 120 | estimated: 63 to 73 g in the shell, about 88% edible. 3 medium is about 153 g. | `egg_raw_uk` (CoFID 12-937) |
| **Egg:** avocado oil, 2 tsp | 9 | estimated: 4.5 g per tsp (USDA) | `avocado_oil` (USDA FDC 173573) |
| **Egg:** paprika, salt, pepper, MSG, a little tomato paste | — | seasoning, not tracked at your request | — |
| **Sardine:** sardines in tomato sauce, 1 tin, whole contents | 120 | estimated: tin size Q17 | `sardines_tomato_sauce` (CoFID 16-422) |
| **Mackerel:** mackerel fillets in tomato sauce, 1 tin, whole contents | 125 | estimated: tin size Q17 | `mackerel_tomato_sauce` (label + CoFID, see `data/foods.csv`) |

## Method

Toast the bread and spread the avocado on it. Egg version: scramble the eggs in the avocado oil with the seasoning and put them on top. Fish versions: put the tin's contents on top, sauce included.

## Nutrients per serving

Computed 2026-12-04 with `python tools/recipe.py avocado-toast --variant <egg|sardine|mackerel>`.

| | Egg (2 large) | Sardine | Mackerel |
|---|---|---|---|
| Energy | 656 kcal | 629 kcal | 652 kcal |
| Protein | 28.7 g | 35.8 g | 29.8 g |
| Fat | 43.5 g | 36.6 g | 39.9 g |
| Saturated fat | 8.6 g | 8.0 g | 8.0 g |
| Carbohydrate | 33.5 g | 34.5 g | 38.8 g |
| Fibre | 11.3 g | 11.3 g | at least 11.3 g |
| Calcium | 219 mg | 710 mg | 185 mg |
| Iron | 4.7 mg | 5.9 mg | 3.8 mg |
| Magnesium | 116 mg | 146 mg | 137 mg |
| Potassium | 837 mg | 1,108 mg | 1,157 mg |
| Zinc | 3.3 mg | 4.3 mg | 2.6 mg |
| Selenium | 41 µg | 60 µg | 52 µg |
| Iodine | at least 61 µg | at least 32 µg | at least 24 µg |
| Vitamin A, preformed | 151 µg | 40 µg | 71 µg |
| Vitamin D | at least 3.8 µg | 4.0 µg | 5.5 µg |
| Vitamin E | at least 3.2 mg | at least 3.9 mg | at least 3.1 mg |
| Folate | at least 80 µg | at least 28 µg | at least 32 µg |
| Vitamin B12 | at least 3.2 µg | at least 10.7 µg | at least 5.9 µg |
| Omega-3, all kinds | at least 0.24 g | at least 3.6 g | at least 3.1 g |
| **of which fish omega-3 (EPA + DHA)** | 0.07 g | 2.9 g | 2.0 g |
| Cost | £1.53 | £1.21 | £1.91 |

- **Fish omega-3:** comes from CoFID table 1.12, because `data/foods.csv` has a single omega-3 column (see [ideas](../ideas.md)).
- **"At least":** the bread has no iodine or B-vitamin values, and the oil has none for vitamins D, E and K.
- **3 medium eggs instead of 2 large:** about +43 kcal, +4 g protein and +16 µg iodine.

## Logging

Food logging is paused ([profile](../profile.md)). When it resumes, log the rows for the version eaten from `data/recipes.csv`, with `recipe` = `avocado-toast`.

## Links

- [Toast rotation](../research/toast-rotation.md): egg or fish, which tin, the week, the costs.
- [Dietary variety](../research/dietary-variety.md): why fish nights and a few rotations beat tracking more.
- Nutrients: [calcium](../nutrients/calcium.md) (sardine bones), [vitamin D](../nutrients/vitamin-d.md), [vitamin A](../nutrients/vitamin-a.md), [protein](../nutrients/protein.md)
