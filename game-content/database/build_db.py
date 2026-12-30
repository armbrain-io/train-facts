"""Build one SQLite database from every CSV and game-content file. Standard library only.
Usage: python3 game-content/database/build_db.py [output.db]

Bad files never stop the build: what could be read is loaded, and each problem is
printed and kept in the table load_problems."""
import csv, glob, json, os, re, sqlite3, sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools"))
import gclib as gc

DEFAULT_OUT = os.path.join(HERE, "train_facts.db")
FOLDERS = ("railroad-news", "engines-and-cars", "people-and-rivals", "railroad-towns", "money-and-cargo")
SKIP_SUB = ("templates", "progress", "index", "decisions", "pictures")
# Lookup files that are not batches but help queries: path -> table
EXTRAS = {
    "railroad-news/index/classification.csv": "railroad_news_index_classification",
    "railroad-news/index/companies.csv": "railroad_news_index_companies",
    "railroad-news/index/people.csv": "railroad_news_index_people",
    "railroad-news/index/places.csv": "railroad_news_index_places",
    "railroad-news/index/problems.csv": "railroad_news_index_problems",
    "railroad-news/index/locations.csv": "railroad_news_index_locations",
    "railroad-news/pictures/pictures-found.csv": "railroad_news_pictures_found",
    "engines-and-cars/index.csv": "engines_and_cars_index",
}
BATCH_FILE = re.compile(r"^(batch-\d+)(?:-([a-z][a-z0-9-]*))?\.csv$")
TAIL = ["batch", "source_file", "source_status"]
EVENT_COLS = ["id", "event_date", "date_precision", "place", "country", "latitude", "longitude", "railroad",
              "event_type", "people_named", "killed", "injured", "money", "first_reported", "how_it_ended",
              "summary", "record_hash"]
FINDING_COLS = ["finding_id", "record_ids", "check", "severity", "field", "problem", "evidence", "suggested_fix"]
ITEM_TAIL = ["source_file", "source_status"]
CARD_COLS = ["card_id", "record_id", "event_date", "title", "setup", "what_really_happened", "sensitive",
             "invented", "source_hash"] + ITEM_TAIL
CHOICE_COLS = ["card_id", "choice_no", "label", "money", "workers", "track", "rivals", "public", "result"] + ITEM_TAIL
ARTICLE_COLS = ["article_id", "record_id", "issue_date", "masthead", "headline", "body", "new_writing", "notice",
                "source_hash"] + ITEM_TAIL
STORY_COLS = ["storyline_id", "kind", "title", "premise", "link_basis", "record_ids", "recurring", "invented",
              "source_hash"] + ITEM_TAIL
CHAPTER_COLS = ["storyline_id", "chapter_order", "record_id", "card_id", "beat"] + ITEM_TAIL

def playable_sql(has_locations):
    """Latitude and longitude: the news record's own figures, then the locations lookup."""
    if has_locations:
        lat, lon = "coalesce(e.latitude, l.latitude)", "coalesce(e.longitude, l.longitude)"
        join = "\nleft join railroad_news_index_locations l on l.record_id = e.id"
    else:
        lat, lon, join = "e.latitude", "e.longitude", ""
    return f"""create view playable as
select e.id as record_id, e.event_date, e.place, e.country, {lat} as latitude, {lon} as longitude,
  e.railroad, e.event_type, e.killed, e.injured,
  e.summary, e.how_it_ended, e.batch, e.source_file, e.source_status,
  c.card_id, c.title as card_title, c.setup, c.what_really_happened, c.sensitive,
  case when c.card_id is not null then c.source_hash is not e.record_hash end as card_stale,
  a.article_id, a.masthead, a.issue_date, a.headline, a.body, a.notice,
  case when a.article_id is not null then a.source_hash is not e.record_hash end as article_stale
from railroad_news_events e{join}
left join cards c on c.rowid = (select min(rowid) from cards where record_id = e.id)
left join articles a on a.rowid = (select min(rowid) from articles where record_id = e.id)
where e.id is not null"""


def rel(path):
    return os.path.relpath(path, gc.ROOT).replace(os.sep, "/")


def sql_name(text):
    return re.sub(r"[^a-z0-9]+", "_", str(text).strip().lower()).strip("_")


