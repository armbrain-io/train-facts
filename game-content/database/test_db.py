"""Test build_db.py on a copy of this repository and on a small broken one.
Usage: python3 game-content/database/test_db.py

Fails if the build is wrong or if game content points at a record that does not exist.
Other faults in the research data are printed as DATA WARNING lines and do not fail."""
import contextlib, csv, datetime, glob, io, json, os, re, shutil, sqlite3, sys, tempfile, unittest

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_db, search
gc = build_db.gc
REAL_ROOT = gc.ROOT
GAME_TABLES = ("cards", "card_choices", "articles", "storylines", "storyline_chapters", "findings")
MAIN_IDS = {"railroad_news_reports": "report_id", "people_and_rivals_deals": "deal_id",
            "railroad_towns_routes": "route_id", "findings": "finding_id", "railroad_news_pictures_found": "picture_id",
            "engines_and_cars_index": "id", "cards": "card_id", "articles": "article_id", "storylines": "storyline_id"}
warnings = []


MONEY_TABLES = tuple("money_and_cargo_" + k for k in ("accounts", "costs", "fares", "rates", "shipments", "wages"))


def set_root(root):
    gc.ROOT, gc.GC, gc.NEWS = root, os.path.join(root, "game-content"), os.path.join(root, "railroad-news")


def good_date(text):
    """YYYY, YYYY-MM or YYYY-MM-DD, and a day that exists."""
    if not re.fullmatch(r"\d{4}(-\d\d(-\d\d)?)?", text or ""):
        return False
    try:
        datetime.date.fromisoformat((text + "-01-01")[:10])
        return True
    except ValueError:
        return False


def write(root, path, text):
    full = os.path.join(root, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "wb") as f:
        f.write(text if isinstance(text, bytes) else text.encode())


class Base(unittest.TestCase):
    @classmethod
    def start(cls, root):
        set_root(root)
        cls.addClassCleanup(set_root, REAL_ROOT)
        cls.root = root
        cls.db = os.path.join(root, "out", "test.db")
        cls.counts, cls.problems = build_db.build(cls.db)
        cls.con = sqlite3.connect(cls.db)
        cls.addClassCleanup(cls.con.close)

    def q(self, sql, *args):
        return self.con.execute(sql, args).fetchall()

    def columns(self, table):
        return [r[1] for r in self.q(f'pragma table_info("{table}")')]


