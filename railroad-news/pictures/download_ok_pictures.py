#!/usr/bin/env python3
"""Download the usable pictures listed in pictures-found.csv into files/ (1600 px wide at most)."""
import csv, pathlib, sys, time, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "files"
OUT.mkdir(exist_ok=True)
AGENT = "train-facts-picture-fetch/1.0"
failed = []
for row in csv.DictReader(open(HERE / "pictures-found.csv", encoding="utf-8", newline="")):
    if row["use_status"] not in ("OK", "OK, SHARE-ALIKE"):
        continue
    page, image = row["page_link"], row["image_link"]
    if page.startswith("https://commons.wikimedia.org/wiki/File:"):
        name = page.split("/wiki/File:", 1)[1]
        url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + name + "?width=1600"
    else:
        url = image
    if not url.startswith("https://"):
        continue
    ext = pathlib.Path(urllib.parse.urlparse(image or url).path).suffix.lower()
    if ext not in (".jpg", ".jpeg", ".png", ".gif"):
        ext = ".jpg"
    safe = "".join(c for c in row["picture_id"] if c.isalnum() or c in "-_")
    target = OUT / (safe + ext)
    if target.exists():
        continue
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=60) as r:
            target.write_bytes(r.read())
        time.sleep(1)
    except Exception as e:
        failed.append((row["picture_id"], str(e)))
for pid, err in failed:
    print("failed", pid, err, file=sys.stderr)
print("done;", len(list(OUT.iterdir())), "files in", OUT)
