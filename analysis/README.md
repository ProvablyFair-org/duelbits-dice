# Reading the results

[Six examples](../normalized/over.csv) · [All targets](targets.csv) · [Range scenarios](ranges.csv) · [Grouped payments](payments.csv) · [Account summary](summary.json)

## Over and Under

Each [target row](targets.csv) asks how many rolls beat a strict comparison. The grid spans Over 2.00 through 99.99 and Under 0.01 through 98.00 in 0.01 steps. The 19,600 rows describe possible settings mathematically. We did not place 19,600 wagers.

Let `T` be an integer target in hundredths and `t` a ticket from 0 to 9,999. The count included in the price is `priced`. The count satisfying the comparison is `winners`.

| Mode | Priced | Winning test | Winners |
|---|---:|---|---:|
| Over | 10,000 − T | t > T | 9,999 − T |
| Under | T | t < T | T |

The unrounded original gross price is `1,000,000 / (101 × priced)`. The displayed percentages use the full 10,000-ticket denominator. To calculate theoretical returns we use the exact probabilities of the published remainder operation, assuming a uniform 32-bit input.

The 4,294,967,296 inputs make 429,496 complete sets of tickets with 7,296 remaining. Each ticket below 7,296 therefore has 429,497 inputs. The rest have 429,496. `weight` sums the inputs corresponding to the winning tickets. This small weighting effect is separate from the missing roll.

- **RTP** is `weight / 4,294,967,296 × gross price`. `rtp_num` and `rtp_den` are the numerator and denominator of this reduced fraction on a 0–1 scale.
- **Percentages** are `rtp_pct = 100 × RTP` and `house_edge_pct = 100 × (1 − RTP)`. Each is rounded half up to six decimal places.
- **Expected loss** is `loss_per_1000 = 1,000 × (1 − RTP)` rounded to the nearest cent. This expectation excludes currency rounding, payout limits, promotions and previous credits.

At Over 99.98, 9,999 is the only winning ticket. Divide 429,496 by 4,294,967,296 and multiply by 1,000,000 / 202. That yields **49.504866% RTP**. At Over 99.99 the first factor is zero.

## Range scenarios

The [52 scenarios](ranges.csv) cover every combination of paying and losing limits for [seven tested settings](../raw/observations.csv). We recorded five exact-limit losses across four settings. Two of those bets shared the same Double Between limits. Three further wagers establish that Duelbits accepted the narrow settings. None of the three landed on a limit.

- **Between.** We lost at 20.00 on 20.00–69.50 and at 60.00 on 40.00–60.00. We observed each type of limit lose on a different range.
- **Outside.** We recorded a loss at 60.00 on 40.00–60.00. The [receipt comparison](../evidence/receipts/README.md) explains the conflicting display. There are 4,000 rolls below 40.00 and 3,999 above 60.00. To reach 8,000 winners, 40.00 would have to pay. We did not roll 40.00.
- **Double Between.** With 20.00–40.00 and 60.00–80.00 selected, both 60.00 and 80.00 lost. We saw 61.62 pay. We did not roll 20.00 or 40.00. The [narrow example](../evidence/double-between.png) uses different limits.

For Between, count tickets strictly inside the interval. For Outside, count those strictly outside. Double Between combines the two disjoint interiors. Then add any limits marked as paying.

| Add to `mask` | Paid endpoint |
|---:|---|
| 1 | `lo1` |
| 2 | `hi1` |
| 4 | `lo2` |
| 8 | `hi2` |

Mask 0 excludes every endpoint. Mask 5 includes both lower limits on Double Between. Each of the five single-range settings has four masks. Each of the two Double Between settings has sixteen. A row with `matches_observed_losses = 0` would pay a limit that lost at that exact setting. A value of 1 means the observed losses are compatible with the mask. It does not establish which other limits paid.

### Double Between with two observed losses

Each interval contains 1,999 rolls strictly inside it. The price counts 4,000 winners. The two upper-interval losses rule out every mask that pays 60.00 or 80.00. That leaves four masks if settlement is consistent at this setting.

