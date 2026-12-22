"""Automatic stress test. Reads the source folders, never changes them, opens no web page.
Writes stress-test/findings/auto.csv and stress-test/REPORT.md.
Usage: python3 game-content/tools/stress_test.py"""
import calendar, csv, datetime, glob, hashlib, os, re
from collections import Counter, defaultdict
import gclib as gc

OUT = os.path.join(gc.GC, "stress-test")
HEADER = ["finding_id", "record_ids", "check", "severity", "field", "problem", "evidence", "suggested_fix"]
RANK = {"high": 0, "medium": 1, "low": 2}
# Most serious kinds first; used only to order the "20 most serious" list.
WEIGHT = ["reading-pass", "event-date-conflict", "impossible-date", "report-before-event", "weekday-mismatch",
          "killed-conflict", "casualty-mismatch", "bad-coordinates", "lifespan-order", "unknown-id", "duplicate-id",
          "no-facts", "first-reported-text", "disagreement-not-stated", "likely-duplicate", "missing-date",
          "missing-country", "not-the-first-report", "late-first-report", "unsupported-number"]
TODAY = datetime.date.today()
found = {}


def add(ids, check, severity, field, problem, evidence, fix):
    ids = ";".join(ids) if isinstance(ids, (list, tuple)) else ids
    fid = "AUTO-" + hashlib.sha1(f"{ids}|{check}|{field}|{problem}".encode()).hexdigest()[:8]
    found[fid] = dict(zip(HEADER, [fid, ids, check, severity, field, problem, " ".join(evidence.split())[:400], fix]))


# ---------- helpers ----------
MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_name) if m}
MONTHS.update({m.lower(): i for i, m in enumerate(calendar.month_abbr) if m})
MONTHS["sept"] = 9
MON = "(" + "|".join(sorted(MONTHS, key=len, reverse=True)) + r")\b\.?"
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen "
         "fourteen fifteen sixteen seventeen eighteen nineteen".split())}
UNITS.update({w: 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)})
UNITS.update(dozen=12, score=20)
BIG = {"hundred": 100, "thousand": 1000, "million": 10**6, "millions": 10**6, "billion": 10**9, "lakh": 10**5, "lakhs": 10**5, "crore": 10**7}


def to_date(y, m, d):
    try:
        return datetime.date(int(y), int(m), int(d))
    except ValueError:
        return None


def span(s):
    """ISO date, month or year -> (first day, last day); None if malformed or impossible."""
    m = re.fullmatch(r"(\d{4})(?:-(\d\d)(?:-(\d\d))?)?", (s or "").strip())
    if not m:
        return None
    y, mo, d = m.groups()
    if d:
        x = to_date(y, mo, d)
        return (x, x) if x else None
    if mo:
        if not 1 <= int(mo) <= 12:
            return None
        return to_date(y, mo, 1), to_date(y, mo, calendar.monthrange(int(y), int(mo))[1])
    return (to_date(y, 1, 1), to_date(y, 12, 31)) if int(y) else None


def dates_in(text):
    """Every full date written in free text -> [(as written, date or None if impossible)]."""
    out, t = [], text or ""
    for m in re.finditer(r"(?<![\d/])(\d{4})-(\d\d)-(\d\d)(?!\d)", t):
        out.append((m.group(), to_date(*m.groups())))
    for m in re.finditer(r"\b(\d{1,2})(?:st|nd|rd|th)? " + MON + r",? (\d{4})\b", t, re.I):
        out.append((m.group(), to_date(m.group(3), MONTHS[m.group(2).lower()], m.group(1))))
    for m in re.finditer(r"\b" + MON + r" (\d{1,2})(?:st|nd|rd|th)?,? (\d{4})\b", t, re.I):
        out.append((m.group(), to_date(m.group(3), MONTHS[m.group(1).lower()], m.group(2))))
    return out


def numbers(text):
    """{value: as written} for digits and English number words."""
    out, t = {}, (text or "").replace("\u2019", "'")
    for m in re.finditer(r"(\d+(?:,\d{2,3})*,\d{3}(?!\d)|\d+(?: \d{3})+(?!\d)|\d+)(\.\d+)?(?:\s*(hundred|thousand|millions?|billion|lakhs?|crore)\b)?", t, re.I):
        v = float(re.sub(r"[ ,]", "", m.group(1)) + (m.group(2) or ""))
        out[v] = m.group().strip()
        if m.group(3):
            out[v * BIG[m.group(3).lower()]] = m.group()
        for part in re.findall(r"\d+", m.group(1)):      # "1864, 200 men" can look like one number
            out.setdefault(float(part), None)
    cur = total = 0
    words = []

    def flush():
        nonlocal cur, total, words
        if words:
            out[float(total + cur)] = " ".join(words)
        cur = total = 0
        words = []
    prev = None
    for w in re.findall(r"[a-z]+|[^a-z\s-]", t.lower()):
        if w in UNITS and not (w == "score"):
            if words and prev in UNITS and not (UNITS[prev] >= 20 and prev != "dozen" and UNITS[w] < 10):
                if w == "dozen":
                    cur = cur * 12 - 12
                else:
                    flush()
            cur += UNITS[w]; words.append(w)
        elif w in BIG and (words or prev in ("a", "an")):
            if BIG[w] == 100:
                cur = max(cur, 1) * 100
            else:
                total += max(cur, 1) * BIG[w]; cur = 0
            words.append(w)
        elif w == "and" and prev in BIG and words:
            continue
        else:
            flush()
        prev = w
    flush()
    return out


