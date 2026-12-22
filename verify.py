"""Verify a clean release offline, with no account or nonstandard libraries."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise SystemExit("FAIL  " + detail)


def inventory():
    # Ignore local Git internals and OS directory metadata. Reject unlisted files.
    files = {}
    def visit(folder):
        for p in folder.iterdir():
            if p == ROOT/".git" or p.name == ".DS_Store":
                continue
            require(not p.is_symlink(), "unexpected symlink")
            if p.is_dir():
                visit(p)
            else:
                require(p.is_file(), "unexpected non-file")
                files[p.relative_to(ROOT).as_posix()] = p
    visit(ROOT)
    return files


def integrity(files):
    hashes = {}
    for name, path in files.items():
        if name != "SHA256SUMS.txt":
            hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    checks = (ROOT/"SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    require(len(checks)==len(hashes), "file count changed, use a clean checkout")
    for line in checks:
        expected,sep,name = line.partition("  ")
        require(sep and hashes.get(name)==expected, "checksum mismatch for " + name)
    require(checks==[hashes[n]+"  "+n for n in sorted(hashes)], "checksum inventory")
    manifest = json.loads((ROOT/"manifest.json").read_text(encoding="utf-8"))
    require(manifest["version"] == json.loads(files["package.json"].read_text())["version"],"version")
    require([item["path"] for item in manifest["files"]] == sorted(set(hashes)-{"manifest.json"}), "payload list")
    for item in manifest["files"]:
        name = item["path"]
        require(hashes[name] == item["sha256"] and files[name].stat().st_size == item["bytes"],"manifest " + name)
    index = (ROOT/"evidence/test-account/README.md").read_text(encoding="utf-8")
    screenshots = {name for name in files if name.startswith("evidence/test-account/") and name.endswith((".jpg",".png"))}
    entries = re.findall(r"^\| \[[^\]]+\]\(([^)]+\.(?:jpg|png))\) .*?\| `([a-f0-9]{64})` \| `[a-f0-9]{64}` \|$", index, re.M)
    require(len(entries) == len(screenshots) == 17 and
            {"evidence/test-account/"+name: h for name,h in entries} == {name: hashes[name] for name in screenshots},
            "test-account screenshot index")
    print(f"PASS  {len(files)} files including manifest and checksum list",flush=True)


def links(files):
    pages = {p:p.read_text(encoding="utf-8") for p in files.values() if p.suffix == ".md"}
    anchors = {}
    for path,body in pages.items():
        heads = re.findall(r"^#{1,6} (.+)$",body,re.M)
        anchors[path] = {re.sub(r"[^\w -]","",h.lower()).replace(" ","-") for h in heads}
    seen = 0
    for path,body in pages.items():
        for link in re.findall(r"\]\(([^)\n]+)\)",body):
            if link.startswith(("https://","mailto:")):
                continue
            name,sep,ref = unquote(link).partition("#")
            dest = (path.parent/name).resolve() if name else path
            require(dest in files.values(), f"{path.name} missing link {link}")
            if sep:
                require(ref in anchors.get(dest,set()), f"{path.name} missing heading {link}")
            seen+=1
    print(f"PASS  {seen} local Markdown links and heading references",flush=True)


def main():
    require(sys.version_info >= (3,9),"Python 3.9+ required")
    files = inventory()
    integrity(files)
    links(files)
    for script in ("check.py","check_history.py","check_runs.py","check_player.py"):
        subprocess.run([sys.executable,"-I",str(ROOT/"source/independent"/script)],cwd=ROOT,check=True)
    for topic in ("receipts", "rounding"):
        subprocess.run([sys.executable, "-I", str(ROOT/"evidence"/topic/"check.py")], cwd=ROOT, check=True)
    print("PASS  Offline checks include the player replay and seven retired test pairs. The private player ledger and external archive bodies are outside the default test.")


if __name__ == "__main__":
    main()
