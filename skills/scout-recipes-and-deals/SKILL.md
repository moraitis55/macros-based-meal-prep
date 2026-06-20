---
name: scout-recipes-and-deals
description: Browse user-chosen grocery and recipe websites for recipes and current weekly offers, then extract each recipe's ingredient list and servings and flag which ingredients are on discount. Maintains a saved list of default sites that the user can extend per run. Use when the user wants to find recipes from their stores, check this week's deals or flyer, see what is on sale, or source meal ideas. Triggers on "scout recipes", "find recipes from a store", "this week's deals/offers", "what's on sale", "grocery flyer", "pull recipes".
---

# Scout recipes and deals

Gather candidate recipes and current discounts from the user's preferred grocery and recipe sites so later skills can build a macro-targeted plan around cheap, available ingredients.

## Sites: defaults plus per-run additions

The user keeps two lists of sites: **grocery sites** (for weekly offers, and often recipes too) and **recipe sites**. Manage them like this:

1. **Load saved defaults.** Look for the user's saved sites file at `meal-prep-sites.md` in the working folder. If it is not there, seed it by copying `references/default-sites.md` to `meal-prep-sites.md`, then ask the user which grocery and recipe sites they actually use and fill it in.
2. **Use the defaults** for this run unless the user says otherwise.
3. **Accept additional sites for this run.** Let the user paste extra grocery or recipe URLs to use just this once.
4. **Offer to save.** When the user supplies a new site (or says "save as default", "remember this site", "add to my sites"), append it to the correct section of `meal-prep-sites.md`. When they say "remove"/"forget" a site, delete that line. Confirm the saved list back to them.

Keep the saved list in the user-writable working folder (or the assistant's memory) — never rely on writing inside the installed plugin, which may be read-only.

## Prerequisite: a browser extension

Grocery and recipe sites render with JavaScript, so a plain web fetch returns an empty shell. Use a connected browser tool (e.g. the Claude browser extension). If no browser is connected, tell the user and give short steps to connect one — do not fall back to fetching raw HTML.

## Steps

1. Resolve the site list (defaults + any additions for this run) and confirm the store location, since offers are usually store-specific.
2. **Offers:** open each grocery site's offers/flyer page, scroll the whole flyer, and capture each discounted item: name, brand, pack size, price, unit price, validity date. Prioritize macro-relevant items — lean proteins, dairy/quark, eggs, fish, grains, fruit, oils.
3. **Recipes:** search each grocery and recipe site for the proteins/themes requested. Open each candidate recipe and extract: title, servings, full ingredient list with quantities, and steps. Note any ingredient that matches a discounted item.
4. **Return a structured summary:** discounted macro-relevant items; and per chosen recipe its servings, ingredients with quantities, steps, and which ingredients are on offer.

## Output

Hand off clean recipe data (servings + ingredient quantities) and a deals list. Do not compute macros here — that is `analyze-recipe-macros`. Flag discounted ingredients clearly so `build-macro-meal-plan` can favor them.

## Guardrails

- Never bypass bot checks or log into the user's account. Read public recipe and offer pages only.
- If a page is client-rendered and the browser tool is unavailable, stop and ask the user to connect it rather than guessing recipe contents.

## Reference
- `references/default-sites.md` — seed template for the user's grocery and recipe site lists.
