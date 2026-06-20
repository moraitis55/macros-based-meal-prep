# Model prices (user-maintained)

Prices per 1,000,000 tokens. Used by `report-run-tokens` to turn token counts
into a cost figure. **Verify against your provider's current pricing — these
change often and the numbers below may be outdated.** Copy this file to
`meal-prep-model-prices.md` in your working folder to customize without
touching the plugin.

```
currency: USD
default_model: claude-opus-4-8
```

Columns: model | input | output | cached_input (cache read) | cache_write (cache creation). Leave a cell blank if not applicable.

## Anthropic (Claude) — verify current prices
| model              | input | output | cached_input | cache_write |
| ------------------ | ----- | ------ | ------------ | ----------- |
| claude-opus-4-8    |  ?    |  ?     |  ?           |  ?          |
| claude-sonnet-4-6  |  ?    |  ?     |  ?           |  ?          |
| claude-haiku-4-5   |  ?    |  ?     |  ?           |  ?          |

## OpenAI (incl. Codex models) — verify current prices
| model              | input | output | cached_input | cache_write |
| ------------------ | ----- | ------ | ------------ | ----------- |
| gpt-5              |  ?    |  ?     |  ?           |             |
| o4-mini            |  ?    |  ?     |  ?           |             |
| (codex model)      |  ?    |  ?     |  ?           |             |

## How cost is computed
```
cost = input/1e6        * input_price
     + output/1e6       * output_price
     + cache_read/1e6   * cached_input_price   (if column present)
     + cache_creation/1e6 * cache_write_price  (if column present)
```

Fill in real numbers from the provider's pricing page before relying on the
cost figure. If a model isn't listed, add a row. The token math is identical
across providers — only these prices differ.
