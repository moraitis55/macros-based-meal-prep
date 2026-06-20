---
name: meal-plan-library
description: Keep a persistent local library of every meal plan generated, and recall past plans for reuse. Saves each finished plan (with its targets, days, meals, ingredients, macros, and any PDF/live-page files) into a meal-plans folder with a browsable index, and lists or loads previous plans on request. Use when the user wants to save a plan, keep it for later, see past plans, reuse or adapt an old plan, or browse their meal-plan history. Triggers on "save this plan", "save to my library", "my past plans", "recall meal plan", "load a previous plan", "meal plan history".
---

# Meal plan library

Persist generated meal plans locally so none are lost, and bring old ones back for reuse.

## Where the library lives

A `meal-plans/` folder in the working folder. Structure:

```
meal-plans/
  index.md                         # one row per saved plan
  2026-06-20--salmon-180-180-55/   # one folder per plan (date + short slug)
    plan.md                        # the full plan (source of truth)
    *.pdf / *.html                 # any generated deliverables, copied in
```

The working folder persists between sessions, so this library is durable and portable. Create `meal-plans/` and `index.md` on first save if missing.

## Saving a plan

Offer to save whenever a plan is finalized in `build-macro-meal-plan`, or when the user asks. To save:

1. Make a folder `meal-plans/DATE--SLUG/` (DATE = YYYY-MM-DD, SLUG = a short kebab name of protein + targets, e.g. `2026-06-20--salmon-180-180-55`). If it exists, append `-v2`, `-v3`.
2. Write `plan.md` containing everything needed to reuse it: title/date, daily targets, days-to-repeat, meals per day, whey/fruit choices, dietary notes, any must-include items, the per-meal ingredients with per-ingredient and per-day macros, the ×N batch quantities, the shopping list, and any tracker-calibration factors used.
3. Copy any generated deliverables (PDFs, live-page HTML) into the folder.
4. Append a row to `meal-plans/index.md`: date, name, targets (P/C/F), days, meals, folder path, and a one-line note. Create the index with a header if it does not exist.
5. Confirm what was saved and where.

## Recalling / reusing a plan

1. Read `meal-plans/index.md` and present the saved plans as a short list (date, name, targets, days/meals).
2. On selection, open that folder's `plan.md` and list its files.
3. Offer to: re-cook it as-is (reprint the shopping list / regenerate deliverables via `generate-deliverables`), adapt it (change days, meals, targets, or swap an item — re-solve with `build-macro-meal-plan`, then save as a new version), or duplicate it as a starting point.

## Housekeeping

- "Rename", "delete", or "archive a plan" — update the folder and the matching `index.md` row accordingly (move to a `meal-plans/archive/` subfolder rather than hard-deleting, unless the user insists).
- Keep `index.md` sorted newest first.

## Reference
- `references/index-template.md` — header format for `index.md`.
