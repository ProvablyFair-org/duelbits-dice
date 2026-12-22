# Our 17,294 test rolls

[Account notes](README.md) · [Retired seeds](../raw/test-pairs.csv) · [Run inputs](../raw/test-runs.csv) · [Selected tickets](../raw/test-bets.csv) · [17 screenshots](../evidence/test-account/README.md) · [Replay checker](../source/independent/check_runs.py)

We staked 10¢ on each roll on 16 and 17 December 2026. **Six rolls landed exactly on a betting limit. History showed $0 paid on all six.** These rolls occurred in five of the eleven runs. For each of those five, counting all the limits we actually hit as losses was the only way to reproduce the recorded net while holding every other payout fixed.

A run groups consecutive bets at the same setting. The eleven runs span seven seed periods. A1 and A2 share one pair, as do G1 through G4. After rotation, Duelbits revealed the previous server seed. Each revealed seed matches the hash we recorded. The screenshots show only hash prefixes after betting, so they cannot establish when the full hash first appeared.

## What each run shows

The win counts below apply strict limits to the reconstructed rolls. A roll exactly on a limit loses under that rule. The recorded net is the change in dollars after stakes and payouts. Its source varies by run.

| Run | Setting | Bets | Modelled wins | Limits hit | Recorded net | Source of net |
|---|---|---:|---:|---|---:|---|
| A1 | Under 50.00 | 1 | 0 | None | −$0.10 | Screen |
| A2 | Over 99.99 | 1 | 0 | None | −$0.10 | Screen |
| B1 | Over 50.50 | 4,506 | 2,291 | None | +$7.60 | Wallet change |
| C1 | Over 50.50 | 3,248 | 1,573 | 50.50 | −$10.20 | Bet log |
| D1 | Double Between 20–40 and 60–80 | 4,558 | 1,859 | 60.00 and 80.00 | −$9.64 | Wallet change |
| E1 | Outside 40–60 | 1,828 | 1,478 | 60.00 | −$5.44 | Bet log |
| F1 | Between 40–60 | 762 | 139 | 60.00 | −$8.09 | Bet log |
| G1 | Between 49.99–50.01 | 1 | 0 | None | −$0.10 | Bet response |
| G2 | Outside 0.01–99.99 | 1 | 0 | None | −$0.10 | Bet response |
| G3 | Double Between 20.00–20.02 and 60.00–60.02 | 1 | 0 | None | −$0.10 | Bet response |
| G4 | Between 20–69.50 | 2,387 | 1,294 | 20.00 | +$20.10 | Bet log |
| **Total** | | **17,294** | **8,634** | **6** | **−$6.17** | |

The [selected tickets](../raw/test-bets.csv) contain 21 rolls. Ten have outcomes transcribed from the original screenshots, server responses or bet log. Ten B1 entries preserve the roll only. The remaining outcome comes from a later history record. We omit full round IDs. Anyone with access to the operator’s own records may still be able to identify the test account.

## The six losses

| Run | Nonce | Roll | Evidence |
|---|---:|---:|---|
| C1 | 3,248 | 50.50 | Original Over response and [receipt](../evidence/test-account/over-5050-tie-roll.png). The reopened display reversed the side. |
| D1 | 122 | 60.00 | Bet log and later history |
| D1 | 4,558 | 80.00 | Later history showed the roll, nonce and zero payout. The original log did not preserve this result. |
| E1 | 1,828 | 60.00 | Recorded Outside response and later history. See the discrepancy below. |
| F1 | 762 | 60.00 | Recorded Between response and later history |
| G4 | 2,390 | 20.00 | Recorded Between response and [history screenshot](../evidence/test-account/between-2000-6950-roll.jpg) |

The [reopened receipts](../evidence/receipts/README.md) include all six losses. Between lost at a lower and an upper limit on **different ranges**. Double Between lost at both ends of the second interval. Neither end of its first interval came up. Our single Under roll missed the limit, as did our Over 99.99 roll of 83.33.

**The three narrow bets tested acceptance.** G1, G2 and G3 rolled 63.65, 87.66 and 7.80. None landed on a limit. The [run table](../analysis/test-runs.csv) gives conditional counts for those settings. For example, if both limits lose on Outside 0.01–99.99, only 0.00 wins. That implies about 0.01% against 0.02% displayed. The lower Outside limit remains untested.

## Checking the Outside setting

Our log recorded Outside 40–60. The reopened 60.00 loss showed a 20% chance, consistent with Between, alongside a 1.20× multiplier. The other 98 sampled bets from the run showed 80% and 1.20×. The recorded net supplies another check.

Using one setting throughout all 1,828 rolls, strict limits and gross returns rounded down per win gives the following comparison on $182.80 staked.

| Assumed setting | Wins | Gross per win | Gross total | Net |
|---|---:|---:|---:|---:|
| Outside 40–60 | 1,478 | $0.12 | $177.36 | **−$5.44** |
| Between 40–60 | 349 | $0.49 | $171.01 | −$11.79 |

Only Outside reproduces the recorded net under those assumptions. Both settings can lose on 60.00, so the total alone cannot establish the instruction on that one bet. We never rolled 40.00 during E1. If it paid, the number of winning tickets would match the displayed 80%.

## Nine wallet readings

Adding the run totals reproduces each recorded balance, including the opening $49.94 and closing $43.77. Blank cells in the [run inputs](../raw/test-runs.csv) indicate missing readings. The same balance at the end of one run and the start of the next counts once.

D1 began at $47.14. Subtracting $455.80 in stakes and adding 1,859 modelled wins at 24¢ gives **$37.50**, the recorded closing balance. Keeping the full formula value of about 24.752¢ per win would give **$51.49**, a difference of **$13.99**. All 94 winning receipts sampled in this run showed 24¢.

Across all eleven runs, keeping the fractions would put the final balance about **$20.35 higher** on the same outcomes. This comparison assumes the recorded settings, 10¢ stakes and no other wallet movements. We cannot see whether the operator tracked fractions separately or credited them later. See the [precision analysis](../evidence/rounding/README.md).

## Rerun the check

From the repository root, run the following with Python 3.9 or later.

```sh
python3 -I source/independent/check_runs.py
```

The checker uses the standard library offline. It rebuilds each roll from the seven retired pairs, checks every nonce appears once and compares the modelled wins and gross cents with the [account totals](../evidence/rounding/account-runs.csv). It also checks whether each of the [701 grouped receipt observations](../evidence/receipts/test-sample.csv) fits the replay, counting repeated rolls separately. Those groups omit nonces. The other 232 receipt observations are published in aggregate.

The [run table](../analysis/test-runs.csv) lists limits and roll values in hundredths. For example, `8000@4558` means 80.00 on nonce 4,558. The [alternative outcomes](../analysis/test-fits.csv) show what each run would return if any combination of the limits actually rolled paid instead. Dollar amounts in the CSVs use cents. Add `--write` to regenerate the two analysis tables.

The roll calculation cannot establish the original selections or wallet credits. The comparison fixes every other payout at its modelled amount. A paid limit offset by an unpaid interior win would produce the same net. The separate history checks matter for that reason. These tests cover our own account and the game we used in December 2026.
