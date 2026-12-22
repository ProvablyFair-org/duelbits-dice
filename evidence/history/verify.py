"""Check the public history index, optionally against local raw response bodies."""

import argparse
import base64
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
OFFSETS = "offsets_in_decoded_bytes"
DIGEST = "archive_payload_digest"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def metadata():
    captures = read("captures.json")
    posts = read("public-posts.json")
    indexed = [r for r in read("../source-index.json") if r.get(DIGEST)]
    check(len(captures) == 10 and len(indexed) == 9 and len(posts) == 3, "record count")
    check([r["kind"] for r in captures] == ["comparison", "game_page"] + ["dice_client"] * 8,
          "capture order")
    check([r["kind"] for r in posts] == ["launch_artwork_jpeg", "forum_html", "comparison_webp"],
          "public post order")
    check(len({r["sha256"] for r in captures + posts}) == 13, "duplicate payload")
    for r in captures + posts:
        check(re.fullmatch("[a-f0-9]{64}", r["sha256"]) and r["bytes"] > 0, "payload metadata")
        check(r["url"].startswith("https://"), "source URL")
        for key, offset in r.get(OFFSETS, {}).items():
            check(0 <= offset <= r["bytes"] - len(key.encode()), "offset outside payload")
    for r in captures:
        stamp = datetime.strptime(r["captured_utc"], "%Y-%m-%dT%H:%M:%SZ")
        check(stamp.strftime("/%Y%m%d%H%M%Sid_/https://duelbits.com/") in r["url"], "capture time")
        check(re.fullmatch("[A-Z2-7]{32}", r[DIGEST]), "archive digest format")
    for row, index in zip(captures[1:], indexed):
        for field in ("url", "bytes", "sha256", DIGEST):
            check(row[field] == index[field], "source index mismatch for " + field)
        # Include extra context markers as well as every position from the main index.
        for text, pos in index[OFFSETS].items():
            check(row[OFFSETS].setdefault(text, pos) == pos, "inconsistent offset for " + text)
            check(0 <= pos <= row["bytes"] - len(text.encode()), "invalid source index offset")
    script = next(iter(captures[1][OFFSETS]))
    check(captures[2]["url"].endswith(script), "launch page script reference")
    for row in captures[2:]:
        check({"Over:return 1e4-e[0]", "100/(1.01*e)", "ticket:e.ticket/100"} <= row[OFFSETS].keys(),
              "missing pricing or display marker")
    for row in captures[2:6]:
        check({"generateDiceTicket", "parseInt(hash.substring(0, 8), 16) % 10000"} <= row[OFFSETS].keys(),
              "missing Dice verifier marker")
    for row, gap in zip(captures[2:4], [".01", ".02"]):
        check(any(".Over,{maxValues:" in s and "typing:99.99" in s for s in row[OFFSETS]),
              "missing typed Over maximum")
        check(sum(s.startswith(("firstMaxValue:", "secondMinValue:")) and s.endswith(gap)
                  for s in row[OFFSETS]) == 4, "missing interval limits")
    excerpt = posts[1]["excerpt"]
    check(0 <= excerpt["byte"] <= posts[1]["bytes"] - excerpt["bytes"], "forum excerpt range")
    check(re.fullmatch("[a-f0-9]{64}", excerpt["sha256"]), "forum excerpt digest")
    for key, offset in posts[1][OFFSETS].items():
        check(0 <= offset - excerpt["byte"] <= excerpt["bytes"] - len(key.encode()), "forum quote")
    return captures + posts


def verify_body(body, records):
    digest = hashlib.sha256(body).hexdigest()
    for r in records:
        if digest == r["sha256"]:
            check(len(body) == r["bytes"], "body size")
            if DIGEST in r:
                # SHA-1 is the archive's legacy catalog identifier.
                check(base64.b32encode(hashlib.sha1(body).digest()).decode() == r[DIGEST],
                      "archive payload digest")
            for text in r.get("absent_literals", []):
                check(text.encode() not in body, "comparison contains " + text)
            for text, pos in r.get(OFFSETS, {}).items():
                check(body.startswith(text.encode(), pos), "wrong bytes for " + text)
            if "excerpt" in r:
                part = r["excerpt"]
                start = part["byte"]
                check(hashlib.sha256(body[start:start + part["bytes"]]).hexdigest() == part["sha256"],
                      "forum excerpt checksum")
            return r.get("captured_utc", r["kind"])
        if digest == r.get("excerpt", {}).get("sha256"):
            part = r["excerpt"]
            check(len(body) == part["bytes"], "excerpt size")
            for text, pos in r[OFFSETS].items():
                check(body.startswith(text.encode(), pos - part["byte"]), "forum excerpt text")
            return "forum excerpt only"
    raise ValueError("unrecognized SHA-256 " + digest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payloads", type=Path, nargs="*", help="unmodified, decompressed bodies")
    args = parser.parse_args()
    try:
        rows = metadata()
        print("History metadata consistent across 10 captures, 9 shared entries and 3 public posts.")
        for name,label in [("2022-02-17-announcement.txt","forum excerpt only"),
                           ("2022-02-19-under-over.webp","comparison_webp")]:
            check(verify_body((HERE/name).read_bytes(), rows)==label,"local source mismatch")
        print("PASS  Saved announcement excerpt and Under/Over image")
        if not args.payloads:
            print("Full archived clients require the original response bodies.")
        for path in args.payloads:
            print("Verified", verify_body(path.read_bytes(), rows))
    except (OSError, KeyError, IndexError, TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
