"""Check the historical index and optional local copies of referenced JS or pages."""
import json
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

EVIDENCE = Path(__file__).resolve().parents[2]/"evidence"
rows = json.loads((EVIDENCE/"source-index.json").read_text(encoding="utf-8"))
current = {r["sha256"]:r for r in rows if r["archive_payload_digest"] is None}
if len(current)!=2 or len(rows)!=11:
    raise SystemExit("Unexpected source count")
for key, row in current.items():
    if len(bytes.fromhex(key)) != 32 or not row["url"].startswith("https://duelbits.com/assets/"):
        raise SystemExit("Invalid contemporary source")
    for text, offset in row["offsets_in_decoded_bytes"].items():
        if not 0 <= offset <= row["bytes"]-len(text.encode()):
            raise SystemExit("Marker out of range")
print("PASS  Two December 2026 source entries and marker bounds",flush=True)
history = []
for file in sys.argv[1:]:
    # Only read bytes. Never import or run a captured website script.
    path = Path(file).resolve()
    payload = path.read_bytes()
    row = current.get(sha256(payload).hexdigest())
    if row is None:
        history.append(str(path))
        continue
    if len(payload) != row["bytes"]:
        raise SystemExit("Source length mismatch")
    for text, offset in row["offsets_in_decoded_bytes"].items():
        if not payload.startswith(text.encode(),offset):
            raise SystemExit(f"Source marker mismatch at byte {offset}")
    print("PASS  Exact body and markers for",row["url"],flush=True)
subprocess.run([sys.executable,"-I",str(EVIDENCE/"history/verify.py"),*history],check=True)
