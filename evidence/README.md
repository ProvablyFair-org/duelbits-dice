# Duelbits Dice · Evidence and calculations

[Read the investigation](../REPORT.md) · [Check the calculations](check.py) · [View the results](results.txt) · [Compare the receipts](receipts/README.md) · [Rainbet receipts and BC.GAME replay](comparisons.md) · [Check payout rounding](rounding/README.md) · [Inspect the source index](source-index.json)

This material concerns standard [Duelbits Originals Dice](https://duelbits.com/en/originals/dice). Dice Duels is a different game. No new bet, login or private seed is required to check the maths.

## What the public pages showed on 16 December 2026

| Evidence | What to look for |
|---|---|
| [Over 99.99](over-9999.jpg) | A 0.0100% win chance at 9,900.9901× and a $400,000 maximum win. |
| [Over 99.98](over-9998.jpg) and [Over 99.89](over-9989.jpg) | Compare the win chance and multiplier against the ticket counts in the results. |
| [Game instructions](rules.jpg) | The rules describe a range up to 100.00, require a result above the Over target and list 99% RTP. |
| [Verification guide](https://help.duelbits.com/en/articles/6515316-how-to-verify-fairness-with-provably-fair) · [saved excerpt](help.jpg) | The Dice entry lists 0.00–99.99. The historic rounds section discusses retention of verification data. It does not establish which wallet records still exist. |
| [Fairness page](https://duelbits.com/en/fairness) · [saved example](verifier.jpg) | The published calculation ends with the remainder after dividing by 10,000. |

These public screens show quotes and instructions. The [test-account screenshots](test-account/README.md) also show a [settled Over 99.99 bet](test-account/first-over-9999-roll.jpg). Our 10¢ wager rolled 83.33 and lost. It establishes that the game accepted this setting. The verifier range and the strict Over rule establish why a win was impossible.

Readers can [replay all 17,294 test rolls](../sessions/runs.md) using seven retired seed pairs. We checked [701 results on screen](../sessions/README.md) in our first review and [232 more](../sessions/README.md#checking-the-balance) from two earlier periods. Those 933 results include all six rolls that landed exactly on a limit. Each of the six paid $0.

- **Over · Confirmed.** No roll in the published range beats 99.99. On our [separate $0.10 test](test-account/over-5050-tie-roll.png), a roll of 50.50 on Over 50.50 paid $0.00. We reproduced that roll from the retired seed. One test cannot establish settlement at every target or on every version.
- **Under · Winning rolls matched.** The strict Under rule identified the same winners and losses as the player’s file across all [49,581 Under wagers](../raw/account-summary.csv).

## Double Between offer on 18 December 2026

The [original screenshot](double-between.png) shows 20.00–20.02 and 60.00–60.02 at a win chance of 0.0400%. The multiplier field shows 2,475.2475×. The headline rounds that figure to 2,475.25×. The screenshot records the offer. It contains no bet receipt or payout decision. [Check which rolls would have to win](#which-rolls-pay-on-double-between).

## Public offers on 22 December 2026

We checked both games while signed out and placed no bets. The screenshots document the prices displayed at the time. They do not establish whether the server would have accepted or paid a new bet.

| Time (UTC) | Game | What the screen showed |
|---|---|---|
| 16:49:28 | [Duelbits Dice](https://duelbits.com/en/originals/dice) | [Roll Over 99.99](over-9999-2026-12-22.jpg) still showed a 0.0100% chance at 9,900.9901×. The headline showed 9,900.99×. |
| 16:50:39 | [BC.GAME Dice](https://bc.game/game/dice) | [Roll Over at 0.01%](bcgame-over-9999-2026-12-22.jpg) showed a 99.99 marker and 9,800×. Compare the [3 December replay](comparisons.md). |

## What players could see about 100.00

Step 3 of the [saved rules](rules.jpg) describes a 1% to 98% win chance when dragging the handles. It also describes entering an exact chance or multiplier. The [Over 99.99 receipt](test-account/first-over-9999-history.jpg) shows an accepted bet at 0.0100%. This establishes that the game took a bet below 1%. The receipt does not identify the input method.

Step 4 of the [saved rules](rules.jpg) describes a number “between 0.00 and 100.00”. The [betting screen](over-9999.jpg) ends its scale at 100 and offers a positive chance of beating 99.99. Those details give a player reason to expect a higher result. The rules do not explicitly say whether the range includes 100.00. We have no evidence of what the individual player read or assumed.

[Duelbits’ guide to playing Dice](https://duelbits.com/blog/casino/how-to-play-dice-on-duelbits/) also uses 0 and 100 when explaining the game. Its [general explanation of game verification](https://duelbits.com/blog/casino/provably-fair-crypto-casinos-explained/) gives 0–10,000 as an illustrative dice range. That example is generic. For standard Duelbits Dice, the [game-specific help page](https://help.duelbits.com/en/articles/6515316-how-to-verify-fairness-with-provably-fair) explicitly lists 0.00–99.99, consistent with the [published code](verifier.jpg).

## Count the tickets

1. Join the server seed text, client seed and decimal nonce with colons in that order. Take SHA-256 of the resulting UTF-8 string. Read the first eight hexadecimal digits as an unsigned integer. The ticket is that integer modulo 10,000. The displayed roll is the ticket divided by 100.
2. Express the target as an integer in hundredths, called `T`. The [game file](https://duelbits.com/assets/definition-C8qaVnUI.js) prices `10,000 − T` tickets on Over. With tickets 0 to 9,999, only `9,999 − T` are strictly higher. The one ticket separating these counts is the target itself.
3. Write the displayed chance in percentage points as `c = (10,000 − T) / 100`. The client uses the gross multiplier `100 / (1.01 × c)`. That differs slightly from the simplified `99 / c` in the instructions. For Over 99.99, the first formula gives 9,900.9901× to four decimals. The second gives 9,900×. Neither can create a winning outcome when no ticket qualifies.
4. Multiply the true win probability by the gross multiplier to get theoretical RTP. House edge is one minus RTP. The calculation assumes the published mapping and uniformly distributed 32-bit hash prefixes. The returns calculated here use the full price before currency rounding and payout limits. [Payout rounding](#payout-rounding) is a separate calculation.

The 4,294,967,296 possible prefixes divide into 429,496 complete sets of 10,000, with 7,296 left over. Tickets 0 through 7,295 get one extra prefix each. The checker uses the exact counts. This tiny difference changes none of the article’s two-decimal RTP figures.

### Run the public example offline

From this folder, run `python3 -I check.py` with Python 3.9 or later. It uses the standard library, reads no account files and makes no network requests. Compare the output with [results.txt](results.txt). The seeds in the script come from the [public example](https://duelbits.com/assets/fairness-CU-hcXRI.js). In that example nonce 4,918 produces 99.99 and nonce 9,669 produces 0.00. These are sample rolls, independent of either account.

The checker counts the rolls above each target and calculates the expected loss per $1,000 using the exact return. The final column compares it with the $10 loss implied by the 99% RTP stated in the rules. It also checks the eight proposed payments below from the grouped stakes. For the separate [player replay](../VALIDATION.md#player-replay), run `python3 -I source/independent/check_player.py` from the package root.

## Could a range have no winning number?

The [16 December 2026 game file](https://duelbits.com/assets/definition-C8qaVnUI.js) lists the five buttons in screen order at byte 84,031. It calls Outside “BetweenOuter” and Between “BetweenInner”. The [source index](source-index.json) locates the inputs, pricing and validation for this version and two 2022 versions. The examples use limits in hundredths.

| Button | What the December 2026 controls allow | Fewest winners if every tie loses |
|---|---|---:|
| 1 · Under | Lowest target 0.01. A roll of 0.00 beats it. | 1 |
| 2 · Over | Highest target 99.99. No roll beats it. | 0 |
| 3 · Outside | Low limit at least 0.01, high limit at most 99.99. The lower side always includes 0.00. | 1 |
| 4 · Between | Minimum width 0.02. There is at least one number inside. | 1 |
| 5 · Double Between | Each range is at least 0.02 wide, with at least 1.00 between the two ranges. There is at least one number inside each. | 2 |

Count the steps between the limits. From 49.99 to 50.01 there are two steps and one number strictly inside. Where the limits are only one step apart, there is no number inside. On Outside, the high side alone can be empty because there is no result above 99.99. The low side still has 0.00.

### Earlier typed limits

| Capture | Between field bounds in bytes | Double Between field bounds in bytes | Minimum gap per interval |
|---|---|---|---:|
| [17 Feb 2022](https://web.archive.org/web/20220217214217id_/https://duelbits.com/static/js/main.63eda138.chunk.js) | 1,492,731 and 1,492,813 | 1,493,101 and 1,493,210 | 0.01 |
| [2 Dec 2022](https://web.archive.org/web/20221202050132id_/https://duelbits.com/static/js/main.f7b72c94.chunk.js) | 1,852,641 and 1,852,723 | 1,853,012 and 1,853,121 | 0.02 |

A [second download from the same archives](history/range-gaps-2022.md) matched the hashes and offsets of both files. These are the minimum and maximum expressions for typed values. The draggable controls have separate bounds. In the launch file the Between and Double Between pricing expressions at 534,210 and 534,258 count the width of one interval or the sum of two widths. The client converts the selections to whole tickets at 1,460,982 and reads a win flag from the server at 1,461,616.

- **Between 50.00–50.01** fits the February input bounds. The formula counts one winner (0.01%, about 9,900.99×). No ticket lies strictly between 5,000 and 5,001.
- **Double Between 20.00–20.01 and 60.00–60.01** fits the February input bounds. The formula counts two winners (0.02%, about 4,950.50×). Neither interval contains a ticket strictly inside it.

These examples would have had **0% RTP only if the server accepted them and excluded every endpoint**. If one end per interval won, the winning count would agree with the price. The files do not establish the outcome of a single historical bet. We need original accepted limits, odds and settlement records from that period. The 2026 endpoint tests cannot establish the 2022 rules.

## Range tests

Five [test-account range bets](../raw/observations.csv) landed on exact limits. All five paid zero. On three separate bets, we checked that Duelbits accepted the [narrow settings](#three-narrow-settings). None of the narrow bets landed on a limit.

- **Between · Confirmed limit losses.** We lost at the lower limit of 20.00–69.50 and the upper limit of 40.00–60.00. Those two losses rule out a fixed policy of always paying the same end across both bets. We did not observe both ends of a single range.
- **Outside · Upper limit lost. Shortfall inferred.** We recorded a 60.00 loss on 40.00–60.00. Its multiplier and the surrounding receipts support Outside despite a [conflicting history display](#checking-the-mode-and-settlement). If 40.00 also loses, the price counts one more roll than can win. We did not roll 40.00 on this setting.
- **Double Between · Confirmed limit losses.** On 20.00–40.00 and 60.00–80.00, we confirmed that [both ends of the upper interval lost](#two-losses-on-the-same-double-between-setting). Applying the same rule to both intervals of the separate narrow offer gives [two winning numbers](#which-rolls-pay-on-double-between).

The [16 December game file](https://duelbits.com/assets/definition-C8qaVnUI.js) prices Between by subtracting the lower limit from the upper one. Outside uses 100 minus that width. Double Between adds the widths of two intervals. As with Over, the full multiplier is 100 divided by 1.01 times the quoted chance in percentage points, with both factors in the denominator.

### Three observed endpoint losses

| Mode and setting | Roll that lost | Unobserved limit | Priced | Winners if both lose | RTP if both lose |
|---|---:|---:|---:|---:|---:|
| Between 20.00–69.50 | 20.00 | 69.50 | 4,950 | 4,949 | 98.9900% |
| Between 40.00–60.00 | 60.00 | 40.00 | 2,000 | 1,999 | 98.9605% |
| Outside 40.00–60.00 | 60.00 | 40.00 | 8,000 | 7,999 | 98.9975% |

The final two columns assume that the unobserved limit loses too. If it wins, add one winning ticket for that row. We assume all other rolls settle according to the selected region.

Between 20.00–69.50 contains 20.01 through 69.49 strictly inside. Between 40.00–60.00 contains 40.01 through 59.99. Outside the latter range there are 4,000 rolls below 40.00 and 3,999 above 60.00. To restore both counts at 40.00–60.00, both modes would need to pay 40.00. The loss at 20.00 concerns a different range.

### Two losses on the same Double Between setting

With 20.00–40.00 and 60.00–80.00 selected together, a $0.10 bet that rolled **61.62** paid **$0.24**. The next roll was **60.00** and paid **$0.00**. A separate **80.00** roll also paid **$0.00**. The original log lacked the 80.00 result. Our later [receipt review](receipts/README.md#six-0-boundary-results) confirmed it at nonce 4,558. Both losing receipts show all four limits and a 40.00% chance.

Each interval contains 1,999 rolls strictly inside it. That makes 3,998 across both, two short of the 4,000 in the price. Assuming the interiors pay and all other non-boundary rolls lose, the only way to reach 4,000 is for **both 20.00 and 40.00 to pay**. We did not hit either limit. [Compare the four remaining scenarios](../analysis/README.md#double-between-with-two-observed-losses).

### Three narrow settings

We [captured these offers](test-account/README.md#offers-before-any-range-bet) and later placed one bet at each setting. The three [recorded rolls](../raw/test-bets.csv) were 63.65, 87.66 and 7.80 respectively. None landed on a limit. The final three columns show our inference **if every exact limit loses**.

| Mode and limits | Quoted chance | Multiplier | Priced winners | Winning rolls | Inferred chance | RTP |
|---|---:|---:|---:|---|---:|---:|
| [Between 49.99–50.01](test-account/form-between-4999-5001.jpg) | 0.02% | 4,950.4950× | 2 | 50.00 | 0.01% | 49.504982% |
| [Outside 0.01–99.99](test-account/form-outside-0001-9999.jpg) | 0.02% | 4,950.4950× | 2 | 0.00 | 0.01% | 49.504982% |
| [Double Between 20.00–20.02 and 60.00–60.02](test-account/form-doublebetween-2000-2002-6000-6002.jpg) | 0.04% | 2,475.2475× | 4 | 20.01 and 60.01 | 0.02% | 49.504982% |

The evidence is weakest for Outside. We observed only the upper limit losing on a wider bet. If the lower limit wins, the narrow bet could pay on 0.00 and 0.01, restoring the quoted count. Paying one endpoint on Between would also restore its quoted count. Double Between would need two of its four endpoints to win alongside the two inside results.

The expected loss under full endpoint exclusion is $504.95 per $1,000 on each narrow setting. The stake, currency, price precision and limits determine a particular payout. These figures use uncapped prices before rounding. We have no estimate of how many people played these settings.

### Which rolls pay on Double Between?

**Basis for our inference.** On the wider Double Between setting, the upper interval lost at both ends. Between also lost at a lower and an upper limit on different bets. We infer that the same rule applies to both intervals in the [captured narrow offer](double-between.png). The [instructions](rules.jpg) use “within” for both modes without specifying what happens at a limit.

The numbers inside the ranges are **20.01** and **60.01**. The four limits are **20.00**, **20.02**, **60.00** and **60.02**. Assuming both inside numbers pay and no outside number pays, here is what evidence of a paid limit would mean.

| Limits that pay | Total winning rolls | Win chance | Theoretical RTP | House edge |
|---:|---:|---:|---:|---:|
| 0 · our inference | 2 | 0.02% | 49.50% | 50.50% |
| 1 | 3 | 0.03% | 74.26% | 25.74% |
| 2 · matches the offer | 4 | 0.04% | 99.01% | 0.99% |

All six tickets have the same weight under the published calculation. The [offline check](check.py) calculates the probability and return for every choice of zero, one or two paying limits. [View the results](results.txt).

One documented payout on any of the four limits for this setting and version would refute the two-winner inference. To verify the full price, we ask Duelbits to name the four winning numbers and provide the rule in force at the time, with anonymised bet records or a reproducible demonstration of how it treated all six results.

### Checking the mode and settlement

Two bets at 40.00–60.00 rolled 60.00 and paid zero. We recorded one as Between and one as Outside. When we reopened them, both showed the middle in green and a 20% chance. Their multipliers differed.

| Recorded setting | Reopened multiplier | Other sampled results at these limits |
|---|---:|---|
| Between | 4.90× | All 51 others showed 20% and 4.90×. |
| Outside | 1.20× | All 98 others showed 80% and 1.20×. |

These figures strongly support the recorded Outside selection. At a $0.10 stake, truncating the potential gross return to whole cents gives $0.49 for Between and $0.12 for Outside. Dividing each by $0.10 gives the multipliers above.

The [1,828-roll run](../sessions/runs.md#checking-the-outside-setting) also fits Outside. With strict limits throughout, 1,478 Outside wins at 12¢ give a net loss of **$5.44**, matching our record. Treating the entire run as Between gives 349 wins at 49¢ and a loss of $11.79. Both modes can lose on 60.00. We still need the accepted instruction to settle the display discrepancy for that one bet.

We matched all [five range endpoint losses](../raw/observations.csv) and the [Over tie](../sessions/over.csv) to expanded receipts and reproduced the rolls from the retired seeds. The seeds establish the roll alone. [See what the game displays when a bet is reopened](receipts/README.md).

## Payout rounding

A $0.10 Double Between win at 40% shows why the order matters. The formula gives about **24.752¢**, including the stake. Dropping the fraction gives **24¢**. Rounding to the nearest cent gives **25¢**. The sample contains 94 wins on this setting, all showing 24¢. Seven wins on Between 40–60 showed 49¢ each against a formula return of about 49.505¢.

Those [101 payouts](receipts/test-sample.csv) total **$25.99**. Keeping the fractions until the end gives **$26.73**. The comparison uses the pricing formula because the reopened receipts do not independently establish the original price. For the [4,558 Double Between bets](rounding/README.md#double-between), the recorded balance went from $47.14 to $37.50. At 24¢ per win, the reconstructed 1,859 wins give exactly that result. Keeping the fractions gives $51.49. This $13.99 difference is part of the [$20.35 across all 11 runs](../sessions/README.md#checking-the-balance). We would need the operator’s ledger to check for later adjustments.

The [20 December calculator check](rounding/README.md) covers [45 previews](rounding/calculator-previews.csv). At Under 91.00, a $0.10 stake showed $0.00 profit on a win. The [57 projected returns](rounding/rounding.csv) include 12 stake and setting combinations calculated from the formula alone. All assume that the wallet credits whole cents on each win and never credits the fractions later. A preview cannot establish whether a wager went through or how the wallet settled it.

## Matching the Over target to the quoted chance

For compensation we retain the accepted price, the stake and the roll. A strict Over bet with one winning ticket has to leave only ticket 9,999 above its target. That target is 9,998, displayed as 99.98. The multiplier comes from the [original 0.0100% offer](over-9999.jpg). The [0.0200% offer](over-9998.jpg) carried a different price and corresponds to a two-ticket bet.

If the original quote counts `K` winning tickets, the unique strict Over target that leaves that many winners on tickets 0 to 9,999 is `9,999 − K`. The displayed target was `10,000 − K`. Moving the target down by one ticket for the calculation adds precisely the previously excluded roll. No other result changes. The nominal chance uses the game’s ticket counts. The checker accounts separately for the small differences in actual ticket weights.

| Original selection | Priced winners | Proposed target | Bets in file | Recorded wins | Additional wins |
|---|---:|---:|---:|---:|---:|
| Over 99.99 | 1 | 99.98 | 36,029 | 0 | 8 |
| Over 99.98 | 2 | 99.97 | 4,587 | 1 | 0 |
| Over 99.89 | 11 | 99.88 | 2,285 | 1 | 0 |
| **Total** | | | **42,901** | **2** | **8** |

We checked individual rolls against the private file. Correcting the targets adds eight wins and preserves both original wins. Neither lower setting recorded a tie. The [same compensation rule](#other-players-and-settings) still covers the lost chance on those wagers if the strict settlement rule applied.

## The eight highest rolls

The [player replay](../VALIDATION.md#player-replay) gives 15 rolls of 99.99 across 98,479 counters, including the eight selected for review. The player’s private file links those eight to Over 99.99 and supplies the stakes grouped below. It lists the other seven on different settings.

Apply the original price to each stake and drop any fraction of a cent on each bet to reproduce our proposed payments. Each gross amount includes that winning stake. The largest is below the cap in the 16 December screen. Confirm the actual terms and limits on the wager dates.

| Number of bets | Stake each | Proposed gross per bet | Subtotal |
|---:|---:|---:|---:|
| 3 | $4.32 | $42,772.27 | $128,316.81 |
| 1 | $7.83 | $77,524.75 | $77,524.75 |
| 1 | $7.00 | $69,306.93 | $69,306.93 |
| 2 | $2.00 | $19,801.98 | $39,603.96 |
| 1 | $3.15 | $31,188.11 | $31,188.11 |
| **8** | | | **$345,940.56** |

The eight stakes total $34.94. The player’s file lists zero paid on each. The **$345,940.56 proposed gross** for these eight rolls exceeds the **$158,759.53 stake refund floor** for all 36,029 Over 99.99 wagers. The larger amount covers the floor in full. Counting both would duplicate the refund.

### Other players and settings

**Scope of the automatic calculation.** Include only affected wagers accepted before ProvablyFair.org first made these findings public. Use the earliest public UTC timestamp of the report, evidence package or public post. Compare that timestamp with the original server acceptance time for each bet. For an autoplay sequence, use each bet’s acceptance time. If the logs cannot establish the order, flag the wager for review.

Apply all three steps below to each account and setting separately, including players who never hit the missing roll.

1. Calculate the unpaid gross returns on the excluded winning rolls, keeping each original roll, stake, price and applicable cap.
2. Calculate the minimum for the same wagers. On an impossible bet, refund all stakes. On a winnable bet with a confirmed shortfall, multiply each possible gross payout by the probability of the missing outcome. Sum those amounts before rounding to cents.
3. Pay the larger amount for that setting. Keep existing wins intact and deduct any previous compensation for those wagers once.

**Later bets.** Keep bets accepted at or after publication in a separate review through the verified correction of each setting. Ask Duelbits to assess fair compensation, including for autoplay and players who missed the warning. Neither part of the automatic calculation applies to those later bets. Never combine the two periods or offset one against the other. No payment is guaranteed.

For this player, the two lower Over settings would each lose one winning ticket under strict settlement. Each of those tickets has probability `429,496 / 4,294,967,296`. The [grouped inputs](../raw/conditional.csv) sum what each wager would have returned on a win, including stakes. Multiplying those sums by that probability gives the [conditional minimums](../analysis/conditional.csv).

| Setting | Bets | Sum of possible gross payouts | Unpaid gross on ties | Conditional minimum |
|---|---:|---:|---:|---:|
| Over 99.98 | 4,587 | $80,415,820.59 | $0.00 | $8,041.57 |
| Over 99.89 | 2,285 | $10,283,528.25 | $0.00 | $1,028.35 |

Neither setting had a tie, so we need Duelbits to confirm whether ties lost there. If they did, these minimums add **$9,069.92** to the eight-roll proposal for a **conditional total of $355,010.48**. This assumes the original prices and payout limits apply as reconstructed and no earlier compensation was credited. Duelbits must check the accepted terms, settlements and wallet credits against its ledger to confirm the amount.

**Review fractional cents separately.** If a wallet discarded part of a winning payout, sum the discarded amounts across the account before rounding once. Exclude any amounts already carried forward or credited. The amounts above address the missing winning roll. They include no separate award for fractions of a cent.

## What was visible at launch

[Historical record](history/README.md) · [Check the source files](../VALIDATION.md#source-files)

Duelbits [announced the game on X](https://x.com/Duelbits/status/1494423591055917057) on 17 February 2022. The [forum announcement](https://bitcointalk.org/index.php?topic=5279042.msg59284529#msg59284529) specifies a 1% edge. Replies [3845](https://bitcointalk.org/index.php?topic=5279042.msg59284815#msg59284815) and [3846](https://bitcointalk.org/index.php?topic=5279042.msg59284871#msg59284871) quote the language. The [19 February comparison](https://bitcointalk.org/index.php?topic=5279042.msg59299522#msg59299522) shows both sides of 33.00. A [22 July player capture](https://x.com/FutureTopG_/status/1550550862958829570) shows a win above 90.00. Neither shows a result equal to its Over target.

The following links identify individual files. We compared the saved archive files with their catalogue digests. Archive access can vary. The [source index](source-index.json) records file sizes, archive digests where available, full SHA-256 values and the byte positions of relevant expressions. Offsets count from zero in the decoded response, before reformatting. The dates apply to the captures. The last two entries are direct asset references from the December 2026 review.

| Date (UTC) | Source | What it establishes |
|---|---|---|
| 17 Feb 2022 | [Game page](https://web.archive.org/web/20220217214125id_/https://duelbits.com/dice) | Names the next file at byte 7,115. |
| 17 Feb 2022 | [Launch game file](https://web.archive.org/web/20220217214217id_/https://duelbits.com/static/js/main.63eda138.chunk.js) | Typed Over 99.99, pricing, ticket range, 0.01 gaps on both inside modes and use of a server win flag. |
| 2 Dec 2022 | [Game file](https://web.archive.org/web/20221202050132id_/https://duelbits.com/static/js/main.f7b72c94.chunk.js) | Typed maximum, pricing, ticket range and 0.02 gaps on both inside modes. |
| 3 Aug 2023 | [Game file](https://web.archive.org/web/20230803235127id_/https://duelbits.com/static/js/main.25223c06.chunk.js) | Pricing and ticket range. The maximum typed value is unresolved. |
| 12 Jan 2024 | [Game file](https://web.archive.org/web/20240112174132id_/https://duelbits.com/static/js/main.c9c889de.chunk.js) | Pricing and ticket range. The maximum typed value is unresolved. |
| 19 Nov 2024 | [Game file](https://arquivo.pt/noFrame/replay/20241119231957id_/https://duelbits.com/static/js/main.fb1acfab.chunk.js) | Over pricing only. |
| 5 Mar 2025 | [Game file](https://arquivo.pt/noFrame/replay/20250305081428id_/https://duelbits.com/static/js/main.e839a954.chunk.js) | Over pricing only. |
| 20 Sep 2025 | [Game file](https://arquivo.pt/noFrame/replay/20250920211552id_/https://duelbits.com/static/js/main.f2849b03.chunk.js) | Over pricing only. |
| 25 Dec 2025 | [Game file](https://arquivo.pt/noFrame/replay/20251225085816id_/https://duelbits.com/static/js/main.531f65b9.chunk.js) | Over pricing only. |
| 16 Dec 2026 | [Game file](https://duelbits.com/assets/definition-C8qaVnUI.js) | Button order, input limits, pricing and historical display logic. |
| 16 Dec 2026 | [Verifier](https://duelbits.com/assets/fairness-CU-hcXRI.js) | Published ticket calculation and sample inputs. |

The launch page was saved at 21:41:25 UTC and the referenced game file 52 seconds later. In that file, the Over count and multiplier appear at bytes 534,137 and 534,343. The Dice verifier starts at 1,330,548. The typed limit appears at 1,489,426 and the slider has a separate limit. The code uses the server’s win decision and payout at 1,461,616. These records cannot establish that the server accepted the maximum or rejected a tie at the time. No continuity between captures is assumed.

## Why the original wager matters

**The same round can look like a bet on the opposite side.** Our original Over 50.50 receipt showed a 49.50% chance with the higher side in green. Reopening it showed 50.50% with the lower side in green. The 50.50 roll, $0.10 stake and $0.00 payout stayed the same. The [receipt review](receipts/README.md) explains how one history format infers the side and why a missing timestamp can make an older wager appear recent. The evidence establishes a display issue. We found no evidence of a change to the stored bet or payment.

The player’s records show 36,029 wagers with a 99.99 target. Of those, 36,021 rolled below the target and paid nothing. The remaining eight landed exactly on it. All eight prices fit Over. Applying the same history rule would make precisely those eight look like Under, a side the 16 December controls did not allow at 99.99. This is a prediction for that record format. The player’s video shows other rounds.

To check a disputed wager, match the round ID to the accepted instruction, quote, roll, settlement decision and dated wallet entries. For the review across accounts, include losing ties even when a reopened panel appears to show Under or Between. The [archived versions](history/README.md) do not establish when this display issue began.

[Return to the investigation](../REPORT.md)
