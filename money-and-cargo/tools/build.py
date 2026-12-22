"""Write one batch's CSV files from a data file kept outside the repo.

Usage: python3 money-and-cargo/tools/build.py /path/to/batch_data.py
The data file sets BATCH (int), SOURCES {key: (link, source_type)}, TABLES {key: (source, context_quote)},
RECORDS [(type, table, row_quote, {field: value})] and NOTES [dict].
"""
import csv, glob, os, runpy, sys, datetime, zoneinfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = {
 "rates": "id,country,railroad,year,cargo,from_place,to_place,distance,amount,currency,per_unit,rate_kind,summary",
 "fares": "id,country,railroad,year,class,from_place,to_place,distance,amount,currency,per_unit,summary",
 "wages": "id,country,railroad,year,job,amount,currency,per_unit,hours_worked,extras,who_it_covers,summary",
 "costs": "id,country,railroad,year,kind,item,amount,currency,per_unit,summary",
 "accounts": "id,country,railroad,year,fiscal_year_end,revenue,freight_revenue,passenger_revenue,operating_cost,net_result,currency,passengers_carried,freight_carried,route_length,summary",
 "shipments": "id,country,railroad,year,season,cargo,quantity,unit,from_place,to_place,revenue,currency,summary",
}
PREFIX = {"rates":"RATE","fares":"FARE","wages":"WAGE","costs":"COST","accounts":"ACCT","shipments":"SHIP"}
KEYS = {"rates":["country","railroad","year","cargo","from_place","to_place","rate_kind","per_unit"],
        "fares":["country","railroad","year","class","from_place","to_place","per_unit"],
        "wages":["country","railroad","year","job","per_unit"],
        "costs":["country","railroad","year","item","per_unit"],
        "accounts":["country","railroad","year"],
        "shipments":["country","railroad","year","season","cargo","from_place","to_place"]}
NOTE_COLS = "country,decade,what_drove_prices,seasonal_swings,shocks,what_in_a_game_this_could_become,ids_used,confidence".split(",")
FACT_COLS = "id,field,value,unit,year,source_link,source_type,exact_quote,english_translation".split(",")

def write(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def converted(kind, r):
    """Metric versions, only where the source unit is unambiguous."""
    out = []
    if r.get("distance"):
        out.append(("distance_converted", f"{float(r['distance'])*1.609344:.1f}", "kilometers"))
    a, cur, per = r.get("amount"), r.get("currency"), r.get("per_unit")
    if a:
        usd = float(a)/100 if cur == "US cents" else float(a)
        if per == "other: 100 pounds":
            out.append(("amount_converted", f"{usd*1000/45.359237:.2f}", "US dollars per tonne"))
        elif per == "other: long ton (2,240 pounds)":
            out.append(("amount_converted", f"{usd/1.0160469088:.3f}", "US dollars per tonne"))
        elif per == "mile":
            out.append(("amount_converted", f"{float(a)/1.609344:.3f}", f"{cur} per kilometer"))
    return out

def main():
    d = runpy.run_path(sys.argv[1])
    n = d["BATCH"]
    tag = f"batch-{n:03d}"
    seen = {}
    for kind, keys in KEYS.items():
        for p in glob.glob(os.path.join(ROOT, f"batch-*-{kind}.csv")):
            if os.path.basename(p).startswith(tag + "-"):
                continue
            for r in csv.DictReader(open(p, encoding="utf-8")):
                seen[(kind,) + tuple(r[k].lower() for k in keys)] = r["id"]
    out = {k: [] for k in COLS}
    facts, problems = [], []
    for kind, table, row_quote, fields in d["RECORDS"]:
        cols = COLS[kind].split(",")
        src_key, ctx = d["TABLES"][table]
        link, stype = d["SOURCES"][src_key]
        rid = f"{PREFIX[kind]}-{n:03d}-{len(out[kind])+1:03d}"
        bad = set(fields) - set(cols)
        if bad:
            problems.append(f"{rid}: unknown fields {bad}")
        r = {c: str(fields.get(c, "")) for c in cols}
        r["id"] = rid
        key = (kind,) + tuple(r[k].lower() for k in KEYS[kind])
        if key in seen:
            problems.append(f"{rid}: repeats {seen[key]}")
        seen[key] = rid
        for q in (ctx, row_quote):
            if len(q.split()) >= 40:
                problems.append(f"{rid}: quote of {len(q.split())} words: {q[:60]}")
        out[kind].append(r)
        unit_for = {"amount": f"{r.get('currency','')} per {r.get('per_unit','')}", "distance": "miles"}
        for c in cols:
            if c in ("id", "summary") or r[c] == "":
                continue
            facts.append({"id": rid, "field": c, "value": r[c], "unit": unit_for.get(c, ""), "year": r["year"],
                          "source_link": link, "source_type": stype,
                          "exact_quote": row_quote if c in ("amount", "year") else ctx, "english_translation": ""})
        for field, value, unit in converted(kind, r):
            facts.append({"id": rid, "field": field, "value": value, "unit": unit, "year": r["year"],
                          "source_link": link, "source_type": "converted", "exact_quote": row_quote, "english_translation": ""})
    ids = {r["id"] for rows in out.values() for r in rows}
    for note in d["NOTES"]:
        for i in note["ids_used"].split():
            if i not in ids:
                problems.append(f"note cites missing {i}")
    if problems:
        sys.exit("\n".join(problems))
    for kind, rows in out.items():
        write(os.path.join(ROOT, f"{tag}-{kind}.csv"), COLS[kind].split(","), rows)
    write(os.path.join(ROOT, f"{tag}-facts.csv"), FACT_COLS, facts)
    write(os.path.join(ROOT, f"{tag}-game-notes.csv"), NOTE_COLS, d["NOTES"])
    print({k: len(v) for k, v in out.items()}, "facts", len(facts), "total", len(ids))

if __name__ == "__main__":
    main()
