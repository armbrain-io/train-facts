"""Shared helpers for game-content. Standard library only."""
import csv, glob, hashlib, json, os, re, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GC = os.path.join(ROOT, "game-content")
NEWS = os.path.join(ROOT, "railroad-news")
SIDE = ("facts", "reports", "pictures", "writing-notes", "check")
BATCH_RE = re.compile(r"^batch-(\d+)\.csv$")
PRODUCTS = ("event-cards", "articles", "storylines", "stress-test")
CLAIM_MINUTES = 90


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [{(k or "_extra"): v for k, v in row.items()} for row in csv.DictReader(f)]


def units():
    """Source batches that hold records, e.g. ['batch-01', 'batch-02']."""
    out = []
    for p in glob.glob(os.path.join(NEWS, "batch-*.csv")):
        m = BATCH_RE.match(os.path.basename(p))
        if m and read_csv(p):
            out.append((int(m.group(1)), "batch-" + m.group(1)))
    return [u for _, u in sorted(out)]


def batch_status(unit):
    rows = read_csv(os.path.join(NEWS, "progress", unit + ".csv"))
    return (rows[-1].get("status") or "").strip().lower() if rows else ""


def records():
    """record id -> {row, unit, status, facts, reports, notes, hash}"""
    out = {}
    for u in units():
        status = "checked" if batch_status(u) == "done" else "unchecked"
        side = {}
        for kind in ("facts", "reports", "writing-notes"):
            for r in read_csv(os.path.join(NEWS, f"{u}-{kind}.csv")):
                side.setdefault((kind, r.get("id")), []).append(r)
        for row in read_csv(os.path.join(NEWS, u + ".csv")):
            rid = (row.get("id") or "").strip()
            if not rid:
                continue
            out[rid] = dict(row=row, unit=u, status=status, hash=row_hash(row),
                            facts=side.get(("facts", rid), []),
                            reports=side.get(("reports", rid), []),
                            notes=side.get(("writing-notes", rid), []))
    return out


def row_hash(row):
    s = json.dumps({k: (v or "").strip() for k, v in row.items()}, sort_keys=True)
    return hashlib.sha1(s.encode()).hexdigest()[:10]


def data_files(product):
    ext = "json" if product == "storylines" else "jsonl"
    return sorted(glob.glob(os.path.join(GC, product, "data", "*." + ext)))


def load_items(product):
    """Yield (path, line_no, item or None, error)."""
    for p in data_files(product):
        with open(p, encoding="utf-8") as f:
            text = f.read()
        if p.endswith(".json"):
            try:
                d = json.loads(text)
                for i, item in enumerate(d if isinstance(d, list) else [d], 1):
                    yield p, i, item, None
            except ValueError as e:
                yield p, 0, None, str(e)
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            try:
                yield p, i, json.loads(line), None
            except ValueError as e:
                yield p, i, None, str(e)


def claim_path(product, unit):
    return os.path.join(GC, product, "claims", unit + ".txt")


def live_claim(product, unit):
    """Return the claim text if someone holds this unit now."""
    p = claim_path(product, unit)
    if not os.path.exists(p):
        return None
    text = open(p, encoding="utf-8").read().strip()
    parts = [x.strip() for x in text.split("|")]
    if len(parts) < 3 or parts[1] != "working":
        return None
    try:
        import calendar
        t = calendar.timegm(time.strptime(parts[2], "%Y-%m-%dT%H:%M:%SZ"))
    except ValueError:
        return None
    return text if time.time() - t < CLAIM_MINUTES * 60 else None


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
