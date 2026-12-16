#!/usr/bin/env python3
"""Verify review patch hashes and textual application without modifying the target."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
if len(sys.argv) != 2:
    raise SystemExit("Usage: python tools/check_patches.py CLEAN_AMPERE_CHECKOUT")
target = Path(sys.argv[1]).resolve()

def git(*args, data=None):
    return subprocess.run(["git", "-C", str(target), *args], input=data,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout

if git("rev-parse", "HEAD").decode().strip() != manifest["ampere_base"]:
    raise SystemExit("Target commit does not match the pinned Ampere revision")
if git("status", "--porcelain").strip():
    raise SystemExit("Target worktree is not clean")

combined = []
for item in manifest["focused_patches"] + manifest["review_patches"]:
    data = (ROOT / item["path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != item["sha256"]:
        raise SystemExit("Checksum mismatch: " + item["path"])
    if item["path"].startswith("patches/ampere-review/"):
        git("apply", "--check", "--whitespace=nowarn", "-", data=data)
        combined.append(data)
        print("PASS", item["path"])
git("apply", "--check", "--whitespace=nowarn", "-", data=b"".join(combined))
print("PASS combined Ampere review patches (textual check only)")
