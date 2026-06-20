# My meal-prep sites

This file stores the sites the scout skill uses by default. Edit it freely, or
ask the assistant to add/remove sites ("save this site as default").

On first use, the assistant copies this template to `meal-prep-sites.md` in the
working folder and asks you to fill in your real sites.

## Grocery sites (weekly offers + store recipes)

List the store sites you shop. Include the offers/flyer URL when you know it.

- name: <your store>
  recipes_url: <store recipe search URL>
  offers_url: <store weekly offers/flyer URL>
  store_location: <your local store, since offers are store-specific>

Examples (replace with your own): Hemköp, ICA, Coop, Willys, Tesco, Kroger.

## Recipe sites (no offers, recipes only)

- name: <recipe site>
  url: <recipe search URL>

Examples: a national recipe site, a fitness/high-protein recipe blog, etc.

## Defaults behavior

- Use every site listed above unless told otherwise for a run.
- The user can paste extra one-off sites that are not saved here.
- "Save as default" / "remember this site" -> append it to the right section.
- "Forget" / "remove" a site -> delete its line.
