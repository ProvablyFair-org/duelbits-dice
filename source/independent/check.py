"""Rebuild the public tables from grouped inputs. Python 3.9+, standard library."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from itertools import accumulate
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
N, WORDS = 10000, 2**32
WEIGHTS = [WORDS // N + (i < WORDS % N) for i in range(N)]
BELOW = list(accumulate(WEIGHTS, initial=0))


def require(ok, reason):
    if not ok:
        raise SystemExit("FAIL  " + reason)


def rows(name):
    with (ROOT / "raw" / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def csv_bytes(header, data):
    out = StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(header.split(","))
    writer.writerows(data)
    return out.getvalue().encode()


def fixed(x, places=6):
    x = Fraction(x)
    scale = 10**places
    units = (2*x.numerator*scale+x.denominator)//(2*x.denominator)
    return f"{units//scale}.{units%scale:0{places}d}"


def price(priced):
    return Fraction(1000000, 101*priced)


def examples():
    sample = json.loads((ROOT/"raw/public-example.json").read_text(encoding="utf-8"))
    checks = []
    for item in sample["examples"]:
        nonce = item["nonce"]
        text = f"{sample['server_seed']}:{sample['client_seed']}:{nonce}"
        digest = sha256(text.encode("utf-8")).digest()
        ticket = int.from_bytes(digest[:4], "big") % N
        require(ticket == item["ticket"], f"public example {nonce}")
        checks.append((nonce, digest[:4].hex(), ticket, fixed(Fraction(ticket, 100), 2)))
    require([r[2] for r in checks] == [9288,9999,0,9998], "public example coverage")
    return checks


def targets():
    for mode, limits in (("Over", range(200, N)), ("Under", range(1, 9801))):
        for t in limits:
            if mode == "Over":
                priced, winners, weight = N-t, N-t-1, WORDS-BELOW[t+1]
            else:
                priced, winners, weight = t, t, BELOW[t]
            r = price(priced) * Fraction(weight, WORDS)
            yield (mode,t,priced,winners,weight,r.numerator,r.denominator,
                   fixed(100*r),fixed(100*(1-r)),fixed(1000*(1-r),2))


def cases():
    # Combine losses only when the mode and every limit coincide.
    expected = {
        ("Between",2000,6950,-1,-1): {2000},
        ("Between",4000,6000,-1,-1): {6000},
        ("Outside",4000,6000,-1,-1): {6000},
        ("DoubleBetween",2000,4000,6000,8000): {6000,8000},
        ("Between",4999,5001,-1,-1): set(),
        ("Outside",1,9999,-1,-1): set(),
        ("DoubleBetween",2000,2002,6000,6002): set(),
    }
    observations = {}
    for row in rows("observations.csv"):
        mode = row["mode"]
        a,b,c,d = [int(row[k]) for k in ("lo1","hi1","lo2","hi2")]
        key = (mode,a,b,c,d)
        require(key in expected, "range setting")
        priced = N-(b-a) if mode == "Outside" else b-a+d-c
        require(priced == int(row["quoted_tickets"]), "range quote")
        if row["kind"] == "observed_limit":
            loss = int(row["observed_loss"])
            previous = observations.setdefault(key,set())
            require(loss in expected[key] and loss not in previous, "observed endpoint")
            previous.add(loss)
        else:
            require(row["kind"] == "accepted_setting" and row["observed_loss"] == ""
                    and not expected[key] and key not in observations, "accepted setting")
            observations[key] = set()
    require(observations == expected, "range test coverage")
    for key, losses in observations.items():
        mode,a,b,c,d = key
        double = mode == "DoubleBetween"
        ends = [a,b,c,d] if double else [a,b]
        interior = set(range(a+1,b))
        if double:
            interior.update(range(c+1,d))
        if mode == "Outside":
            interior = set(range(a)) | set(range(b+1,N))
        priced = N-(b-a) if mode == "Outside" else b-a+d-c
        for mask in range(1 << len(ends)):
            winning = interior.union(t for bit,t in enumerate(ends) if mask & (1<<bit))
            weight = sum(WEIGHTS[i] for i in winning)
            r = price(priced) * Fraction(weight, WORDS)
            compatible = int(winning.isdisjoint(losses))
            yield (*key,mask,priced,len(winning),weight,fixed(100*r),compatible)


def payments():
    for row in rows("stakes.csv"):
        cents, count = int(row["stake_cents"]), int(row["count"])
        require(cents > 0 and count > 0, "stake and count")
        unit = int(cents*price(1))
        yield cents,count,unit,unit*count


def offers(grid):
    with (ROOT/"sessions/over.csv").open(encoding="utf-8",newline="") as stream:
        test, = csv.DictReader(stream)
    require((test["date"],test["mode"],test["source"]) == ("2026-12-16","Over","test_account"), "test provenance")
    require(test["target"] == test["roll"] == "5050" and test["stake_cents"] == "10"
            and test["paid_cents"] == "0", "test observation")
    lookup = {row[1]: row for row in grid if row[0] == "Over"}
    for row in rows("offers.csv"):
        t = int(row["target"])
        _,_,priced,winners,weight,_,_,rtp,edge,loss = lookup[t]
        require(row["quoted_percent"] == fixed(Fraction(priced,100),4), f"chance {t}")
        require(row["quoted_multiplier"] == fixed(price(priced),4), f"price {t}")
        if row["evidence"] == "test_account":
            require((test["target"],test["quoted_pct"],test["multiplier"]) ==
                    (row["target"],row["quoted_percent"],row["quoted_multiplier"]), "test price")
        yield (fixed(Fraction(t,100),2),row["evidence"],row["quoted_multiplier"],
               row["quoted_percent"],priced,winners,fixed(Fraction(100*weight,WORDS),8),rtp,edge,loss)


def conditional():
    # The two lower targets had no observed ties. The proposed minimum
    # applies only if the original rule excluded the target at that setting.
    account = {int(r["target"]): r for r in rows("account-summary.csv")
               if r["mode"] == "Over"}
    groups = rows("conditional.csv")
    require([r["target"] for r in groups] == ["9998","9989"], "conditional targets")
    for group in groups:
        target = int(group["target"])
        record = account[target]
        bets, stake, ties = (int(record[key]) for key in ("bets","staked_cents","ties"))
        gross = int(group["possible_gross_cents"])
        require(group["mode"] == "Over" and bets > 0 and stake > 0 and ties == 0,
                "conditional group")
        # Each potential payout drops less than a cent. This bounds the
        # supplied aggregate without publishing the underlying wagers.
        require(0 <= stake * price(N-target) - gross < bets, "possible gross bounds")
        weight = WEIGHTS[target]
        missing = Fraction(gross * weight, WORDS)
        # Round once per setting, half up to a cent.
        floor = int(missing + Fraction(1, 2))
        yield ("Over",target,bets,stake,ties,gross,weight,WORDS,floor)


def summary(paid, lower):
    records = rows("account-summary.csv")
    under = [r for r in records if r["mode"] == "Under"]
    require(len(under)==1 and under[0]["ties"]=="6", "Under ties")
    over = [r for r in records if r["mode"] == "Over"]
    high = [r for r in over if r["target"] == "9999"]

    def totals(part):
        result = {k: sum(int(r[k]) for r in part)
                  for k in ("bets","staked_cents","wins","paid_cents","rolls_9999")}
        result["net_loss_cents"] = result["staked_cents"]-result["paid_cents"]
        return result

    all_bets,overs,top = map(totals,(records,over,high))
    require(list(all_bets.values()) == [92482,43690303,19,34464064,15,9226239], "account totals")
    require(overs["bets"] == 42901 and overs["wins"] == 2, "Over bets")
    require(list(top.values()) == [36029,15875953,0,0,8,15875953], "Over 99.99 totals")
    n = sum(x[1] for x in paid)
    stakes = sum(x[0]*x[1] for x in paid)
    gross = sum(x[3] for x in paid)
    require(n == sum(int(r["ties"]) for r in over) == top["rolls_9999"], "ties")
    require((n,stakes,gross) == (8,3494,34594056), "proposed gross payment")
    lower_bets = sum(row[2] for row in lower)
    require(lower_bets == overs["bets"] - top["bets"] == 6872, "conditional wager count")
    floors = {row[1]:row[-1] for row in lower}
    require(floors == {9998:804157,9989:102835}, "conditional floors")
    additional = sum(floors.values())
    total = max(gross, top["staked_cents"]) + additional
    require((additional,total) == (906992,35501048), "conditional total")
    return {"scope":"Player-supplied grouped records. No operator ledger authentication.",
            "all_bets_in_file":all_bets,"over":overs,"over_99_99":top,
            "proposal":{"count":n,"staked_cents":stakes,"gross_cents":gross},
            "conditional":{
                "assumption":"If ties lost on Over 99.98 and 99.89, with no binding caps or prior credits.",
                "bets":lower_bets,
                "over_99_98_cents":floors[9998],"over_99_89_cents":floors[9989],
                "additional_cents":additional,"total_cents":total}}


def tables():
    grid, ranges, paid = list(targets()), list(cases()), list(payments())
    lower = list(conditional())
    require(len(grid)==19600 and len(ranges)==52, "coverage")
    require(sum(row[-1] for row in ranges)==34, "range scenarios consistent with observed losses")
    return {
        "analysis/targets.csv":csv_bytes("mode,target,priced,winners,weight,rtp_num,rtp_den,rtp_pct,house_edge_pct,loss_per_1000",grid),
        "analysis/ranges.csv":csv_bytes("mode,lo1,hi1,lo2,hi2,mask,priced,winners,weight,rtp_pct,matches_observed_losses",ranges),
        "analysis/payments.csv":csv_bytes("stake_cents,count,per_bet_cents,total_cents",paid),
        "analysis/conditional.csv":csv_bytes("mode,target,bets,staked_cents,ties,possible_gross_cents,weight,words,conditional_floor_cents",lower),
        "normalized/over.csv":csv_bytes("target,source,multiplier,quoted_pct,priced,winners,strict_pct,rtp_pct,house_edge_pct,loss_per_1000",offers(grid)),
        "normalized/public-rolls.csv":csv_bytes("nonce,first_four_bytes_hex,ticket,roll",examples()),
        "analysis/summary.json":(json.dumps(summary(paid, lower), indent=2)+"\n").encode()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="regenerate seven tables, leave checksums untouched")
    opts = parser.parse_args()
    for name,data in tables().items():
        path = ROOT/name
        require(not path.is_symlink() and path.parent.resolve()==path.parent, "unsafe output path")
        if opts.write:
            path.write_bytes(data)
        require(path.read_bytes()==data, "different file " + name)
        print("PASS ",name)
    output = subprocess.check_output([sys.executable,"-I",str(ROOT/"evidence/check.py")],cwd=ROOT)
    require(output == (ROOT/"evidence/results.txt").read_bytes(), "standalone example results")
    print("PASS  Standalone results. Public calculations only.")


if __name__ == "__main__":
    main()
