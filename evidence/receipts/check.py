"""Offline comparison of displayed fields and a model of the ticket-history branch.

Only standard-library modules and the public CSVs are needed. This cannot
authenticate accounts, recover original instructions or prove settlement rules.
"""
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COLOURS = {
    "Under": "green red", "Over": "red green",
    "Between": "red green red", "Outside": "green red green",
    "DoubleBetween": "red green red green red",
}


def require(ok, message):
    if not ok:
        raise SystemExit("FAIL  " + message)


def records(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def hundredths(s):
    n = Decimal(s) * 100
    require(n == int(n) and 0 <= n <= 10000, "invalid hundredths")
    return int(n)


def single(relation, profit):
    if profit:
        return "Under" if relation == "below" else "Over"
    return "Over" if relation == "below" else "Under"


def infer(x, t, profit):
    # Translation of Li on the fetched ticket path. No original side is used.
    if len(x) == 4:
        return "DoubleBetween"
    if len(x) == 2:
        lo, hi = x
        if profit:
            return "Outside" if t < lo or t > hi else "Between"
        return "Outside" if lo < t < hi else "Between"
    return single("below" if t < x[0] else "equal" if t == x[0] else "above", profit)


def choices(x):
    # Quoted chances in hundredths of one percentage point.
    if len(x) == 1:
        return {"Under": x[0], "Over": 10000 - x[0]}
    if len(x) == 2:
        gap = x[1] - x[0]
        return {"Between": gap, "Outside": 10000 - gap}
    return {"DoubleBetween": x[1] - x[0] + x[3] - x[2]}


def check_sample():
    first, = records(ROOT / "sessions/over.csv")
    require((first["mode"], first["quoted_pct"], first["multiplier"]) ==
            ("Over", "49.5000", "2.0002"), "original Over transcription")
    runs, ties, flips = Counter(), Counter(), Counter()
    layouts = 0
    for r in records(HERE / "test-sample.csv"):
        m, n = r["test_mode"], int(r["count"])
        x = tuple(map(hundredths, r["limits"].split()))
        t = hundredths(r["roll"])
        stake, paid = int(r["stake_cents"]), int(r["paid_cents"])
        require(len(x) in (1, 2, 4) and tuple(sorted(set(x))) == x and
                0 < min(x) <= max(x) < 10000 and t < 10000 and
                n > 0 and stake > 0 and paid >= 0, "invalid sample row")
        h = infer(x, t, paid > stake)
        q = choices(x)
        require(q[h] == hundredths(r["shown_pct"]), "chance mismatch")
        if r["colours"]:
            require(COLOURS[h] == r["colours"], "colour mismatch")
            layouts += n
        # A separate price check. Floor gross cents at the formula price.
        gross = Decimal(r["shown_multiplier"]) * stake
        matches = [mode for mode, ticks in q.items()
                   if stake * 1000000 // (101 * ticks) == gross]
        require(matches == [m], "displayed price inconsistent with test setting")
        runs[m, x] += n
        if t in x:
            require(paid == 0, "nonzero boundary payout")
            ties[m, x, t] += n
            if m == "Over":
                require((x[0], t, stake, paid) == tuple(int(first[k]) for k in
                        ("target", "roll", "stake_cents", "paid_cents")), "Over fields")
                require(r["shown_multiplier"] == "2.0000", "reopened Over price")
        if h != m:
            flips[m, x, t, h] += n
    require(sum(runs.values()) == 701 and layouts == 677, "sample sizes")
    require(runs["Outside", (4000, 6000)] == 99, "Outside control count")
    require(ties == Counter({
        ("Over", (5050,), 5050): 1, ("Between", (2000, 6950), 2000): 1,
        ("Between", (4000, 6000), 6000): 1, ("Outside", (4000, 6000), 6000): 1,
        ("DoubleBetween", (2000, 4000, 6000, 8000), 6000): 1,
        ("DoubleBetween", (2000, 4000, 6000, 8000), 8000): 1,
    }), "boundary observations")
    require(flips == Counter({("Over", (5050,), 5050, "Under"): 1,
                              ("Outside", (4000, 6000), 6000, "Between"): 1}),
            "side disagreements")
    print("PASS  Test account | 701 chances, 677 available colour layouts, 701 prices")
    print("PASS  Six boundary rolls paid zero | Over 50.50 looked like Under, "
          "Outside 60.00 looked like Between")


def check_groups():
    counts, wins, ties, flips = Counter(), Counter(), Counter(), Counter()
    for r in records(HERE / "player-groups.csv"):
        m, t, n = r["recorded_mode"], hundredths(r["target"]), int(r["count"])
        rel, pay = r["roll_relative_to_target"], r["payment"]
        require(n > 0 and pay in ("profit", "zero") and rel in
                ("above", "equal", "below"), "invalid player group")
        # Compare with the reviewed entry limits. Not a server acceptance test.
        possible = [side for side, ok in (("Under", 1 <= t <= 9800),
                                          ("Over", 200 <= t <= 9999)) if ok]
        require(possible == [m], "target incompatible or ambiguous")
        key = m, str(t) if m == "Over" else "all"
        counts[key] += n
        wins[key] += n * (pay == "profit")
        ties[key] += n * (rel == "equal")
        h = single(rel, pay == "profit")
        if h != m:
            flips[m, t, rel, pay, h] += n
    summary = records(ROOT / "raw/account-summary.csv")
    require(set(counts) == {(r["mode"], r["target"]) for r in summary}, "groups")
    for r in summary:
        k = r["mode"], r["target"]
        require((counts[k], wins[k], ties[k]) == tuple(int(r[f]) for f in
                ("bets", "wins", "ties")), "account summary " + r["target"])
    require(sum(counts.values()) == 92482 and ties["Under", "all"] == 6, "player totals")
    require(flips == Counter({("Over", 9999, "equal", "zero", "Under"): 8}),
            "player conflicts")
    print("PASS  Player groups | 92,474 of 92,482 agree, eight Over 99.99 ties "
          "would look like Under on this path")
    print("The eight displays are modelled. The player's disputed receipts remain unverified.")


if __name__ == "__main__":
    check_sample()
    check_groups()
