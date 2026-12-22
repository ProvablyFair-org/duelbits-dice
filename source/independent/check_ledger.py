"""Optional offline check of an authorised Dice ledger. See LEDGER.md."""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


FIELDS = ("direction", "target", "ticket", "amount", "payout")
SUMMARY = ("mode", "target", "bets", "staked_cents", "wins", "paid_cents",
           "rolls_9999", "ties")
STAKES = ("stake_cents", "count")
CONDITIONAL = ("mode", "target", "possible_gross_cents")
RAW = Path(__file__).resolve().parents[2] / "raw"


def records(path, fields, exact=False):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        header = next(reader, [])
        if (len(header) != len(set(header)) or any(not x.strip() for x in header)
                or not set(fields).issubset(header)
                or (exact and tuple(header) != fields)):
            raise ValueError("Invalid CSV header.")
        indices = [header.index(field) for field in fields]
        count = 0
        for count, row in enumerate(reader, 1):
            if len(row) != len(header):
                raise ValueError("Wrong field count at record %d." % count)
            yield tuple(row[i] for i in indices)
        if not count:
            raise ValueError("Empty CSV.")


def aggregate(path):
    groups = defaultdict(lambda: [0] * 6)
    stakes = Counter()
    potential = Counter()
    mismatches = 0
    for i, fields in enumerate(records(path, FIELDS), 1):
        if not all(re.fullmatch(r"0|[1-9][0-9]{0,18}", x) for x in fields):
            raise ValueError("Invalid unsigned integer at record %d." % i)
        side, target, ticket, stake, payout = map(int, fields)
        if (side not in (0, 1) or not 1 <= target <= 9999
                or ticket > 9999 or not stake):
            raise ValueError("Out-of-range value at record %d." % i)
        expected = ticket > target if side else ticket < target
        mismatches += expected != (payout > 0)
        key = ("Over", str(target)) if side else ("Under", "all")
        totals = groups[key]
        totals[0] += 1
        totals[1] += stake
        totals[2] += payout > 0
        totals[3] += payout
        totals[4] += ticket == 9999
        totals[5] += ticket == target
        if side and target == ticket == 9999:
            stakes[stake] += 1
        if side and target in (9998, 9989):
            # Original quote, gross cents truncated separately for each win.
            potential[target] += stake * 1_000_000 // (101 * (10_000 - target))
    summary = [(mode, target, *map(str, totals))
               for (mode, target), totals in sorted(groups.items())]
    amounts = [(str(k), str(v)) for k, v in sorted(stakes.items())]
    gross = [("Over", str(k), str(v)) for k, v in sorted(potential.items())]
    return summary, amounts, gross, mismatches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--compare", action="store_true",
                        help="Check all three published aggregate tables.")
    args = parser.parse_args()
    summary, amounts, gross, mismatches = aggregate(args.ledger)
    out = csv.writer(sys.stdout, lineterminator="\n")
    for header, rows in ((SUMMARY, summary), (STAKES, amounts),
                         (CONDITIONAL, gross)):
        out.writerow(header)
        out.writerows(rows)
    print("Strict win flag mismatches:", mismatches)
    failed = bool(mismatches)
    if args.compare:
        for name, fields, actual in (("account-summary.csv", SUMMARY, summary),
                                     ("stakes.csv", STAKES, amounts),
                                     ("conditional.csv", CONDITIONAL, gross)):
            reference = records(RAW / name, fields, exact=True)
            matches = Counter(reference) == Counter(actual)
            print(name, "MATCH" if matches else "MISMATCH")
            failed |= not matches
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, UnicodeError, csv.Error):
        sys.exit("Cannot read a required file as UTF-8 CSV.")
    except ValueError as error:
        sys.exit(str(error))