def num_groups(text):
    """Numbers as written, one entry each (parts of a grouped number are not separate)."""
    return {v: s for v, s in numbers(text).items() if s}


STOP = set("""the a an of and to in on at by for from with was were is are be been had has have it its that this which who
near line train trains railway railroad rail road station company first new after before about into over between two one three
their his her they he she as not but out up then when while where there than more some all other left ran run would could
day night morning evening afternoon passengers passenger engine cars car people men man killed hurt injured state states united
texas county town city street north south east west opened opening made took said says told later january february march april may
june july august september october november december""".split())


def words_of(text):
    return {w for w in re.findall(r"[^\W\d_]{3,}", (text or "").lower()) if w not in STOP}


def expand_ids(text):
    """Record ids named in a decisions line, including ranges like '04-006 to 04-009'."""
    ids = set(re.findall(r"\b\d{2,3}-\d{3}\b", text))
    for a, b, c in re.findall(r"\b(\d{2,3})-(\d{3}) (?:to|through|-|\u2013) (?:\d{2,3}-)?(\d{3})\b", text):
        ids |= {f"{a}-{n:03d}" for n in range(int(b), int(c) + 1)}
    return ids


# Rough boxes: south, north, west, east. Generous on purpose.
BOXES = {
    "united states": (18, 72, -180, -65), "canada": (41, 84, -142, -52), "mexico": (14, 33, -118, -86),
    "texas": (25.5, 36.7, -107, -93), "britain": (49, 61.5, -9, 2.5), "united kingdom": (49, 61.5, -9, 2.5),
    "england": (49, 56, -7, 2.5), "scotland": (54.5, 61.5, -9, 0), "wales": (51, 54, -6, -2.5),
    "ireland": (51, 56, -11, -5), "france": (41, 51.5, -5.5, 10), "germany": (47, 56, 5.5, 23),
    "netherlands": (50.5, 54, 3, 7.5), "belgium": (49, 52, 2, 7), "spain": (27, 44, -19, 5),
    "italy": (35, 47.5, 6, 19), "austria": (46, 49.5, 9, 17.5), "hungary": (45, 49, 16, 23), "switzerland": (45, 48, 5, 11),
    "india": (6, 37, 67, 98), "pakistan": (23, 38, 60, 78), "bangladesh": (20, 27, 88, 93), "china": (17, 54, 73, 136),
    "japan": (24, 46, 122, 146), "australia": (-44, -10, 112, 160), "new zealand": (-48, -33, 165, 180),
    "south africa": (-35.5, -22, 16, 33), "egypt": (21, 32, 24, 37), "sudan": (3, 23, 21, 39), "jamaica": (17.5, 19, -79, -76),
    "brazil": (-34, 6, -74, -34), "costa rica": (8, 11.5, -86, -82), "malaya": (1, 7, 99, 105), "siam": (5, 21, 97, 106),
    "kenya": (-5, 5, 33, 42), "malaysia": (0, 8, 99, 120), "thailand": (5, 21, 97, 106)}


def degrees(s):
    s = (s or "").strip()
    try:
        return float(s)
    except ValueError:
        m = re.fullmatch(r"(\d+)\D+(\d+)\D+(\d+(?:\.\d+)?)\D+([NSEW])", s)
        if not m:
            return None
        v = int(m[1]) + int(m[2]) / 60 + float(m[3]) / 3600
        return -v if m[4] in "SW" else v


def check_coordinates(rid, row):
    a, b = (row.get("latitude") or "").strip(), (row.get("longitude") or "").strip()
    if not a and not b:
        return
    lat, lon = degrees(a), degrees(b)
    ev = f"latitude={a} longitude={b} country={row.get('country') or ''}"
    if lat is None or lon is None:
        add(rid, "bad-coordinates", "medium", "latitude/longitude", "One coordinate is missing or not readable as a number", ev, "Give both as decimal degrees")
        return
    if abs(lat) > 90 or abs(lon) > 180:
        add(rid, "bad-coordinates", "high", "latitude/longitude", "Coordinate is out of range", ev, "Recheck the source")
        return
    c = (row.get("country") or "").lower()
    for name in sorted(BOXES, key=len, reverse=True):
        if re.search(r"\b" + name + r"\b", c):
            s, n, w, e = BOXES[name]
            if not (s <= lat <= n and w <= lon <= e):
                add(rid, "bad-coordinates", "high", "latitude/longitude", f"Point is outside {name.title()}", ev, "Check for swapped values or a missing minus sign")
            break


