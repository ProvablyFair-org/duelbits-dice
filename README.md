# Duelbits Dice evidence and reproduction

ProvablyFair.org · Evidence through 22 December 2026 · v1.0.0

**Duelbits offered a 0.01% chance of beating 99.99 at 9,900.99×. Its published Dice calculation stops at 99.99.** The written rule requires a higher roll. No result meets that condition. Under the same rule, Over 99.98 had one winning roll where the price counted two.

One player’s records show **36,029 bets on Over 99.99**, **$158,759.53 staked** and **$0 paid**. His file lists eight rolls of 99.99 on that setting. [Replay all eight rolls offline](VALIDATION.md#player-replay). Duelbits still needs to confirm the bets and credits in its own records.

> **Do not bet to test this finding.** No refund or payout is guaranteed. The [automatic payment proposal](evidence/README.md#other-players-and-settings) covers bets accepted before the first public release of these findings. We ask Duelbits to review later bets separately until a verified fix.

[Full investigation](REPORT.md) · [Evidence by claim](claims/claims.md) · [Screenshots and calculations](evidence/README.md) · [Historical record](evidence/history/README.md) · [Verification guide](VALIDATION.md) · [Rainbet receipts and BC.GAME replay](evidence/comparisons.md)

## Check the finding in a minute

1. Compare the Over 99.99 offer on [16 December](evidence/over-9999.jpg) and [22 December](evidence/over-9999-2026-12-22.jpg) with the [rule for winning](evidence/rules.jpg).
2. Check the [game-specific guide](evidence/help.jpg) and the [public verifier](evidence/verifier.jpg). There are 10,000 results starting at 0.00. The last is 99.99.
3. Count the rolls strictly above each target. Each price counts one more roll than can win.

| Roll Over | Win chance offered | Rolls priced | Rolls above target | Calculated RTP |
|---|---:|---:|---:|---:|
| [99.89](evidence/over-9989.jpg) | 0.11% | 11 | 10 | 90.01% |
| [99.98](evidence/over-9998.jpg) | 0.02% | 2 | 1 | 49.50% |
| [99.99](evidence/over-9999.jpg) | 0.01% | 1 | **0** | **0.00%** |

The table uses the strict Over rule, the published roll calculation and the unrounded price before currency rounding and payout limits. Our [own test](sessions/README.md) showed a losing tie at 50.50. The 99.99 tie settlements are from the player’s file. None of his 4,587 bets on Over 99.98 rolled exactly 99.98.

**Proposed compensation for bets accepted before publication.** At the original one-in-10,000 price there should be one winning roll. Over 99.98 leaves precisely one, 99.99. Keeping the original rolls, stakes and price gives [**$345,940.56 in gross returns**](analysis/payments.csv) on the eight bets. The player’s net loss across the whole file was $92,262.39. We ask Duelbits to [review every affected account](REPORT.md#06-what-duelbits-should-do), including players who never rolled the missing number.

The [same minimum](evidence/README.md#other-players-and-settings) covers his other **6,872 Over bets**. If ties lost on both lower targets, applying that minimum adds [**$9,069.92**](analysis/conditional.csv), bringing the conditional proposal to **$355,010.48**. This assumes the recorded stakes and prices hold and no caps or previous credits reduce the amount.

## What the evidence establishes

Across [11 runs covering 17,294 rolls](sessions/runs.md), six rolls landed on a limit. Our bet history showed **$0 paid on all six**. The [17 test screenshots](evidence/test-account/README.md) include two of these losses and the three narrow offers. Five limit losses have contemporaneous results. The later history check documented the sixth, at 80.00 on Double Between. On reopening our Over 50.50 bet, history showed the opposite side in green. [Check how the receipt changed](evidence/receipts/README.md).

| Mode | Finding | Basis |
|---|---|---|
| Over | Confirmed | The published range ends at 99.99. A tie at 50.50 lost in our test. |
| Between | Confirmed limit losses | On our test account we lost at the lower limit of 20.00 on 20.00–69.50 and the upper limit of 60.00 on 40.00–60.00. |
| Outside | Inferred shortfall | The 40–60 run lost at 60.00. Its price and total support Outside despite a conflicting receipt. We did not hit 40.00. On 0.01–99.99 only 0.00 would win if both limits lose, giving 0.01% against 0.02% shown. |
| Double Between | Confirmed limit losses | Both 60.00 and 80.00 lost on 20–40 and 60–80. The two-winner finding on the narrower setting remains an inference. |
| Under | Winning rolls matched | All 49,581 Under results in the player’s file agreed with the strict rule. The size of a winning payout is a separate question. |

- **Public and reproducible.** The screens, published roll range, winning counts, modelled returns and arithmetic using the five grouped stakes. The [receipt check](evidence/receipts/README.md) compares the history rule against 701 results and grouped player records. It predicts a reversal on just the eight disputed bets in his file. We have not seen those eight receipts.
- **Reproducible rolls.** The [player’s retired pair](raw/player-replay.json) produces 99.99 at 15 of 98,479 positions, including all eight selected for replay.
- **Privately checked.** We compared the sequence with the player’s results list and all 92,482 recorded wagers. His wager file links eight of the 15 to Over 99.99, six to Under and one to Over 99.98. His recording shows a sample from Over 99.98. The eight disputed entries still need operator confirmation.
- **Strongly inferred.** [Double Between](evidence/double-between.png) priced four winning results. If all four endpoints lose, only 20.01 and 60.01 win. [All 16 possibilities](analysis/README.md#range-scenarios) are included. The settlement of the four boundaries on this setting remains unverified.
- **Historical.** The [17 February 2022 client](evidence/history/README.md) already contains the maximum typed target, pricing and verifier range. Its presence warrants a review from launch. The first affected wager and duration remain unknown.

## Small bets can get a worse return

For a 10¢ bet on **Under 50.00**, Duelbits’ calculator showed 9¢ profit on a win. A loss costs 10¢. With a 50% chance of winning, that payout implies a **5% house edge**, five times the advertised **1%**.

Duelbits’ formula gives back about **19.8¢** on a win, including your 10¢ stake. The calculator drops the fraction of a cent and leaves **19¢**. This is called truncation. [Compare calculated returns by stake](REPORT.md#03a-small-bets-can-get-a-worse-return).

Of the 449 wins we checked, 101 would have paid more if Duelbits rounded to the nearest cent. **All 101 showed the lower payout.** The same was true of all 10 wins in the player’s file where the two methods gave different answers.

At 10¢ on Under 90.01, the calculator showed **$0.00 profit on a win**. We recorded [45 calculator previews](evidence/rounding/calculator-previews.csv) and calculated [57 projections](evidence/rounding/rounding.csv), including 12 based on the formula alone. These assume no later credit for fractions.

We placed **17,294 bets of 10¢**, wagering $1,729.40. At the advertised 1% house edge, the expected loss on that amount is **$17.29**.

Dropping fractions on every win matched **all nine wallet balances** we recorded. We finished with $43.77. Keeping the fractions on the same 8,634 reconstructed wins would have left $64.12. That **$20.35 difference** is larger than the expected loss at 1%. Only Duelbits’ full ledger can show whether it kept those fractions separately or credited them later. [Check the test account](sessions/runs.md).

## Verify offline

From this directory with Python 3.9 or later, run the following command. No account, network access or package installation is required.

```sh
python3 -I verify.py
```

The default check includes both replays.

- **[Player](VALIDATION.md#player-replay).** Run `python3 -I source/independent/check_player.py` for this check alone. It matches the retired server seed to its recorded hash, calculates the rolls for counters 1 through 98,479 and checks that all eight selected counters produced 99.99.
- **[Test account](VALIDATION.md#test-account-replay).** Run `python3 -I source/independent/check_runs.py` to rebuild all **17,294 test rolls** from [seven retired test pairs](raw/test-pairs.csv). It compares the [recorded runs](raw/test-runs.csv), [selected tickets](raw/test-bets.csv) and [alternative settlements](analysis/test-fits.csv).

The pairs can identify the respective accounts to Duelbits. Full round IDs remain private. A replay cannot establish when Duelbits committed to a seed, which wagers it accepted, their stakes or how it settled and credited them.

For an independent check of the player replay, pricing and compensation calculations, run `node source/verifier/check.mjs` with Node.js 18 or later. To rebuild and compare the tables run `npm run setup`, `npm run build` and `npm test`. [Validation instructions](VALIDATION.md) include optional checks against original files held outside this repository.

## What’s included

| Path | Contents |
|---|---|
| [REPORT.md](REPORT.md) and [claims](claims/claims.md) | The investigation, evidence for each finding and outstanding questions |
| [evidence](evidence/README.md) | Game screens, the standalone checker, saved results and source locations |
| [evidence/history](evidence/history/README.md) | Ten archive records, three public post references, a saved launch excerpt and the 2022 Under/Over screenshot |
| [Player replay](VALIDATION.md#player-replay) and [input](raw/player-replay.json) | One retired seed pair, the recorded server seed hash and eight selected round counters |
| [Test account](sessions/runs.md) and [screenshot index](evidence/test-account/README.md) | 7 retired test pairs, 11 runs, 21 selected tickets, 9 balance readings and 17 screenshots |
| [Receipt comparison](evidence/receipts/README.md) | [Side-by-side diagram](evidence/receipt-comparison.svg), grouped tests, player totals and offline display check |
| [Payout calculations](evidence/rounding/README.md) | Calculator previews, sampled wins, balance comparison and expected returns by stake |
| [sessions](sessions/README.md) and [raw](raw/README.md) | Test observations, transcribed offers, public example inputs and grouped account figures |
| [normalized](normalized/README.md) and [analysis](analysis/README.md) | Six example prices, four public rolls, 19,600 targets, 52 range scenarios, eight proposed payments and two conditional minimums |
| [Python](source/independent/check.py) and [JavaScript](source/verifier/check.mjs) | Two implementations with different ways of counting winning rolls |
| [manifest.json](manifest.json) and [SHA256SUMS.txt](SHA256SUMS.txt) | Inventory and file integrity checks |

## Corrections and licensing

Please send corrections or evidence to [audit@provablyfair.org](mailto:audit@provablyfair.org). Include the relevant [claim ID](claims/claims.md) and game version if known. Keep personal records, bet IDs and seeds out of public issues.

[MIT for code and CC BY 4.0 for our original research and data](LICENSE). Third-party rights remain with their owners.
