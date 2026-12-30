"""Put freight rates on one scale: US dollars of the rate's own year, per metric tonne-kilometer.

Reads money-and-cargo/derived/exchange-rates.csv, currency-names.csv and units.csv.
Writes money-and-cargo/derived/rates-one-scale.csv.
Does not edit the batch files.

Mass uses the pound and the mile printed in NIST Special Publication 811, Appendix B.9
(checked 2026-12-30): an avoirdupois pound is 4.535924e-1 kg, and a mile is 1.609344 km.
A short ton is 2,000 of those pounds. A long ton is 2,240 of them.
"""
import argparse
import csv
import glob
import os
import re
from decimal import Decimal, ROUND_HALF_EVEN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DERIVED = os.path.join(ROOT, "derived")
UNITS_PATH = os.path.join(DERIVED, "units.csv")
EXCHANGE_PATH = os.path.join(DERIVED, "exchange-rates.csv")
NAMES_PATH = os.path.join(DERIVED, "currency-names.csv")
OUT_PATH = os.path.join(DERIVED, "rates-one-scale.csv")

# NIST SP 811 Appendix B.9: pound (avoirdupois) to kilogram, 4.535 924 E-01.
LB_KG = Decimal("0.4535924")
# NIST SP 811 Appendix B.9: mile to kilometer, 1.609 344 E+00.
MILE_KM = Decimal("1.609344")
# NIST SP 811 Appendix B.9: ounce (troy) to kilogram, 3.110 348 E-02.
TROY_OZ_KG = Decimal("0.03110348")
Q = Decimal("0.0000000001")

OUT_COLS = [
    "id", "currency_code", "amount_decimal", "mass_kg", "distance_km",
    "usd_per_tonne_km", "exchange_basis", "exchange_source", "exchange_year",
    "assumptions", "reason_not_converted",
]
UNIT_COLS = [
    "per_unit", "mass_rule", "mass_kg", "mass_n", "distance_unit", "distance_n",
    "not_a_price", "why",
]

SHORT_TON_COUNTRIES = {"United States", "Canada"}
# Britain and places that used the British ton. The assumption is written on each row.
LONG_TON_COUNTRIES = {
    "Britain", "United Kingdom", "Ireland", "Australia", "New Zealand",
    "India", "Ceylon", "Burma", "Pakistan", "Nigeria", "South Africa",
    "Kenya", "Uganda", "Ghana", "Hong Kong", "Malaya", "Malaysia",
    "Singapore", "Jamaica", "Sri Lanka", "Gold Coast", "Southern Rhodesia",
    "Rhodesia", "Zambia", "Tanganyika", "Tanzania", "Trinidad", "Barbados",
    "Guyana", "British Guiana", "Sierra Leone", "Gambia", "Malawi", "Fiji",
    "Cyprus", "Bahamas",
}
# Decisions file for batch 001: these two gross tons are 2,240 pounds.
GROSS_TON_LONG = {"RATE-001-037", "RATE-001-038"}

FRACS = {
    "½": Decimal("1") / 2, "¼": Decimal("1") / 4, "¾": Decimal("3") / 4,
    "⅓": Decimal("1") / 3, "⅔": Decimal("2") / 3,
    "⅛": Decimal("1") / 8, "⅜": Decimal("3") / 8,
    "⅝": Decimal("5") / 8, "⅞": Decimal("7") / 8,
}
WORD_TONS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "twelve": 12, "twenty": 20,
}


def fmt(value):
    """Half-even to 10 decimal places, then drop trailing zeros."""
    q = Decimal(value).quantize(Q, rounding=ROUND_HALF_EVEN)
    s = format(q, "f")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s


def parse_num_token(tok):
    tok = tok.strip().rstrip(".")
    for ch, val in FRACS.items():
        if tok.endswith(ch):
            head = tok[:-1]
            return (Decimal(head) if head else Decimal(0)) + val
    return Decimal(tok.replace(",", ""))


def try_plain(amount):
    s = amount.strip().replace(",", "")
    m = re.fullmatch(r"(\d+)\s+(\d+)\s*/\s*(\d+)", s)
    if m:
        return Decimal(m.group(1)) + Decimal(m.group(2)) / Decimal(m.group(3))
    m = re.fullmatch(r"(\d+)\s*/\s*(\d+)", s)
    if m:
        return Decimal(m.group(1)) / Decimal(m.group(2))
    if re.fullmatch(r"\d*[¼½¾⅓⅔⅛⅜⅝⅞]", s):
        return parse_num_token(s)
    if re.fullmatch(r"\d+(\.\d+)?", s) or re.fullmatch(r"\.\d+", s):
        return Decimal(s)
    return None


