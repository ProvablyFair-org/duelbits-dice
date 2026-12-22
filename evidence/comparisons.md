# Which roll wins a one-in-10,000 high bet?

[Investigation](../REPORT.md) · [Evidence guide](README.md) · [Claim D12b](../claims/claims.md)

On 22 December 2026, we checked two public Rainbet receipts and a BC.GAME replay. On a scale of 10,000 rolls from 0.00 to 99.99, either of these rules makes **99.99** the only winning roll.

- A roll **at or above 99.99** wins.
- A roll **strictly above 99.98** wins.

The [Duelbits offer](over-9999.jpg) displayed a 0.0100% chance. At that target, the [written rule](rules.jpg) requires a roll strictly above 99.99, leaving no winner on the [published scale](help.jpg).

## Two Rainbet receipts and a BC.GAME replay

| Receipt | Selection | Roll | Multiplier | Payout shown |
|---|---|---:|---:|---:|
| [Rainbet · 5 January 2026](https://rainbet.com/casino/originals/dice?modal=bet&betId=149bd1ae-6859-4eee-b6e8-86692ffa098d&tab=result) | Roll Over 99.99 | 99.99 | 9,900× | $19,800 |
| [Rainbet · 11 January 2026](https://rainbet.com/casino/originals/dice?modal=bet&betId=1d99f276-d80f-4e48-a14d-048ef1bc854a&tab=result) | Roll Over 99.99 | 99.99 | 9,900× | $19,800 |
| [BC.GAME · 3 December 2026](https://bc.game/game-detail/1883573143641967812) | Over 99.99 | 99.99 | 9,800× | 20,580 PHP |

**Rainbet.** Both receipts show a $2 stake and a 0.01% chance. In each, compare the result above the slider with the **Roll Over** field below it. The [published Dice verifier](https://rainbet.com/provably-fair/game-verifier/dice) draws an integer from 0 through 9,999. On Over, the result wins when it equals or exceeds the selected target. Each displayed payout matches $2 × 9,900.

**BC.GAME.** Open **Game Detail** and scroll within the slip. The winning roll appears above the far-right marker, with the losing region to its left. The graphic supports a win on an exact match. The replay doesn't print the mode. On 22 December 2026, [BC.GAME's Roll Over at a 0.01% chance](bcgame-over-9999-2026-12-22.jpg) showed the same 99.99 marker and 9,800×. The [combined Dice game](https://bc.game/game/dice) lists a 0.00–99.99 scale. Its [verifier](https://github.com/game-verify/public/blob/main/dice.html#L100) calculates the roll without testing the winning condition.

## How this informs the proposal

For the eight disputed rolls we propose retaining each original stake and the price Duelbits quoted, subject to the applicable limits. Moving the strict target down by 0.01 gives the same winning roll that Rainbet paid. Each operator sets its own prices and terms.

The linked slips show recorded payouts. We have no independent wallet records for those bets or evidence that the operators later reversed earlier losses. These examples illustrate a way to honour the quoted chance. They cannot establish how Duelbits settled a particular wager or what compensation it owes.
