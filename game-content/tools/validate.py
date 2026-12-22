"""Check game content against the source records. Exit code 1 if any ERROR.
Usage: python3 game-content/tools/validate.py [product] [file-substring]"""
import os, re, sys
import gclib as gc

MASTHEADS = ["The Cowcatcher Chronicle", "The Semaphore and Whistle", "The Brass Lantern Dispatch",
             "The Sleeper and Spike Gazette", "The Footplate Examiner", "The Coupling Pin Courier"]
CORE = ("money", "workers", "track")
EXTRA = ("rivals", "public")
KINDS = ("campaign", "rivalry", "recurring-character")
QUOTE_MARKS = ('"', "\u201c", "\u201d", "\u00ab", "\u00bb", "\u300c")

errors, warnings = [], []
recs = gc.records()


def nums(text):
    out = set()
    for t in re.findall(r"\d[\d,]*(?:\.\d+)?", text or ""):
        t = t.replace(",", "")
        out.add(t.lstrip("0") or "0")
    return out


def blob(rid, hindsight=True):
    v = recs[rid]
    parts = list(v["row"].values())
    for group in ("facts", "reports", "notes"):
        for r in v[group]:
            parts += [x for k, x in r.items() if hindsight or k != "what_came_out_later"]
    return " ".join(str(p) for p in parts if p)


def check_numbers(where, text, rids, hindsight=True):
    allowed = set()
    for r in rids:
        allowed |= nums(blob(r, hindsight))
    extra = nums(text) - allowed
    if extra:
        errors.append(f"{where}: numbers not found in the source record: {sorted(extra)}")


def check_source(where, item, rids):
    ok = True
    for r in rids:
        if r not in recs:
            errors.append(f"{where}: record {r} does not exist (removed by the checker?)"); ok = False
            continue
        h = (item.get("source_hash") or {}).get(r)
        if not h:
            errors.append(f"{where}: source_hash missing for {r}")
        elif h != recs[r]["hash"]:
            warnings.append(f"{where}: STALE, record {r} changed after this was written")
    if item.get("source_status") not in ("checked", "unchecked"):
        errors.append(f"{where}: source_status must be checked or unchecked")
    elif ok and item["source_status"] == "checked" and any(recs[r]["status"] != "checked" for r in rids):
        errors.append(f"{where}: says checked but a source batch is not done")
    return ok


def limit(where, name, text, hi):
    if not text:
        errors.append(f"{where}: {name} is empty")
    elif len(text) > hi:
        errors.append(f"{where}: {name} longer than {hi} characters")


def card(where, c):
    rids = c.get("record_ids") or []
    if len(rids) != 1 or c.get("card_id") != f"EC-{rids[0]}":
        errors.append(f"{where}: need one record_id and card_id EC-<record_id>"); return
    if not check_source(where, c, rids):
        return
    row = recs[rids[0]]["row"]
    limit(where, "title", c.get("title"), 70)
    limit(where, "setup", c.get("setup"), 450)
    if c.get("date") != row.get("event_date"):
        errors.append(f"{where}: date differs from the record's event_date")
    ch = c.get("choices") or []
    if not 2 <= len(ch) <= 3:
        errors.append(f"{where}: need 2 or 3 choices"); return
    vectors = []
    for x in ch:
        limit(where, "choice label", x.get("label"), 70)
        limit(where, "choice result", x.get("result"), 260)
        e = x.get("effects") or {}
        if any(k not in e for k in CORE) or any(k not in CORE + EXTRA for k in e) or \
                any(not isinstance(n, int) or not -3 <= n <= 3 for n in e.values()):
            errors.append(f"{where}: effects need money, workers, track (optional rivals, public), whole numbers -3 to 3"); return
        vectors.append([e.get(k, 0) for k in CORE + EXTRA])
    for i, a in enumerate(vectors):
        for j, b in enumerate(vectors):
            if i != j and a != b and all(x >= y for x, y in zip(a, b)):
                errors.append(f"{where}: choice {i+1} is at least as good as choice {j+1} on everything; add a trade-off")
    if "choices" not in (c.get("invented") or []):
        errors.append(f"{where}: 'invented' must list the invented parts, including choices")
    check_numbers(where, " ".join([c.get("title", ""), c.get("setup", ""), c.get("what_really_happened", "")]), rids)