class RealData(Base):
    """A copy, so that files other people add meanwhile cannot upset the counts."""
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        ignore = shutil.ignore_patterns("__pycache__", "*.db", "*.pyc")
        for name in build_db.FOLDERS + ("game-content",):
            if os.path.isdir(os.path.join(REAL_ROOT, name)):
                shutil.copytree(os.path.join(REAL_ROOT, name), os.path.join(tmp.name, name), ignore=ignore)
        cls.start(tmp.name)
        warnings.extend(f"{p}: {t}" for p, t in cls.problems)

    def warn(self, label, found):
        if found:
            show = "; ".join(str(x) for x in found[:5]) + (f"; and {len(found) - 5} more" if len(found) > 5 else "")
            warnings.append(f"{label} ({len(found)}): {show}")

    def data_tables(self):
        return [t for t in self.counts if t not in ("playable", "load_problems")]

    def test_tables_exist(self):
        for t in GAME_TABLES + MONEY_TABLES + ("railroad_news_events", "load_problems", "playable"):
            self.assertIn(t, self.counts)
        for t in self.data_tables():
            self.assertTrue({"source_file", "source_status"} <= set(self.columns(t)), t)

    def test_csv_row_counts(self):
        paths = [p for f in build_db.FOLDERS for p in glob.glob(os.path.join(self.root, f, "batch-*.csv"))
                 + glob.glob(os.path.join(self.root, f, "station-research", "batch-*.csv"))]
        paths += glob.glob(os.path.join(self.root, "game-content/stress-test/findings/*.csv"))
        paths += [os.path.join(self.root, p) for p in build_db.EXTRAS]
        got = {}
        for t in self.data_tables():
            for f, n in self.q(f'select source_file, count(*) from "{t}" group by 1'):
                got[f] = got.get(f, 0) + n
        skipped = {p for p, t in self.problems if "not loaded" in t or "missing" in t}
        checked = 0
        for p in paths:
            name = os.path.relpath(p, self.root).replace(os.sep, "/")
            if name in skipped:
                continue
            with open(p, encoding="utf-8-sig", newline="") as f:
                rows = sum(1 for r in csv.reader(f) if r)
            self.assertEqual(got.get(name, 0), max(rows - 1, 0), name)
            checked += 1
        self.assertTrue(checked)

    def test_content_row_counts(self):
        for product, table in (("event-cards", "cards"), ("articles", "articles")):
            lines = 0
            for p in gc.data_files(product):
                with open(p, encoding="utf-8", errors="replace") as f:
                    lines += sum(1 for x in f.read().splitlines() if x.strip())
            if not any("not loaded" in t and f"/{product}/" in p for p, t in self.problems):
                self.assertEqual(self.counts[table], lines)

    def test_status(self):
        for t in self.data_tables():
            self.assertFalse(self.q(f'select 1 from "{t}" where source_status is null '
                                    "or source_status not in ('checked','unchecked')"), t)
        for unit in gc.units():
            want = "checked" if gc.batch_status(unit) == "done" else "unchecked"
            self.assertEqual(self.q("select distinct source_status from railroad_news_events where batch=?", unit), [(want,)])

    def test_locations_name_real_records(self):
        self.assertIn("railroad_news_index_locations", self.counts)
        real = {r[0] for r in self.q("select id from railroad_news_events")}
        ids = [r[0] for r in self.q("select record_id from railroad_news_index_locations")]
        self.assertTrue(ids)
        self.assertFalse([i for i in ids if i not in real])
        bad = []
        for rid, lat, lon in self.q(
                "select record_id, latitude, longitude from railroad_news_index_locations"):
            if lat is None and lon is None:
                continue
            try:
                la, lo = float(lat), float(lon)
            except (TypeError, ValueError):
                bad.append(rid)
                continue
            if lat is None or lon is None or not (-90 <= la <= 90 and -180 <= lo <= 180):
                bad.append(rid)
        self.assertFalse(bad)

    def test_playable(self):
        self.assertEqual(self.counts["playable"], self.q("select count(id) from railroad_news_events")[0][0])
        for kind in ("card", "article"):
            self.assertGreaterEqual(
                self.q(f"select count({kind}_id) from playable")[0][0],
                self.q(f"select count(distinct record_id) from {kind}s "
                       "where record_id in (select id from railroad_news_events)")[0][0])

    def test_content_points_at_real_records(self):
        real = {r[0] for r in self.q("select id from railroad_news_events")}
        broken = []
        for t, key in (("cards", "card_id"), ("articles", "article_id"), ("storyline_chapters", "storyline_id")):
            broken += [f"{f}: {i} -> {r}" for i, r, f in
                       self.q(f"select {key}, record_id, source_file from {t}") if r not in real]
        for sid, ids, f in self.q("select storyline_id, record_ids, source_file from storylines"):
            broken += [f"{f}: {sid} -> {r}" for r in json.loads(ids or "[null]") if r not in real]
        self.assertFalse(broken, "game content points at records that do not exist:\n" + "\n".join(broken))
        cards = {r[0] for r in self.q("select card_id from cards")}
        self.warn("storyline chapters whose card is not written yet",
                  [f"{s} {c}" for s, c in self.q("select storyline_id, card_id from storyline_chapters") if c not in cards])

    # ---- data warnings only ----
    def test_ids(self):
        for t in self.data_tables():
            key = MAIN_IDS.get(t)
            if not key and "_index_" not in t:
                key = ("picture_id" if t.endswith("_pictures") else "photo_id" if t.endswith("_photos") else
                       "id" if t.endswith(("_events", "_people", "_companies")) else None)
            if key and key in self.columns(t):
                self.warn(f"{t}: repeated {key}", [f"{i} in {files}" for i, files in self.q(
                    f'select "{key}", group_concat(source_file, \' and \') from "{t}" where "{key}" is not null '
                    'group by 1 having count(*) > 1')])
                self.warn(f"{t}: no {key}", [r[0] for r in self.q(f'select source_file from "{t}" where "{key}" is null')])

    def test_dates(self):
        for t, key, col in (("railroad_news_events", "id", "event_date"), ("railroad_news_reports", "report_id", "print_date"),
                            ("cards", "card_id", "event_date"), ("articles", "article_id", "issue_date")):
            if t not in self.counts or col not in self.columns(t):
                continue
            rows = self.q(f'select "{key}", "{col}" from "{t}"')
            self.warn(f"{t}: {col} empty", [i for i, d in rows if not d])
            self.warn(f"{t}: {col} not a real YYYY-MM-DD date", [f"{i} {d!r}" for i, d in rows if d and not good_date(d)])
        size = {"year": 4, "month": 7, "day": 10}
        self.warn("railroad_news_events: date_precision does not fit event_date", [
            f"{i} {d} ({p})" for i, d, p in self.q("select id, event_date, date_precision from railroad_news_events")
            if d and good_date(d) and size.get(p) != len(d)])

    def test_side_rows_have_a_record(self):
        parents = {"railroad_towns_station_research": ("railroad_towns_station_research_events",),
                   "railroad_news": ("railroad_news_events",), "engines_and_cars": ("engines_and_cars_events",),
                   "people_and_rivals": ("people_and_rivals_people", "people_and_rivals_companies", "people_and_rivals_deals"),
                   "railroad_towns": ("railroad_towns_events", "railroad_towns_routes"),
                   "money_and_cargo": MONEY_TABLES}
        for t in self.data_tables():
            group = next((g for g in parents if t.startswith(g + "_")), None)
            key = next((c for c in ("id", "id_or_deal_id") if c in self.columns(t)), None)
            if not group or not key or t in parents[group] or "batch" not in self.columns(t) or "_index" in t:
                continue
            if t.endswith("_check"):        # may rightly name a record that the checker removed
                continue
            real = set()
            for p in parents[group]:
                if p in self.counts:
                    col = next(c for c in ("id", "deal_id", "route_id") if c in self.columns(p))
                    real |= set(self.q(f'select batch, "{col}" from "{p}"'))
            rows = self.q(f'select distinct batch, "{key}", source_file from "{t}"')
            self.warn(f"{t}: rows about an id not in that batch",
                      [f"{i} in {f}" for b, i, f in rows if (b, i) not in real])

    def test_stale(self):
        for kind in ("card", "article"):
            self.warn(f"{kind}s written before their record changed",
                      [r[0] for r in self.q(f"select {kind}_id from playable where {kind}_stale")])


