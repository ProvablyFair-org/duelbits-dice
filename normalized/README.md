# Figures for the report

[Over offers and calculated returns](over.csv) brings the six [input examples](../raw/offers.csv) together with their strict winning counts. `target` is a displayed roll, `multiplier` is shown to four decimal places and `source` distinguishes captures, the live test and illustrations. `strict_pct` is the exact model probability expressed as a percentage and rounded to eight decimals. [Return definitions](../analysis/README.md) explain the remaining columns.

[Public verification example](public-rolls.csv) contains four calculations from [Duelbits’ public example strings](../raw/public-example.json). Each row gives the decimal nonce, first four digest bytes as eight hexadecimal characters, integer ticket and displayed roll. Preserve leading zeroes when reading the hexadecimal column.

Regenerate both files with `python3 -I source/independent/check.py --write` from the repository root.
