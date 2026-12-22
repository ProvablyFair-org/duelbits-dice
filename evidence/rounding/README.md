# Where the fraction of a cent goes

A 10¢ Double Between bet with a 40% chance gives a gross return of about **24.752¢** by the game’s formula. On 94 wins we checked at that setting, history showed **24¢ every time**. Rounding each win to the nearest cent would give 25¢.

The calculator and bet history both support dropping the fraction **on each winning return**. The same method matched all nine [recorded test balances](../../raw/test-runs.csv), including the opening and closing readings. We cannot tell from those screens whether Duelbits tracked any fractions elsewhere or credited them later.

Run `python3 -I evidence/rounding/check.py` from the repository root. The [offline check](check.py) uses Python 3.9 or later with no dependencies. It compares the public receipt sample with the recorded amounts, rebuilds three balance scenarios from aggregate inputs and checks all 45 calculator previews and 57 projections.

## Winning receipts

The [original sample](../receipts/test-sample.csv) covers 701 distinct results. Its `count` column gives the number of observations for each row. Of 331 wins, 101 distinguish rounding down from rounding to the nearest cent. All were 10¢ wagers. The table shows **gross returns including stake**.

| Test setting | Wins checked | Formula per win | Recorded per win | Nearest cent | Recorded total |
|---|---:|---:|---:|---:|---:|
| Double Between 20–40 and 60–80 | 94 | 24.752¢ | 24¢ | 25¢ | $22.56 |
| Between 40–60 | 7 | 49.505¢ | 49¢ | 50¢ | $3.43 |
| **Combined** | **101** | | | | **$25.99** |

Keeping all fractions gives about $26.732673 across those wins, or **$26.73** rounded once. Rounding each return to the nearest cent gives **$27.00**. These comparisons use the game’s formula at the recorded test settings. We lack original pre-bet quotes for each of those rounds. The [history comparison](../receipts/README.md) explains why a reopened receipt can show a different chance on a losing tie. We use the test setting for the calculation and the recorded payout field for the comparison. This targeted sample cannot measure overall return to player.

## Account balance

We saw one $49.94 deposit, $1,729.40 staked on 17,294 bets, no other visible credits or withdrawals, and a balance of **$43.77**. We knew that balance before completing the reconstruction.

[Account runs](account-runs.csv) combines the [original review](../../sessions/README.md) with a follow-up covering two earlier periods. The original review checked 701 of 12,786 results. The follow-up checked 232 of 4,508. Its 118 wins all showed 20¢ on 10¢ bets and fit both cent rules. In total we checked **933 results including 449 wins**. The same 101 wins distinguish the methods in the combined sample.

For each setting, `bets` and `model_wins` cover the whole run. We reconstructed rolls from seven completed seed periods, assumed strict limits and followed the recorded or sampled settings with 10¢ staked per bet. For the 16,361 unsampled results we inferred the terms. The last three columns describe only results we viewed. The final column is blank when we saw no win. The three narrow tests share a period with Between 20–69.50. The two single opening bets share another period.

The [test-account replay](../../sessions/runs.md) reconstructs 8,634 wins from the seven published test pairs and the recorded settings. Run `python3 -I source/independent/check_runs.py` to reproduce those counts. The rounding check uses the same counts to compare three payout methods. It checks the first sample against the grouped receipts and uses aggregate counts for the additional 232 results. The files cannot independently confirm every accepted setting or ledger entry.

| Method applied to the same modelled wins | Gross returns | Closing balance |
|---|---:|---:|
| Drop the fraction on each win | $1,723.23 | **$43.77** |
| Round each win to the nearest cent | $1,743.21 | $63.75 |
| Retain fractions until the end | $1,743.584358 | $64.124358 |

Starting with the deposit, subtract total stakes and add gross returns. The calculation assumes zero opening funds and no other movements. The **$20.35** gap is a comparison between models. It does not establish an amount owed.

### Double Between

Run D1 isolates most of the difference. The recorded balance went from **$47.14 to $37.50** over 4,558 bets. The replay gives 1,859 wins. We saw 94 of those winning receipts and each showed 24¢.

| Calculation for the whole run | Amount |
|---|---:|
| Stakes on 4,558 bets of 10¢ | $455.80 |
| Returns on 1,859 wins of 24¢ | $446.16 |
| Opening balance less stakes plus returns | **$37.50** |
| Closing balance if each win retained the full formula amount | $51.49 |

The **$13.99** difference is part of the $20.35 gap above. The [run inputs](../../raw/test-runs.csv) record the balances. We have no full ledger for this period.

