---
name: build-macro-meal-plan
description: Build a multi-day meal-prep plan whose every day hits exact protein/carb/fat targets, using selected recipes and whole-food components. Lets the user set how many days to cook the same menu for, how many meals per day, whether whey and a daily fruit are included, and optional must-include items (food at home to use up, a craving, or a spotted deal). Solves portion sizes to land on target, calibrates to the user's nutrition tracker, and supports batch cooking. Use when the user wants a meal plan, meal prep, to hit specific macros (e.g. "180p/180c/55f"), a cut/bulk plan, or a multi-day plan. Triggers on "build a meal plan", "macro meal prep", "plan to hit my macros", "3-day/4-day meal prep".
---

# Build a macro-target meal plan

Turn macro targets + chosen recipes into a plan where every day lands on the target P/C/F.

## 1. Gather requirements

Collect these inputs (ask with a short form if not already given; use the prior run's answers as defaults):

- **Daily targets** — P/C/F, per day vs total (usually per day).
- **Days to repeat** — how many consecutive days the same menu is cooked and eaten. Default to 3 or 4 (the most common); this sets the batch multiplier N for shopping and cooking.
- **Meals per day** — how many eating occasions the plan covers (e.g. 3, 4, 5). Distribute the daily macros across this many meals.
- **Whey allowed?** and **fruit per day required?**
- **Dietary restrictions** and which recipes/ingredients to use (from `scout-recipes-and-deals`).
- **Must-include items (optional)** — anything the user wants the plan built around: groceries already at home that need using up soon, a current craving, or a spotted store deal. Treat each as a fixed inclusion: place it in a sensible meal, weigh its macros first, and solve the remaining portions around it so the day still hits target. If a must-include is high in one macro, offset with the levers in step 3. Confirm back which meals each must-include landed in.

Also note any ingredient the user has already bought or cooked — treat that quantity as fixed too.

## 2. Propose menu alternatives and confirm

Before solving any numbers, offer the user a choice of complete menus. Using the scouted recipes/deals and the requirements, draft **2-3 distinct menu alternatives** (e.g. "Alternative A", "Alternative B") and present them side by side for confirmation. Each alternative is a high-level menu only — for every meal slot, name the dish/recipe and its main protein/carb/fat sources, the theme (e.g. "Mediterranean", "quick/no-cook", "budget — uses this week's deals"), and which must-include items and discounts it uses. Do not compute exact grams yet.

Keep the alternatives genuinely different (different proteins, cuisines, or effort levels) so the choice is meaningful, and make sure each looks able to hit the macro target. Ask the user to pick one (or mix meals across them). Only after they confirm, proceed to solve portions for the chosen menu.

## 3. Pick sources that fit the fat budget

Compute the protein:fat ratio implied by the target. Tight fat budgets (e.g. 180 P at 55 F) require **lean** sources — chicken breast, white fish, lean quark/skyr, whey, egg whites. Fatty items (Turkish/Greek yoghurt, 20% beef, cheese, oils, nuts) blow the fat budget fast; use them as small flavor/fat levers, not protein bases. Whey is usually essential to reach high protein at low fat.

## 4. Solve the portions

Use `references/solver.py` as a starting tool: a small food database (per-100 g raw macros) plus `meal()` / `day()` helpers that print per-meal and per-day totals and the diff from target. Iterate gram quantities until every day is within a few grams of target. Three independent levers make this fast:

- **Protein** without much else: lean meat/fish, whey, lean quark.
- **Fat** without much else: olive oil, nuts.
- **Carbs** without much else: starch (rice/potato/oats/pasta) and fruit.

Keep one fruit per day. Always verify by summing each day and showing the diff.

## 5. Calibrate to the user's tracker

The user logs in a `~~nutrition tracker` whose database differs from reference values. After they log one day, compare the tracker's totals to your computed totals and compute a per-macro scale factor:

`factor_macro = tracker_total / your_estimated_total`  (one each for P, C, F)

Multiply every ingredient's reference macros by these factors to get a calibrated model, then re-solve portions so the *tracker* reads on target. The two biggest real-world gaps: cooked-vs-raw weights, and the quark/yoghurt protein entry — steer the user to a lean quark entry (~11 P/100 g) and to log raw weights. See `references/calibration.md`.

## 6. Batch for meal prep

For "cook once, eat N days", multiply every per-day quantity by N to get the shopping/cook quantities (the "×N batch"). Each cooked day still equals one day of targets. Note items that don't keep well (cooked fish ≈ 1-2 days) and suggest freezing or splitting cooks.

## Output

A per-day plan (meals with ingredient quantities and per-meal + per-day macros), the ×N batch quantities, and a shopping list favoring discounted items. Hand off to `generate-deliverables` for a live page and PDFs, and offer to save it via `meal-plan-library` so it is kept for future reuse.

## References
- `references/solver.py` — food DB + meal/day helper for portion solving.
- `references/calibration.md` — tracker calibration method, worked example.