def check_quotes(rid, rows, where):
    for r in rows:
        q = r.get("exact_quote") or ""
        n = len(q.split())
        if n > 40:
            add(rid, "long-quote", "low", f"{where}.{r.get('field') or 'exact_quote'}", f"Quote is {n} words; the limit is 40", q[:200], "Shorten the quote")


def check_future_and_bad_dates(rid, row, where, skip=()):
    for k, v in row.items():
        if k in skip or not isinstance(v, str) or "link" in k:
            continue
        for s, d in dates_in(v):
            if d is None:
                add(rid, "impossible-date", "high", f"{where}{k}", f"There is no such date: {s}", v[:200], "Recheck the source")


# ---------- railroad news ----------
def news(recs):
    files = {}
    for p in glob.glob(os.path.join(gc.NEWS, "batch-*.csv")):
        m = re.match(r"batch-(\d+)(?:-(.+))?\.csv$", os.path.basename(p))
        if m:
            files[m.group(1), m.group(2) or "main"] = gc.read_csv(p)
    ids = Counter((r.get("id") or "").strip() for (b, k), rows in files.items() if k == "main" for r in rows)
    for rid, n in ids.items():
        if not rid:
            add("(blank)", "duplicate-id", "high", "id", "Record without an id", f"{n} rows", "Give it an id")
        elif n > 1:
            add(rid, "duplicate-id", "high", "id", f"Id used {n} times", "", "Give each event its own id")
    for key in ("reports", "pictures"):
        col = "report_id" if key == "reports" else "picture_id"
        for x, n in Counter(r.get(col) for (b, k), rows in files.items() if k == key for r in rows if r.get(col)).items():
            if n > 1:
                add(x, "duplicate-id", "medium", col, f"{col} used {n} times", "", "Renumber")
    for (b, k), rows in sorted(files.items()):
        if k in ("main", "check"):
            continue
        for x, n in Counter((r.get("id") or "").strip() for r in rows).items():
            if x not in ids:
                add(x or "(blank)", "unknown-id", "high" if k == "facts" else "medium", f"{k}.id",
                    f"{n} {k} row(s) in batch-{b} point at a record that does not exist", f"batch-{b}-{k}.csv", "Fix the id or remove the rows")

    logs, no_report, lag_ok = {}, set(), set()
    for p in glob.glob(os.path.join(gc.NEWS, "decisions", "batch-*.md")):
        text = open(p, encoding="utf-8").read()
        logs[os.path.basename(p)[:-3]] = text
        for line in text.splitlines():
            if re.search(r"no (newspaper |period |contemporary )?(report|account|paper)|not opened|30 days", line, re.I):
                no_report |= expand_ids(line)
                if re.search(r"every (wreck|record|event)|all (records|events)|applies to every", line, re.I):
                    no_report |= {i for i, v in recs.items() if v["unit"] == os.path.basename(p)[:-3]
                                  and (v["row"].get("event_type") == "wreck" or "every wreck" not in line.lower())}
            if re.search(r"30 days|months? (later|after)|weeks? (later|after)|days (later|after)|earliest report|no report|reprint|only (newspaper|report|account)", line, re.I):
                lag_ok |= expand_ids(line)

    logged_missing = 0
    for rid, v in recs.items():
        row, facts, reports = v["row"], v["facts"], v["reports"]
        date, prec = (row.get("event_date") or "").strip(), (row.get("date_precision") or "").strip()
        ev = span(date)
        check_future_and_bad_dates(rid, row, "", skip=("event_date",))
        for f in facts:
            check_future_and_bad_dates(rid, {"value": f.get("value")}, f"facts.{f.get('field')}.")
        # dates
        if not date:
            add(rid, "missing-date", "medium", "event_date", "Record has no event date", f"date_precision={prec}", "Add at least the year, or leave the record out of dated content")
        elif not ev:
            add(rid, "impossible-date", "high", "event_date", f"Malformed or impossible date: {date}", "", "Use YYYY-MM-DD, YYYY-MM or YYYY")
        else:
            want = {4: "year", 7: "month", 10: "day"}[len(date)]
            if prec != want:
                add(rid, "date-precision", "medium", "date_precision", f"date_precision is '{prec}' but the date is written to the {want}", f"event_date={date}", f"Set to {want}, or change the date")
            if ev[0] > TODAY:
                add(rid, "impossible-date", "high", "event_date", "Event is in the future", date, "Recheck")
            elif ev[1].year < 1830:
                add(rid, "date-out-of-range", "low", "event_date", "Event is before 1830, the start of the dataset", date, "Confirm it belongs")
        if not (row.get("country") or "").strip():
            add(rid, "missing-country", "medium", "country", "Record has no country", f"place={row.get('place')}", "Fill it in from the source")
        if ev:
            for f in facts:
                if f.get("field") == "event_date":
                    fs = span(f.get("value"))
                    if fs and (fs[1] < ev[0] or fs[0] > ev[1]):
                        noted = rid in " ".join(logs.get(v["unit"], "").split())
                        add(rid, "event-date-conflict", "medium" if noted or any(x.get("field") == "event_date" and (x.get("value") or "").strip() == date for x in facts) else "high",
                            "event_date", f"A fact row gives {f['value']}, the record gives {date}", f.get("exact_quote") or "", "Settle which date is right and say so in the summary")
            if ev[0] == ev[1]:
                for f in facts:
                    if f.get("field") != "event_date":
                        continue
                    q = (f.get("english_translation") or f.get("exact_quote") or "").lower()
                    named = [d for d in DAYS if re.search(r"\b" + d + r"\b", q)]
                    if len(named) == 1 and named[0] != DAYS[ev[0].weekday()] and not re.search(r"\b(last|next|before|since|until|till|dated|issue|reported)\b", q):
                        add(rid, "weekday-mismatch", "medium", "event_date", f"Quote says {named[0].title()} but {date} was a {DAYS[ev[0].weekday()].title()}",
                            f.get("exact_quote") or "", "Work the date out again from the print date")
        # reports
        printed = [(span(r.get("print_date")), r) for r in reports]
        for r in reports:
            pd = (r.get("print_date") or "").strip()
            if pd and not span(pd):
                add(rid, "impossible-date", "high", "reports.print_date", f"Malformed or impossible print date: {pd}", r.get("paper") or "", "Use YYYY-MM-DD")
        printed = [(s, r) for s, r in printed if s]
        fr = row.get("first_reported") or ""
        fds = [d for _, d in dates_in(fr) if d]
        fspan = span(fr) or ((min(fds), min(fds)) if fds else None)
        if fr.strip() and not re.search(r"\d{4}", fr) and not re.search(r"date not", fr):
            add(rid, "first-reported-text", "medium", "first_reported", "first_reported holds no date; the value looks misplaced", fr, "Move the text to its own field and give the date")
        ahead = re.compile(r"\b(will (?:be|open|run|start|begin|leave)|(?:is|are|was|were) (?:to|due to|set to) (?:be|open|run|start|begin|leave)|announce\w*|advertis\w*|notice|planned|proposed|intend\w*|scheduled|beforehand)\b", re.I)
        planned = ahead.search(" ".join([row.get("summary") or "", row.get("how_it_ended") or ""]))
        logtext = " ".join(l for l in logs.get(v["unit"], "").splitlines() if rid in l)
        planned = planned or ahead.search(logtext)
        if ev:
            if fspan and fspan[1] < ev[0]:
                add(rid, "report-before-event", "low" if planned else "high", "first_reported",
                    "First report is dated before the event" + (" (text suggests an advance notice)" if planned else ""),
                    f"event_date={date}; first_reported={fr}", "Recheck both dates, or say the report was printed beforehand")
            for s, r in printed:
                if s[1] < ev[0] and not (fspan and fspan[1] < ev[0]):
                    after = any(t[1] >= ev[0] for t, _ in printed)
                    add(rid, "report-before-event", "low" if planned or after else "high", "reports.print_date",
                        "A report is dated before the event" + (" (text or later reports suggest an advance notice)" if planned or after else ""),
                        f"event_date={date}; {r.get('paper')} {r.get('print_date')}: {r.get('headline_as_printed') or ''}", "Recheck both dates")
            firsts = [s[0] for s, _ in printed] + ([fspan[0]] if fspan else [])
            if firsts:
                gap = (min(firsts) - ev[1]).days
                hedged = re.search(r"earliest report|not proven|as (quoted|cited)|date not", fr) or rid in lag_ok
                if gap > 30 and not hedged:
                    add(rid, "late-first-report", "medium" if gap > 60 else "low", "first_reported", f"Earliest report is {gap} days after the event and no note explains it",
                        f"event_date={date}; earliest={min(firsts)}", "Look for an earlier report, or log that none was found")
        if fspan and printed:
            s, r = min(printed, key=lambda x: x[0][0])
            if s[1] < fspan[0]:
                add(rid, "not-the-first-report", "medium", "first_reported", "A report row is earlier than first_reported",
                    f"first_reported={fr}; {r.get('paper')} {r.get('print_date')}", "Update first_reported")
        # completeness
        if not facts:
            add(rid, "no-facts", "high", "facts", "Record has no fact rows", row.get("summary") or "", "Add sourced facts or drop the record")
        if not reports:
            if rid in no_report:
                logged_missing += 1
            else:
                add(rid, "no-report", "low", "reports", "No newspaper report row and no note saying none was found", f"first_reported={fr}", "Add the report or log that none was found")
        # numbers
        support = " | ".join(str(x) for f in facts for k, x in f.items() if x and k in ("value", "unit", "year", "exact_quote", "english_translation"))
        support += " | " + " | ".join(str(x) for r in reports for k, x in r.items() if x and k in ("print_date", "headline_as_printed", "exact_quote", "english_translation"))
        support += " | " + " | ".join(row.get(k) or "" for k in ("event_date", "first_reported", "place", "railroad", "people_named"))
        have = set(numbers(support))
        for col in ("killed", "injured", "money"):
            text = (row.get(col) or "").strip()
            if not text:
                continue
            col_facts = [f for f in facts if (f.get("field") or "").startswith(col)]
            bad = {x: s for x, s in num_groups(text).items() if x not in have}
            if not col_facts:
                add(rid, "unsupported-number", "high" if bad else "medium", col, f"{col} is filled in but no {col} fact row exists", f"{col}={text}", "Add the sourced fact or clear the field")
                continue
            vals = [x for f in col_facts for x in num_groups(f.get("value"))]
            sums = {sum(vals)} | {a + b for i, a in enumerate(vals) for b in vals[i + 1:]}
            bad = {x: s for x, s in bad.items() if x not in sums}
            if bad:
                add(rid, "unsupported-number", "high", col, f"{col} says {', '.join(bad.values())}, which no fact row gives", f"{col}={text}; facts: " + "; ".join(f.get("value") or "" for f in col_facts), "Correct the number or add its fact")
            elif col != "money":
                mine = set(num_groups(text))
                if mine and vals and not mine & (set(vals) | sums):
                    add(rid, "casualty-mismatch", "high", col, f"{col} in the record differs from its own fact rows", f"{col}={text}; facts: " + "; ".join(f.get("value") or "" for f in col_facts), "Settle the count")
        rowtext = " | ".join(row.get(k) or "" for k in ("killed", "injured", "money", "how_it_ended"))
        elsewhere = set(numbers(rowtext))
        text = row.get("summary") or ""
        logged = set(numbers(logtext))
        big, small = [], []
        for x, n in num_groups(text).items():
            if x in have or x <= 3 or (x < 13 and not n[0].isdigit()):
                continue
            at = re.search(r"(?<![\d,])" + re.sub(r"[ -]", "[ -]", re.escape(n).replace("\\ ", " ").replace("\\-", "-")), text, re.I)
            around = text[max(0, at.start() - 14):at.end() + 14] if at else ""
            minor = (x in elsewhere or x in logged or (1500 <= x <= 2030 and n.isdigit())                     # years, or explained nearby
                     or re.search(r"\d:\d\d|\b[ap]\.? ?m\b|o'clock|in the morning", around)                    # clock times
                     or re.search(MON + r"\s+" + re.escape(n) + r"\b|\b" + re.escape(n) + r"(?:st|nd|rd|th)?\s+(?:a )?" + MON, around, re.I)
                     or re.search(r"\b(over|about|nearly|more than|almost|barely|a|than)\s+" + re.escape(n), around) and any(.8 * x <= h <= 1.25 * x and h != x for h in have)
                     or re.search(re.escape(n) + r"(st|nd|rd|th)\b", around) or re.match(r"\W*years?\b", text[at.end():] if at else ""))
            (small if minor else big).append(n)
        if big:
            add(rid, "unsupported-number", "medium", "summary", "Summary has numbers no fact row gives: " + ", ".join(big), text, "Add the fact that carries the number, or take it out")
        if small:
            add(rid, "unsupported-number", "low", "summary", "Summary has dates, times or rounded figures no fact row gives: " + ", ".join(small), text, "Add a fact row for it")
        # counts that disagree but are not explained
        for col in ("killed", "injured"):
            vals = {}
            for f in facts:
                ns = set(num_groups(f.get("value")))
                if f.get("field") == col and ns:
                    vals[f["value"]] = (ns, (f.get("exact_quote") or "") + f["value"])
            mine = set(num_groups(row.get(col)))
            told = mine | set(numbers(text))
            hidden = {t for t, (ns, q) in vals.items() if not ns & told and not re.search(r"instantly|on impact|at once|on the spot", q)}
            said_so = re.search(r"differ|disagree|dispute|varies|vary", text, re.I)
            if mine and hidden and not said_so:
                add(rid, "disagreement-not-stated", "medium", col, f"Fact rows also give {col} = {'; '.join(sorted(hidden))}, but the record gives only {row.get(col)} and the summary does not mention it",
                    text, "Say in the summary that sources differ")
            elif vals and not mine and not (row.get(col) or "").strip():
                add(rid, "disagreement-not-stated", "low", col, f"{col} is blank although fact rows give {'; '.join(vals)}", text, "Fill the field, or log why it is blank")
        # summary casualty counts against the columns
        for col, verbs in (("killed", r"(?:were |was )?killed|dead|died"), ("injured", r"(?:were |was )?(?:injured|hurt|wounded)")):
            mine = set(num_groups(row.get(col)))
            m = re.findall(r"(?<!of )(?<!\w)(\d+|[a-z]+(?:-[a-z]+)?) (?:people |persons |men |passengers |soldiers )?(?:" + verbs + r")\b", (row.get("summary") or "").lower())
            said = {x for s in m for x in num_groups(s)}
            facts_say = {x for f in facts if f.get("field") == col for x in num_groups(f.get("value"))}
            if mine and said and not said & (mine | facts_say) and max(said) > max(mine):
                add(rid, "casualty-mismatch", "medium", col, f"Summary says {max(said):g} {col}, the {col} field says {row.get(col)}", row.get("summary") or "", "Make the two agree or explain the difference")
        check_quotes(rid, facts, "facts")
        check_quotes(rid, reports, "reports")
        check_coordinates(rid, row)
    news_weekdays(logs)
    news_duplicates(recs)
    return logged_missing