def text_of(v):
    """CSV and JSON values as SQLite values; empty means NULL."""
    if v is None or v == "" or v == [] or v == {}:
        return None
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, (list, dict)):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, (int, float)):
        return v if abs(v) < 2 ** 63 else str(v)
    return str(v).strip() or None


def whole(v):
    return v if isinstance(v, int) and not isinstance(v, bool) and abs(v) < 1000 else None


class Builder:
    def __init__(self, con):
        self.con, self.problems, self.tables = con, [], {}
        self.news_status = {}

    def report(self, path, text):
        self.problems.append((rel(path), text))

    # ---- reading CSVs ----
    def read(self, path):
        try:
            rows = gc.read_csv(path)
        except (OSError, UnicodeError, csv.Error, ValueError) as e:
            self.report(path, f"not loaded, cannot be read: {e}")
            return []
        if not rows and (not os.path.exists(path) or os.path.getsize(path) == 0):
            self.report(path, "missing or empty file (no header)")
        short = [i for i, r in enumerate(rows, 1) if None in r.values()]
        long_ = [i for i, r in enumerate(rows, 1) if isinstance(r.get("_extra"), list)]
        for name, bad in (("too few", short), ("too many", long_)):
            if bad:
                self.report(path, f"{name} cells in {len(bad)} row(s), first is data row {bad[0]}")
        for i, r in enumerate(rows, 1):
            cells = [v for v in r.values() if isinstance(v, str)]
            if any(re.match(r"<{7}|={7}$|>{7}", v) for v in cells):
                self.report(path, f"merge conflict marker in data row {i}")
            if any(re.search(r"\n[A-Z]*-?\d+-\d+[\w-]*,", v) for v in cells):
                self.report(path, f"data row {i} seems to swallow the next row (unclosed quote?)")
        return rows

    def status(self, folder, batch):
        """checked only if this exact batch (batch-01 is not batch-001) is marked done."""
        rows, pdir = [], os.path.join(folder, "progress")
        single = os.path.join(folder, "progress.csv")
        try:
            if os.path.isdir(pdir):
                rows = gc.read_csv(os.path.join(pdir, batch + ".csv"))[-1:]
            elif os.path.exists(single):
                rows = [r for r in gc.read_csv(single) if "batch-" + (r.get("batch") or "").strip() == batch][-1:]
        except (OSError, UnicodeError, csv.Error, ValueError) as e:
            self.report(pdir, f"progress of {batch} cannot be read, treated as unchecked: {e}")
        done = rows and (rows[0].get("status") or "").strip().lower() == "done"
        return "checked" if done else "unchecked"

    def add_csv(self, table, path, batch, status, hashed=False):
        """status is a word, or a function of the row."""
        cols, out = self.tables.setdefault(table, ([], []))
        for raw in self.read(path):
            row = {}
            for k, v in raw.items():
                name = sql_name(k) or "unnamed"
                if k == "_extra":
                    name, v = "extra_cells", ",".join(map(str, v)) if isinstance(v, list) else v
                elif name in ("source_file", "source_status", "record_hash") or name == "batch" and batch:
                    name = "csv_" + name
                while name in row:
                    name += "_2"
                row[name] = text_of(v)
            if hashed:
                try:
                    row["record_hash"] = gc.row_hash(raw)
                except AttributeError:      # row with too many cells, already reported
                    row["record_hash"] = None
            if batch:
                row["batch"] = batch
            row["source_file"] = rel(path)
            row["source_status"] = status(row) if callable(status) else status
            cols.extend(k for k in row if k not in cols)
            out.append(row)
        if not cols:                        # header-only file: still make the table
            try:
                with open(path, encoding="utf-8-sig", newline="") as f:
                    cols.extend(dict.fromkeys(sql_name(c) or "unnamed" for c in next(csv.reader(f), [])))
            except (OSError, UnicodeError, csv.Error):
                pass

    def load_sources(self):
        self.tables["railroad_news_events"] = (list(EVENT_COLS), [])
        for name in FOLDERS:
            top = os.path.join(gc.ROOT, name)
            if not os.path.isdir(top):
                self.report(top, "folder is missing")
                continue
            subs = [os.path.join(top, d) for d in sorted(os.listdir(top)) if d not in SKIP_SUB]
            for folder in [top] + [d for d in subs if os.path.isdir(d)]:
                for path in sorted(glob.glob(os.path.join(folder, "batch-*.csv"))):
                    m = BATCH_FILE.match(os.path.basename(path))
                    if not m:
                        self.report(path, "not loaded, file name is not batch-NN.csv or batch-NN-kind.csv")
                        continue
                    batch, status = m.group(1), self.status(folder, m.group(1))
                    table = f"{sql_name(rel(folder))}_{sql_name(m.group(2) or 'events')}"
                    self.add_csv(table, path, batch, status, hashed=table == "railroad_news_events")
        for r in self.tables["railroad_news_events"][1]:
            if r.get("id"):
                self.news_status[r["id"]] = r["source_status"]

    def load_extras(self):
        for path, table in EXTRAS.items():
            full = os.path.join(gc.ROOT, path)
            folder = os.path.join(gc.ROOT, path.split("/")[0])
            if not os.path.exists(full):
                self.report(full, "lookup file is missing")
                continue

            def status(row, folder=folder):
                if row.get("batch"):
                    return self.status(folder, "batch-" + row["batch"])
                return self.news_status.get(row.get("record_id") or row.get("id"), "unchecked")
            self.add_csv(table, full, None, status)

    # ---- game content ----
    def items(self, product):
        """Like gc.load_items, but one unreadable file does not end the loop."""
        for path in gc.data_files(product):
            try:
                with open(path, encoding="utf-8-sig") as f:
                    text = f.read()
            except (OSError, UnicodeError) as e:
                self.report(path, f"not loaded, cannot be read: {e}")
                continue
            parts = [(0, text)] if path.endswith(".json") else list(enumerate(text.splitlines(), 1))
            for n, part in parts:
                if not part.strip():
                    if not n:
                        self.report(path, "empty file")
                    continue
                try:
                    data = json.loads(part)
                except (ValueError, RecursionError) as e:
                    self.report(path, f"bad JSON{f' on line {n}' if n else ''}, not loaded: {e}")
                    continue
                for item in (data if not n and isinstance(data, list) else [data]):
                    if isinstance(item, dict):
                        yield path, item
                    else:
                        self.report(path, f"an entry{f' on line {n}' if n else ''} is not an object, not loaded")

    def base(self, path, item, id_key):
        """Shared fields of a card, article or storyline."""
        rids = item.get("record_ids")
        rids = [str(r).strip() for r in rids] if isinstance(rids, list) else []
        if not item.get(id_key):
            self.report(path, f"item without {id_key}")
        status = item.get("source_status")
        if status not in ("checked", "unchecked"):
            self.report(path, f"{item.get(id_key)}: source_status missing or wrong, stored as unchecked")
            status = "unchecked"
        hashes = item.get("source_hash") if isinstance(item.get("source_hash"), dict) else {}
        return rids, hashes, dict(source_file=rel(path), source_status=status)

    def dicts(self, path, owner, value, what):
        if not isinstance(value, list):
            self.report(path, f"{owner}: no list of {what}")
            return []
        good = [v for v in value if isinstance(v, dict)]
        if len(good) != len(value):
            self.report(path, f"{owner}: {len(value) - len(good)} of its {what} not loaded, not an object")
        return good

    def load_content(self):
        cards, choices, articles, stories, chapters = [], [], [], [], []
        for product, key, out in (("event-cards", "card_id", cards), ("articles", "article_id", articles)):
            for path, it in self.items(product):
                rids, hashes, tail = self.base(path, it, key)
                if len(rids) != 1:
                    self.report(path, f"{it.get(key)}: has {len(rids)} record_ids, needs 1")
                rid = rids[0] if rids else None
                out.append({**it, "event_date": it.get("date"), "record_id": rid, "source_hash": hashes.get(rid), **tail})
                if product != "event-cards":
                    continue
                for n, ch in enumerate(self.dicts(path, it.get(key), it.get("choices"), "choices"), 1):
                    eff = ch.get("effects") if isinstance(ch.get("effects"), dict) else {}
                    row = {k: whole(eff.get(k, 0 if k in ("rivals", "public") else None))
                           for k in ("money", "workers", "track", "rivals", "public")}
                    if None in row.values():
                        self.report(path, f"{it.get(key)}: choice {n} has a missing or non-whole effect")
                    choices.append({"card_id": it.get(key), "choice_no": n, "label": ch.get("label"),
                                    "result": ch.get("result"), **row, **tail})
        for path, it in self.items("storylines"):
            rids, hashes, tail = self.base(path, it, "storyline_id")
            stories.append({**it, "record_ids": rids, "source_hash": hashes, **tail})
            for n, ch in enumerate(self.dicts(path, it.get("storyline_id"), it.get("chapters"), "chapters"), 1):
                chapters.append({**ch, "storyline_id": it.get("storyline_id"),
                                 "chapter_order": whole(ch.get("order")) or n, **tail})
        for name, cols, rows in (("cards", CARD_COLS, cards), ("card_choices", CHOICE_COLS, choices),
                                 ("articles", ARTICLE_COLS, articles), ("storylines", STORY_COLS, stories),
                                 ("storyline_chapters", CHAPTER_COLS, chapters)):
            self.tables[name] = (cols, rows)

    def load_findings(self):
        self.tables["findings"] = (list(FINDING_COLS), [])
        for path in sorted(glob.glob(os.path.join(gc.GC, "stress-test", "findings", "*.csv"))):
            unit = os.path.splitext(os.path.basename(path))[0]
            self.add_csv("findings", path, None, self.status(gc.NEWS, unit))

    # ---- writing ----
    def write(self):
        for table, (cols, rows) in sorted(self.tables.items()):
            tail = [c for c in TAIL if c in cols or c != "batch"]
            cols = [c for c in cols if c not in tail] + tail
            if table == "railroad_news_events" and "batch" not in cols:
                cols.append("batch")
            ints = ("choice_no", "chapter_order", "money", "workers", "track", "rivals", "public")
            kinds = {c: "integer" for c in ints} if table in ("card_choices", "storyline_chapters") else {}
            kinds.update({"sensitive": "integer", "new_writing": "integer"})
            self.con.execute(f'create table "{table}" (' + ", ".join(f'"{c}" {kinds.get(c, "text")}' for c in cols) + ")")
            self.con.executemany(f'insert into "{table}" values ({",".join("?" * len(cols))})',
                                 ([text_of(r.get(c)) for c in cols] for r in rows))
            for c in cols:
                if c == "id" or c.endswith("_id") or c == "event_date":
                    self.con.execute(f'create index "ix_{table}_{c}" on "{table}" ("{c}")')
        self.con.execute("create table load_problems (source_file text, problem text)")
        self.con.executemany("insert into load_problems values (?,?)", self.problems)
        self.con.execute(playable_sql("railroad_news_index_locations" in self.tables))