def try_lsd(amount, bare):
    """Pounds, from sterling notation. None if this is not that notation."""
    raw = amount.strip()
    if re.search(r"\bor\b|\bto\b", raw, re.I):
        return None
    if raw.startswith("£"):
        rest = raw[1:].strip()
        n = try_plain(rest)
        if n is not None:
            return n
    m = re.fullmatch(r"£?\s*(\d+)\s*/\s*(\d+|[-–])", raw)
    if m:
        sh = Decimal(m.group(1))
        d = Decimal(0) if m.group(2) in "-–" else Decimal(m.group(2))
        return (sh * 12 + d) / Decimal(240)
    m = re.fullmatch(r"£?\s*(\d+)\s*/\s*", raw)
    if m:
        return Decimal(m.group(1)) / Decimal(20)
    s = raw.replace("£", " ").replace("₤", " ")
    s = s.replace("s.", "s").replace("d.", "d")
    s = re.sub(r"\s+", " ", s).strip()
    num = r"(?:[0-9]+(?:\.[0-9]+)?|[0-9]*[¼½¾⅓⅔⅛⅜⅝⅞])"
    has_letter = re.search(r"s\b|d\b", s) and re.search(r"\d|[¼½¾⅓⅔⅛⅜⅝⅞]", s)
    if has_letter and ("s" in s or s.endswith("d") or re.search(r"d$", s)):
        m = re.fullmatch(
            r"(?:([0-9]+)\s+)?"
            rf"(?:({num})\s*s\s*)?"
            rf"(?:({num})\s*d\s*)?",
            s,
        )
        if m and ((m.group(2) or "") != "" or (m.group(3) or "") != ""):
            pounds = Decimal(m.group(1) or 0)
            sh = parse_num_token(m.group(2)) if m.group(2) else Decimal(0)
            d = parse_num_token(m.group(3)) if m.group(3) else Decimal(0)
            if m.group(2) or m.group(3):
                return pounds + sh / Decimal(20) + d / Decimal(240)
    if bare:
        parts = s.split()
        if 2 <= len(parts) <= 3 and all(re.fullmatch(r"\d+", p) for p in parts):
            nums = [Decimal(p) for p in parts]
            if len(nums) == 3:
                return nums[0] + nums[1] / Decimal(20) + nums[2] / Decimal(240)
            return nums[0] / Decimal(20) + nums[1] / Decimal(240)
    return None


def to_major(amount, kind, years, per_major=""):
    """Amount in the major unit (dollar, pound, yen, mark, franc)."""
    if amount is None or str(amount).strip() == "":
        return None, "amount is not a single number"
    raw = str(amount).strip()
    if re.search(r"\bor\b", raw, re.I):
        return None, "amount is not a single number"
    if kind == "rap":
        # Rupees-annas-pies, as 0-8-5. 16 annas to the rupee, 12 pies to the anna.
        m = re.fullmatch(r"(\d+)\s*-\s*(\d+)\s*-\s*(\d+)", raw)
        if not m:
            return None, "amount is not a single number"
        val = Decimal(m.group(1)) + Decimal(m.group(2)) / 16 + Decimal(m.group(3)) / 192
        return val, "annas and pies"
    if kind == "ap":
        m = re.fullmatch(r"(\d+)\s*a\s*(\d+)\s*p", raw, re.I)
        if not m:
            return None, "amount is not a single number"
        val = Decimal(m.group(1)) / 16 + Decimal(m.group(2)) / 192
        return val, "annas and pies"
    if kind == "milreis_notation":
        # 15$500 is 15 milreis and 500 reis. 1$000 is one milreis.
        m = re.fullmatch(r"(\d*)\$(\d{3})", raw)
        if not m:
            return None, "amount is not a single number"
        left = Decimal(m.group(1) or "0")
        return left + Decimal(m.group(2)) / 1000, "milreis notation"
    noted = try_lsd(raw, bare=(kind == "lsd"))
    if noted is not None:
        return noted, "old sterling notation, 20 shillings and 12 pence to the pound"
    n = try_plain(raw)
    if n is None:
        return None, "amount is not a single number"
    if kind == "major":
        return n, ""
    if kind in ("cents", "pfennig", "centimes"):
        return n / Decimal(100), kind
    if kind == "mills":
        return n / Decimal(1000), "mill"
    if kind == "shillings":
        return n / Decimal(20), "shilling"
    if kind == "farthing":
        return n / Decimal(960), "farthing"
    if kind == "pence":
        if not years:
            return None, "no year"
        if any(y == 1971 for y in years) or (min(years) <= 1970 and max(years) >= 1972):
            return None, "pence in 1971 are not converted"
        if all(y <= 1970 for y in years):
            return n / Decimal(240), "old pence, 240 to the pound"
        if all(y >= 1972 for y in years):
            return n / Decimal(100), "new pence, 100 to the pound"
        return None, "pence in 1971 are not converted"
    if kind == "subunit" and str(per_major) in ("", "1"):
        return None, "subunit count is not stated"
    if str(per_major) not in ("", "1"):
        return n / Decimal(per_major), kind or ""
    if kind in ("major", "", None):
        return n, ""
    return None, "amount is not a single number"


