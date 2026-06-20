---
name: generate-deliverables
description: Turn a finished meal plan into shareable deliverables — a live interactive HTML page (tabs per plan or day, tickable shopping list) and per-plan PDFs that show batch quantities plus a per-meal one-day ingredient table with macros. Use when the user asks for a PDF, a shopping-list document, a live page, a meal-prep doc, or to export/share the plan. Triggers on "generate meal prep PDF", "live meal plan page", "shopping list document", "make this shareable", "export the plan".
---

# Generate meal-prep deliverables

Render a finished plan (from `build-macro-meal-plan`) into two outputs. Ask which the user wants if unclear.

## Live interactive page

Build a self-contained HTML artifact (one file, inline CSS/JS, light mode). Include:

- One tab per plan or per day. If each day is a separate "cook once, eat N days" package, make each tab a standalone plan.
- A batch-prep section (cook-once game plan) and per-meal cards: ×N batch quantities, cooking steps, per-meal macros, and a per-day total vs target.
- Storage notes (what keeps, what to freeze).
- An interactive shopping list grouped by aisle, with checkboxes persisted in `localStorage`, and a flag on discounted items.

Deliver it as a persisted artifact so the user can re-open it. Checkboxes are per-device.

## Per-plan PDFs

Use `references/pdf_builder.py` as a template (reportlab; no network needed). For each plan render:

1. Title, subtitle, and per-day macro line vs target.
2. A calibration note if the plan was tuned to a tracker; state values are raw weights.
3. Each meal: a **×N batch** line, a **1-day ingredient table** (ingredient | qty | P | C | F | meal subtotal), then numbered steps. The 1-day table lets the user compare to / swap items in their tracker.
4. A per-day total line, a storage note, and an N-day shopping list with checkboxes and deal flags.

### Font gotchas (reportlab base fonts)

- Do not use Unicode subscript/superscript, arrows (→), or checkbox glyphs (☐) — base fonts render them as boxes or wrong characters. Use a middot (·) for separators, the word instead of an arrow, and draw checkboxes as a small bordered table cell.
- After building, render a page to PNG (e.g. `pdftoppm`) and view it to confirm the layout before delivering.

## Output

Present the generated files. Offer to apply the same format to the other plans, add a combined PDF, or update the live page. Also offer to save the plan and its files to the persistent library via the `meal-plan-library` skill so it can be reused later.

## References
- `references/pdf_builder.py` — reportlab template producing a per-plan PDF with ×N batch lines and per-meal 1-day macro tables.