def build(out=DEFAULT_OUT):
    """Write the database to out. Returns ({table: rows}, [(file, problem)])."""
    out = os.path.abspath(out)
    if os.path.isdir(out):
        raise OSError(f"{out} is a folder")
    if os.path.exists(out) and os.path.getsize(out):
        with open(out, "rb") as f:
            if f.read(15) != b"SQLite format 3":
                raise OSError(f"{out} exists and is not a SQLite database; not overwriting it")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = f"{out}.{os.getpid()}.building.db"
    try:
        con = sqlite3.connect(tmp)
        try:
            b = Builder(con)
            b.load_sources()
            b.load_extras()
            b.load_content()
            b.load_findings()
            b.write()
            con.commit()
            counts = {t: con.execute(f'select count(*) from "{t}"').fetchone()[0]
                      for t, in con.execute("select name from sqlite_master where type in ('table','view') order by name")}
        finally:
            con.close()
        os.replace(tmp, out)        # an earlier database survives a failed build
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    return counts, b.problems


def main():
    if len(sys.argv) > 2 or sys.argv[1:] in (["-h"], ["--help"]):
        print(__doc__)
        return 0 if len(sys.argv) == 2 else 2
    out = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUT
    try:
        counts, problems = build(out)
    except (OSError, sqlite3.Error) as e:
        print(f"FAILED: {e}")
        return 1
    for name, n in counts.items():
        print(f"{n:7}  {name}")
    for path, text in problems:
        print(f"PROBLEM  {path}: {text}")
    print(f"Wrote {out} ({len(problems)} loading problems)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
