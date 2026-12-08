"""Nutrients for one version of a recipe, from data/recipes.csv and data/foods.csv.

Usage:
  python tools/recipe.py NAME [VERSION] [--variant V] [--plus FOOD_ID:GRAMS ...] [--md]

  NAME       recipe name, as in recipes/<name>.md and the recipe column of data/recipes.csv
  VERSION    version number (default: the latest)
  --variant  pick a variant, for recipes that have them (the smoothie: berry or exotic)
  --plus     foods eaten with one portion, such as pasta_wholewheat_dry:170 spinach_raw:80.
             Adds a "meal" column.
  --md       print a markdown table for a recipe page

"at least" (or * in plain output) means some ingredients have no value for that nutrient.
Salt is left out: the user asked for it not to be tracked (profile.md, 2026-12-03).
Cost uses the newest row per food in data/prices.csv: pack_price_gbp / pack_g, where pack_g is
the usable grams in the form data/recipes.csv weighs the food (peeled, flesh only, edible).
"""
import argparse, csv, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Foods whose vitamin A counts as preformed (retinol). Add any new animal food here.
ANIMAL = {"chicken_liver_raw", "beef_mince_5pct_raw", "pork_mince_5pct_raw",
          "chicken_mince_5pct_raw", "milk_semi_skimmed", "egg_raw_uk",
          "sardines_tomato_sauce", "mackerel_tomato_sauce"}
ROWS = [("Energy", "energy_kcal", "kcal"), ("Protein", "protein_g", "g"), ("Fat", "fat_g", "g"),
        ("Saturated fat", "saturated_fat_g", "g"), ("Carbohydrate", "carbohydrate_g", "g"),
        ("Sugars", "sugars_g", "g"), ("Fibre", "fibre_g", "g"), ("Calcium", "calcium_mg", "mg"),
        ("Iron", "iron_mg", "mg"), ("Magnesium", "magnesium_mg", "mg"), ("Potassium", "potassium_mg", "mg"),
        ("Zinc", "zinc_mg", "mg"), ("Selenium", "selenium_ug", "µg"), ("Iodine", "iodine_ug", "µg"),
        ("Vitamin A, preformed", "PRE", "µg"), ("Vitamin A, from carotene", "CAR", "µg RAE"),
        ("Vitamin C", "vitamin_c_mg", "mg"), ("Vitamin D", "vitamin_d_ug", "µg"),
        ("Vitamin E", "vitamin_e_mg", "mg"), ("Vitamin K", "vitamin_k_ug", "µg"),
        ("Thiamin", "thiamin_mg", "mg"), ("Riboflavin", "riboflavin_mg", "mg"), ("Niacin", "niacin_mg", "mg"),
        ("Vitamin B6", "vitamin_b6_mg", "mg"), ("Folate", "folate_ug", "µg"),
        ("Vitamin B12", "vitamin_b12_ug", "µg"), ("Omega-3", "omega3_g", "g"), ("Cost", "cost_gbp", "£")]


def add_costs(foods):
    """Put a cost_gbp per 100 g into each food, from its newest row in data/prices.csv.
    Returns {food_id: price row used}."""
    latest = {}
    for r in csv.DictReader(open(ROOT / "data/prices.csv", encoding="utf-8")):
        if r["food_id"] not in latest or r["date"] >= latest[r["food_id"]]["date"]:
            latest[r["food_id"]] = r
    for fid, f in foods.items():
        p = latest.get(fid)
        f["cost_gbp"] = str(float(p["pack_price_gbp"]) / float(p["pack_g"]) * 100) if p else ""
    return latest


def total(items, foods, col):
    """Sum a nutrient over {food_id: grams}. Returns (value, foods with no value)."""
    v, missing = 0.0, []
    for fid, g in items.items():
        if col in ("PRE", "CAR"):
            if (fid in ANIMAL) != (col == "PRE"):
                continue
            col_ = "vitamin_a_ug_rae"
        else:
            col_ = col
        cell = foods[fid][col_]
        if cell == "":
            missing.append(fid)
        else:
            v += float(cell) * g / 100
    return v, missing


