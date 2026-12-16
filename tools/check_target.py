#!/usr/bin/env python3
"""Repeat target-specific textual patch checks without applying changes."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("target", choices=sorted(p.name for p in (ROOT / "targets").iterdir() if p.is_dir()))
parser.add_argument("checkout", type=Path)
args = parser.parse_args()
inventory = json.loads((ROOT / "targets" / args.target / "inventory.json").read_text(encoding="utf-8"))
manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
checks = inventory.get("checks")
if not checks:
    print("Architecture reference only: no direct patch checks.")
    raise SystemExit(0)

def git(*argv, data=None, check=True):
    return subprocess.run(["git", "-C", str(args.checkout.resolve()), *argv],
                          input=data, capture_output=True, check=check)

if git("rev-parse", "HEAD").stdout.decode().strip() != inventory["head"]:
    parser.error("Checkout is not at the pinned target revision")
if git("status", "--porcelain").stdout.strip():
    parser.error("Checkout must be clean")
hashes = {p["path"]: p["sha256"] for p in manifest["review_patches"] + manifest["focused_patches"]}
mismatches = 0
for item in checks:
    path = item["patch"]
    data = (ROOT / path).read_bytes()
    if hashlib.sha256(data).hexdigest() != hashes[path]:
        parser.error("Patch checksum mismatch: " + path)
    result = git("apply", "--check", "--whitespace=nowarn", "-", data=data, check=False)
    actual = result.returncode == 0
    mismatches += actual != item["pass"]
    print(("PASS" if actual else "ADAPTATION NEEDED"), path,
          "(matches snapshot)" if actual == item["pass"] else "(differs from snapshot)")
print("Differences from recorded textual checks:", mismatches)
raise SystemExit(1 if mismatches else 0)