| Limits that pay on 20.00–40.00 and 60.00–80.00 | Mask | Winners | Chance by count | Theoretical RTP |
|---|---:|---:|---:|---:|
| Neither remaining limit | 0 | 3,998 | 39.98% | 98.9604% |
| Only 20.00 | 1 | 3,999 | 39.99% | 98.9852% |
| Only 40.00 | 2 | 3,999 | 39.99% | 98.9852% |
| Both 20.00 and 40.00 | 3 | 4,000 | 40.00% | 99.0099% |

Assuming ordinary rolls settle by region, only mask 3 restores the quoted count. It would require paying both limits of the first interval while excluding both limits of the second.

### Double Between on the narrow offer

All sixteen masks remain possible from observations at this separate setting. The two-winner estimate applies the same exclusion rule to each interval.

| Double Between 20.00–20.02 and 60.00–60.02 | Possible masks | Winning count | Rounded chance | RTP |
|---|---:|---:|---:|---:|
| No endpoints paid | 1 | 2 | 0.02% | 49.50% |
| One paid | 4 | 3 | 0.03% | 74.26% |
| Two paid | 6 | 4 | 0.04% | 99.01% |
| Three paid | 4 | 5 | 0.05% | 123.76% |
| Four paid | 1 | 6 | 0.06% | 148.51% |

These are alternative rules, with no probability assigned to which rule applied. Two endpoints would have to pay alongside both inner rolls to match the count in the quoted chance.

## Replaying the test account

The [run table](test-runs.csv) compares the 11 recorded nets with the corresponding seed replays. [All combinations](test-fits.csv) vary only the limits we actually rolled. We held all other payouts fixed at the recorded whole-cent returns. The combination labelled `none` pays no limits. It reproduces all five runs with a boundary result. The other six runs contain no such roll and cannot distinguish settlement rules. The [run notes](../sessions/runs.md) link the six results to their sources and the nine recorded balances.

## Player account and proposed credit

[summary.json](summary.json) adds the [account groups](../raw/account-summary.csv). The Over 99.99 wagers are a subset of all Over wagers, themselves a subset of the file. Do not add those three totals together.

The [player replay](../VALIDATION.md#player-replay) confirms 99.99 at each of the eight selected counters. The selection and stake for each bet come from the player’s private wager file.

[payments.csv](payments.csv) starts with the [five stake groups](../raw/stakes.csv). Apply the original gross price to each stake. For a one-roll quote, `per_bet_cents = floor(stake_cents × 1,000,000 / 101)`. Multiply that integer by the count to get `total_cents`. The order matters. A $4.32 stake gives $42,772.27, and three of those returns total $128,316.81.

The eight bets have $34.94 in combined stakes and **$345,940.56 in proposed gross payments**. The wider $158,759.53 stake refund would be a minimum for the same setting. We propose the larger figure once. [The wider recommendation](../REPORT.md#06-what-duelbits-should-do) preserves paid wins. The automatic calculation covers wagers accepted before first publication. Later bets are reviewed separately through a verified correction.

### The same minimum on both lower Over settings

[conditional.csv](conditional.csv) joins [possible gross amounts](../raw/conditional.csv) to the [account summary](../raw/account-summary.csv) by mode and target. Under strict settlement each target lacks one winning ticket. Both omitted tickets have weight `429496` out of `4294967296` equally likely 32-bit words. For each setting, multiply `possible_gross_cents` by `weight / words`, then round half up once to the nearest cent. Compare that minimum with unpaid gross returns for the same player and setting. Use the greater amount once.

The player had zero ties on those two settings. The conditional minimum is $8,041.57 for Over 99.98 and $1,028.35 for Over 99.89. Together they would add **$9,069.92** to the eight returns, bringing the proposal to **$355,010.48**. This assumes ties lost at both targets, the supplied stakes and prices hold, caps did not bind and no previous compensation applies. Only the operator can confirm those conditions against its records.