def news_weekdays(logs):
    """Weekday workings in the decision logs, such as '10-001: Sat 5 Nov 1864'."""
    pat = re.compile(r"\b(" + "|".join(d[:3] for d in DAYS) + r")[a-z]*\.?,? (?:(\d{4})-(\d\d)-(\d\d)|(\d{1,2}) " + MON + r" (\d{4})|" + MON + r" (\d{1,2}),? (\d{4}))", re.I)
    for unit, text in logs.items():
        for line in text.splitlines():
            ids = sorted(expand_ids(line))
            for m in pat.finditer(line):
                g = m.groups()
                d = to_date(*g[1:4]) if g[1] else to_date(g[6], MONTHS[g[5].lower()], g[4]) if g[4] else to_date(g[9], MONTHS[g[7].lower()], g[8])
                if d and DAYS[d.weekday()][:3] != g[0].lower():
                    add(ids or unit, "weekday-mismatch", "medium", "event_date", f"The date log says '{m.group()}' but that day was a {DAYS[d.weekday()].title()}", line, "Work the event date out again")


def news_duplicates(recs):
    items = []
    for rid, v in recs.items():
        row = v["row"]
        items.append(dict(id=rid, unit=v["unit"], span=span(row.get("event_date")), day=len((row.get("event_date") or "").strip()) == 10,
                          place=words_of(row.get("place")), text=words_of(" ".join(row.get(k) or "" for k in ("summary", "railroad", "people_named", "place", "how_it_ended"))),
                          names=words_of(row.get("people_named")), type=row.get("event_type"), row=row,
                          links={r.get("page_link") for r in v["reports"] if r.get("page_link")}))
    df = Counter(w for i in items for w in i["text"])
    for n, a in enumerate(items):
        for b in items[n + 1:]:
            if not a["span"] or not b["span"]:
                continue
            if a["day"] and b["day"]:
                gap = abs((a["span"][0] - b["span"][0]).days)
                if gap > 1:
                    continue
            elif a["span"][1] < b["span"][0] or b["span"][1] < a["span"][0]:
                continue
            else:
                gap = 99
            place = a["place"] & b["place"]
            shared = a["text"] & b["text"]
            rare = {w for w in shared if df[w] <= 4}
            small = min(len(a["text"]), len(b["text"])) or 1
            overlap = len(shared) / small
            same = (len(rare) >= 3 and overlap >= .3 and (place or a["names"] & b["names"])) if gap <= 1 else (len(rare) >= 4 and overlap >= .4 and place)
            if not same:
                continue
            pair = [a["id"], b["id"]]
            ev = f"{a['row'].get('event_date')} {a['row'].get('place')}: {(a['row'].get('summary') or '')[:120]} || {b['row'].get('event_date')} {b['row'].get('place')}: {(b['row'].get('summary') or '')[:120]}"
            cross = a["unit"] != b["unit"]
            add(pair, "likely-duplicate", "medium" if cross else "low", "record",
                "Probably the same event in two batches" if cross else "Two records in one batch cover the same or closely linked events", ev,
                "Keep one record and merge the facts" if cross else "Confirm they are separate events")
            ka, kb = set(num_groups(a["row"].get("killed"))), set(num_groups(b["row"].get("killed")))
            if ka and kb and not ka & kb and gap <= 1:
                add(pair, "killed-conflict", "high", "killed", "Same event, different death counts", f"{a['id']}: {a['row'].get('killed')}; {b['id']}: {b['row'].get('killed')}", "Settle the count, or state both with their sources")


