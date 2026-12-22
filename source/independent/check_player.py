"""Reproduce the eight selected rolls and count maximum results offline.

Only the retired pair, recorded hash and eight round counters are inputs.
This cannot authenticate wagers or wallet credits.
"""
import hashlib
import json
import re
from pathlib import Path

INPUT = Path(__file__).resolve().parents[2] / "raw/player-replay.json"
LAST_NONCE = 98_479


def require(ok, reason):
    if not ok:
        raise SystemExit("FAIL  Player replay | " + reason)


def unique_fields(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate field")
    return dict(pairs)


def main():
    try:
        record = json.loads(INPUT.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    except (OSError, ValueError):
        raise SystemExit("FAIL  Player replay | input file missing or invalid") from None
    require(isinstance(record, dict) and set(record) == {
        "server_seed", "server_seed_hash", "client_seed", "nonces"
    }, "unexpected fields")
    server, client = record["server_seed"], record["client_seed"]
    require(isinstance(server, str) and re.fullmatch("[0-9a-f]{64}", server), "server seed format")
    require(isinstance(client, str) and client, "client seed format")
    require(hashlib.sha256(server.encode()).hexdigest() == record["server_seed_hash"],
            "server seed does not match the recorded hash")
    selected = record["nonces"]
    require(isinstance(selected, list) and len(selected) == 8 and
            all(type(n) is int and 1 <= n <= LAST_NONCE for n in selected) and
            selected == sorted(set(selected)), "expected eight distinct ordered counters")

    maxima = set()
    for n in range(1, LAST_NONCE + 1):
        digest = hashlib.sha256(f"{server}:{client}:{n}".encode("utf-8")).digest()
        if int.from_bytes(digest[:4], "big") % 10_000 == 9_999:
            maxima.add(n)
    require(len(maxima) == 15, "unexpected count of maximum results")
    require(maxima.issuperset(selected), "at least one selected counter did not produce 99.99")
    print("PASS  Player replay | server seed matches the recorded hash.")
    print("PASS  15 of 98,479 positions produced 99.99, including all eight selected counters.")
    print("The calculation establishes the rolls only. Checking bets and payouts requires original records.")


if __name__ == "__main__":
    main()