Five consecutive wins within D1 illustrate the timing. We checked the receipts for nonces 135–139, without separate wallet readings around those five bets. Five returns of 24¢ less five stakes of 10¢ give a net gain of **70¢**. Keeping the fractions gives **73.7624¢**. Dropping the fraction only once at the end would leave **73¢**. Rounding each win to the nearest cent gives **75¢**. The team retained the round IDs privately. Full ledger entries for these five bets, including opening and closing balances and any later adjustments, would test what happened to the fractions.

## Calculator previews and projections

[Calculator previews](calculator-previews.csv) transcribes the USD **Profit on Win** field in [Duelbits Dice](https://duelbits.com/en/originals/dice) on 20 December 2026. We used Manual with Instant Bet off. We placed no bets for this check. The five profit columns exclude the stake. All 45 matched rounding down, 16 differed from nearest-cent rounding and five showed zero profit. We have no winning receipts for these exact combinations.

[Projected outcomes](rounding.csv) models 10,000 bets at each of 57 combinations of setting and stake. The first 45 rows correspond to the calculator previews. The final **12 are formula-only projections**. We calculated Under 40.00 and Under 80.00 at all five stakes below, plus the $10 stakes at Under 50.00 and Under 91.00. We did not record calculator previews for those 12 combinations.

### How the stake affects the return

The table shows calculated return to player (RTP) if Duelbits accepts the bets, pays each win in whole cents and gives no later credit for the fractions. We use Under bets to isolate the effect of dropping fractions. The 94 wins with a displayed 40% chance above were on Double Between, a different bet.

| Under target | 10¢ | 25¢ | 50¢ | $1 | $10 |
|---|---:|---:|---:|---:|---:|
| 40.00 | 96.0% | 97.6% | 98.4% | 98.8% | 99.0% |
| 50.00 | **95.0%** | 98.0% | 99.0% | 99.0% | 99.0% |
| 80.00 | 96.0% | 96.0% | 97.6% | 98.4% | 99.0% |
| 91.00 | 91.0% | 98.3% | 98.3% | 98.3% | 99.0% |

At Under 50.00, the formula returns about 19.8¢ on a 10¢ win, including the stake. The calculator showed 9¢ profit, or 19¢ back. Winning about half the time at that payout gives an average return of 9.5¢ per 10¢ bet. That implies a 5% house edge.

We show RTP to one decimal place. At Under 80.00, the $10 example gives about 98.96%, which displays as 99.0%. The CSV shows seven decimal places. We chose these examples to illustrate the size of the effect. We have no usage rankings.

### Calculation method

- The gross multiplier is `100 / (1.01 × chance in percentage points)`. Use 40 for 40%. Multiply the full price by the stake in cents, then drop the fraction. The four-decimal multiplier on screen can mask the difference. Under 90.01 shows 1.1000× while the full price is about 1.09998779×.
- Each win can lose **less than one cent** from this step. A loss has no payout to truncate. The nearest-cent comparison rounds a half cent up.
- The check weights each roll by the exact number of 32-bit values mapping to it under the [published calculation](../verifier.jpg). It uses strict Under and Over limits. Both comparisons keep the same winning rolls so the difference isolates the cent calculation.
- Expected extra loss equals the fraction discarded on each win times the expected number of wins. Return to player equals win probability times gross return divided by stake. The check uses exact fractions and rounds only for reporting and the specified payout rules.

## Source trail

The team reviewed the [Dice client](https://duelbits.com/assets/definition-C8qaVnUI.js) and the separate [payout calculator](https://duelbits.com/assets/calculateHouseGamePayout-DhKNWMJN.js) in December 2026. Offsets are zero-based bytes in the decoded files.

- The [indexed client](../source-index.json) calculates the price at byte 8,417. The profit preview calls the payout helper at byte 97,279.
- The calculator retrieved on 19 December is 891 bytes. Its SHA-256 is `afddd7b59d36b0bd293828289a5d8f4f1b94af2c2cadbedfe73d6724b63d3695`. At byte 702, `Math.floor(e*t)` drops the fractional cent before display conversion. The source files are external and the offline check does not fetch them.
- [Duelbits’ currency guide](https://help.duelbits.com/en/articles/12147981-understanding-display-currencies-on-duelbits) distinguishes the display currency from the internal USD-equivalent balance. It does not explain how fractional cents are stored. A whole-cent price set before acceptance and a whole-cent credit calculated after a win can produce the same observed amounts.
