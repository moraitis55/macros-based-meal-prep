# Macros-based Meal Prep

Turn a macro goal (e.g. **180 g protein / 180 g carbs / 55 g fat per day**) into a finished, shoppable meal-prep plan: recipes pulled from your grocery store, portions solved to hit the targets exactly, calibrated to match your nutrition tracker, and exported as a live page and per-meal PDFs — with every plan saved for reuse.

---

## Install

1. Open the `macros-based-meal-prep.plugin` file (it appears in chat as a card). Click it and choose **Install / Add plugin**.
   - You can also manage plugins under **Settings → Capabilities**.
2. After installing, start a **new chat** (or continue this one) — the skills load automatically when your request matches them.
3. **Updating:** to move to a newer version, install the new `.plugin` the same way; it replaces the old one.

No API keys are required.

## Requirements

- **A browser extension** (e.g. Claude in Chrome) — only needed for `scout-recipes-and-deals`, because grocery sites render recipes and flyers with JavaScript. Everything else works without it.
- **A working folder** — connect a folder so the plugin can save your sites list, token log, and plan library there (these persist between sessions). Without a connected folder those files live only in the temporary workspace.
- A **nutrition tracker** (MyFitnessPal, Cronometer, …) is optional — used only for calibration; no integration needed, you just read its totals back.

## Quick start

Just describe what you want in plain language, for example:

> "Build me a 4-day meal prep, 4 meals a day, hitting 180p/180c/55f, using this week's deals at my store. I've got chicken thighs to use up."

The plugin will scout recipes + offers, propose a couple of menu options to confirm, solve the portions, and offer to export PDFs/a live page and save the plan.

## Skills and how to trigger them

| Skill | Say something like | What it does |
|-------|--------------------|--------------|
| `scout-recipes-and-deals` | "find recipes and this week's deals at my store" | Browses your saved grocery + recipe sites for recipes and current offers; extracts ingredients, servings, and which items are discounted. |
| `build-macro-meal-plan` | "build a 4-day plan, 4 meals/day, 180p/180c/55f" | Asks days-to-repeat, meals/day, whey/fruit, and any must-include items; proposes menu alternatives to confirm; solves portions to hit targets; calibrates to your tracker. |
| `analyze-recipe-macros` | "what are the macros of this recipe?" | Per-ingredient and per-serving protein/carb/fat from raw weights. |
| `generate-deliverables` | "make a PDF / a live page for this plan" | A live interactive page and per-plan PDFs with ×N batch quantities and per-meal 1-day macro tables. |
| `meal-plan-library` | "save this plan" / "show my past plans" | Saves every plan to a local `meal-plans/` folder + index; lists, reloads, and adapts past plans. |
| `report-run-tokens` | "how many tokens / how much did that cost?" | Reports tokens (input/output/cached/total) for the latest run and cumulative, with an optional cost line. |

Each skill works on its own, or chains into a full flow.

## Typical flow

1. **Scout** — "find recipes and deals at my store."
2. **Plan** — "build a 4-day, 4-meal plan at 180/180/55." It proposes menu Alternatives A/B/C; you pick one.
3. **Calibrate** (optional) — log one day in your tracker, tell it the totals, and it re-tunes so the tracker reads on target.
4. **Export** — "make the PDFs and a live page."
5. **Save** — "save this to my library" for next time.

## First-time setup (optional files)

These are created/seeded automatically the first time they're needed, in your working folder:

- **`meal-prep-sites.md`** — your default grocery and recipe sites. On first scout, you'll be asked to fill it in; afterwards it's reused. Add one-off sites per run, or say "save this site as default."
- **`meal-prep-model-prices.md`** — per-model token prices for the cost line. Copy from the bundled template and fill in current prices for your model(s) — Claude or OpenAI/Codex. Prices change, so verify them.

## Token tracking and cost

A `Stop` hook logs each run's real token usage to `.meal-prep-token-usage.jsonl` in your working folder. Ask **"how many tokens did that run cost?"** and `report-run-tokens` summarizes the latest run and cumulative total, and (if you've filled in prices) adds a cost line like `5,960 tokens ≈ $0.04`.

**Model detection:** on Claude, the hook also records which model ran, so the cost line picks the right prices automatically — you don't have to tell it. If the model isn't recorded (an older log, or a run under Codex/another tool whose transcript this hook doesn't read), it uses the `default_model` in your prices file, or asks once. The cost math itself is provider-agnostic (works for Claude and OpenAI/Codex prices). The log starts from the second turn onward; if hooks aren't active in your setup, the skill falls back to a clearly-labelled estimate.

## Your plan library

Every plan you save goes to a `meal-plans/` folder in your working folder — one subfolder per plan (`plan.md` plus its PDFs/HTML) and a newest-first `index.md`. Ask "show my past plans" to browse, reload, or adapt one. It persists across sessions and is fully portable — no cloud or connector required.

## Customization (for sharing)

This plugin is tool-agnostic: it refers to external tools by category using `~~` placeholders (see `CONNECTORS.md`):

| Category | Placeholder | Examples |
|----------|-------------|----------|
| Grocery website | `~~grocery site` | Hemköp, ICA, Coop, Tesco, Kroger |
| Nutrition tracker | `~~nutrition tracker` | MyFitnessPal, Cronometer, MacroFactor |

So anyone can use it with their own store and app.

## Version history

| Version | Changes |
|---------|---------|
| 0.4.3 | Token hook now records the model name, so `report-run-tokens` auto-selects the right prices on Claude (falls back to `default_model` or asks for other tools like Codex). |
| 0.4.2 | Added this version history. |
| 0.4.1 | Rewrote the README with install steps, trigger phrases, setup files, and usage walkthrough. |
| 0.4.0 | Added an optional provider-agnostic cost line (Claude + OpenAI/Codex prices) to `report-run-tokens`; added a menu-alternatives confirmation step (Plan A/B/C) to `build-macro-meal-plan`; added the `meal-plan-library` skill for a persistent local library of plans. |
| 0.3.0 | Added per-run token tracking: a `Stop` hook logs usage to the working folder, plus the `report-run-tokens` skill. |
| 0.2.0 | `scout-recipes-and-deals` now keeps a saved, extendable list of grocery + recipe sites; `build-macro-meal-plan` gained days-to-repeat, meals-per-day, and optional must-include items. |
| 0.1.0 | Initial release: `scout-recipes-and-deals`, `analyze-recipe-macros`, `build-macro-meal-plan`, `generate-deliverables`; tool-agnostic with `CONNECTORS.md`. |

## Notes and limitations

- Macro values are estimates; databases vary per item. Default is **raw/uncooked weights** — log raw and calibrate to your tracker for accuracy.
- Cooked fish doesn't keep a full 4 days; plans flag what to freeze or cook in two rounds.
- The plugin reads public recipe/offer pages only — it won't log into your store account or bypass bot checks.
