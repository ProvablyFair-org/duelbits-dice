"""Replay retired test seeds and compare with receipts, run nets and wallet readings.

Python 3.9+, standard library. This checks internal consistency. Seeds alone
cannot recover original settings, transactions or settlement decisions.
"""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
N = 10_000
MODES = {"Over": 1, "Under": 1, "Between": 2, "Outside": 2, "DoubleBetween": 4}


def require(ok, reason):
    if not ok:
        raise SystemExit("FAIL  " + reason)


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        data = list(csv.DictReader(stream))
    require(all(None not in r and None not in r.values() for r in data), "ragged row in " + name)
    return data


def csv_bytes(header, data):
    out = StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(header.split(","))
    writer.writerows(data)
    return out.getvalue().encode()


def ticket(server, client, nonce):
    digest = sha256(f"{server}:{client}:{nonce}".encode("utf-8")).digest()
    return int.from_bytes(digest[:4], "big") % N


def replay():
    pairs = rows("raw/test-pairs.csv")
    require(len(pairs) == 7 and {p["pair"] for p in pairs} == set("ABCDEFG"), "seed periods")
    tickets = {}
    for p in pairs:
        key, server = p["pair"], p["revealed_server_seed"]
        require(sha256(server.encode("utf-8")).hexdigest() == p["server_seed_hash"],
                f"pair {key} revealed seed does not match its hash")
        for n in range(1, int(p["last_nonce"]) + 1):
            tickets[key, n] = ticket(server, p["client_seed"], n)
    require(len(tickets) == 17_294, "ticket count")
    print("PASS  Seven revealed test seeds match their hashes. Rebuilt 17,294 rolls.")
    return tickets


def priced(mode, x):
    if mode == "Over":
        return N - x[0]
    if mode == "Under":
        return x[0]
    if mode == "Between":
        return x[1] - x[0]
    if mode == "Outside":
        return N - (x[1] - x[0])
    return x[1] - x[0] + x[3] - x[2]


def wins(mode, x, t):
    if mode == "Over":
        return t > x[0]
    if mode == "Under":
        return t < x[0]
    if mode == "Between":
        return x[0] < t < x[1]
    if mode == "Outside":
        return t < x[0] or t > x[1]
    return x[0] < t < x[1] or x[2] < t < x[3]


def price(count):
    return Fraction(1_000_000, 101 * count)


def rounded(value, places):
    scale = 10**places
    return Fraction(int(value * scale + Fraction(1, 2)), scale)


def selected(bets, runs, tickets):
    lookup = {r["run"]: r for r in runs}
    by_nonce = {(b["run"], int(b["nonce"])): b for b in bets}
    require(len(by_nonce) == len(bets) == 21, "selected ticket coverage")
    for (name, n), bet in by_nonce.items():
        run = lookup[name]
        t = int(bet["ticket"])
        label = f"{name} nonce {n}"
        require(int(run["first_nonce"]) <= n <= int(run["last_nonce"]), label + " outside run")
        require(tickets[run["pair"], n] == t, label + " ticket")
        method = "server_response"
        if name in ("A1", "A2"):
            method = "screenshot"
        elif (name, n) == ("D1", 4558):
            method = "later_history"
        elif name in ("B1", "D1"):
            method = "bet_log"
        require(bet["source"] == "transcribed_from_" + method, label + " source")
        if name == "B1":
            require(1 <= n <= 10 and bet["won"] == bet["paid_cents"] == "", label + " ticket only")
        else:
            require((bet["won"], bet["paid_cents"]) == ("false", "0"), label + " result")
            x = tuple(map(int, run["numbers"].split()))
            require(not wins(run["mode"], x, t), label + " recorded loss")
        images = bet["receipt_screenshot"].split()
        require(bool(images) == (name in {"A1", "A2", "C1", "G4"}), label + " screenshot coverage")
        for image in images:
            require(Path(image).name == image and (ROOT / "evidence/test-account" / image).is_file(),
                    label + " screenshot")
    require(sum(b["won"] == "false" for b in bets) == 11, "settled sample")
    print("PASS  21 selected tickets, including 10 original settlements and one later history loss")
    return by_nonce


def check_receipts(available, limits):
    # Entries are grouped without nonces. Match multiplicities rather than
    # inferring which specific occurrence a repeated ticket represented.
    seen, landed = Counter(), Counter()
    for row in rows("evidence/receipts/test-sample.csv"):
        mode, numbers = row["test_mode"], row["limits"]
        ticket100 = Fraction(row["roll"]) * 100
        count = int(row["count"])
        require(ticket100.denominator == 1 and count > 0, "receipt roll or count")
        t = int(ticket100)
        key = (mode, numbers, t, int(row["stake_cents"]), int(row["paid_cents"]))
        seen[key] += count
        if t in [Fraction(n) * 100 for n in numbers.split()]:
            landed[key] += count
    require(sum(seen.values()) == 701 and not (seen - available), "receipt sample vs replay")
    require(landed == limits and sum(landed.values()) == 6, "six boundary losses vs receipt sample")
    print("PASS  701 grouped receipt observations fit the replay, including all six zero-paid limits")