HEAD = "id,event_date,railroad,summary\n"


class BrokenData(Base):
    """A made-up repository with every fault we expect to meet."""
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        r = tmp.name
        write(r, "railroad-news/batch-01.csv",
              HEAD + '01-001,1852-12-24,"A, B",ok\n01-002,1853\n01-003,1854,C,ok,extra,more\n')
        write(r, "railroad-news/batch-02.csv", "")
        write(r, "railroad-news/batch-03.csv", b"id,summary\n03-001,\xff\xfe\n")
        write(r, "railroad-news/batch-04.csv", HEAD)
        write(r, "railroad-news/batch-001.csv", "ID,Old Value,source_file\n001-001,x,mine\n")
        write(r, "railroad-news/batch-05 copy.csv", HEAD)
        write(r, "railroad-news/progress/batch-01.csv", "status\nworking\ndone\n")
        write(r, "railroad-news/templates/batch-09.csv", HEAD + "09-001,1900,T,template\n")
        write(r, "engines-and-cars/batch-01.csv", "id,name\nE1,Planet\n")
        write(r, "engines-and-cars/progress/batch-01.csv", "status\nchecking\n")
        write(r, "railroad-towns/station-research/batch-01.csv", "id,town\nS1,Bath\n")
        write(r, "railroad-towns/station-research/progress.csv", "batch,status\n01,done\n")
        rec = gc.read_csv(os.path.join(r, "railroad-news/batch-01.csv"))[0]
        card = {"card_id": "EC-01-001", "record_ids": ["01-001"], "source_status": "checked", "date": "1852-12-24",
                "source_hash": {"01-001": gc.row_hash(rec)}, "title": "T", "sensitive": False,
                "choices": [{"label": "a", "effects": {"money": 1, "workers": -1, "track": 0}, "result": "r"},
                            {"label": "b", "effects": {"money": "lots"}}, "junk"]}
        write(r, "game-content/event-cards/data/batch-01.jsonl",
              json.dumps(card) + "\n\n{bad json\n[1]\n" + json.dumps({"card_id": "EC-none"}) + "\n")
        write(r, "game-content/event-cards/data/batch-02.jsonl", b"\xff\xfe\n")
        write(r, "game-content/event-cards/data/batch-03.jsonl", json.dumps({**card, "title": "second"}) + "\n")
        write(r, "game-content/articles/data/batch-01.jsonl", json.dumps(
            {"article_id": "NA-01-001", "record_ids": ["01-001"], "source_hash": {"01-001": "old"},
             "source_status": "checked"}))
        write(r, "game-content/storylines/data/a.json", "")
        write(r, "game-content/storylines/data/b.json", json.dumps(
            [{"storyline_id": "SL-b-01", "record_ids": ["01-001"], "source_status": "checked",
              "chapters": [{"order": 1, "record_id": "01-001", "beat": "x"}]}, 5]))
        write(r, "game-content/stress-test/findings/batch-01.csv", "finding_id,record_ids,new_column\nST-1,01-001,y\n")
        cls.start(r)

    def test_loaded(self):
        want = dict(railroad_news_events=4, engines_and_cars_events=1, railroad_towns_station_research_events=1,
                    cards=3, card_choices=4, articles=1, storylines=1, storyline_chapters=1, findings=1, playable=4)
        self.assertEqual({k: self.counts.get(k) for k in want}, want)

    def test_status_needs_the_exact_batch(self):
        got = dict(self.q("select id, source_status from railroad_news_events"))
        self.assertEqual((got["01-001"], got["001-001"]), ("checked", "unchecked"))
        self.assertEqual(self.q("select source_status from engines_and_cars_events"), [("unchecked",)])
        self.assertEqual(self.q("select source_status from railroad_towns_station_research_events"), [("checked",)])

    def test_columns(self):
        self.assertEqual(self.q("select old_value, csv_source_file, source_file from railroad_news_events where id='001-001'"),
                         [("x", "mine", "railroad-news/batch-001.csv")])
        self.assertEqual(self.q("select extra_cells from railroad_news_events where id='01-003'"), [("extra,more",)])
        self.assertEqual(self.q("select new_column from findings"), [("y",)])

    def test_playable(self):
        self.assertEqual(self.q("select card_id, card_title, card_stale, article_id, article_stale from playable "
                                "where record_id='01-001'"), [("EC-01-001", "T", 0, "NA-01-001", 1)])

    def test_problems_reported(self):
        said = "\n".join(f"{p}: {t}" for p, t in self.problems)
        for part in ("batch-02.csv: missing or empty", "batch-03.csv: not loaded", "batch-01.csv: too few",
                     "batch-01.csv: too many", "batch-05 copy.csv: not loaded", "bad JSON on line 3",
                     "line 4 is not an object", "EC-none: has 0 record_ids", "batch-02.jsonl: not loaded", "a.json: empty",
                     "an entry is not an object", "missing or non-whole effect", "people-and-rivals: folder is missing"):
            self.assertIn(part, said)
        self.assertEqual(self.counts["load_problems"], len(self.problems))

    def test_output_path(self):
        write(self.root, "notes.txt", "do not lose me, I am not a database")
        with self.assertRaises(OSError):
            build_db.build(os.path.join(self.root, "notes.txt"))
        folder = os.path.join(self.root, "new", "folder")
        for _ in range(2):              # the second build replaces the first
            build_db.build(os.path.join(folder, "x.db"))
        self.assertEqual(os.listdir(folder), ["x.db"])