# ---------- the other three folders, lighter ----------
def year(s, last=False):
    y = [int(x) for x in re.findall(r"\b(1[5-9]\d\d|20\d\d)\b", s or "")]
    return (max(y) if last else min(y)) if y else None


def side(folder, mains, order_checks, refs):
    rows = defaultdict(list)
    for p in sorted(glob.glob(os.path.join(gc.ROOT, folder, "batch-*.csv"))):
        m = re.match(r"batch-(\d+)(?:-(.+))?\.csv$", os.path.basename(p))
        if m:
            for r in gc.read_csv(p):
                r["_file"] = os.path.basename(p)
                rows[m.group(2) or "main"].append(r)
    where = defaultdict(list)
    for kind, col in mains.items():
        for r in rows[kind]:
            where[(r.get(col) or "").strip()].append(r["_file"])
    for x, fs in where.items():
        if len(fs) > 1:
            add(x or "(blank)", "duplicate-id", "high", "id", f"{folder}: id used {len(fs)} times", ", ".join(sorted(set(fs))), "Give each entry its own id")
    fact_ids = set()
    unknown = Counter()
    for kind, rs in rows.items():
        if kind in mains or kind == "check":
            continue
        for r in rs:
            x = (r.get("id_or_deal_id") or r.get("id") or "").strip()
            if kind == "facts":
                fact_ids.add(x)
                check_quotes(x, [r], f"{folder} facts")
            for one in [i.strip() for i in x.split(";")]:
                if one not in where:
                    unknown[one, kind, r["_file"]] += 1
    for (x, kind, f), n in unknown.items():
        add(x or "(blank)", "unknown-id", "high" if kind == "facts" else "medium", f"{kind}.id", f"{folder}: {n} {kind} row(s) point at an entry that does not exist", f, "Fix the id or remove the rows")
    for kind, col, target in refs:
        for r in rows[kind]:
            for x in re.findall(r"\b[A-Z]{2,4}-\d{2,3}-\d{3}\b", r.get(col) or ""):
                if x not in where:
                    add(r.get(mains[kind]), "unknown-id", "medium", col, f"{folder}: {col} names {x}, which does not exist", r["_file"], "Fix the reference")
    names = defaultdict(list)
    for kind, idc in mains.items():
        for r in rows[kind]:
            rid = (r.get(idc) or "").strip()
            if not (rid in fact_ids):
                add(rid, "no-facts", "high" if kind != "routes" else "low", "facts", f"{folder}: entry has no fact rows", (r.get("summary") or "")[:200], "Add sourced facts or drop the entry")
            check_future_and_bad_dates(rid, {k: v for k, v in r.items() if k != "_file"}, "")
            check_coordinates(rid, r)
            for a, b, limit in order_checks.get(kind, []):
                ya, yb = year(r.get(a)), year(r.get(b), last=True)
                if ya and yb and (yb < ya or (limit and yb - ya > limit)):
                    add(rid, "lifespan-order", "high", f"{a}/{b}", f"{folder}: {b} ({yb}) is before {a} ({ya})" if yb < ya else f"{folder}: {yb - ya} years between {a} and {b}", f"{a}={r.get(a)}; {b}={r.get(b)}", "Recheck both dates")
            if kind in ("main", "people", "companies"):
                nm = r.get("name") or ((r.get("station") or "") + " " + (r.get("town") or "")).strip()
                key = re.sub(r"[^\w]+", " ", re.sub(r"\(.*?\)", "", nm).lower()).strip()
                if key and key != "station":
                    names[kind, key].append((rid, words_of((r.get("maker") or "") + " " + (r.get("railroad") or ""))))
    for (kind, key), ids in names.items():
        if kind == "main" and all(m for _, m in ids) and not set.intersection(*[m for _, m in ids]):
            continue        # same nickname, different maker and railroad
        ids = sorted({i for i, _ in ids})
        if len(ids) > 1:
            add(ids, "likely-duplicate", "medium", "name", f"{folder}: the same name appears {len(ids)} times", key, "Merge them, or add what tells them apart")


