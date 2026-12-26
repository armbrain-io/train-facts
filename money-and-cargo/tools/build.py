"""Write one batch's CSV files from a data file kept outside the repo.

Usage: python3 money-and-cargo/tools/build.py /path/to/batch_data.py
The data file sets BATCH (int), SOURCES {key: (link, source_type)}, TABLES {key: (source, context_quote)},
RECORDS [(type, table, row_quote, {field: value, "_q": {field: quote}})] and NOTES [dict].
Each quote must be copied word for word. For year, amount, distance and for names (railroad, cargo, places,
job, class, item) the quote used has to contain the value; give a per-field quote in "_q" when the row and
table quotes do not. "_dunit": "kilometers" for distances in a metric source. Amounts are always plain numerals; where the page prints them as words or non-Latin numerals, set
"_words": True and give the quote in "_q". "_l": {field: link} cites another page (such as the facing page) for one field.
Money, unit and per-unit quotes must also show the money or unit (heading words are fine). Once a batch is checked, do not rebuild it from its old data file.
"""
import csv, glob, os, re, runpy, sys, datetime, zoneinfo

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
KEYS = {"rates":["country","railroad","year","cargo","from_place","to_place","distance","rate_kind","per_unit"],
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

def converted(kind, r, dunit="miles"):
    """Metric versions, only where the source unit is unambiguous."""
    out = []
    if r.get("distance") and dunit == "miles":
        try:
            out.append(("distance_converted", f"{float(r['distance'].replace(',', ''))*1.609344:.1f}", "kilometers"))
        except ValueError:
            pass
    a, cur, per = r.get("amount"), r.get("currency"), r.get("per_unit")
    if a:
        try:
            c100 = cur in ("US cents", "Canadian cents")
            usd = float(a.replace(",", ""))/100 if c100 else float(a.replace(",", ""))
            big = cur.replace("cents", "dollars") if c100 else cur
        except ValueError:
            return out
        if per == "other: 100 pounds":
            out.append(("amount_converted", f"{usd*1000/45.359237:.2f}", f"{big} per tonne"))
        elif per == "other: long ton (2,240 pounds)":
            out.append(("amount_converted", f"{usd/1.0160469088:.3f}", f"{big} per tonne"))
        elif per == "mile":
            out.append(("amount_converted", format(float(f"{float(a)/1.609344:.4g}"), ".12g"), f"{cur} per kilometer"))
    return out

MONEY_MARKS = ("piaster","pi. g","¢","schekel","shekel","lw ","din ","ƒ","kronor","kr.","groszy","paras","fen","yuan","sapèq","sap.","dpf","pfennig","(won","p.t.","escudo","s/.","van f ","DM","Rpf/Pf","Kr:","₩","원","Rpf","marek","mk.","pengő","forint","korona","cruzeiro","латах","лата","baht","riel","dong","million won","billion won","won per","kr)","rouble","rb billion","dram","€","euro","× f","f 0,","руб","коп","rbl","ruble","kop","$","£","¥","元","yuan","rmb","thlr","thaler","sgr","silbergr","sg.","pfennig","pf.","pfg","fl.","gulden","kr.","xr.","kreuzer","mk","lire","fr.","peseta","réis","$","piastre","krone","öre","penni","cent","dollar","rs","rupee","anna","pie","penc","shilling","s.","d.","franc","mark","yen","sen","rin","円","銭","lira","peso","rouble","ruble","florin","crown","kreuz","gulden","real","reis","tael") + ("rand","l. e.","l.e.","/-","mill","₱"," tl","øre","sek","schilling","eur","groschen","paise","paisa","₹","crore","lakh","rb.","cop.","r. k.","р.","zł","kč"," p ","rial","fils","mils","prutot","prutah","dinar","£p","£e","£t","toman","kran","lei","leva","drachma","dr.","dinars","centime","taka","(tk","libra","sucre","dólar","colon","colón","córdoba","quetzal"," fen","tael","lempira","zaire","cfaf","cedi")

CHECKED = ("year","amount","distance","railroad","cargo","from_place","to_place","job","class","item","quantity","revenue",
           "freight_revenue","passenger_revenue","operating_cost","net_result","passengers_carried","freight_carried","route_length","hours_worked")
NUMERIC = ("year","amount","distance","quantity","revenue","freight_revenue","passenger_revenue","operating_cost","net_result",
           "passengers_carried","freight_carried","route_length","hours_worked")

def holds(quote, field, value):
    q, v = (x.lower().replace("\u2013", "-").replace("\u2014", "-").replace("\u00b7", ".") for x in (quote, value))
    if field in NUMERIC:
        first = v.split()[0].replace(",", "") if field != "amount" else v.replace(",", "")
        return re.sub(r"[\s,.]", "", first) in re.sub(r"[\s,.]", "", q) or v in q or first in q.replace(",", "") or first in q.replace(",", ".") or first.replace(".", "") in q.replace(" ", "").replace(".", "")
    words = [w.strip(".,()") for w in v.split() if len(w.strip(".,()")) > 3] or [v]
    return any(w in q for w in words)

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
        own = fields.get("_q", {})
        bad = set(fields) - set(cols) - {"_q", "_l", "_words", "_dunit"}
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
        unit_for = {"amount": " per ".join(x for x in (r.get('currency',''), r.get('per_unit','')) if x), "distance": fields.get("_dunit", "miles")}
        for c in cols:
            if c in ("id", "summary") or r[c] == "":
                continue
            choices = [own[c]] if c in own else ([row_quote, ctx] if c in ("amount", "year", "distance") else [ctx, row_quote])
            if c == "currency" and c not in own:
                choices = sorted([row_quote, ctx], key=lambda q: not any(m in q.lower() for m in MONEY_MARKS))
            quote = next((q for q in choices if c not in CHECKED or holds(q, c, r[c]) or (c in own and fields.get("_words"))), None)
            if quote is None:
                problems.append(f"{rid}: no quote holds {c}={r[c]}")
                continue
            if len(quote.split()) >= 40:
                problems.append(f"{rid}: {c} quote too long")
            if c == "currency" and not re.search(r"\d\s?p\b|\bR\s?\d", ctx + " " + row_quote + " " + quote) and not any(m.lower() in (ctx + " " + row_quote + " " + quote).lower() for m in MONEY_MARKS):
                problems.append(f"{rid}: quotes do not show the currency {r[c]}")
            flink = fields.get("_l", {}).get(c, link)
            # a borrowed quote takes the label of the document its link names, not the table's main source
            ftype = stype if flink == link else next((t for l, t in d["SOURCES"].values() if l == flink),
                next((t for l, t in d["SOURCES"].values() if l.split("#")[0] == flink.split("#")[0]), stype))
            facts.append({"id": rid, "field": c, "value": r[c], "unit": unit_for.get(c, ""), "year": r["year"],
                          "source_link": flink, "source_type": ftype, "exact_quote": quote,
                          "english_translation": own.get("english_" + c, own.get("english", ""))})
        for field, value, unit in converted(kind, r, fields.get("_dunit", "miles")):
            facts.append({"id": rid, "field": field, "value": value, "unit": unit, "year": r["year"],
                          "source_link": fields.get("_l", {}).get(c, link), "source_type": "converted", "exact_quote": row_quote, "english_translation": ""})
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
