#!/usr/bin/env python3
"""Download the files listed in manifest.csv (all cleared on their own page for reuse).
Usage: python3 download.py [destination-folder]   (add --dry-run to only list them)
Run it on a machine with normal internet access. Keep CREDITS.md with the files."""
import csv, os, shutil, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
HOSTS = {"upload.wikimedia.org", "www.openbeelden.nl", "openbeelden.nl"}
args = [a for a in sys.argv[1:] if a != "--dry-run"]
dry = "--dry-run" in sys.argv
dest = args[0] if args else "other-media-files"
failed = done = 0
if not dry:
    os.makedirs(dest, exist_ok=True)
    for n in ("manifest.csv", "CREDITS.md"):
        shutil.copy(os.path.join(HERE, n), os.path.join(dest, n))
with open(os.path.join(HERE, "manifest.csv"), encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        url = row["download_link"]
        u = urllib.parse.urlparse(url)
        if u.scheme != "https" or u.hostname not in HOSTS:
            print("skipped (no usable link):", row["file_title"]); continue
        name = os.path.basename(urllib.parse.unquote(u.path)).replace(os.sep, "_")
        path = os.path.join(dest, name)
        if dry:
            print(row["size_mb"] or "?", "MB", name); continue
        if os.path.exists(path):
            continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "train-facts-downloader/1.0"})
            with urllib.request.urlopen(req, timeout=120) as r, open(path + ".part", "wb") as out:
                shutil.copyfileobj(r, out)
            os.replace(path + ".part", path)
            done += 1
            print("got", name)
        except Exception as e:
            failed += 1
            print("FAILED", name, e)
        time.sleep(2)
if not dry:
    print(f"downloaded {done}, failed {failed}, folder: {os.path.abspath(dest)}")
