# What the accounts establish

[Evidence map](../claims/claims.md) · [Input definitions](../raw/README.md)

## Test account

We placed 17,294 bets of $0.10 across 11 runs. [Replay the rolls](runs.md) using the seven retired test pairs. The [17 test-account screenshots](../evidence/test-account/README.md) show the offers, the first two settled bets, two of the six limit losses and the seed history. We used a separate review of the same account to check individual results.

### Original sample for the boundary tests

Our first review of five retired seed pairs reproduced **12,786 rolls**. We checked 701 distinct results on screen, including every twentieth position and targeted checks around the boundaries. All 701 rolls matched. We expanded 30 receipts to verify round IDs and nonces, including all six boundary losses. Each of those six bets showed a $0.10 stake and $0.00 paid.

| Test setting | Positions in the test run | Results viewed | Expanded receipts | Exact limits that lost |
|---|---:|---:|---:|---|
| Over 50.50 | 3,248 | 170 | 4 | 50.50 |
| Between 20.00–69.50 | 2,387 | 128 | 4 | 20.00 |
| Between 40.00–60.00 | 762 | 52 | 3 | 60.00 |
| Outside 40.00–60.00 | 1,828 | 99 | 9 | 60.00 |
| Double Between 20.00–40.00 and 60.00–80.00 | 4,558 | 249 | 7 | 60.00 and 80.00 |
| [Three narrow settings](../evidence/README.md#three-narrow-settings) | 3 | 3 | 3 | None reached |
| **Total** | **12,786** | **701** | **30** | **Six losses** |

The test log supplies the setting for each run. We did not inspect individual receipts for the 12,085 other positions in that review. Replaying a seed cannot establish the accepted terms, stake or payment. We matched all five retired seeds to their recorded hashes. Those matches alone cannot establish when each hash was committed. We selected the sample to examine boundary decisions. It cannot estimate overall RTP.

### What the receipts establish

- **Over.** Our [original 50.50 receipt](../evidence/test-account/over-5050-tie-roll.png) showed 49.5000% at 2.0002×. Reopening the same round reversed the green side and showed 50.5000% at 2.0000×. The roll and zero payout agreed. The [transcription](over.csv) uses hundredths for the target and roll, and cents for the stake and payment.
- **Between.** We confirmed that a lower limit and an upper limit lost on two different settings. The wallet matched the [20.00 loss](../evidence/test-account/between-2000-6950-roll.jpg) by round ID and showed the $0.10 debit. It also matched the stake and credit on an adjacent win.
- **Outside.** Our test log identifies the 60.00 loss as Outside. The reopened panel showed a green middle and 20%, yet its 1.20× multiplier matched the 98 other sampled results from the 80% run. The separate Between loss showed 4.90×. The [run total](runs.md#checking-the-outside-setting) also fits Outside. The original accepted instruction would resolve the discrepancy for this bet. We did not roll 40.00. On Outside 0.01–99.99, we infer about 0.01% against the quoted 0.02% if both limits lose. Neither narrow limit was tested.
- **Double Between.** Both ends of the upper interval lost on the same setting. The original log recorded the 60.00 loss. We confirmed the 80.00 loss separately when we reopened the bet at nonce 4,558. A roll of 61.62 inside the interval paid $0.24. We did not roll either end of the lower interval. [Which limits would have to pay?](../analysis/README.md#double-between-with-two-observed-losses)

The [range observations](../raw/observations.csv) distinguish exact losses from accepted settings. The [receipt comparison](../evidence/receipts/README.md) explains how a historical display can differ from the original wager.

### Checking the balance

On 19 December we added two earlier seed periods covering 4,508 more rolls. We checked another 232 distinct results privately, including 118 wins. These are earlier bets on the same test account. The [public receipt sample](../evidence/receipts/test-sample.csv) still covers the original 701 results.

| Scope | Reproduced rolls | Results checked on screen | Positive payouts checked | Wins where rounding methods differ |
|---|---:|---:|---:|---:|
| Original five periods | 12,786 | 701 | 331 | 101 |
| Two earlier periods | 4,508 | 232 | 118 | 0 |
| **Combined** | **17,294** | **933** | **449** | **101** |

All 933 records matched the reconstruction for roll, stake and payout. Every sampled stake was $0.10. On 348 of the 449 wins, rounding down and rounding to the nearest cent gave the same payout. For the other 101, rounding down explained every recorded payout. [Check those wins](../evidence/rounding/README.md).

The account showed one $49.94 deposit, $1,729.40 wagered and a **$43.77 balance**. Apart from bet payouts, we saw no further credits. We saw no withdrawals. We used [the same bets and outcomes](../evidence/rounding/account-runs.csv) for all three calculations, changing only how we counted each winning return.

| Calculation | Modelled closing balance |
|---|---:|
| Drop the fraction of a cent on each win | **$43.77** |
| Round each win to the nearest cent | $63.75 |
| Carry all fractions forward | $64.12 |

We knew the closing balance before reconstructing the two earliest periods. We assumed a zero opening balance, complete account totals, $0.10 stakes and the settings indicated by the test runs and samples for the 16,361 results we did not inspect individually. The seeds reproduce the rolls alone.

The [11 net results and nine recorded balances](../raw/test-runs.csv) all match the reconstruction. The opening $49.94 and closing $43.77 are included in the nine readings. The Double Between run alone covered 4,558 bets. Starting from $47.14 and paying $0.24 on each of 1,859 modelled wins gives the recorded $37.50. Carrying fractions on those same wins gives $51.49. That $13.99 difference is included in the overall $20.35 gap.

The match supports a real effect on the visible balance. The model cannot distinguish a reduced payout fixed before the bet from rounding at settlement. We need the operator’s ledger to check whether it retained or later credited fractions.

**Five consecutive wins.** In our later review we saved five Double Between receipts with their round IDs. They cover nonces 135–139 in run D1. Each showed $0.24 on $0.10. Subtracting $0.50 staked from $1.20 returned gives **$0.70 net**. The formula gives about **$0.737624** with fractions retained or **$0.75** if each payout rounds to the nearest cent. We have no wallet readings immediately before and after these five bets. The five credits, debits and any later adjustments would let us compare the receipt totals with the full ledger.

## Player account

The player collected his own wager history using a script he says he no longer has. We could check his files but could not repeat the collection. The results list and recorded bets came from the same player. His recording shows the retired seed and a sample of Over 99.98 history. We privately matched every roll in his results list. The [player replay](../VALIDATION.md#player-replay) lets readers check the server seed against the recorded hash and calculate the entire sequence. A match cannot establish when Duelbits committed to that seed.

Of the 98,479 nonce positions, 92,482 matched Dice wagers in the player’s file. The remaining 5,997 may relate to bets placed on other Duelbits Originals using the same seed pair. We couldn’t confirm that from the file.

We excluded those 5,997 positions from the wager totals and compensation calculations. None would have produced 99.99 under the Dice formula.

**Under · Winning rolls matched.** All 49,581 Under results in the file agreed with the strict rule. Across all 19 wins in the player’s file, including both Over and Under, the recorded gross returns totalled $344,640.64. Keeping the fractions in the formula gives about $344,640.71. All 19 payouts matched truncation. On nine wins, rounding to the nearest cent gives the same result. On the other 10, it gives a cent more each time. We checked these outcomes against the private file. The public totals alone cannot reproduce the individual payout comparisons. The eight disputed rolls paid zero and contributed nothing to this comparison. We have no operator ledger for these wagers.

All eight selected counters produced 99.99, out of 15 such rolls in the sequence. The private wager file links the eight to Over 99.99, six others to Under and one to Over 99.98. The recording does not show the eight disputed entries. The [grouped figures](../raw/account-summary.csv) let readers check the sums. The operator can confirm or correct each selection, amount, applicable limit and payment from its original records.

Using each stake, target and multiplier to infer the priced side gave the same direction as the player’s file on all 92,482 rows. Applying the [history display rule](../evidence/receipts/README.md) instead would reverse only the eight disputed Over 99.99 ties. The six Under ties would stay Under. These are checks within the supplied data. We did not see any of the eight receipts on his account.

The [proposed gross for the eight rolls](../evidence/README.md#the-eight-highest-rolls) is **$345,940.56**, including the $158,759.53 stake floor. No Over 99.98 or Over 99.89 wager landed on its own target. If both excluded ties, the same rule adds $8,041.57 and $1,028.35 respectively. That extra $9,069.92 brings the conditional total to **$355,010.48**. The [inputs](../raw/conditional.csv) and [calculation](../analysis/conditional.csv) assume the original prices and payout limits apply and no prior compensation has been credited. Duelbits’ ledger is needed to verify those terms and payments.

The [player’s retired pair](../raw/player-replay.json) may identify his account to Duelbits. We withhold his recordings, screenshots, full round IDs, timestamps, original results list and private wager files. The [seven test pairs](../raw/test-pairs.csv) belong to our test account. We keep the full test round IDs and unredacted account views private. An authorised holder can [recheck a local ledger](../source/independent/LEDGER.md) without submitting any data.