def fmt(v, unit, lower, none=False):
    if none:
        return "no value"
    if unit == "£":
        s = f"£{v:.2f}"
    else:
        s = f"{v:,.0f}" if v >= 100 else f"{v:.1f}" if v >= 1 else f"{v:.2f}"
        s = f"{s} {unit}"
    return ("at least " if lower else "") + s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name"); ap.add_argument("version", nargs="?", type=int)
    ap.add_argument("--variant"); ap.add_argument("--plus", nargs="*", default=[]); ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    foods = {r["food_id"]: r for r in csv.DictReader(open(ROOT / "data/foods.csv", encoding="utf-8"))}
    prices = add_costs(foods)
    rows = [r for r in csv.DictReader(open(ROOT / "data/recipes.csv", encoding="utf-8")) if r["recipe"] == a.name]
    if not rows:
        sys.exit(f"no recipe '{a.name}' in data/recipes.csv")
    ver = a.version or max(int(r["version"]) for r in rows)
    rows = [r for r in rows if int(r["version"]) == ver]
    if not rows:
        sys.exit(f"{a.name} has no version {ver}")
    variants = sorted({r["variant"] for r in rows if r["variant"]})
    if variants and a.variant not in variants:
        sys.exit(f"{a.name} v{ver} has variants {variants}: pass --variant")
    rows = [r for r in rows if r["variant"] in ("", a.variant)]
    n = int(rows[0]["portions"])
    batch, skipped = {}, []
    for r in rows:
        if r["food_id"] and r["grams"]:
            batch[r["food_id"]] = batch.get(r["food_id"], 0) + float(r["grams"])
        else:
            skipped.append(r["note"] or "(no note)")
    unknown = [f for f in batch if f not in foods]
    if unknown:
        sys.exit(f"food_id not in data/foods.csv: {unknown}")
    plus = {p.split(":")[0]: float(p.split(":")[1]) for p in a.plus}

    title = f"{a.name} v{ver}" + (f" ({a.variant})" if a.variant else "") + f", {rows[0]['date']}, {n} portion(s)"
    head = ["", f"Per portion (1/{n})" if n > 1 else "Per portion"]
    if plus: head.append("Meal")
    if n > 1: head.append("Whole batch")
    out = []
    for label, col, unit in ROWS:
        b, miss = total(batch, foods, col)
        none = len(miss) == len(batch)  # no ingredient has a value: say so, not "at least 0"
        cells = [fmt(b / n, unit, bool(miss), none)]
        if plus:
            p, pmiss = total(plus, foods, col)
            cells.append(fmt(b / n + p, unit, bool(miss or pmiss), none and len(pmiss) == len(plus)))
        if n > 1:
            cells.append(fmt(b, unit, bool(miss), none))
        out.append((label, cells, miss + ([f for f in pmiss if f not in miss] if plus else [])))
    if a.md:
        print(f"<!-- {title} -->")
        print("| " + " | ".join(head) + " |"); print("|" + "---|" * len(head))
        for label, cells, _ in out:
            print(f"| {label} | " + " | ".join(cells) + " |")
    else:
        print(title)
        for label, cells, miss in out:
            print(f"  {label:26} " + "  |  ".join(cells) + (f"   * no value for: {', '.join(miss)}" if miss else ""))
    used = [prices[f]["date"] for f in {**batch, **plus} if f in prices]
    if used:
        span = min(used) if min(used) == max(used) else f"{min(used)} to {max(used)}"
        print(f"Prices from data/prices.csv, dated {span}.")
    if skipped:
        print("Not counted: " + "; ".join(skipped))
    if plus:
        print("Meal adds: " + ", ".join(f"{f} {g:g} g" for f, g in plus.items()))


if __name__ == "__main__":
    main()
