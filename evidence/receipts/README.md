# Same roll, opposite side

Our [original Over 50.50 receipt](../test-account/over-5050-tie-roll.png) showed green **above** the target. When we reopened the same round, the green side moved **below** it. We matched the round ID and checked the roll against the retired seed. Both views showed a 50.50 roll, $0.10 staked and $0 paid. The [expanded details](../test-account/over-5050-tie-round.png) show nonce 3,248. The [replay](../../sessions/runs.md) gives 50.50 at that position in run C1.

![Illustration of the opposite green sides in two views of one test round](../receipt-comparison.svg)

| View | Green side | Chance shown | Multiplier shown |
|---|---|---:|---:|
| Original | Above 50.50 | 49.5000% | 2.0002× |
| Reopened | Below 50.50 | 50.5000% | 2.0000× |

## Why the display can change

Both directions can lose on a tie. One history format guesses the side from the roll, limits and whether the payout exceeded the stake. On a losing tie it always chooses Under. On a losing endpoint with two limits it chooses Between. It draws the green area and calculates the chance from that choice, while retaining a supplied multiplier. Another format reads the mode directly.

The [saved client index](../source-index.json) identifies the December 2026 file. Look at byte 73,626 for the decision, 74,808 for the history record and 66,749 for the displayed chance. A missing timestamp can default to the current time at byte 75,046. Use original instructions and ledger entries for disputes. This evidence establishes a display problem. It does not show that a stored wager or payment changed.

## Six $0 boundary results

All six bets below showed a 10¢ stake and a zero payout in the later history review. We recorded each round ID and matched the roll at its nonce. The [ticket records](../../raw/test-bets.csv) distinguish the original evidence from later history. The [run totals](../../analysis/test-fits.csv) provide a separate consistency check, conditional on all other payouts.

| Test setting | Roll | Reopened chance | Reopened multiplier |
|---|---:|---:|---:|
| Over 50.50 | 50.50 | 50.50% | 2.00× |
| Between 20–69.50 | 20.00 | 49.50% | 2.00× |
| Between 40–60 | 60.00 | 20% | 4.90× |
| Recorded Outside 40–60 | 60.00 | 20% | 1.20× |
| Double Between 20–40 and 60–80 | 60.00 | 40% | 2.40× |
| Double Between 20–40 and 60–80 | 80.00 | 40% | 2.40× |

**Between.** The [20.00 receipt](../test-account/between-2000-6950-roll.jpg) shows 18 December, when we reopened it. We matched the same round to a debit on 17 December. The 2.0000× display differs from the 2.0002× we recorded at placement.

**Outside.** The 1.20× multiplier matches the other 98 sampled bets in that run. All 98 showed 80%. The separate Between loss showed 4.90×. The [replayed run](../../sessions/runs.md#checking-the-outside-setting) also matches the net loss of $5.44 for Outside. Both modes can lose on 60.00. We would need the original accepted instruction to confirm that single bet’s mode.

**Double Between.** Both ends of the upper interval lost. The original log records 60.00 at nonce 122. The 80.00 result at nonce 4,558 was missing from that log. We confirmed its zero payout in the later history review. Neither lower-interval endpoint came up. The [narrow example](../double-between.png) is a different wager. We infer that two rolls win there at a price that counts four.

## Check the comparison

Run `python3 -I evidence/receipts/check.py` from the repository root.

- [Test sample](test-sample.csv) groups 701 distinct receipt views by their displayed fields and our recorded test settings. Limits and colours run left to right. Blanks mean colour was unavailable. The [checker](check.py) reproduced 701 chances and 677 colour layouts. For a separate price check, it truncates the hypothetical gross return to cents and divides by stake. All 701 displayed multipliers fit their recorded settings. The targeted sample cannot estimate overall RTP.
- [Player groups](player-groups.csv) retain the comparison inputs for 92,482 supplied bets. The model agrees with 92,474 recorded directions, including six Under ties. **Only the eight disputed Over 99.99 ties would look like Under** on this path. The reviewed form capped Under at 98.00. We have not observed those eight screens or authenticated the original instructions. The grouped figures let readers check this prediction without the individual wager file. The separate [player replay](../../VALIDATION.md#player-replay) checks the rolls alone.

[Account evidence](../../sessions/README.md) · [Compensation proposal](../README.md#other-players-and-settings)
