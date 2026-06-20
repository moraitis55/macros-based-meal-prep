# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user
connects in that category. Plugins are tool-agnostic — they describe
workflows in terms of categories rather than specific products.

## Connectors for this plugin

| Category          | Placeholder          | Options                                              |
| ----------------- | -------------------- | --------------------------------------------------- |
| Grocery website   | `~~grocery site`     | Any store with online recipes + offers (Hemköp, ICA, Coop, Tesco, Kroger, …) — accessed via a connected browser extension |
| Nutrition tracker | `~~nutrition tracker`| MyFitnessPal, Cronometer, Lose It!, MacroFactor, …  |

## Notes

- The grocery website is read through a **browser extension** (e.g. a Claude browser tool), because most store sites render recipes and flyers with JavaScript and cannot be read by a plain fetch.
- The nutrition tracker is used only for **calibration**: the user reads back the totals their app shows for a logged day, and the plan is rescaled so the app lands on target. No direct integration is required.
