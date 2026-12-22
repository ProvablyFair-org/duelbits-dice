"""Reconcile public Dice receipt counts, account scenarios and calculator previews.

Run with Python 3.9+ and no network access. The balance comparison takes model
win counts as inputs. It does not authenticate the operator's accounting.
"""
from collections import Counter
import csv
from fractions import Fraction as F
from math import floor
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAKES = (10, 25, 50, 100, 200)  # cents
TARGETS = {("Under", x) for x in (4950, 5000, 7500, 9000, 9001, 9100, 9520, 9521)}
TARGETS.add(("Over", 5000))
# Combinations calculated from the formula only, with no calculator preview.
MODEL_ONLY = {("Under", t, c) for t in (4000, 8000) for c in (10, 25, 50, 100, 1000)}
MODEL_ONLY.update({("Under", 5000, 1000), ("Under", 9100, 1000)})


def check(ok, detail):
    if not ok:
        raise SystemExit("FAIL  " + detail)


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            check(None not in row and None not in row.values(), "ragged row in " + name)
            yield row


def rounded(n):
    return floor(n + F(1, 2))


def show(value, precision=2):
    """Render nonnegative fractions to the indicated places, ties up."""
    scale = 10 ** precision
    whole, frac = divmod(rounded(value * scale), scale)
    return f"{whole}.{frac:0{precision}d}"


def hundredths(s):
    value = F(s) * 100
    check(value.denominator == 1 and 0 <= value <= 10_000, "invalid target or roll")
    return int(value)


def terms(mode, text):
    """Return priced count out of 10,000 and the strict test used in the model."""
    x = tuple(hundredths(s) for s in text.split())
    if mode == "Over":
        a, = x
        return 10_000 - a, lambda t: t > a
    if mode == "Under":
        a, = x
        return a, lambda t: t < a
    if mode == "Between":
        a, b = x
        return b - a, lambda t: a < t < b
    if mode == "Outside":
        a, b = x
        return 10_000 - b + a, lambda t: t < a or t > b
    check(mode == "DoubleBetween", "unknown mode")
    a, b, c, d = x
    return b - a + d - c, lambda t: a < t < b or c < t < d


def price(k):
    return F(1_000_000, 101 * k)


def receipts():
    observed, decisive = Counter(), Counter()
    shown, full, nearest = 0, F(0), 0
    for r in rows("../receipts/test-sample.csv"):
        mode, limits = r["test_mode"], r["limits"]
        # The recorded test context can differ from the reopened chance on ties.
        k, wins = terms(mode, limits)
        stake, paid, n = (int(r[x]) for x in ("stake_cents", "paid_cents", "count"))
        check(stake == 10 and n > 0, "test sample size or stake")
        gross = stake * price(k)
        won = wins(hundredths(r["roll"]))
        check(paid == (floor(gross) if won else 0), f"history payout {mode} {limits}")
        observed[mode, limits, paid] += n
        if won and rounded(gross) != floor(gross):
            decisive[mode, limits, paid] += n
            shown += n * paid
            full += n * gross
            nearest += n * rounded(gross)
    check(decisive == {("DoubleBetween", "20.00 40.00 60.00 80.00", 24): 94,
                       ("Between", "40.00 60.00", 49): 7}, "distinct rounding cases")
    check((shown, rounded(full), nearest) == (2599, 2673, 2700), "101 win totals")
    print("PASS  94 x 24c and 7 x 49c. History $25.99, formula $" +
          show(full / 100, 6) + ", nearest per win $27.00")
    return observed


