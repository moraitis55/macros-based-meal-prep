---
name: report-run-tokens
description: Report how many tokens the user spent on a run when using this plugin, and optionally an estimated cost. Reads the per-run token log written by the plugin's Stop hook, summarizes the latest run plus the cumulative total, and computes cost from a user-maintained, provider-agnostic price table (works for Anthropic Claude and OpenAI/Codex models). Use when the user asks how many tokens a run cost, wants token usage or spend, or asks how much it cost in money. Triggers on "how many tokens", "token usage", "tokens spent", "cost of this run", "how much did that cost", "usage report".
---

# Report run tokens

Tell the user how many tokens recent runs used.

## Where the data comes from

The plugin's `Stop` hook (`hooks/log_tokens.py`) runs each time a response finishes and appends one record per run to `.meal-prep-token-usage.jsonl` in the working folder, with fields: `ts`, `input_tokens`, `output_tokens`, `cache_read_tokens`, `cache_creation_tokens`, `total_tokens`. A skill cannot read raw token usage itself — this log is the source of truth.

## Steps

1. Read `.meal-prep-token-usage.jsonl` from the working folder.
2. Report the **most recent run**: input, output, cache-read, cache-creation, and total tokens. Note the timestamp.
3. If asked for more, summarize the **last N runs** and the **cumulative total** across the file.
4. Present a small table (run time, input, output, cached, total). Keep it brief.

Note for the user: the latest line is written when the *previous* response finished, so it reflects the run just before the current question. "input" includes the prompt and context; "cache_read" tokens are previously-cached context (billed cheaper); "output" is what was generated.

## If the log is missing or empty

The hook may not have run yet (it logs from the second turn onward) or hooks may be disabled in this environment. In that case:

- Tell the user no logged usage was found and why.
- Offer a rough **estimate** instead, clearly labelled as approximate: estimate tokens as the character count of the run's prompts + responses divided by ~4. This is a ballpark, not billing data.

## Cost line (optional, provider-agnostic)

Add a cost figure alongside the tokens when the user wants one. The math is the same for any provider (Anthropic Claude, OpenAI/Codex, etc.) — only the per-model prices differ.

1. Read prices from `meal-prep-model-prices.md` in the working folder if present, otherwise from `references/model-prices.md`. Each row gives a model and its price per **1,000,000** tokens for input, output, and (optionally) cached input.
2. Determine the model in use, in this order:
   a. The `model` field recorded in the latest log entry (the Stop hook captures it automatically from the transcript — no need to ask). Match it to a price row by **prefix** (logged names often carry a date/version suffix, e.g. `claude-opus-4-8-20260515` matches the `claude-opus-4-8` row).
   b. If the log has no `model` (e.g. an older log, or the run was under Codex/another tool whose tokens this hook doesn't capture), fall back to the `default_model` line in the prices file.
   c. If neither is available or the model isn't in the table, ask the user once.
3. Compute:
   - `cost = input/1e6*price_in + output/1e6*price_out + cache_read/1e6*price_cache_in + cache_creation/1e6*price_cache_write`
   - If a price column is missing, fall back to the input price (or skip that component) and say so.
4. Report cost in the file's `currency` (default USD) next to the token line, e.g. `5,960 tokens ≈ $0.04 (claude-opus-4-8)`.

Prices change often and differ by provider — treat the table as user-maintained. If the model isn't in the table or prices look stale, say so and ask the user to confirm/update rather than guessing. Report tokens regardless; cost is best-effort.

> Note: this cost math is provider-neutral, so the same prices file works whether the run was on Claude or on an OpenAI model under Codex. Token *capture* differs per tool (the Stop hook here parses a Claude-style transcript); under a different runner, supply the token counts and this skill still computes the cost.
