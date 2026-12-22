"""Claim a unit so two Claudes never do the same work.
Usage: python3 game-content/tools/claim.py PRODUCT UNIT WHO [done]
Commits and pushes only the claim file. Exit code 1 means someone else has it."""
import os, subprocess, sys
import gclib as gc

product, unit, who = sys.argv[1:4]
state = "done" if sys.argv[4:] == ["done"] else "working"
assert product in gc.PRODUCTS, "product must be one of " + ", ".join(gc.PRODUCTS)

def git(*a, check=True):
    return subprocess.run(["git", "-C", gc.ROOT, *a], check=check, capture_output=True, text=True)

git("pull", "--rebase", "--autostash")
held = gc.live_claim(product, unit)
if held and held.split("|")[0].strip() != who:
    sys.exit("taken: " + held)
path = gc.claim_path(product, unit)
os.makedirs(os.path.dirname(path), exist_ok=True)
open(path, "w").write(f"{who} | {state} | {gc.now()}\n")
git("add", path)
git("commit", "-m", f"claim {product} {unit} ({who}, {state})", "--", path)
for _ in range(4):
    if git("push", check=False).returncode == 0:
        print("claimed" if state == "working" else "released"); break
    if git("pull", "--rebase", "--autostash", check=False).returncode != 0:
        git("rebase", "--abort", check=False)
        git("reset", "--soft", "HEAD~1"); git("restore", "--staged", path, check=False)
        if git("checkout", "--", path, check=False).returncode != 0 and os.path.exists(path):
            os.remove(path)
        sys.exit("taken: someone else claimed it first. Pick another unit.")
else:
    sys.exit("could not push the claim; try again")