# ---------- output ----------
def write(recs, logged_missing):
    rows = sorted(found.values(), key=lambda r: (RANK[r["severity"]], r["check"], r["record_ids"], r["finding_id"]))
    os.makedirs(os.path.join(OUT, "findings"), exist_ok=True)
    with open(os.path.join(OUT, "findings", "auto.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, HEADER, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    hand, batches = [], []
    for p in sorted(glob.glob(os.path.join(OUT, "findings", "batch-*.csv"))):
        batches.append(os.path.basename(p)[:-4])
        for r in gc.read_csv(p):
            r = {k: (r.get(k) or "").strip() for k in HEADER}
            r["check"] = re.sub(r"[\s_]+", "-", r["check"].lower())
            r["severity"] = r["severity"].lower() if r["severity"].lower() in RANK else "low"
            hand.append(r)

    def table(rs):
        c = Counter((r["check"], r["severity"]) for r in rs)
        out = ["| Check | High | Medium | Low | Total |", "|---|---|---|---|---|"]
        for k in sorted({r["check"] for r in rs}, key=lambda k: (-c[k, "high"], -c[k, "medium"], k)):
            n = [c[k, s] for s in RANK]
            out.append(f"| {k} | {n[0]} | {n[1]} | {n[2]} | {sum(n)} |")
        n = [sum(r["severity"] == s for r in rs) for s in RANK]
        return out + [f"| **All** | {n[0]} | {n[1]} | {n[2]} | {sum(n)} |"]

    def cell(s, n=230):
        s = " ".join(s.split()).replace("|", "/")
        return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "..."

    def weight(r):
        k = "reading-pass" if r in hand else r["check"]
        return RANK[r["severity"]], WEIGHT.index(k) if k in WEIGHT else 99, r["check"], -len(r["problem"]) if k == "unsupported-number" else 0, r["record_ids"]
    # one line per record, reading-pass items taking up to half the places
    top, seen = [], set()
    ordered = sorted(hand + rows, key=weight)
    for cap in (10, 20):
        for r in ordered:
            if len(top) >= 20 or r["record_ids"] in seen or (r in hand and sum(t in hand for t in top) >= cap):
                continue
            top.append(r); seen.add(r["record_ids"])
    top = sorted(top, key=weight)[:20]
    n = Counter(r["severity"] for r in rows)
    done = sum(v["status"] == "checked" for v in recs.values())
    lines = ["# Stress test report", "",
             f"Made by `python3 game-content/tools/stress_test.py` on {gc.now()}. Run it again to refresh; do not edit by hand.", "",
             "**No web source was rechecked.** This compares the files with each other. A record with no finding can still be wrong, and a finding is a reason to look, not proof of a mistake.", "",
             f"- Railroad news records tested: {len(recs)} in {len(gc.units())} batches ({done} in batches marked done). Every rule was applied to these.",
             "- Engines and cars, people and rivals, and railroad towns got a lighter test: ids, dates, coordinates, repeated names, missing facts and quote length.",
             f"- Automatic findings: {len(rows)} ({n['high']} high, {n['medium']} medium, {n['low']} low).",
             f"- Reading pass: {len(batches)} batches read, {len(hand)} findings." if batches else "- Reading pass: no batch files yet.",
             f"- {logged_missing} news records have no newspaper report but their decisions log says so. They are not counted as findings.", "",
             "High means a fact looks wrong or has nothing behind it. Medium means likely wrong or misleading. Low means untidy.", "",
             "## Automatic findings by check", ""] + table(rows) + [""]
    if hand:
        lines += ["## Reading-pass findings by check", ""] + table(hand) + [""]
    lines += ["## The 20 most serious", "", "| # | Records | Severity | Check | Problem | Evidence |", "|---|---|---|---|---|---|"]
    for i, r in enumerate(top, 1):
        lines.append(f"| {i} | {cell(r['record_ids'])} | {r['severity']} | {r['check']} | {cell(r['problem'])} | {cell(r['evidence'])} |")
    lines += ["", "## What the rules cannot see", "",
              "- Whether a quote really appears on the page it links to, or a translation is right.",
              "- Numbers written in words other than English, unless the fact row has a translation. Spelled-out numbers up to twelve in summaries are not checked.",
              "- Duplicates told in very different words, or dated more than a day apart.",
              "- Coordinates are tested against rough country boxes only.", "",
              "Full lists: `findings/auto.csv` and `findings/batch-*.csv`.", ""]
    with open(os.path.join(OUT, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"{len(rows)} automatic findings: {n['high']} high, {n['medium']} medium, {n['low']} low; {len(hand)} from the reading pass")


if __name__ == "__main__":
    recs = gc.records()
    missing = news(recs)
    side("engines-and-cars", {"main": "id"}, {"main": [("first_built", "last_built", 90)]}, [])
    side("people-and-rivals", {"people": "id", "companies": "id", "deals": "deal_id"},
         {"people": [("born", "died", 105)], "companies": [("founded", "ended", None)]}, [("deals", "ids_involved", None)])
    side("railroad-towns", {"main": "id", "routes": "route_id"},
         {"main": [("opened", "closed", None)], "routes": [("opened", "closed", None)]}, [("routes", "station_ids", None)])
    write(recs, missing)
