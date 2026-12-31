"""Find rows by plain words in the game database. Build it first with build_db.py.

Usage: python3 game-content/database/search.py [options] word [word ...]
  --table NAME   look only in this table (may be given more than once)
  --checked      only rows whose source_status is 'checked'
  --limit N      rows to show from each table (default 10)
  --db PATH      the database (default: train_facts.db beside this file)

A row is found when every word is somewhere in it, in any order and any column
except source_file (a folder name such as money-and-cargo is not what the row says). Capital letters do not matter (A to Z).
Prints table, id and the text of the row. Exit code 0: found, 1: nothing found, 2: wrong use."""
import argparse, os, pathlib, sqlite3, sys

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "train_facts.db")


def quoted(name):
    return '"' + name.replace('"', '""') + '"'


def search(con, text, tables=None, checked=False, limit=10):
    """Return {table: [row as a dict without empty cells]} for the tables with a row that holds every word."""
    words = text.split()
    if not words:
        raise ValueError("give at least one word")
    known = [r[0] for r in con.execute("select name from sqlite_master where type='table' order by name")]
    for t in tables or ():
        if t not in known:
            raise ValueError(f"no table named {t}")
    like = ["%" + w.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%" for w in words]
    found = {}
    for t in tables or known:
        columns = [r[1] for r in con.execute(f"pragma table_info({quoted(t)})")]
        if checked and "source_status" not in columns:
            continue
        row_text = " || ' ' || ".join(f"coalesce({quoted(c)}, '')" for c in columns if c != "source_file")
        where = " and ".join([f"({row_text}) like ? escape '\\'"] * len(like))
        if checked:
            where += " and source_status = 'checked'"
        rows = con.execute(f"select * from {quoted(t)} where {where} limit ?", like + [limit]).fetchall()
        if rows:
            found[t] = [{c: v for c, v in zip(columns, r) if v is not None} for r in rows]
    return found


def main(args=None):
    p = argparse.ArgumentParser(description="Find rows by plain words in the game database.")
    p.add_argument("word", nargs="+")
    p.add_argument("--table", action="append")
    p.add_argument("--checked", action="store_true")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--db", default=DB)
    a = p.parse_args(args)
    if not os.path.isfile(a.db):
        p.error(f"{a.db} is not there: run build_db.py first")
    con = sqlite3.connect(pathlib.Path(os.path.abspath(a.db)).as_uri() + "?mode=ro", uri=True)
    try:
        found = search(con, " ".join(a.word), a.table, a.checked, a.limit)
    except ValueError as e:
        p.error(str(e))
    finally:
        con.close()
    for table, rows in found.items():
        for row in rows:
            first = next(iter(row.values()), "")
            rest = " | ".join(f"{c}: {v}" for c, v in list(row.items())[1:])
            print(f"{table}\t{first}\t{' '.join(rest.split())}")
    if not found:
        print("no rows hold all of these words", file=sys.stderr)
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())