def years_of(text):
    """A list of calendar years, or None if the text is not one year or two adjacent years."""
    y = (text or "").strip()
    if re.fullmatch(r"\d{4}", y):
        return [int(y)]
    m = re.fullmatch(r"(\d{4})\s*[/\-]\s*(\d{2}|\d{4})", y)
    if not m:
        return None
    a = int(m.group(1))
    b = int(m.group(2))
    if b < 100:
        b = (a // 100) * 100 + b
        if b < a:
            b += 100
    if b == a:
        return [a]
    if b == a + 1:
        return [a, b]
    return None


def _unit_row(mass_rule, mass_kg, mass_n, distance_unit, distance_n, not_a_price, why):
    return {
        "mass_rule": mass_rule,
        "mass_kg": mass_kg,
        "mass_n": mass_n,
        "distance_unit": distance_unit,
        "distance_n": distance_n,
        "not_a_price": not_a_price,
        "why": why,
    }


def _none_unit(why, not_a_price="no"):
    return _unit_row("none", "", "", "none", "", not_a_price, why)


def _prepare_body(label):
    low = label.lower().strip()
    body = low[6:].strip() if low.startswith("other:") else low
    body = body.replace("kilometres", "kilometers").replace("kilometre", "kilometer")
    body = body.replace("chilometri", "kilometers").replace("chilometro", "kilometer")
    body = re.sub(r"\btonnellata\b", "tonne", body)
    body = re.sub(r"\btonelada\b", "tonne", body)
    body = re.sub(r"\btonneau\b", "tonne", body)
    body = re.sub(r"\bmetric\s+tons?\b", "tonne", body)
    body = re.sub(r"\bthousand\b", "1000", body)
    body = re.sub(r"\s+", " ", body).strip()
    return body


def _find_distance(body):
    if re.search(r"\bup to\b|\bnot exceeding\b|\bor part\b|\bzone of\b", body):
        return "none", "", "the label gives a maximum or a range, not one distance"
    m = re.search(r"per\s+([\d,]+)\s+(kilometers|kilometer|km|miles|mile)\b", body)
    if m:
        n = m.group(1).replace(",", "")
        unit = "km" if m.group(2).startswith("k") else "mile"
        return unit, n, ""
    if re.search(r"\b(kilometers|kilometer|km)\b", body):
        return "km", "1", ""
    if re.search(r"\bmiles?\b", body):
        return "mile", "1", ""
    return "trip", "", ""


def _compound(body):
    m = re.search(
        r"(?:([\d,]+)\s+)?(?:gross\s+|net\s+|conventional\s+)?"
        r"(tonnes|tonne|tons|ton)\s*[-]?\s*"
        r"(kilometers|kilometer|km|miles|mile)\b",
        body,
    )
    if not m:
        m = re.search(
            r"(?:([\d,]+)\s+)?(?:gross\s+|net\s+)?"
            r"(tonnes|tonne|tons|ton)\s+per\s+"
            r"(kilometers|kilometer|km|miles|mile)\b",
            body,
        )
    if not m:
        return None
    n = Decimal(m.group(1).replace(",", "")) if m.group(1) else Decimal(1)
    kind = m.group(2)
    dist = "km" if m.group(3).startswith("k") else "mile"
    if kind.startswith("tonne"):
        return _unit_row(
            "fixed", "1000", "", dist, fmt(n), "no",
            "metric tonne of 1,000 kg; the price already covers %s %s" % (fmt(n), dist),
        )
    return _unit_row(
        "country-ton", "", "1", dist, fmt(n), "no",
        "ton of a kind not named in the label; the price already covers %s %s" % (fmt(n), dist),
    )


def _pounds_mass(body):
    m = re.search(r"(\d+)\s+(\d)\s*/\s*(\d)\s*(?:pounds|pound|lbs?\.?)\b", body)
    if m:
        n = Decimal(m.group(1)) + Decimal(m.group(2)) / Decimal(m.group(3))
        return n
    m = re.search(r"([\d,]+(?:\.\d+)?)\s*(?:pounds|pound|lbs?\.?)\b", body)
    if m:
        return Decimal(m.group(1).replace(",", ""))
    return None


def _kg_mass(body):
    m = re.search(r"([\d,]+(?:\.\d+)?)\s*(?:kilograms|kilogrammes|kilogram|kilos|kgrms|kg)\b", body)
    if m:
        return Decimal(m.group(1).replace(",", ""))
    return None


def classify_unit(label):
    """Map one per_unit label. Country tons stay as a rule; the row picks the weight."""
    if label in SPECIAL_UNITS:
        return dict(SPECIAL_UNITS[label])
    body = _prepare_body(label)
    if body == "":
        return _none_unit("no unit on the row")
    # A head, car, wagon or parcel stays unconverted unless the label states the tons.
    if re.search(r"\b(parcel|package|head|animal|horse|dog|coffin|passenger|cars?|wagons?|vehicles?|trucks?|carriages?)\b", body):
        if not re.search(r"\b(tons?|tonnes?)\b", body):
            return _none_unit("a head, car, wagon or parcel has no mass unless the label states the tons")
    if "percent" in body:
        return _none_unit("a percent is not a price", "yes")
    if "increase" in body or "added to the normal" in body or "surcharge" in body:
        return _none_unit("an increase or surcharge is not a price", "yes")
    if re.search(r"\bup to\b|\bnot exceeding\b|\bor part\b|\bzone of\b", body):
        return _none_unit("the label gives a maximum or a range, not one weight and distance")
    if re.search(r"\bgross\s+tons?\b", body) and "tonne" not in body:
        return _unit_row("none", "", "", "trip", "", "no", "gross ton weight is not stated")

    dist_unit, dist_n, dist_why = _find_distance(body)

    if re.search(r"\bshort\s+tons?\b", body) or re.search(r"\b2[,]?000\s*(?:pounds|pound|lbs?\.?)\b", body):
        return _unit_row(
            "fixed", fmt(Decimal(2000) * LB_KG), "", dist_unit, dist_n or "", "no",
            "short ton, 2,000 pounds at 0.4535924 kg" + (("; " + dist_why) if dist_why else ""),
        )
    if re.search(r"\blong\s+tons?\b", body) or re.search(r"\b2[,]?240\s*(?:pounds|pound|lbs?\.?)\b", body):
        return _unit_row(
            "fixed", fmt(Decimal(2240) * LB_KG), "", dist_unit, dist_n or "", "no",
            "long ton, 2,240 pounds at 0.4535924 kg" + (("; " + dist_why) if dist_why else ""),
        )

    compound = _compound(body)
    if compound:
        return compound

    pounds = _pounds_mass(body)
    if pounds is not None:
        why = "%s pounds at 0.4535924 kg" % fmt(pounds)
        unit = dist_unit if dist_unit != "none" else "trip"
        return _unit_row("fixed", fmt(pounds * LB_KG), "", unit, dist_n, "no", why)

    kilos = _kg_mass(body)
    if kilos is not None:
        unit = dist_unit if dist_unit != "none" else "trip"
        return _unit_row("fixed", fmt(kilos), "", unit, dist_n, "no", "%s kilograms, as the label states" % fmt(kilos))

    if re.search(r"\b(cwt|hundredweight)\b", body):
        m = re.search(r"([\d,]+)\s*(cwt|hundredweight)", body)
        n = m.group(1).replace(",", "") if m else "1"
        unit = dist_unit if dist_unit != "none" else "trip"
        return _unit_row("country-cwt", "", n, unit, dist_n, "no", "hundredweight follows the country's ton, 20 to the ton")

    if "troy" in body and re.search(r"\bounces?\b", body):
        m = re.search(r"([\d,]+)\s*troy\s+ounces?", body)
        n = Decimal(m.group(1).replace(",", "")) if m else Decimal(1)
        unit = dist_unit if dist_unit != "none" else "trip"
        return _unit_row("fixed", fmt(n * TROY_OZ_KG), "", unit, dist_n, "no", "troy ounce is 0.03110348 kg")

    if "tonne" in body:
        m = re.search(r"([\d,]+)\s+tonnes?\b", body)
        n = Decimal(m.group(1).replace(",", "")) if m else Decimal(1)
        unit = dist_unit if dist_unit != "none" else "trip"
        return _unit_row("fixed", fmt(n * Decimal(1000)), "", unit, dist_n, "no", "metric tonne of 1,000 kg")

    m = re.search(r"\b([\d,]+)\s*-\s*tons?\b", body)
    if not m:
        m = re.search(r"\b([\d,]+)\s+tons?\b", body)
    if not m:
        for word, n in WORD_TONS.items():
            if re.search(r"\b%s\s+tons?\b" % word, body):
                m = word
                mass_n = str(n)
                break
        else:
            mass_n = None
    else:
        mass_n = m.group(1).replace(",", "")
    if mass_n:
        unit = dist_unit if dist_unit != "none" else "trip"
        return _unit_row("country-ton", "", mass_n, unit, dist_n, "no", "the label states %s ton, kind not named" % mass_n)

    if re.search(r"\btons?\b", body):
        unit = dist_unit if dist_unit != "none" else "trip"
        return _unit_row("country-ton", "", "1", unit, dist_n, "no", "ton of a kind not named in the label")

    if dist_why:
        return _none_unit(dist_why)
    return _none_unit("this unit has no stated mass")


SPECIAL_UNITS = {
    "other: ton (噸) per kilometer (法里)": _unit_row(
        "fixed", "1000", "", "km", "1", "no",
        "Batch decisions: 1,000 fa bang make one ton, read there as the metric ton, per kilometer.",
    ),
    "other: 20-ton wagon per kilometer (法里)": _unit_row(
        "fixed", "20000", "", "km", "1", "no",
        "Twenty of the metric tons defined for this tariff (1,000 fa bang), per kilometer.",
    ),
}


def country_piece_kg(country, piece):
    """piece is 'ton' (2000 or 2240 lb) or 'cwt' (100 or 112 lb)."""
    if country in SHORT_TON_COUNTRIES:
        pounds = Decimal(2000 if piece == "ton" else 100)
        why = "%s taken as %s lb because the country is %s" % (
            "ton" if piece == "ton" else "hundredweight", fmt(pounds), country)
        return pounds * LB_KG, why
    if country in LONG_TON_COUNTRIES:
        pounds = Decimal(2240 if piece == "ton" else 112)
        why = "%s taken as %s lb because the country is %s, using the British ton" % (
            "ton" if piece == "ton" else "hundredweight", fmt(pounds), country)
        return pounds * LB_KG, why
    return None, ""


def mass_from_unit(unit, country, rate_id):
    if rate_id in GROSS_TON_LONG:
        return Decimal(2240) * LB_KG, "gross ton taken as 2,240 pounds, as this batch's decisions file states"
    rule = unit["mass_rule"]
    if rule == "fixed" and unit["mass_kg"] != "":
        return Decimal(unit["mass_kg"]), unit["why"]
    if rule == "country-ton":
        one, why = country_piece_kg(country, "ton")
        if one is None:
            return None, ""
        return one * Decimal(unit["mass_n"] or "1"), why
    if rule == "country-cwt":
        one, why = country_piece_kg(country, "cwt")
        if one is None:
            return None, ""
        return one * Decimal(unit["mass_n"] or "1"), why
    return None, ""


def load_currency_names(path=NAMES_PATH):
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows.append(row)
    return rows


def match_currency_row(table, label, country, year):
    """One name-table row for this label, country and year, or None.

    A country-specific row beats one for any country. A row with years beats an open row.
    year is an int, or None when the freight row has no year.
    """
    country = (country or "").strip()
    cands = []
    for row in table:
        if row["currency"] != label:
            continue
        if row["country"] not in ("*", country):
            continue
        yf, yt = row["year_from"], row["year_to"]
        bounded = bool(yf or yt)
        if year is None:
            if bounded:
                continue
        else:
            if yf and year < int(yf):
                continue
            if yt and year > int(yt):
                continue
        cands.append(row)
    specific = [row for row in cands if row["country"] != "*"]
    if specific:
        cands = specific
    bounded_rows = [row for row in cands if row["year_from"] or row["year_to"]]
    if bounded_rows and year is not None:
        cands = bounded_rows
    if not cands:
        return None

    def span(row):
        if not row["year_from"] and not row["year_to"]:
            return 10 ** 9
        start = int(row["year_from"] or 0)
        end = int(row["year_to"] or 9999)
        return end - start

    cands.sort(key=span)
    return cands[0]


def identify_currency(currency, country, year=None, table=None):
    """Return (code or '', kind, per_major, why) from currency-names.csv."""
    if table is None:
        table = load_currency_names()
    row = match_currency_row(table, (currency or "").strip(), country, year)
    if row is None:
        return "", "", "", ""
    return row["currency_code"], row["kind"], row["per_major"], row["why"]


SUBUNIT_NOTE = {
    "cents": "cent taken as 1/100 of the unit",
    "mills": "mill taken as 1/1000 of a dollar",
    "pfennig": "pfennig taken as 1/100 of the mark",
    "centimes": "centime taken as 1/100 of the franc",
    "shillings": "shilling taken as 1/20 of a pound",
    "farthing": "farthing taken as 1/4 of an old penny, 960 to the pound",
    "old sterling notation, 20 shillings and 12 pence to the pound":
        "sterling notation read as pounds, shillings and pence",
    "old pence, 240 to the pound": "pence taken as 1/240 of a pound",
    "new pence, 100 to the pound": "pence taken as 1/100 of a pound",
    "pies": "pie taken as 1/192 of a rupee",
    "annas": "anna taken as 1/16 of a rupee",
    "paise": "paisa taken as 1/100 of a rupee",
    "sen": "sen taken as 1/100 of a yen",
    "rin": "rin taken as 1/1000 of a yen",
    "fen": "fen taken as 1/100 of a yuan",
    "li": "li taken as 1/1000 of a yuan",
    "reis": "reis taken as 1/1000 of a milreis",
    "annas and pies": "annas and pies, 16 annas and 192 pies to the rupee",
    "milreis notation": "milreis notation, three figures after the sign are thousandths of a milreis",
}


def load_units(path=UNITS_PATH):
    out = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            out[row["per_unit"]] = row
    return out


def load_exchange(path=EXCHANGE_PATH):
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows.append(row)
    return rows


def lookup_exchange(table, code, year):
    hits = [
        r for r in table
        if r["currency"] == code and int(r["year_from"]) <= year <= int(r["year_to"])
    ]
    if len(hits) != 1:
        return None
    return hits[0]


def load_distance_facts():
    found = {}
    for path in glob.glob(os.path.join(ROOT, "batch-*-facts.csv")):
        with open(path, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                if row["field"] != "distance" or not row["id"].startswith("RATE-"):
                    continue
                found.setdefault(row["id"], []).append((row["unit"].strip(), row["value"].strip()))
    return found


def trip_km(rate, facts):
    raw = (rate.get("distance") or "").strip()
    if raw == "":
        return None, "no distance"
    if re.search(r"\bto\b|up to|/", raw, re.I):
        return None, "distance is a range"
    bare = raw.replace(",", "")
    if not re.fullmatch(r"\d+(\.\d+)?", bare):
        return None, "distance is a range"
    items = facts.get(rate["id"], [])
    units = {u for u, _v in items}
    if units == {"miles"}:
        return Decimal(bare) * MILE_KM, ""
    if units == {"kilometers"}:
        return Decimal(bare), ""
    return None, "distance unit is not miles or kilometers"


def not_a_price_reason(rate, unit):
    if unit and unit.get("not_a_price") == "yes":
        if "percent" in (unit.get("why") or ""):
            return "percent, not a price"
        return "increase or surcharge, not a price"
    summary = rate.get("summary") or ""
    if re.search(r"\b(a subsidy|the subsidy|subsidy was)\b", summary, re.I):
        return "subsidy, not a price"
    if "not a full rate" in summary.lower() or "extra track charge" in summary.lower():
        return "increase or surcharge, not a price"
    return None


def blank_out(rate_id):
    return {c: "" for c in OUT_COLS} | {"id": rate_id}


def _name_for_years(names, label, country, years):
    """The one name-table row that fits every year, or None, or the marker SPLIT."""
    if not years:
        return match_currency_row(names, label, country, None)
    found = [match_currency_row(names, label, country, year) for year in years]

    def sig(row):
        if row is None:
            return None
        return (row["currency_code"], row["kind"], row["per_major"], row["why"])

    if len({sig(row) for row in found}) != 1:
        return "SPLIT"
    return found[0]


def convert_row(rate, units, exchange, facts, names=None):
    out = blank_out(rate["id"])
    assumptions = []
    label = rate.get("per_unit") or ""
    unit = units.get(label)
    if unit is None:
        unit = _none_unit("this unit has no stated mass")
    blocked = not_a_price_reason(rate, unit)
    if blocked:
        out["reason_not_converted"] = blocked
        return out

    if names is None:
        names = load_currency_names()
    years = years_of(rate.get("year") or "")
    matched = _name_for_years(names, (rate.get("currency") or "").strip(), rate.get("country") or "", years)
    if matched == "SPLIT":
        out["reason_not_converted"] = "year is not one covered year"
        return out
    code = matched["currency_code"] if matched else ""
    kind = matched["kind"] if matched else ""
    per_major = matched["per_major"] if matched else ""
    name_why = matched["why"] if matched else ""
    # Gold-peso quotations are a separate money. Use them only when the row says gold.
    gold_text = "%s %s" % (rate.get("currency") or "", rate.get("summary") or "")
    if years and re.search(r"\bgold\b", gold_text, re.I):
        if code == "MXP" and all(1921 <= y <= 1930 for y in years):
            code = "MXP_GOLD"
        if code == "ARS" and all(y in (1924, 1925) for y in years):
            code = "ARS_GOLD"
    if code:
        out["currency_code"] = code
    amount, how = to_major(rate.get("amount") or "", kind or "major", years, per_major)
    if how in SUBUNIT_NOTE and amount is not None:
        assumptions.append(SUBUNIT_NOTE[how])
    if code in ("AUD",) and kind == "cents":
        assumptions.append("Australian cent taken as 1/100 of the Australian dollar")
    if code == "USD" and kind == "cents":
        assumptions.append("cent taken as 1/100 of a dollar")
    if code == "USD" and kind == "mills":
        assumptions.append("mill taken as 1/1000 of a dollar")

    if amount is None:
        # A missing year is reported as no year, even when the amount also needed the year.
        if not (rate.get("year") or "").strip():
            out["reason_not_converted"] = "no year"
        else:
            out["reason_not_converted"] = how or "amount is not a single number"
        out["assumptions"] = "; ".join(assumptions)
        return out
    out["amount_decimal"] = fmt(amount)

    if not code:
        if name_why and "sterling" in name_why:
            out["reason_not_converted"] = name_why
        else:
            out["reason_not_converted"] = "currency not identified"
        out["assumptions"] = "; ".join(assumptions)
        return out

    if not (rate.get("year") or "").strip():
        out["reason_not_converted"] = "no year"
        out["assumptions"] = "; ".join(assumptions)
        return out
    if years is None:
        out["reason_not_converted"] = "year is not one covered year"
        out["assumptions"] = "; ".join(assumptions)
        return out

    hits = []
    for y in years:
        hit = lookup_exchange(exchange, code, y)
        if hit is None:
            out["reason_not_converted"] = "no exchange rate for this currency and year"
            out["assumptions"] = "; ".join(assumptions)
            return out
        hits.append(hit)
    if len({h["usd_per_unit"] for h in hits}) != 1:
        out["reason_not_converted"] = "year is not one covered year"
        out["assumptions"] = "; ".join(assumptions)
        return out
    hit = hits[0]
    usd_per = Decimal(hit["usd_per_unit"])
    if hit["basis"] == "silver market":
        note = "silver value of the coin, not a market exchange rate"
        if years and all(y < 1890 for y in years):
            note += "; the figure is the value on January 1, not a yearly average"
        assumptions.append(note)
    if hit["basis"] == "gold parity":
        assumptions.append("legal gold value of the coin, not a market exchange rate")
    if code == "AUP" and years and all(y < 1914 for y in years):
        assumptions.append("Australian pound taken at the sterling rate, because it was fixed in value to sterling")
    if code == "FRF" and (rate.get("country") or "") in ("Belgium", "Switzerland") and hit["basis"] == "gold parity":
        assumptions.append("franc taken at the French franc's gold value; the Mint table gives the same figure for each franc")

    mass, mass_why = mass_from_unit(unit, (rate.get("country") or "").strip(), rate["id"])
    if mass is None:
        if unit["mass_rule"] in ("country-ton", "country-cwt"):
            out["reason_not_converted"] = "ton kind not stated for this country"
        else:
            out["reason_not_converted"] = "no mass for this unit"
        out["assumptions"] = "; ".join(a for a in assumptions if a)
        return out
    if mass_why:
        assumptions.append(mass_why)
    out["mass_kg"] = fmt(mass)

    dist_unit = unit["distance_unit"]
    if dist_unit in ("mile", "km"):
        n = Decimal(unit["distance_n"] or "1")
        dist = n * (MILE_KM if dist_unit == "mile" else Decimal(1))
        if dist_unit == "mile":
            assumptions.append("mile taken as 1.609344 km")
    elif dist_unit == "trip":
        dist, why = trip_km(rate, facts)
        if dist is None:
            out["reason_not_converted"] = why
            out["assumptions"] = "; ".join(assumptions)
            return out
        assumptions.append("distance taken from the row")
    else:
        out["reason_not_converted"] = "no distance"
        out["assumptions"] = "; ".join(assumptions)
        return out
    out["distance_km"] = fmt(dist)

    amount_q = Decimal(out["amount_decimal"])
    mass_q = Decimal(out["mass_kg"])
    dist_q = Decimal(out["distance_km"])
    if mass_q == 0 or dist_q == 0:
        out["reason_not_converted"] = "no distance" if dist_q == 0 else "no mass for this unit"
        out["assumptions"] = "; ".join(assumptions)
        return out
    rate_usd = amount_q * usd_per / (mass_q / Decimal(1000)) / dist_q
    out["usd_per_tonne_km"] = fmt(rate_usd)
    out["exchange_basis"] = hit["basis"]
    out["exchange_source"] = hit["source_name"]
    out["exchange_year"] = (rate.get("year") or "").strip()
    out["assumptions"] = "; ".join(assumptions)
    out["reason_not_converted"] = ""
    return out


def rate_paths():
    paths = glob.glob(os.path.join(ROOT, "batch-*-rates.csv"))

    def key(path):
        m = re.search(r"batch-(\d+)-rates", os.path.basename(path))
        return int(m.group(1)) if m else 0

    return sorted(paths, key=key)


def iter_rates():
    for path in rate_paths():
        with open(path, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                yield row


def build_rows():
    units = load_units()
    exchange = load_exchange()
    facts = load_distance_facts()
    names = load_currency_names()
    return [convert_row(row, units, exchange, facts, names) for row in iter_rates()]


def write_rates(rows, path=OUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, OUT_COLS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_units():
    labels = sorted({row.get("per_unit") or "" for row in iter_rates()})
    os.makedirs(DERIVED, exist_ok=True)
    with open(UNITS_PATH, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, UNIT_COLS, lineterminator="\n")
        writer.writeheader()
        for label in labels:
            item = classify_unit(label)
            item["per_unit"] = label
            writer.writerow(item)


def report(rows):
    converted = sum(1 for r in rows if r["usd_per_tonne_km"] != "")
    missing = [r for r in rows if r["usd_per_tonne_km"] == ""]
    print("converted: %d" % converted)
    print("not converted: %d" % len(missing))
    print("total: %d" % len(rows))
    counts = {}
    for r in missing:
        counts[r["reason_not_converted"] or "(blank reason)"] = counts.get(r["reason_not_converted"] or "(blank reason)", 0) + 1
    for reason, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print("%s: %d" % (reason, n))


def main():
    parser = argparse.ArgumentParser(description="Build the one-scale freight rate table.")
    parser.add_argument("--report", action="store_true", help="print converted and not-converted counts")
    parser.add_argument("--write-units", action="store_true", help="rewrite derived/units.csv from the labels")
    args = parser.parse_args()
    if args.write_units:
        write_units()
    rows = build_rows()
    write_rates(rows)
    if args.report:
        report(rows)


if __name__ == "__main__":
    main()
