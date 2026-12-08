# Breakfast bowl

**Status: complete.**

**Version 2**, from 2026-12-04. Daily habit, soaked overnight, 1 serving. Earlier versions are under [History](#history).

**About 549 kcal, 23 g protein, 28 g fat, 54 g carbohydrate and 12 g fibre.** The 2 tbsp of peanut butter supplies about 190 kcal and 7 g of the protein.

**Cost: about 44p**, at Tesco prices from 2026-12-05 (`data/prices.csv`; brands of oats, chia and peanut butter assumed).

## Ingredients

| Ingredient | Grams | How known | `food_id` |
|---|---|---|---|
| Chia seeds | 15 | weighed | `chia_seeds` (USDA FDC 170554) |
| Rolled oats | 50 | weighed | `oats_rolled` (USDA FDC 173904) |
| Milk, semi-skimmed | 200 | weighed | `milk_semi_skimmed` (CoFID 12-313) |
| Peanut butter, 2 tbsp | 32 | estimated: 16 g per tbsp (USDA); smooth assumed | `peanut_butter_smooth` (CoFID 14-892) |

The whey and collagen now go in a separate [protein shake](protein-shake.md). Creatine is taken with the smoothie or scooped dry (see [profile](../profile.md)).

## Method

Mix everything and leave in the fridge overnight.

## Nutrients per serving

Computed on 2026-12-04 with `tools/recipe.py`.

| | Per serving |
|---|---|
| Energy | 549 kcal |
| Protein | 23.4 g |
| Fat | 27.8 g |
| Saturated fat | 7.3 g |
| Carbohydrate | 53.8 g |
| Fibre | 12.3 g |
| Calcium | 372 mg |
| Iron | 4.0 mg |
| Magnesium | 199 mg |
| Zinc | 4.3 mg |
| Iodine | at least 60 µg (from the milk) |
| Niacin | 6.1 mg |
| Folate | 58 µg |
| Vitamin B12 | 1.8 µg |
| Omega-3 (ALA, plant form) | 2.7 g |
| Cost | £0.44 |

## History

The ingredients of every version are in `data/recipes.csv`.

- **v2, from 2026-12-04:** milk up from 150 g to 200 g, 2 tbsp of peanut butter added, and the yoghurt dropped. The whey and collagen moved to the protein shake, and the creatine to the smoothie or taken dry.
- **v1, 2026-11-14 to 2026-12-03:** oats 50 g, chia 15 g, milk 150 g, Greek yoghurt 50 g, whey 1/2 scoop, collagen 1/3 scoop and creatine 5 g. Only the oats, chia and milk were ever counted (331 kcal, 14 g protein), because the yoghurt, whey and collagen labels were never given.

## Links

- [Iron absorption](../research/iron-absorption.md): the bowl's iron is all plant iron, eaten with calcium from the milk. The effect is small, so keep the milk. Having the smoothie with the bowl adds vitamin C.
- [Iron](../nutrients/iron.md), [calcium](../nutrients/calcium.md), [protein](../nutrients/protein.md)
- [Meal timing](../research/meal-timing.md): have the smoothie with the bowl; the bowl's 23 g of protein is about one meal's worth.
- [Dietary variety](../research/dietary-variety.md): yoghurt or kefir, nuts and raisins as possible additions. These are proposals only (see [ideas](../ideas.md)).
