# Evidence by claim

[Investigation](../REPORT.md) · [Run the checks](../VALIDATION.md) · [Package overview](../README.md)

Readers can check the offers, count winning numbers, [replay the player’s eight rolls](../VALIDATION.md#player-replay) and [replay all 17,294 test rolls](../sessions/runs.md). We used [screenshots](../evidence/test-account/README.md), logged results and later receipts to check stakes and payouts on the test account. The player’s individual wager file remains private.

| Mode | Status | What the evidence supports |
|---|---|---|
| Over | **Confirmed** | No published roll beats 99.99. Our own 50.50 tie paid zero. We have not observed a tie at every target or on every version. |
| Between | **Confirmed limit losses** | We lost on the lower limit of one bet and the upper limit of another. The ranges differed. We did not observe both ends of the same Between range. |
| Outside | **Upper limit lost. Shortfall inferred.** | We recorded a 60.00 loss on 40.00–60.00. The price, nearby receipts and run total support Outside despite a conflicting history display. We never rolled 40.00. A win there would restore the quoted count. |
| Double Between | **Confirmed limit losses** | Both ends of the 60.00–80.00 interval lost with 20.00–40.00 also selected. Applying that rule to both intervals of the separate narrow offer gives two winners. None of the narrow limits came up. |
| Under | **Winning rolls matched.** | All 49,581 Under results in the player’s file agreed with the strict rule. See D19–D22 for payout precision. |

## Offers and returns

| ID | Finding | Evidence and limits |
|---|---|---|
| D01 | **Captured.** Over 99.99 offered 0.0100% at 9,900.9901×. | The [game screen](../evidence/over-9999.jpg) shows a scale ending at 100. The [22 December check](../evidence/over-9999-2026-12-22.jpg) shows the same offer. The [instructions](../evidence/rules.jpg) require a higher roll. Step 3 describes 1% to 98% when dragging the handles and also mentions direct entry. Our [accepted $0.10 wager](../evidence/test-account/first-over-9999-roll.jpg) rolled 83.33. |
| D02 | **Reproducible.** Tickets run from 0 to 9,999, so rolls run from 0.00 to 99.99. | [Help](../evidence/help.jpg), [verifier](../evidence/verifier.jpg), [example inputs](../raw/public-example.json) and [four calculated rolls](../normalized/public-rolls.csv). The remainder operation establishes the limit. The examples illustrate it. |
| D03 | **Calculated.** No result strictly exceeds 99.99. The same comparison leaves every Over price one roll short. | [Six examples](../normalized/over.csv) and [all targets](../analysis/targets.csv). Requires the published mapping and strict settlement. A paid tie on a given version would change its result. |
| D04 | **Observed on our account.** Over 50.50 rolled 50.50 at 49.50% and paid zero. | [Original result](../evidence/test-account/over-5050-tie-roll.png), [expanded receipt](../evidence/test-account/over-5050-tie-round.png) and [run C1](../sessions/runs.md). We observed this settlement at 50.50. |
| D05 | **Calculated under the strict Over rule.** Over 99.98 has one winning roll at a two-roll price, giving 49.504866% RTP. Over 99.89 has ten at an eleven-roll price, giving 90.008848%. | [99.98](../evidence/over-9998.jpg), [99.89](../evidence/over-9989.jpg) and [method](../analysis/README.md). Returns precede rounding and caps. None of the player’s 4,587 Over 99.98 or 2,285 Over 99.89 bets tied the target. |
| D06 | **Matched.** Under prices the same number of rolls as a strict comparison allows. | [Target grid](../analysis/targets.csv) and [player totals](../raw/account-summary.csv). The grid checks winning numbers. The private comparison used whole-cent payouts. |

## Other modes

| ID | Finding | Evidence and limits |
|---|---|---|
| D07 | **Between and Outside.** We observed three losses at exact limits and reproduced each roll from the revealed seeds. | [Recorded rolls and payouts](../raw/test-bets.csv), [Between receipt](../evidence/test-account/between-2000-6950-roll.jpg) and [Outside evidence](../evidence/README.md#checking-the-mode-and-settlement). See D07b for the untested limit. |
| D07a | **Observed on our account.** With 20.00–40.00 and 60.00–80.00 selected together, both 60.00 and 80.00 paid zero. A roll of 61.62 paid $0.24 on $0.10. | Our later [history review](../evidence/receipts/README.md#six-0-boundary-results) confirmed the 80.00 loss missing from the original log. See [scenarios consistent with both losses](../analysis/README.md#double-between-with-two-observed-losses). To reach the priced 4,000 winners, 20.00 and 40.00 would both have to pay if ordinary rolls settle by region. Neither came up. |
| D07b | **Inferred.** If both limits lose on Outside 0.01–99.99, only 0.00 wins. That gives about 0.01% against a quoted 0.02%. | [Offer](../evidence/test-account/form-outside-0001-9999.jpg) and [test scope](../sessions/README.md). Neither limit of this narrow bet came up. The wider Outside run tested only the upper limit. |
| D08 | **Accepted on our account.** We placed all three narrow bets. | [Offers](../evidence/test-account/README.md#offers-before-any-range-bet) and [outcomes](../evidence/README.md#three-narrow-settings). None landed on a boundary. |
| D09 | **Strongly inferred.** The narrow Double Between offer prices four rolls. Two inside rolls give about 49.50% RTP if all four limits lose. | [Offer](../evidence/double-between.png), [reasoning](../REPORT.md#which-four-rolls-win-on-double-between) and [endpoint combinations](../analysis/ranges.csv). A winning limit on this version and setting would disprove the strict model. Two paid limits restore the priced count. |

## Player and remedy

| ID | Finding | Evidence and limits |
|---|---|---|
| D10 | **Reproducible rolls.** The retired server seed matches the recorded hash. Nonces 1 through 98,479 produce 15 rolls of 99.99, including all eight selected nonces. | [Replay](../VALIDATION.md#player-replay) and [input](../raw/player-replay.json). The hash cannot date the operator’s commitment. We [privately matched](../REPORT.md#04-all-92482-rolls-matched) all 98,479 supplied results and all 92,482 recorded wager rolls. Both files came from the player. |
| D11 | **Player records.** 36,029 Over 99.99 wagers, $158,759.53 staked, eight highest rolls and zero paid. Net loss across the full file was $92,262.39. | [Grouped records](../raw/account-summary.csv) and [sums](../analysis/summary.json). Only the private wager file links the eight to Over 99.99, six others to Under and one to Over 99.98. The recording shows other bets. Confirming the selections, stakes, prices, settlements and credits requires operator records. |
| D12 | **Proposed gross for Over 99.99.** The eight highest rolls give $345,940.56. This includes the $158,759.53 refund floor. | [Stake groups](../raw/stakes.csv), [payments](../analysis/payments.csv) and [pre-publication calculation](../evidence/README.md#other-players-and-settings). The gross amounts include the winning stakes. |
| D12a | **Conditional total.** Over 99.98 adds $8,041.57 and Over 99.89 adds $1,028.35 under the same rule. Together they add $9,069.92, bringing the proposal to $355,010.48. | [Grouped inputs](../raw/conditional.csv) and [calculation](../analysis/conditional.csv). Neither lower target had a tie in the file. The figures assume strict settlement, the original prices and caps, and no previous compensation. Duelbits must confirm the wagers and credits against its ledger. |
| D12b | **Comparison.** Two Rainbet receipts record wins on Roll Over 99.99 with a roll of 99.99. The BC.GAME replay shows a win at the 99.99 marker, which matches its Over 99.99 setting. | [Public examples and limits](../evidence/comparisons.md). These examples support the proposed interpretation. They cannot establish any obligation to pay historical claims. |

## Historical reach

| ID | Finding | Evidence and limits |
|---|---|---|
| D13 | **Dated public evidence.** The 17 February 2022 launch and two 2022 clients document the context, typed target, price and verifier range. | [Posts](../evidence/history/public-posts.json) and [dated files with byte offsets](../evidence/history/captures.json). The advertised 1% edge comes from the [launch announcement](../evidence/history/2022-02-17-announcement.txt). The [19 February screenshot](../evidence/history/2022-02-19-under-over.webp) shows the two offers at 33.00. A client setting alone cannot prove server acceptance. |
| D14 | **Conditional historical example.** A 0.01 gap leaves no interior roll. | [Typed minimums](../evidence/README.md#earlier-typed-limits) and [examples](../evidence/results.txt). A [second download](../evidence/history/range-gaps-2022.md) confirmed the February and December 2022 minimums differ. Actual bets and settlement rules for that period are missing. |
| D15 | **Review scope.** Examine every standard Dice version from launch. | [Timeline](../evidence/history/README.md) and [questions for Duelbits](../REPORT.md#07-check-the-evidence). The archive is intermittent. We cannot date the first loss or estimate a platform-wide amount from one account. |

## Reopened receipts

| ID | Finding | Evidence and limits |
|---|---|---|
| D16 | **Observed on our account.** Reopening the same Over 50.50 tie reversed the green side and changed the chance from 49.50% to 50.50%. The roll and payout agreed. | The [history calculation](../evidence/receipts/README.md) matched 701 displayed chances and 677 captured colour layouts. The other 24 lacked colour data. The display discrepancy does not establish a change to a stored wager or payment. |
| D17 | **Conditional reconstruction.** One history format would reverse eight of the player’s 92,482 recorded directions. All eight are the disputed Over 99.99 ties. | [Account checks](../sessions/README.md#player-account) and [display rule](../evidence/receipts/README.md). The video showed none of those eight receipts. The reviewed form capped Under at 98.00. The player’s bets predate that client capture. |
| D18 | **Observed date discrepancy.** Our wallet showed the 10¢ debit for the 20.00 roll on 17 December. The [Dice panel](../evidence/test-account/between-2000-6950-roll.jpg) showed 18 December for the same round ID. | The [game client](../evidence/source-index.json) can substitute the current time if a timestamp is missing. The screenshots cannot establish which time fields the server supplied. The [earlier archives](../evidence/history/README.md) do not date these display issues to launch. |

## Fractions of a cent

| ID | Finding | Evidence and limits |
|---|---|---|
| D19 | **Observed in bet history.** All 94 sampled $0.10 Double Between wins at 40% showed $0.24 each. All seven $0.10 Between wins at 20% showed $0.49 each. | [Grouped records](../evidence/receipts/test-sample.csv) and [calculation](../evidence/rounding/README.md). In all 101 cases, ordinary nearest-cent rounding of the formula return would give one cent more. We lack original pre-bet quotes for these rounds. |
| D20 | **Observed in the calculator.** All 45 profit previews matched rounding down. Five showed zero profit. | [Transcribed previews](../evidence/rounding/calculator-previews.csv), 20 December 2026. Sixteen distinguish rounding down from rounding to the nearest cent. The previews alone cannot establish acceptance or wallet settlement. |
| D21 | **Modelled.** At $0.10 on Under 50.00, paying 19¢ on a win implies about 95% RTP. Relative to keeping the fractions, the extra expected loss over 10,000 bets is $40.10. | [Worked examples](../evidence/rounding/rounding.csv). Rounding down cuts a winning return by less than a cent and leaves losses unchanged. This assumes whole-cent credits with no carry or subsequent adjustment. |
| D22 | **Reconstructed.** Dropping the fractions per win gives the $43.77 balance we saw. Keeping them gives $64.12. | [Account comparison](../sessions/README.md#checking-the-balance). We checked 933 results on screen and used the run settings and 10¢ stake for 16,361 others. The $20.35 gap compares models. We need ledger entries to establish any amount owed. |
| D22a | **Reconciled.** The Double Between run closed at $37.50. The same 1,859 modelled wins with fractions retained would give $51.49. | [Calculation](../evidence/rounding/README.md#double-between). The $13.99 difference is part of the $20.35. The balances cover 4,558 bets. We have no separate wallet readings around the five consecutive wins. |

## Test-account replay

| ID | Finding | Evidence and limits |
|---|---|---|
| D23 | **Reproducible.** Seven retired test pairs cover 11 runs and 17,294 rolls. The model matches all 11 net results and nine recorded balances. | [Run inputs](../raw/test-runs.csv), [seed pairs](../raw/test-pairs.csv) and [replay](../analysis/test-runs.csv). The seeds cannot establish the accepted settings, ledger entries or when Duelbits first displayed each hash. |
| D24 | **Observed and cross-checked.** All six rolls that landed on a limit in the tests paid $0. They occurred in five runs. | [Comparison of the six later receipts](../evidence/receipts/README.md#six-0-boundary-results). With all other payouts fixed, the [run totals](../analysis/test-fits.csv) match only when all six lose. Offsetting errors could produce the same totals. We cannot infer settlement on unobserved limits from the run totals alone. |
