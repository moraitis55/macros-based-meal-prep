---
name: analyze-recipe-macros
description: Calculate protein, carbohydrate, and fat for a recipe or ingredient list — per ingredient and per serving — from raw/uncooked weights. Use when the user asks to analyze or calculate macros, wants a macro or calorie breakdown of a recipe, asks how much protein/carbs/fat something has, or wants to reconcile a recipe against a nutrition tracker. Triggers on "analyze recipe macros", "macro breakdown", "calculate macros/calories", "how much protein".
---

# Analyze recipe macros

Compute accurate protein/carb/fat for recipes and ingredients so a plan can be built and logged.

## Core rules

- **Default to RAW / uncooked weights.** People buy and weigh ingredients raw, and trackers are logged that way. Cooked values per 100 g are higher (water cooks off), so mixing them up overstates protein. State explicitly that the numbers are raw unless the user says otherwise.
- **Work per 100 g**, then scale by grams used. Convert household units (dl, tbsp, tsp, "1 medium") to grams first. Treat whey protein per scoop.
- Use the reference values in `references/macro-values.md` for common foods. If an exact product label is available (a grocery item or the user's tub), prefer the label.

## Steps

1. Gather every ingredient with a quantity. Convert each to grams (raw).
2. Look up per-100 g macros (reference file or product label).
3. Compute each ingredient's P/C/F = per-100 g × grams ÷ 100.
4. Sum to a per-serving total (divide by servings if the recipe yields several).
5. Present a table: ingredient | qty | P | C | F, with a subtotal row. Round sensibly (1 decimal per ingredient, integers for totals).

## Reconciling with a tracker

If the user reports different numbers from their `~~nutrition tracker`, the gap is almost always (a) cooked-vs-raw weights, (b) a different database entry for a high-volume item (especially quark/yoghurt protein content and chicken/fish), or (c) a forgotten item (nuts/oil). Show the per-ingredient table so they can compare line by line, then identify the mismatched entries. The systematic rescaling method lives in the `build-macro-meal-plan` skill.

## Reference

- `references/macro-values.md` — per-100 g raw macros for common meal-prep foods, plus unit-to-gram conversions.
