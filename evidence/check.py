"""Duelbits Dice | ProvablyFair.org. Offline, Python 3.9+. No account data required.

The public verifier example is the source of the two example strings. The
stakes below are a summary from the player's file. This confirms the arithmetic
given those inputs. It cannot authenticate the original wagers or settlement.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations

if not __debug__:
    raise SystemExit("Run with assertions enabled")

N = 10_000
SPACE = 2**32
q, rem = divmod(SPACE, N)
weights = [q + (t < rem) for t in range(N)]
assert sum(weights) == SPACE

def roll(nonce):
    # Public example on Duelbits' fairness page. No player seed.
    sample = "04093dcb0d2790612ecd6d9837e2e3c6144f30f16bf560357ecc14ac0f0236e3"
    payload = f"{sample}:my client seed:{nonce}".encode()
    return int.from_bytes(sha256(payload).digest()[:4], 'big') % N

def quote(t):
    # The percentage is displayed in percentage points, e.g. 0.01.
    chance = F(N - t, 100)
    return F(100, 1) / (F(101, 100) * chance)

def fmt(x, digits=4):
    return f"{float(x):,.{digits}f}"

def usd(cents):
    return f"${cents // 100:,}.{cents % 100:02d}"

def check_mode_limits():
    # Only the typed field bounds are known for February and December 2022.
    # These constructed examples are neither accepted wagers nor settlements.
    print("\nFive modes | 16 Dec 2026 controls | exact limits assumed to lose")
    # Smallest sets in screen order, from the client limits in source-index.json.
    # The December minimum inside width is two tickets. Outside always includes 0.
    modes = [
        ("Under 0.01", lambda t: t < 1, {0}),
        ("Over 99.99", lambda t: t > 9999, set()),
        ("Outside 0.01-99.99", lambda t: t < 1 or t > 9999, {0}),
        ("Between 49.99-50.01", lambda t: 4999 < t < 5001, {5000}),
        ("Double Between 20.00-20.02 and 60.00-60.02",
         lambda t: 2000 < t < 2002 or 6000 < t < 6002, {2001, 6001})
    ]
    for name, test, expected in modes:
        hits = [t for t in range(N) if test(t)]
        assert set(hits) == expected
        unit = "winning roll" if len(hits)==1 else "winning rolls"
        print(name, "|", len(hits), unit, "|",
              ", ".join(f"{t/100:.2f}" for t in hits) or "none")
    assert [t for t in range(200,N) if N-t-1==0] == [9999]
    assert min(len(range(t)) for t in range(1,9801)) == 1
    print("\n17 Feb 2022 | constructed examples only | acceptance and settlement unknown")
    for name, pairs in [
        ("Between", [(5000,5001)]),
        ("Double Between", [(2000,2001),(6000,6001)])
    ]:
        assert all(1 <= lo < hi <= 9999 for lo,hi in pairs)
        if len(pairs)==2:
            assert 50 <= pairs[0][0] and pairs[1][1] <= 9950
            assert pairs[1][0]-pairs[0][1] >= 100
        widths = [hi-lo for lo,hi in pairs]
        assert min(widths)==1 and max(widths)==1
        # February minimum one, December minimum two.
        assert all(w >= 1 for w in widths) and not all(w >= 2 for w in widths)
        priced = sum(widths)
        interior = [t for t in range(N) if any(a<t<b for a,b in pairs)]
        one_end = [t for t in range(N) if any(a<=t<b for a,b in pairs)]
        assert not interior and len(one_end)==priced
        label = " and ".join(f"{a/100:.2f}-{b/100:.2f}" for a,b in pairs)
        print(f"{name} {label} | implied {priced/100:.2f}% at {fmt(quote(N-priced))}x"
              f" | all endpoints lose | {len(interior)} winners | one end per range wins | {len(one_end)}")

def check_ranges():
    # Integer hundredths. Our observed endpoint losses and the narrow
    # acceptance tests are separate bets. None of these are live queries.
    cases = [
        ("Between", ((2000,6950),), {2000}, 4950),
        ("Between", ((4000,6000),), {6000}, 2000),
        ("Outside", ((4000,6000),), {6000}, 8000),
        ("Double Between", ((2000,4000),(6000,8000)), {6000,8000}, 4000),
        ("Between", ((4999,5001),), set(), 2),
        ("Outside", ((1,9999),), set(), 2),
        ("Double Between", ((2000,2002),(6000,6002)), set(), 4)
    ]
    narrow_winners = {'Between': {5000}, 'Outside': {0}, 'Double Between': {2001,6001}}
    print("\nTest account | five observed range limit losses and three separate narrow bets")
    print("Between lost at a lower and an upper limit on two different settings.")
    print("The recorded Outside bet lost at 60.00. Its lower limit remains untested.")
    print("On Double Between, both ends of the upper interval lost on the same setting.")
    for mode, bounds, losses, priced in cases:
        width = sum(hi-lo for lo,hi in bounds)
        assert priced == (N-width if mode == 'Outside' else width)
        endpoints = {x for pair in bounds for x in pair}
        if mode == 'Outside':
            lo,hi = bounds[0]
            base = {t for t in range(N) if t < lo or t > hi}
        else:
            base = {t for t in range(N) if any(lo < t < hi for lo,hi in bounds)}
        assert len(base)==priced-len(bounds)
        price = F(1000000,101*priced)
        limits = " and ".join(f"{a/100:.2f}-{b/100:.2f}" for a,b in bounds)
        print(f"\n{mode} {limits} | priced {priced} | {priced/100:.2f}% | {float(price):,.6f}x")
        if losses:
            assert losses <= endpoints
            remaining = sorted(endpoints-losses)
            print("Observed losses at", " and ".join(f"{x/100:.2f}" for x in sorted(losses)))
            print("Untested limits on this setting", " and ".join(f"{x/100:.2f}" for x in remaining))
            scenarios = []
            for k in range(len(remaining)+1):
                for paid in combinations(remaining,k):
                    label = "Paying limits | " + (" and ".join(f"{x/100:.2f}" for x in paid) or "none")
                    scenarios.append((label, base.union(paid)))
            if mode == "Double Between":
                assert [len(win) for _,win in scenarios]==[3998,3999,3999,4000]
                print("Both 20.00 and 40.00 must pay to reach 4,000 winners.")
        else:
            assert base==narrow_winners[mode]
            print("Duelbits accepted our bet. We have no result on a limit at this setting.")
            print("Rolls if all endpoints lose |", ", ".join(f"{t/100:.2f}" for t in sorted(base)))
            scenarios = [("If all endpoints lose",base)]
        for label,winners in scenarios:
            win = F(sum(weights[t] for t in winners),SPACE)
            rtp = price*win
            unit = "winner" if len(winners)==1 else "winners"
            print(f"{label} | {len(winners)} {unit} | chance {fmt(100*win,6)}%"
                  f" | RTP {fmt(100*rtp,6)}% | edge {fmt(100*(1-rtp),6)}%"
                  f" | loss per $1,000 = $"+fmt(1000*(1-rtp),2))

def check_double_between():
    # The offer is visible. Payment of any particular limit remains unverified.
    inside = {2001,6001}
    limits = (2000,2002,6000,6002)
    assert inside == {t for t in range(N) if 2000<t<2002 or 6000<t<6002}
    priced = (2002-2000) + (6002-6000)
    price = F(1000000,101*priced)
    assert priced==4 and fmt(price)=="2,475.2475"
    print("\nDouble Between | 18 Dec offer | two inside rolls assumed to pay")
    print("Our Between tests and both upper-interval losses on the wider Double Between bet support two winners here.")
    print("All four limits on this offer remain untested. Two must pay to reach 0.04%.")
    print("Paid limits   Combinations   Winners   Chance   RTP       House edge")
    expected = [("0.02","49.50","50.50"),("0.03","74.26","25.74"),("0.04","99.01","0.99")]
    for paid,expected_figures in enumerate(expected):
        sets = [inside.union(selection) for selection in combinations(limits,paid)]
        assert len(sets)==(1,4,6)[paid] and all(len(x)==2+paid for x in sets)
        probabilities = {F(sum(weights[t] for t in winset),SPACE) for winset in sets}
        assert len(probabilities)==1
        prob, = probabilities
        rtp = price*prob
        figures = tuple(fmt(100*x,2) for x in (prob,rtp,1-rtp))
        assert figures==expected_figures
        print(f"{paid:>11}   {len(sets):>12}   {paid+2:>7}    {figures[0]}%   {figures[1]}%   {figures[2]}%")

def check_over_remedy():
    # The figures here are grouped observations from the private history.
    # Check the price and winning set without changing a single ticket.
    rows = [(9999,36029,0,8), (9998,4587,1,0), (9989,2285,1,0)]
    print("\nProposed compensation | original price, stake and roll")
    print("Shown   Priced   Proposed   First win    Bets  Recorded wins  Extra wins")
    for shown, bets, wins, ties in rows:
        k = N-shown
        target = N-1-k
        before = set(range(shown+1,N))
        after = set(range(target+1,N))
        assert len(after)==k and after-before=={shown} and before<=after
        assert F(1000000,101*len(after))==quote(shown)
        print(f"{shown/100:5.2f}  {k:7d}  {target/100:9.2f}  {min(after)/100:10.2f}"
              f"  {bets:6,}  {wins:13}  {ties:10}")
    totals = tuple(sum(row[i] for row in rows) for i in (1,2,3))
    assert totals==(42901,2,8)
    print(f"{totals[0]:,} Over bets, {totals[1]} existing wins and {totals[2]} additional wins")
    return rows

def check_conditional(rows, eight_rolls):
    # Lower targets had no observed ties. These figures apply only if
    # the same strict rule held there and no caps or prior credits apply.
    # Inputs are staked cents and aggregate possible gross cents after
    # dropping fractions of cents separately on every potential win.
    inputs = {9998: (1624400,8041582059), 9989: (1142500,1028352825)}
    print("\nConditional floors | only if the lower Over targets also excluded ties")
    print("Assumes no binding caps or prior credits. No observed ties at either lower target.")
    print("Over    Bets   Possible gross   Missing probability   Conditional floor")
    extra = lower_count = 0
    for t, bets, wins, ties in rows:
        if t == 9999:
            continue
        stake, possible = inputs[t]
        assert ties == 0 and 0 <= stake*quote(t) - possible < bets
        probability = F(weights[t],SPACE)
        # Round once, half up, after applying the exact weight to the sum.
        floor = int(possible*probability + F(1,2))
        assert floor == {9998:804157,9989:102835}[t]
        lower_count += bets
        extra += floor
        print(f"{t//100}.{t%100:02d}  {bets:5,}  {usd(possible):>16}  {weights[t]:,}/{SPACE:,}  {usd(floor):>16}")
    minimum = 15875953
    combined = max(minimum,eight_rolls) + extra
    assert (lower_count,extra,combined) == (6872,906992,35501048)
    print(f"Conditional addition for {lower_count:,} lower-target wagers",usd(extra))
    print(f"The eight-roll proposal already covers the {usd(minimum)} stake floor.")
    print("Conditional total including the eight rolls",usd(combined))

def main():
    print("Public example | generated tickets only")
    for nonce, expected in [(1,9288),(4918,9999),(9669,0),(25574,9998)]:
        got = roll(nonce)
        assert got == expected
        print(f"Nonce {nonce:5d}  roll {got/100:05.2f}")

    print("\nOver | theoretical values before currency rounding and limits")
    print("Target  Priced  Above   Quote (x)   Win %      RTP %    Edge %   Loss / $1k   Extra vs $10")
    for t in [5050,9900,9989,9995,9998,9999]:
        m = quote(t)
        strict = [v for i,v in enumerate(weights) if i > t]
        assert len(strict) == N-t-1
        win = F(sum(strict),SPACE)
        rtp = win*m
        edge = 1-rtp
        loss = 1000*edge
        print(f"{t/100:6.2f}  {N-t:6d}  {len(strict):5d}  {fmt(m):>10}"
              f"  {fmt(100*win,6):>9}  {fmt(100*rtp,4):>8}  {fmt(100*edge,4):>8}"
              f"  {fmt(loss,2):>10}  {fmt(loss-10,2):>12}")
    check_mode_limits()
    check_ranges()
    check_double_between()
    over_rows = check_over_remedy()
    print("\nEight highest rolls | proposed gross payments at the recorded prices")
    # Cents, count, gross cents per bet implied by the recorded multiplier.
    summary = [(432,3,4277227),(783,1,7752475),(700,1,6930693),
               (200,2,1980198),(315,1,3118811)]
    gross = stake = count = 0
    for cents, num, recorded in summary:
        computed = int(cents*quote(9999))  # drop fractional cents on each win
        assert computed == recorded
        print(f"{num} x {usd(cents)} stake at {usd(recorded)} gross each = {usd(num*recorded)}")
        gross += computed*num
        stake += cents*num
        count += num
    assert (count,stake,gross) == (8,3494,34594056)
    print("Stake total for eight bets",usd(stake))
    print("Proposed payment on the eight original rolls",usd(gross))
    check_conditional(over_rows, gross)

if __name__ == '__main__':
    main()