def tables():
    tickets = replay()
    runs = rows("raw/test-runs.csv")
    require([r["run"] for r in runs] == "A1 A2 B1 C1 D1 E1 F1 G1 G2 G3 G4".split(), "run order")
    recorded = selected(rows("raw/test-bets.csv"), runs, tickets)
    controls = Counter()
    for row in rows("evidence/rounding/account-runs.csv"):
        key = (row["sample"], row["mode"], row["limits"], int(row["stake_cents"]),
               int(row["bets"]), int(row["model_wins"]), row["shown_gross_cents_on_win"])
        controls[key] += 1

    summary, fits, covered, readings = [], [], set(), {}
    available, limits, models = Counter(), Counter(), Counter()
    balance = 4994
    total_wins = 0
    for run in runs:
        name, pair, mode = run["run"], run["pair"], run["mode"]
        x = tuple(map(int, run["numbers"].split()))
        require(pair == name[0] and mode in MODES and len(x) == MODES[mode] and
                x == tuple(sorted(set(x))) and 0 < x[0] and x[-1] < N, f"{name} limits")
        numbers = " ".join(f"{t // 100}.{t % 100:02}" for t in x)
        count = priced(mode, x)
        require(Fraction(run["quoted_pct"]) * 100 == count, f"{name} quoted chance")
        places = len(run["multiplier"].partition(".")[2])
        require(Fraction(run["multiplier"]) == rounded(price(count), places), f"{name} multiplier")
        stake, net = int(run["stake_cents"]), int(run["net_cents"])
        first, last = int(run["first_nonce"]), int(run["last_nonce"])
        require(stake == 10 and 1 <= first <= last, f"{name} stake and nonces")
        before, after = run["balance_before_cents"], run["balance_after_cents"]
        if before:
            require(balance == int(before), f"{name} opening balance")
            readings[len(covered)] = balance
        gross = stake * price(count)
        win = int(gross)  # Drop the fraction on each gross return.
        bets = last - first + 1
        w, hits, links = 0, Counter(), []
        sample = "additional" if pair in ("A", "B") else "original"
        for n in range(first, last + 1):
            require((pair, n) not in covered, f"{name} duplicate nonce")
            covered.add((pair, n))
            t = tickets[pair, n]
            won = wins(mode, x, t)
            w += won
            key = (mode, numbers, t, stake, win if won else 0)
            if sample == "original":
                available[key] += 1
            if t in x:
                hit = recorded.get((name, n))
                require(hit is not None and hit["won"] == "false", f"{name} missing limit loss at {n}")
                limits[key] += 1
                hits[t] += 1
                links.append(f"{t}@{n}")
        require(run["win_cents"] == (str(win) if w else ""), f"{name} gross cents")
        models[sample, mode, numbers, stake, bets, w, run["win_cents"]] += 1
        total_wins += w
        # Hold the rest of the run fixed and try each rule for the limits seen.
        matched = []
        for choice in product((False, True), repeat=len(hits)):
            paying = tuple(e for e, pay in zip(hits, choice) if pay)
            nw = w + sum(hits[e] for e in paying)
            result = nw * win - bets * stake
            if result == net:
                matched.append(paying)
            fits.append((name, " ".join(map(str, paying)) or "none", nw, result, net,
                         "yes" if result == net else "no"))
        require(matched == [()], f"{name} recorded net vs strict limits")
        strict = sum(wins(mode, x, t) for t in range(N))
        summary.append((name, mode, run["numbers"], count, strict, bets, " ".join(links) or "none",
                        w, w * win - bets * stake, net, run["net_source"]))
        if name == "E1":
            # Compare two constant settings across the whole run, not the side
            # of a single losing tie. Either setting could show that loss.
            inside = sum(wins("Between", x, tickets[pair, n]) for n in range(first, last + 1))
            alt_net = inside * int(stake * price(priced("Between", x))) - bets * stake
            require((w, net, inside, alt_net) == (1478, -544, 349, -1179), "Outside comparison")
            print("PASS  E1 constant setting, strict limits. Outside -$5.44 vs Between -$11.79")
        if name == "D1":
            carry = balance - bets * stake + w * gross
            require(balance == 4714 and balance + net == 3750 and rounded(carry, 0) == 5149,
                    "Double Between wallet comparison")
        balance += net
        if after:
            require(balance == int(after), f"{name} closing balance")
            readings[len(covered)] = balance
    require(covered == set(tickets), "nonce coverage")
    require(readings == {0: 4994, 1: 4984, 2: 4974, 4508: 5734, 7756: 4714, 12314: 3750,
                         14142: 3206, 14907: 2367, 17294: 4377}, "nine recorded balances")
    require(total_wins == 8634 and models == controls, "counts and whole-cent payouts vs account runs")
    check_receipts(available, limits)
    print("PASS  11 run nets, 8,634 model wins, 9 recorded balances from $49.94 to $43.77")
    return {
        "analysis/test-runs.csv": csv_bytes(
            "run,mode,numbers,priced,strict_winners,bets,limit_losses_recorded,"
            "wins_if_limits_lose,net_if_limits_lose_cents,recorded_net_cents,net_source", summary),
        "analysis/test-fits.csv": csv_bytes(
            "run,paying_limits,wins,net_cents,recorded_net_cents,fits", fits),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the two test-account tables")
    opts = parser.parse_args()
    for name, data in tables().items():
        path = ROOT / name
        require(not path.is_symlink() and path.parent.resolve() == path.parent, "unsafe output path")
        if opts.write:
            path.write_bytes(data)
        require(path.read_bytes() == data, "different file " + name)
        print("PASS ", name)
    print("Only losses at all rolled limits fit the affected runs when other payouts are fixed.")


if __name__ == "__main__":
    main()