def balances(observed):
    # Transcribed account controls in USD cents. No other movement was visible.
    deposit, wagered, closing = 4994, 172940, 4377
    sample = Counter()
    counts = Counter()
    floor_end = nearest_end = carry_end = deposit - wagered
    for r in rows("account-runs.csv"):
        mode, limits, part = r["mode"], r["limits"], r["sample"]
        check(part in ("original", "additional"), "unknown sample")
        k, _ = terms(mode, limits)
        stake, bets, wins, viewed, paid = (int(r[x]) for x in (
            "stake_cents", "bets", "model_wins", "viewed", "viewed_wins"))
        check(stake == 10 and 0 <= paid <= viewed <= bets and
              0 <= wins - paid <= bets - viewed, "inconsistent coverage")
        gross = stake * price(k)
        check(r["shown_gross_cents_on_win"] == (str(floor(gross)) if paid else ""),
              "sampled winning amount")
        if part == "original":
            if viewed > paid:
                sample[mode, limits, 0] += viewed - paid
            if paid:
                sample[mode, limits, floor(gross)] += paid
        counts[part, "viewed"] += viewed
        counts[part, "paid"] += paid
        counts[part, "bets"] += bets
        counts["separating"] += paid * (rounded(gross) != floor(gross))
        counts["stake"] += stake * bets
        counts["wins"] += wins
        floor_end += wins * floor(gross)
        nearest_end += wins * rounded(gross)
        carry_end += wins * gross
    check(sample == observed, "public sample of 701 against run totals")
    check(counts == {("original", "viewed"): 701, ("original", "paid"): 331,
                     ("original", "bets"): 12786, ("additional", "viewed"): 232,
                     ("additional", "paid"): 118, ("additional", "bets"): 4508,
                     "separating": 101, "stake": wagered, "wins": 8634}, "run totals")
    check((floor_end, nearest_end, show(carry_end / 100, 6)) ==
          (closing, 6375, "64.124358"), "balance scenarios")
    gross = price(4000) * 10
    net = [show(F(5 * (p - 10), 100), 6) for p in (floor(gross), rounded(gross), gross)]
    check(net == ["0.700000", "0.750000", "0.737624"], "five-win illustration")
    print("PASS  701 grouped results + 232 in aggregate, 449 wins, 101 distinguish rounding")
    print("PASS  17,294 bets using supplied model counts. Ending USD 43.77 down, "
          "63.75 nearest, 64.124358 with fractions")


def previews():
    quotes = {}
    for r in rows("calculator-previews.csv"):
        mode, target = r["mode"], r["target"]
        k, _ = terms(mode, target)
        check(r["shown_chance_pct"] == show(F(k, 100), 4) and
              r["shown_multiplier"] == show(price(k), 4), "preview chance or multiplier")
        for cents in STAKES:
            key = mode, hundredths(target), cents
            check(key not in quotes, "duplicate preview")
            quotes[key] = r["profit_at_" + show(F(cents, 100))]
    check(set(quotes) == {(m, t, s) for m, t in TARGETS for s in STAKES}, "preview grid")
    check(MODEL_ONLY.isdisjoint(quotes), "projection-only key also recorded as a quote")
    remaining = set(quotes) | MODEL_ONLY
    different = zero = 0
    # Each uint32 residue occurs q or q+1 times. Count qualifying residues directly.
    q, remainder = divmod(2 ** 32, 10_000)
    for r in rows("rounding.csv"):
        mode, target = r["mode"], r["target"]
        cents = hundredths(r["stake_usd"])
        key = mode, hundredths(target), cents
        check(key in remaining, "unexpected or repeated example")
        remaining.remove(key)
        k, wins = terms(mode, target)
        weight = sum(q + (t < remainder) for t in range(10_000) if wins(t))
        p = F(weight, 2 ** 32)
        gross = cents * price(k)
        down = floor(gross)
        check(0 <= gross - down < 1, "sub-cent bound")
        profit = show(F(down - cents, 100))
        if key in quotes:
            check(profit == quotes[key], f"profit preview {key}")
            different += down != rounded(gross)
            zero += down == cents
        trials = 10_000
        turnover = F(trials * cents, 100)
        expected = trials * p
        model = dict(mode=mode, target=target, stake_usd=show(F(cents, 100)),
                     bets=str(trials), turnover_usd=show(turnover),
                     win_probability_pct=show(100 * p, 8), expected_wins=show(expected, 6),
                     multiplier=show(price(k), 10), full_return_per_win_usd=show(gross / 100, 10),
                     whole_cent_return_per_win_usd=show(F(down, 100)), profit_on_win_usd=profit,
                     expected_loss_full_usd=show(turnover - expected * gross / 100, 6),
                     expected_loss_rounded_down_usd=show(turnover - expected * down / 100, 6),
                     extra_loss_rounding_only_usd=show(expected * (gross - down) / 100, 6),
                     rtp_full_pct=show(100 * p * gross / cents, 7),
                     rtp_rounded_down_pct=show(100 * p * down / cents, 7))
        check(r == model, f"projection {key}")
    check(not remaining, "missing projection")
    check(different == 16 and zero == 5, "preview counts")
    print("PASS  45 previews and projections, 16 differ from nearest, 5 show zero profit")
    print("PASS  12 additional formula-only projections, 57 projections in total")


if __name__ == "__main__":
    balances(receipts())
    previews()
