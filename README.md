# Macros-based Meal Prep — plugin marketplace

A macro-targeted meal-prep assistant for **Claude Code / Cowork** and **Codex**. Give it a macro goal (e.g. 180 g protein / 180 g carbs / 55 g fat per day) and it scouts recipes and weekly grocery deals, solves portions to hit your targets, keeps a library of past plans, and exports a live page plus per-meal PDFs.

This repository is a **dual marketplace**: the same plugin installs on both Claude Code and Codex.

## Repository layout

```
.claude-plugin/marketplace.json      # Claude Code marketplace catalog
.agents/plugins/marketplace.json     # Codex marketplace catalog
plugins/macros-based-meal-prep/      # the plugin (works for both)
  .claude-plugin/plugin.json         #   Claude manifest
  .codex-plugin/plugin.json          #   Codex manifest
  skills/                            #   6 skills (shared, SKILL.md standard)
  hooks/                             #   Claude-only token-usage hook
  README.md, CONNECTORS.md
```

## Install on Claude Code / Cowork

```shell
/plugin marketplace add moraitis55/macros-based-meal-prep
/plugin install macros-based-meal-prep@macros-meal-prep
```

(Replace `moraitis55/macros-based-meal-prep` with this repo. You can also pass a full git URL.) Updates: push to the repo, then users run `/plugin marketplace update`.

## Install on Codex

Codex reads a repo marketplace at `.agents/plugins/marketplace.json` automatically when run inside the repo. The simplest path for most people:

```shell
git clone https://github.com/moraitis55/macros-based-meal-prep
# Option A: copy the skills into your personal Codex skills folder
mkdir -p ~/.agents/skills
cp -R macros-based-meal-prep/plugins/macros-based-meal-prep/skills/* ~/.agents/skills/
# restart Codex; invoke with $build-macro-meal-plan etc.
```

Option B (plugin form): copy the plugin into a Codex plugins location and point a personal marketplace at it — see `developers.openai.com/codex/plugins/build`. Note: OpenAI's official public Plugin Directory and self-serve publishing are "coming soon," so for now friends install via this repo (or your shared ChatGPT workspace), not a global store.

## The skills

| Skill | Trigger | Purpose |
|-------|---------|---------|
| `scout-recipes-and-deals` | "find recipes and this week's deals" | Browse your saved grocery/recipe sites; extract ingredients + offers. |
| `build-macro-meal-plan` | "build a 4-day plan at 180/180/55" | Days-to-repeat, meals/day, whey/fruit, must-includes; proposes menu options; solves portions; calibrates to your tracker. |
| `analyze-recipe-macros` | "macros of this recipe?" | Per-ingredient/per-serving P/C/F from raw weights. |
| `generate-deliverables` | "make a PDF / live page" | Live page + per-plan PDFs with batch quantities and 1-day macro tables. |
| `meal-plan-library` | "save this plan" / "my past plans" | Persistent local library of plans. |
| `report-run-tokens` | "how many tokens / cost?" | Per-run tokens + optional cost line (Claude or OpenAI/Codex prices). |

## Notes for users

- **Browser:** `scout-recipes-and-deals` needs a browser extension (grocery sites are JavaScript-rendered).
- **Token hook:** the per-run token logging is a Claude Code hook; on Codex the skills work but that hook does not run.
- **Tool-agnostic:** sites and trackers are referenced generically (see the plugin's `CONNECTORS.md`).
- **Trust:** this plugin browses websites and writes files in your working folder, and runs a `Stop` hook on Claude. Install only from sources you trust, and read the skills before use.

## License

MIT — see `LICENSE`.
