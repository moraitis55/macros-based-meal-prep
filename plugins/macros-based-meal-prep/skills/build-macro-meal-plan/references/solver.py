"""Portion solver for macro-target meal planning.

Edit the per-day MEALS, run `python solver.py`, read the per-day diff from
target, and nudge gram quantities until each day is within a few grams.

All DB values are per 100 g RAW (per 100 ml for milk). Whey is per scoop.
Replace/extend DB with product-label values or tracker-calibrated values
(see calibration.md) for accuracy.
"""

DB = {
    'oats':        (13.0, 60.0, 7.0),
    'milk':        (3.5,  5.0,  1.5),
    'blueberries': (0.7, 12.0,  0.4),
    'nectarine':   (1.1, 10.0,  0.3),
    'apple':       (0.3, 14.0,  0.2),
    'banana':      (1.1, 23.0,  0.3),
    'chia':        (17.0, 8.0, 31.0),
    'quark':       (11.0, 4.0,  0.3),   # lean quark / skyr
    'chicken':     (23.0, 0.0,  1.5),   # breast, raw
    'whitefish':   (18.0, 0.0,  1.0),
    'salmon':      (20.0, 0.0, 13.0),   # fillet, raw
    'beef':        (20.0, 0.0, 10.0),   # ~10% fat, raw
    'egg':         (13.0, 1.0, 11.0),
    'bulgur':      (12.0, 64.0, 1.5),   # dry
    'rice':        (7.0, 78.0,  1.0),   # dry
    'pasta':       (12.0, 70.0, 1.5),   # dry
    'potato':      (2.0, 17.0,  0.1),   # raw
    'feta':        (13.0, 1.0, 10.0),
    'oil':         (0.0,  0.0,100.0),
    'walnuts':     (15.0, 7.0, 65.0),
}
SCOOP = (24.0, 2.0, 2.0)  # whey, per 30 g scoop

# Optional MFP-style calibration factors (P, C, F). Set to your tracker's
# ratios = tracker_total / your_total. Leave at 1.0 for raw reference values.
CAL = (1.0, 1.0, 1.0)

TARGET = (180, 180, 55)  # per-day P / C / F


def m(item, grams):
    p, c, f = DB[item]
    return (p * grams / 100, c * grams / 100, f * grams / 100)


def meal(name, items, scoops=0):
    parts = [m(i, g) for i, g in items]
    if scoops:
        parts.append(tuple(s * scoops for s in SCOOP))
    t = tuple(sum(x) for x in zip(*parts)) if parts else (0, 0, 0)
    t = tuple(t[i] * CAL[i] for i in range(3))
    return name, t


def day(label, meals):
    print("\n=== %s ===" % label)
    tot = [0, 0, 0]
    for name, t in meals:
        print("  %-46s P%5.0f C%5.0f F%5.0f" % (name, t[0], t[1], t[2]))
        for i in range(3):
            tot[i] += t[i]
    print("  %-46s P%5.0f C%5.0f F%5.0f  (target %d/%d/%d)"
          % ("DAY TOTAL", tot[0], tot[1], tot[2], *TARGET))
    print("  %-46s P%+5.0f C%+5.0f F%+5.0f"
          % ("diff", tot[0]-TARGET[0], tot[1]-TARGET[1], tot[2]-TARGET[2]))
    return tot


if __name__ == "__main__":
    # Example day — edit quantities to hit the target.
    d = [
        meal("Breakfast: oats + quark + fruit",
             [('oats', 45), ('milk', 100), ('nectarine', 140),
              ('apple', 100), ('quark', 150), ('chia', 4)], scoops=1),
        meal("Lunch: chicken + bulgur + feta salad",
             [('chicken', 160), ('bulgur', 55), ('feta', 30), ('oil', 4)]),
        meal("Dinner: salmon + potatoes",
             [('salmon', 125), ('potato', 180), ('oil', 4)]),
        meal("Snack: quark + fruit + whey + walnuts",
             [('quark', 210), ('nectarine', 100), ('walnuts', 6)], scoops=1),
    ]
    day("DAY 1", d)