def article(where, a):
    rids = a.get("record_ids") or []
    if len(rids) != 1 or a.get("article_id") != f"NA-{rids[0]}":
        errors.append(f"{where}: need one record_id and article_id NA-<record_id>"); return
    if not check_source(where, a, rids):
        return
    row = recs[rids[0]]["row"]
    if a.get("masthead") not in MASTHEADS:
        errors.append(f"{where}: masthead must be one of the invented ones in the guide")
    if a.get("new_writing") is not True or not a.get("notice"):
        errors.append(f"{where}: new_writing true and a notice are required")
    first = re.search(r"\b\d{4}-\d\d(-\d\d)?\b", row.get("first_reported") or "")
    want = first.group(0) if first else row.get("event_date")
    if a.get("issue_date") != want:
        errors.append(f"{where}: issue_date should be {want}")
    limit(where, "headline", a.get("headline"), 90)
    body = a.get("body") or ""
    if not 80 <= len(body.split()) <= 230:
        errors.append(f"{where}: body should be 80 to 230 words")
    if any(q in body + a.get("headline", "") for q in QUOTE_MARKS):
        errors.append(f"{where}: no quotation marks; do not invent or repeat speech")
    check_numbers(where, a.get("headline", "") + " " + body, rids, hindsight=False)


def storyline(where, s):
    rids = s.get("record_ids") or []
    if not re.fullmatch(r"SL-[a-z0-9-]+-\d\d", s.get("storyline_id", "")):
        errors.append(f"{where}: storyline_id like SL-texas-outlaws-01")
    if s.get("kind") not in KINDS:
        errors.append(f"{where}: kind must be one of {KINDS}")
    if len(set(rids)) < 3 or len(set(rids)) != len(rids):
        errors.append(f"{where}: needs at least 3 different records"); return
    if not check_source(where, s, rids):
        return
    limit(where, "title", s.get("title"), 80)
    limit(where, "premise", s.get("premise"), 500)
    limit(where, "link_basis", s.get("link_basis"), 300)
    chapters = s.get("chapters") or []
    if sorted(c.get("record_id") for c in chapters) != sorted(rids):
        errors.append(f"{where}: one chapter per record in record_ids")
    dates = [recs[c["record_id"]]["row"].get("event_date", "") for c in chapters if c.get("record_id") in recs]
    if dates != sorted(dates):
        errors.append(f"{where}: chapters must be in date order")
    for c in chapters:
        limit(where, "chapter beat", c.get("beat"), 400)
        if c.get("record_id") in recs:
            check_numbers(where, c.get("beat", ""), [c["record_id"]])
    names = " ".join(recs[r]["row"].get(k, "") or "" for r in rids for k in ("people_named", "railroad", "summary"))
    for p in s.get("recurring") or []:
        if not isinstance(p.get("real"), bool):
            errors.append(f"{where}: every recurring entry needs real true or false")
        elif p["real"] and p.get("name", "") not in names:
            errors.append(f"{where}: real name {p.get('name')!r} is not in these records")


def run(product=None, needle=""):
    for prod, fn, key in (("event-cards", card, "card_id"), ("articles", article, "article_id"),
                          ("storylines", storyline, "storyline_id")):
        if product and prod != product:
            continue
        seen = {}
        for path, n, item, err in gc.load_items(prod):
            where = f"{os.path.relpath(path, gc.GC)}:{n}"
            if err:
                errors.append(f"{where}: bad JSON: {err}"); continue
            i = item.get(key)
            if i in seen:
                errors.append(f"{where}: {i} already used in {seen[i]}")
            seen[i] = where
            if needle in path:
                fn(f"{where} {i}", item)
        print(f"{prod}: {len(seen)} items")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else None, sys.argv[2] if len(sys.argv) > 2 else "")
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)