class WordSearch(Base):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        r = tmp.name
        write(r, "railroad-news/batch-01.csv", HEAD + "01-001,1852,Erie,Passenger fares fell\n"
              "01-002,1853,Erie,Freight only\n01-003,1854,O'Hara 100% Line,a_b\n")
        write(r, "railroad-news/progress/batch-01.csv", "status\ndone\n")
        write(r, "engines-and-cars/batch-01.csv", "id,name\nE1,Fares car for the passenger\n")
        cls.start(r)

    def ids(self, text, **options):
        return {t: [r["id"] for r in rows] for t, rows in search.search(self.con, text, **options).items()}

    def test_every_word_in_any_order_or_column(self):
        both = {"engines_and_cars_events": ["E1"], "railroad_news_events": ["01-001"]}
        self.assertEqual(self.ids("passenger fares"), both)
        self.assertEqual(self.ids("FARES passenger"), both)
        self.assertEqual(self.ids("fares Erie 1852"), {"railroad_news_events": ["01-001"]})
        self.assertEqual(self.ids("passenger zeppelin"), {})

    def test_signs_are_plain_text(self):
        only = {"railroad_news_events": ["01-003"]}
        for text in ("O'Hara line", "100% line", "a_b line"):
            self.assertEqual(self.ids(text, tables=["railroad_news_events"]), only, text)
        for text in ('fares "', "e%e fares", "f_res"):
            self.assertEqual(self.ids(text, tables=["engines_and_cars_events"]), {}, text)

    def test_folder_name_is_not_a_find(self):
        self.assertEqual(self.ids("engines passenger"), {})

    def test_options(self):
        self.assertEqual(self.ids("passenger fares", checked=True), {"railroad_news_events": ["01-001"]})
        self.assertEqual(self.ids("erie", limit=1), {"railroad_news_events": ["01-001"]})
        for bad in (dict(text="erie", tables=["nope"]), dict(text="  ")):
            with self.assertRaises(ValueError):
                self.ids(**bad)

    def test_command(self):
        def run(*args):
            with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
                return search.main(["--db", self.db, *args]), out.getvalue()
        want = "railroad_news_events\t01-001\t"
        for args in (("passenger fares", "--checked"), ("passenger", "fares", "--checked")):
            code, out = run(*args)
            self.assertEqual((code, out[:len(want)], out.count("\n")), (0, want, 1))
        self.assertEqual(run("zeppelin"), (1, ""))


class EmptyRepository(unittest.TestCase):
    def test_builds(self):
        self.addCleanup(set_root, REAL_ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            set_root(tmp)
            counts, problems = build_db.build(os.path.join(tmp, "x.db"))
        self.assertEqual(counts["playable"], 0)
        self.assertTrue(problems)


if __name__ == "__main__":
    result = unittest.main(exit=False).result
    for w in warnings:
        print("DATA WARNING", w)
    print(f"{len(warnings)} data warnings (not test failures)")
    sys.exit(not result.wasSuccessful())
