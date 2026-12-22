#!/usr/bin/env python3
"""Download the usable pictures in pictures-found.csv into files/, at most 1280 px wide.

One file per picture, named as CREDITS.md says. Safe to run again: it only fetches what is missing.
"""
import csv, pathlib, sys, time, urllib.error, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "files"
AGENT = "train-facts-picture-fetch/1.0 (https://github.com/armbrain-io/train-facts)"
EXT = {"image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif", "image/webp": ".webp"}
WIKI = "https://commons.wikimedia.org/wiki/File:"


def fetch(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": AGENT})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.headers.get_content_type(), r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 3:
                raise
            time.sleep(60 * (attempt + 1))


def main():
    OUT.mkdir(exist_ok=True)
    rows = csv.DictReader(open(HERE / "pictures-found.csv", encoding="utf-8", newline=""))
    wanted = {}
    for row in rows:
        if row["use_status"] in ("OK", "OK, SHARE-ALIKE"):
            page = row["page_link"]
            if page not in wanted or row["picture_id"] < wanted[page]["picture_id"]:
                wanted[page] = row
    failed = []
    for page, row in sorted(wanted.items(), key=lambda kv: kv[1]["picture_id"]):
        name = "".join(c for c in row["picture_id"] if c.isalnum() or c in "-_")
        if any(OUT.glob(name + ".*")):
            continue
        if page.startswith(WIKI):
            url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + page[len(WIKI):] + "?width=1280"
        else:
            url = row["image_link"]
        if not url.startswith("https://"):
            failed.append((name, "no https link"))
            continue
        try:
            kind, data = fetch(url)
            if kind not in EXT:
                raise ValueError("not a picture: " + kind)
            (OUT / (name + EXT[kind])).write_bytes(data)
            time.sleep(2)
        except Exception as e:
            failed.append((name, str(e)))
    for name, err in failed:
        print("failed", name, err, file=sys.stderr)
    print(f"done: {len(list(OUT.iterdir()))} of {len(wanted)} files in {OUT}")


if __name__ == "__main__":
    main()
