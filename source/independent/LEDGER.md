# Optional local ledger check

For authorised holders of an existing standard Dice history only. Keep the input and output outside the repository. Python 3.9+ uses only the standard library and reads local CSV text. It makes no network requests and writes no files.

From the package root, run `python3 -I source/independent/check_ledger.py /path/to/local.csv`. Add `--compare` to compare the three tables with `raw/account-summary.csv`, `raw/stakes.csv` and `raw/conditional.csv` in any row order.

Supply a UTF-8 CSV with unique headers and **wager rows only**. Remove blank lines, separators, totals and footers from a working copy before running the check. Prefer a projection containing only the five fields below. Extra columns are ignored. Use unsigned base-10 integers of up to 19 digits without leading zeros, signs or separators. Direction is 0 for Under and 1 for Over. Target and ticket use hundredths (1–9,999 and 0–9,999 respectively). Amount and gross payout use cents, with positive stakes and zero for a loss.

Synthetic example only, suitable for a test without `--compare`.

```csv
direction,target,ticket,amount,payout
0,5000,4999,100,198
1,9999,9999,100,0
```

Expected result is zero mismatches and one 100-cent stake in the second table. The checker compares a positive gross payout with a strict win, so an exact tie loses. It groups Under together, reports Over by target, and counts stakes on Over 99.99 rolls of 99.99. The published summary counts six Under ties. They are separate from the six Under rolls of 99.99. A discrepancy, malformed input or failed comparison returns a nonzero exit status.

The third table sums possible gross returns in cents on Over 99.98 and Over 99.89. For each such wager, divide `amount × 1,000,000` by `101 × (10,000 − target)` and discard the fractional cent before adding. This assumes the original quote without a binding cap. The synthetic example has no rows for those settings.

Only aggregates and diagnostics are printed. Small groups may still be sensitive. This check cannot authenticate the export, establish completeness, reproduce rolls or verify the exact payout due on each bet.
