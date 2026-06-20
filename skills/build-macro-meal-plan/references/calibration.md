# Calibrating a plan to a nutrition tracker

Reference databases and a user's `~~nutrition tracker` rarely agree per item.
Calibrate so the tracker — what the user actually follows — reads on target.

## Method

1. Build the plan with reference values; record your computed day total `(Pe, Ce, Fe)`.
2. Ask the user to log exactly that day in their tracker and report the totals `(Pt, Ct, Ft)`.
3. Compute per-macro scale factors:

   ```
   fP = Pt / Pe
   fC = Ct / Ce
   fF = Ft / Fe
   ```

4. Multiply every ingredient's reference macros by the matching factor (set `CAL = (fP, fC, fF)` in `solver.py`). Now the model predicts what the tracker shows.
5. Re-solve the portions against the target using the calibrated model.

## Worked example

Plan computed at 181 P / 180 C / 55 F; the tracker showed 184 P / 212 C / 66 F on the same food.

```
fP = 184/181 = 1.017
fC = 212/180 = 1.178
fF = 66/55  = 1.200
```

Carbs run ~18% high and fat ~20% high in that tracker's database. After applying `CAL = (1.017, 1.178, 1.200)` and re-solving, the tracker reads ~180/180/55.

## The two gaps that cause most of the difference

- **Cooked vs raw weights.** Reference and trackers must be on the same basis. Default to raw and tell the user to log raw weights.
- **High-volume item entries.** Quark/yoghurt protein and chicken/fish vary a lot between database entries. Steer the user to a lean quark entry (~11 g protein/100 g) and a raw meat/fish entry. A forgotten oil or nut portion explains most fat gaps.

## When the user has already bought/cooked something

Treat that quantity as fixed (e.g. "I cooked 220 g bulgur"), and adjust other meals' carbs/fat/protein to keep the day on target.
