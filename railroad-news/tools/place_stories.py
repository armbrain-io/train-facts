"""Put each railroad news story on the map, in a lookup file.

Reads railroad-news/batch-NN.csv (never writes those files) and a GeoNames
gazetteer folder. Writes railroad-news/index/locations.csv, one row per story,
in batch order. The same inputs always produce the same bytes.

Usage:
  python3 railroad-news/tools/place_stories.py --gazetteer <folder>
  python3 railroad-news/tools/place_stories.py --gazetteer <folder> --report

GeoNames is used under Creative Commons Attribution 4.0:
https://creativecommons.org/licenses/by/4.0/
"""
import argparse, csv, os, re, sys, unicodedata

COLS = ["record_id", "place_as_written", "latitude", "longitude", "geonames_id",
        "geonames_name", "admin1", "country_code", "precision", "match_rule", "reason_empty"]
# Sections of a city, destroyed places and abandoned places are not towns.
SKIP_CODE = {"PPLX", "PPLW", "PPLQ", "STLMT"}
# A short alternate that is only an airport code, or a generic word, is not a town name.
ALT_SKIP = {"city", "the city", "station", "airport", "county", "central", "junction", "north",
            "south", "east", "west", "new", "old", "port", "fort", "saint", "san"}

# Old and renamed countries, as written in the news files, mapped to today's ISO
# country and, when the label names one, today's state or province. A label that
# is not in this table and is not a modern GeoNames country name is not guessed.
OLD_COUNTRIES = {
    "Algeria (French)": [("DZ", None)],
    "Algeria and Morocco": [("DZ", None), ("MA", None)],
    "Austria (Austrian Empire)": [("AT", None)],
    "Austria (then Austria-Hungary)": [("AT", None)],
    "Austria-Hungary (Bohemia)": [("CZ", None)],
    "Austria-Hungary (Bukovina)": [("UA", None), ("RO", None)],
    "Austria-Hungary (Styria and Upper Austria)": [("AT", "Styria"), ("AT", "Upper Austria")],
    "Austria-Hungary (Tyrol and Vorarlberg)": [("AT", "Tyrol"), ("AT", "Vorarlberg")],
    "Austria-Hungary (now Italy)": [("IT", None)],
    "Austria-Hungary (now Italy, Slovenia and Croatia)": [("IT", None), ("SI", None), ("HR", None)],
    "Austria-Hungary; Germany": [("AT", None), ("DE", None)],
    "Belgian Congo (DR Congo)": [("CD", None)],
    "Belgium and France": [("BE", None), ("FR", None)],
    "Benin (then Dahomey)": [("BJ", None)],
    "Britain": [("GB", None)],
    "British Guiana": [("GY", None)],
    "Bulgaria (then Ottoman Empire)": [("BG", None)],
    "Bulgaria and Ukraine (then Soviet Union)": [("BG", None), ("UA", None)],
    "Burma": [("MM", None)],
    "Burma (now Myanmar)": [("MM", None)],
    "Cambodia (then French Indochina)": [("KH", None)],
    "Canada (Newfoundland, then a separate colony)": [("CA", "Newfoundland and Labrador")],
    "Canada and United States": [("CA", None), ("US", None)],
    "Ceylon": [("LK", None)],
    "Channel Islands": [("GG", None), ("JE", None)],
    "China, Mongolia and Soviet Union (now Russia)": [("CN", None), ("MN", None), ("RU", None)],
    "Congo Free State (DR Congo)": [("CD", None)],
    "Croatia and Slovenia (then Austrian Empire)": [("HR", None), ("SI", None)],
    "Czech Republic": [("CZ", None)],
    "Czech Republic (then Austria-Hungary)": [("CZ", None)],
    "Czech Republic (then Austrian Empire)": [("CZ", None)],
    "Czechoslovakia (now Czech Republic)": [("CZ", None)],
    "Czechoslovakia (now Czechia)": [("CZ", None)],
    "Czechoslovakia and Poland (now Czech Republic and Poland)": [("CZ", None), ("PL", None)],
    "Djibouti and Ethiopia": [("DJ", None), ("ET", None)],
    "Dutch East Indies": [("ID", None)],
    "England": [("GB", "England")],
    "France (about Senegal)": [("FR", None)],
    "France (engine for Algeria)": [("FR", None)],
    "France (then Kingdom of Sardinia)": [("FR", None)],
    "France and Germany (new border)": [("FR", None), ("DE", None)],
    "France, about Ethiopia and Djibouti": [("FR", None)],
    "French Somaliland (now Djibouti)": [("DJ", None)],
    "Gaza (then under Egypt)": [("PS", None)],
    "Germany (Baden)": [("DE", "Baden-Wurttemberg")],
    "Germany (Bavaria)": [("DE", "Bavaria")],
    "Germany (Grand Duchy of Baden)": [("DE", "Baden-Wurttemberg")],
    "Germany (Kingdom of Bavaria)": [("DE", "Bavaria")],
    "Germany (Kingdom of Saxony)": [("DE", "Saxony")],
    "Germany (Kingdom of Württemberg)": [("DE", "Baden-Wurttemberg")],
    "Germany (then Prussia)": [("DE", None)],
    "Germany, for a train from Poland": [("DE", None)],
    "Ghana (then Gold Coast)": [("GH", None)],
    "Gold Coast (Ghana)": [("GH", None)],
    "Hungary (then Austria-Hungary)": [("HU", None)],
    "India (British)": [("IN", None)],
    "India (now Bangladesh)": [("BD", None)],
    "India (now Pakistan)": [("PK", None)],
    "Italy (now Italy, Slovenia and Croatia)": [("IT", None), ("SI", None), ("HR", None)],
    "Italy (then Grand Duchy of Tuscany)": [("IT", None)],
    "Italy (then Kingdom of Sardinia)": [("IT", None)],
    "Italy (then Kingdom of the Two Sicilies)": [("IT", None)],
    "Italy (then Papal States)": [("IT", None)],
    "Jordan and Saudi Arabia": [("JO", None), ("SA", None)],
    "Kenya (then British East Africa)": [("KE", None)],
    "Kenya (then East Africa Protectorate)": [("KE", None)],
    "Kenya and Uganda": [("KE", None), ("UG", None)],
    "Korea": [("KR", None), ("KP", None)],
    "Korea (then under Japanese rule)": [("KR", None), ("KP", None)],
    "Laos and Cambodia (then French Indochina)": [("LA", None), ("KH", None)],
    "Lithuania (then Russian Empire)": [("LT", None)],
    "Lithuania (under German occupation)": [("LT", None)],
    "Malaya": [("MY", None)],
    "Mali (then French Sudan)": [("ML", None)],
    "Mozambique (then Portuguese East Africa)": [("MZ", None)],
    "Netherlands": [("NL", None)],
    "Netherlands; Germany": [("NL", None), ("DE", None)],
    "Northern Ireland": [("GB", "Northern Ireland")],
    "Ottoman Empire (now Saudi Arabia)": [("SA", None)],
    "Ottoman Empire (now Syria)": [("SY", None)],
    "Ottoman Empire (now Turkey)": [("TR", None)],
    "Ottoman Empire (now Turkey, Syria and Iraq)": [("TR", None), ("SY", None), ("IQ", None)],
    "Ottoman Empire (now Turkey, Syria, Jordan and Saudi Arabia)": [("TR", None), ("SY", None), ("JO", None), ("SA", None)],
    "Palestine": [("IL", None), ("PS", None)],
    "Palestine (British Mandate)": [("IL", None), ("PS", None)],
    "Panama (then New Granada)": [("PA", None)],
    "Poland (then Austria-Hungary)": [("PL", None)],
    "Poland (then Germany)": [("PL", None)],
    "Poland (then Prussia)": [("PL", None)],
    "Poland (then under Russia)": [("PL", None)],
    "Republic of Texas": [("US", "Texas")],
    "Romania (then Austria-Hungary)": [("RO", None)],
    "Romania and Bulgaria": [("RO", None), ("BG", None)],
    "Russia (Russian Empire)": [("RU", None)],
    "Russia (Russian Empire); now Russia, Belarus": [("RU", None), ("BY", None)],
    "Russia (Soviet Russia)": [("RU", None)],
    "Russia (now Estonia and Latvia)": [("EE", None), ("LV", None)],
    "Russia (now Ukraine)": [("UA", None)],
    "Scotland": [("GB", "Scotland")],
    "Senegal and Mali (then French Sudan)": [("SN", None), ("ML", None)],
    "Siam (Thailand)": [("TH", None)],
    "Siam (now Thailand)": [("TH", None)],
    "South Africa (then Cape Colony)": [("ZA", None)],
    "South Africa (then Natal)": [("ZA", None)],
    "Soviet Russia (now Russia)": [("RU", None)],
    "Soviet Union (Transcaucasia, outside present-day Russia)": [("GE", None), ("AM", None), ("AZ", None)],
    "Soviet Union (now Russia)": [("RU", None)],
    "Syria / Palestine": [("SY", None), ("IL", None), ("PS", None)],
    "Taiwan (then under Japanese rule)": [("TW", None)],
    "Tanzania and Zambia": [("TZ", None), ("ZM", None)],
    "Texas": [("US", "Texas")],
    "Tonkin (French Indochina, now Vietnam)": [("VN", None)],
    "Trinidad": [("TT", None)],
    "Turkey (Ottoman Empire)": [("TR", None)],
    "United Kingdom (England and Scotland)": [("GB", "England"), ("GB", "Scotland")],
    "United Kingdom (England)": [("GB", "England")],
    "United Kingdom (Scotland and England)": [("GB", "Scotland"), ("GB", "England")],
    "United Kingdom (about Gold Coast)": [("GB", None)],
    "United Kingdom (about Nigeria)": [("GB", None)],
    "United Kingdom, about Kenya and Uganda": [("GB", None)],
    "United States (Texas)": [("US", "Texas")],
    "United States and Canada": [("US", None), ("CA", None)],
    "Vietnam (then French Indochina)": [("VN", None)],
    "Wales": [("GB", "Wales")],
    "Yugoslavia (now Croatia)": [("HR", None)],
    "Yugoslavia (now Serbia and Montenegro)": [("RS", None), ("ME", None)],
    "Yugoslavia (now Serbia)": [("RS", None)],
    "Yugoslavia (now Slovenia, Croatia and Serbia)": [("SI", None), ("HR", None), ("RS", None)],
    "Yugoslavia (then Kingdom of Serbs, Croats and Slovenes; now Serbia)": [("RS", None)],
    "Zambia (then Northern Rhodesia)": [("ZM", None)],
    "Zimbabwe (then Southern Rhodesia)": [("ZW", None)],
    "Zimbabwe and Zambia (then Rhodesia)": [("ZW", None), ("ZM", None)],
}

# Names used in the news for a state or province that GeoNames spells differently.
# The value is a list of today's admin1 names, in English, for that one country.
ADMIN_ALIAS = {
    "US": {
        "utah territory": ["Utah"],
        "wyoming territory": ["Wyoming"],
        "idaho territory": ["Idaho"],
        "washington territory": ["Washington"],
        "arizona territory": ["Arizona"],
        "new mexico territory": ["New Mexico"],
        "dakota territory": ["North Dakota", "South Dakota"],
        "d c": ["District of Columbia"],
        "dc": ["District of Columbia"],
        "washington dc": ["District of Columbia"],
        "washington d c": ["District of Columbia"],
    },
    "DE": {
        "baden": ["Baden-Wurttemberg"],
        "wurttemberg": ["Baden-Wurttemberg"],
        "westphalia": ["North Rhine-Westphalia"],
        "westfalen": ["North Rhine-Westphalia"],
    },
    "CA": {"newfoundland": ["Newfoundland and Labrador"]},
    "GB": {
        "middlesex": ["England"], "surrey": ["England"], "kent": ["England"], "essex": ["England"],
        "yorkshire": ["England"], "lancashire": ["England"], "cheshire": ["England"],
        "somerset": ["England"], "devon": ["England"], "cornwall": ["England"], "dorset": ["England"],
        "hampshire": ["England"], "sussex": ["England"], "norfolk": ["England"], "suffolk": ["England"],
        "cambridgeshire": ["England"], "lincolnshire": ["England"], "nottinghamshire": ["England"],
        "derbyshire": ["England"], "leicestershire": ["England"], "warwickshire": ["England"],
        "worcestershire": ["England"], "staffordshire": ["England"], "shropshire": ["England"],
        "herefordshire": ["England"], "gloucestershire": ["England"], "oxfordshire": ["England"],
        "berkshire": ["England"], "buckinghamshire": ["England"], "hertfordshire": ["England"],
        "bedfordshire": ["England"], "northamptonshire": ["England"], "huntingdonshire": ["England"],
        "rutland": ["England"], "wiltshire": ["England"], "durham": ["England"],
        "northumberland": ["England"], "cumberland": ["England"], "westmorland": ["England"],
        "glamorgan": ["Wales"], "glamorganshire": ["Wales"], "carmarthenshire": ["Wales"],
        "pembrokeshire": ["Wales"], "denbighshire": ["Wales"], "flintshire": ["Wales"],
        "monmouthshire": ["Wales"], "cardiganshire": ["Wales"], "brecknockshire": ["Wales"],
        "radnorshire": ["Wales"], "montgomeryshire": ["Wales"], "merionethshire": ["Wales"],
        "anglesey": ["Wales"], "caernarfonshire": ["Wales"], "carnarvonshire": ["Wales"],
        "lanarkshire": ["Scotland"], "midlothian": ["Scotland"], "aberdeenshire": ["Scotland"],
        "ayrshire": ["Scotland"], "fife": ["Scotland"], "perthshire": ["Scotland"],
        "renfrewshire": ["Scotland"], "fifeshire": ["Scotland"],
    },
    "IE": {
        "dublin": ["Leinster"], "county dublin": ["Leinster"], "wicklow": ["Leinster"],
        "county wicklow": ["Leinster"], "wexford": ["Leinster"], "county wexford": ["Leinster"],
        "carlow": ["Leinster"], "kildare": ["Leinster"], "meath": ["Leinster"], "westmeath": ["Leinster"],
        "louth": ["Leinster"], "longford": ["Leinster"], "laois": ["Leinster"], "queen's county": ["Leinster"],
        "offaly": ["Leinster"], "king's county": ["Leinster"], "kilkenny": ["Leinster"],
        "cork": ["Munster"], "county cork": ["Munster"], "kerry": ["Munster"], "county kerry": ["Munster"],
        "limerick": ["Munster"], "tipperary": ["Munster"], "waterford": ["Munster"], "clare": ["Munster"],
        "county clare": ["Munster"], "galway": ["Connacht"], "mayo": ["Connacht"], "roscommon": ["Connacht"],
        "sligo": ["Connacht"], "leitrim": ["Connacht"], "donegal": ["Ulster"], "cavan": ["Ulster"],
        "monaghan": ["Ulster"],
    },
}

NOTE_PAREN = re.compile(
    r"\s*\([^)]*\b(?:then|now|formerly|opinion|not stated|place not|town not|abstract|contest|"
    r"telegram|spur|division|route|order of)\b[^)]*\)", re.I)
LINE_CLAUSE = re.compile(r"(?i)^(.+?),\s+on the\s+.+\bline\b.*$")
PROX = re.compile(
    r"(?i)(?:near|opposite|outside|off|in front of|close to|next to|vicinity of|outskirts of|edge of|"
    r"(?:about\s+)?\d[\d,]*\s*(?:miles?|kilometres?|kilometers?|km|yards?)\s+"
    r"(?:north|south|east|west|northeast|northwest|southeast|southwest|above|below|from)\s+(?:of\s+)?|"
    r"(?:a\s+)?few\s+miles?\s+(?:north|south|east|west|northeast|northwest|southeast|southwest|above|below|from)\s+(?:of\s+)?|"
    r"(?:a\s+)?(?:mile|miles)\s+and\s+a\s+(?:half|quarter)\s+from|"
    r"(?:north|south|east|west|northeast|northwest|southeast|southwest|above|below)\s+of|"
    r"above|below)\b")
SHORT_TAIL = re.compile(
    r"\s+(?:an der|am|auf der|im|in der|sur|sous|lez|upon|regis)\b.*$"
    r"|\s+(?:le|la|de|du|des|di|del)\s+\S.*$")
FACILITY_TAIL = re.compile(
    r"(?i)\s+(?:station|depot|yard|yards|junction|bridge|tunnel|viaduct|terminal|terminus|"
    r"halt|crossing|platform|wharf|quay|pier|sidings?|roundhouse)s?$")
RIVERISH = re.compile(r"(?i)\b(?:river|creek|bayou|canal|railway|railroad|line)\b")
REGION_LEAD = re.compile(r"^(?:northern|southern|eastern|western|central|north|south|east|west)\s+(.+)$")
# A word for a whole region, not the town that happens to share the name.
REGION_NAMES = {"new england"}
FACILITY_WORD = re.compile(
    r"(?i)\b(?:stations?|depots?|yards?|junctions?|bridges?|streets?|avenues?|roads?|wharves|wharfs?|"
    r"quays?|piers?|tunnels?|viaducts?|platforms?|halts?|sidings?|terminals?|terminuses?|termini|"
    r"roundhouses?|crossings?|houses?|hotels?|parks?|squares?|plazas?|sheds?|towers?|works|shops?|cross)\b")


def fold(text):
    """Lower case, drop accents and punctuation, and expand St, Mt and Ft."""
    text = text.replace("ß", "ss")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.casefold()
    for a, b in (("æ", "ae"), ("œ", "oe"), ("ø", "o"), ("ł", "l"), ("đ", "d"), ("ð", "d"), ("þ", "th")):
        text = text.replace(a, b)
    text = text.replace("'", "").replace("’", "").replace("`", "")
    text = re.sub(r"[^a-z0-9]+", " ", text)
    text = re.sub(r"\bst\b", "saint", text)
    text = re.sub(r"\bmt\b", "mount", text)
    text = re.sub(r"\bft\b", "fort", text)
    return " ".join(text.split())


def short_form(name):
    """'Hohenau an der March' is also just Hohenau. None when nothing was dropped."""
    folded = fold(name)
    short = SHORT_TAIL.sub("", folded)
    if short != folded and len(short) >= 4 and short not in ALT_SKIP:
        return short
    return None


def news_rows(news_dir):
    paths = []
    for name in os.listdir(news_dir):
        m = re.fullmatch(r"batch-(\d+)\.csv", name)
        if m:
            paths.append((int(m.group(1)), os.path.join(news_dir, name)))
    for _, path in sorted(paths):
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                yield row


def load_countries(path):
    """Modern GeoNames country name -> ISO code. Header and comments are skipped."""
    out = {}
    codes = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 5 or parts[0] == "ISO":
                continue
            codes.add(parts[0])
            name = fold(parts[4])
            out.setdefault(name, parts[0])
            if name.startswith("the "):
                out.setdefault(name[4:], parts[0])
    return out, codes


def load_admin(path):
    """(country, folded English name) -> list of admin1 codes as cities500 writes them."""
    by_name = {}
    code_name = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 3 or "." not in parts[0]:
                continue
            cc, code = parts[0].split(".", 1)
            code_name[(cc, code)] = parts[1]
            for label in (parts[1], parts[2]):
                by_name.setdefault((cc, fold(label)), [])
                if code not in by_name[(cc, fold(label))]:
                    by_name[(cc, fold(label))].append(code)
    return by_name, code_name


class Gazetteer:
    def __init__(self, folder):
        self.modern, self.iso = load_countries(os.path.join(folder, "countryInfo.txt"))
        self.admin_by_name, self.admin_title = load_admin(os.path.join(folder, "admin1CodesASCII.txt"))
        self.primary = {}
        self.primary_c = {}
        self.short = {}
        self.short_c = {}
        self.alt = {}
        self.alt_c = {}
        self.country_names = set(self.modern)
        self.admin_names = {name for (_, name) in self.admin_by_name}
        self._check_old()
        self._load_cities(os.path.join(folder, "cities500.txt"))

    def _check_old(self):
        bad = []
        for label, slots in OLD_COUNTRIES.items():
            for cc, admin in slots:
                if cc not in self.iso:
                    bad.append(f"{label}: unknown country {cc}")
                elif admin and not self._admin_codes(cc, admin):
                    bad.append(f"{label}: unknown admin {admin} in {cc}")
        for cc, aliases in ADMIN_ALIAS.items():
            for alias, names in aliases.items():
                for name in names:
                    if not self._admin_codes(cc, name):
                        bad.append(f"alias {cc} {alias}: unknown admin {name}")
        if bad:
            raise SystemExit("gazetteer does not contain:\n" + "\n".join(bad))

    def _admin_codes(self, cc, phrase):
        return list(self.admin_by_name.get((cc, fold(phrase)), []))

    def _add(self, index, key, rec):
        bucket = index.setdefault(key, [])
        if rec[0] not in {r[0] for r in bucket}:
            bucket.append(rec)

    def _load_cities(self, path):
        cities = []
        primary_norm = {}
        with open(path, encoding="utf-8") as f:
            for line in f:
                p = line.rstrip("\n").split("\t")
                if len(p) < 11 or p[6] != "P" or p[7] in SKIP_CODE:
                    continue
                rec = (p[0], p[1], p[4], p[5], p[8], p[10], self.admin_title.get((p[8], p[10]), ""))
                cities.append((rec, p[2], p[3]))
                for label in (p[1], p[2]):
                    key = fold(label)
                    if key:
                        primary_norm.setdefault((p[8], key), set()).add(p[0])
                        self._add(self.primary, (p[8], p[10], key), rec)
                        self._add(self.primary_c, (p[8], key), rec)
                    short = short_form(label)
                    if short and short != key:
                        self._add(self.short, (p[8], p[10], short), rec)
                        self._add(self.short_c, (p[8], short), rec)
        for rec, ascii_name, alts in cities:
            cc = rec[4]
            owned = {fold(rec[1]), fold(ascii_name)}
            for raw in alts.split(","):
                if not raw or raw.startswith("http") or re.fullmatch(r"[A-Z0-9]{2,4}", raw):
                    continue
                if any(ch.isdigit() for ch in raw) or len(raw) > 40:
                    continue
                key = fold(raw)
                if not key or len(key) < 4 or len(key.split()) > 4 or key in ALT_SKIP or key in owned:
                    continue
                others = primary_norm.get((cc, key), set())
                if others and others != {rec[0]}:
                    continue  # this spelling is another town's own name; do not borrow it
                self._add(self.alt, (cc, rec[5], key), rec)
                self._add(self.alt_c, (cc, key), rec)

    def country_slots(self, raw):
        """List of (iso, admin code or None). Empty list means the label is not mapped."""
        text = (raw or "").strip()
        if not text:
            return []
        if text in OLD_COUNTRIES:
            slots = []
            for cc, admin in OLD_COUNTRIES[text]:
                if admin:
                    slots.extend((cc, code) for code in self._admin_codes(cc, admin))
                else:
                    slots.append((cc, None))
            return slots
        iso = self.modern.get(fold(text))
        if iso:
            return [(iso, None)]
        return []

    def admin_codes(self, phrase, ccs):
        """Admin codes the phrase names, limited to these countries. Empty if it names none."""
        n = fold(phrase)
        found = []
        for cc in ccs:
            names = ADMIN_ALIAS.get(cc, {}).get(n)
            if names is None and n.endswith(" city"):
                names = ADMIN_ALIAS.get(cc, {}).get(n[:-5])
            if names:
                for name in names:
                    for code in self._admin_codes(cc, name):
                        found.append((cc, code))
                continue
            shorter = n
            for prefix in ("kingdom of ", "grand duchy of ", "free state of ", "state of ",
                           "province of ", "republic of "):
                if shorter.startswith(prefix):
                    shorter = shorter[len(prefix):]
            for code in self._admin_codes(cc, n) or self._admin_codes(cc, shorter):
                found.append((cc, code))
            if not self._admin_codes(cc, n) and n.endswith(" city"):
                for code in self._admin_codes(cc, n[:-5]):
                    found.append((cc, code))
        return found

    def hits(self, slots, name, kind):
        """kind is full (the town's own name), short (Hohenau for Hohenau an der March) or alt."""
        key = fold(name)
        if not key:
            return []
        table = {"full": self.primary, "short": self.short, "alt": self.alt}[kind]
        table_c = {"full": self.primary_c, "short": self.short_c, "alt": self.alt_c}[kind]
        found = {}
        for cc, adm in slots:
            bucket = table.get((cc, adm, key), []) if adm else table_c.get((cc, key), [])
            for rec in bucket:
                found[rec[0]] = rec
        return list(found.values())


def in_range(lat, lon):
    try:
        la, lo = float(lat), float(lon)
    except (TypeError, ValueError):
        return False
    return -90 <= la <= 90 and -180 <= lo <= 180


def is_county(phrase):
    n = fold(phrase)
    return n.startswith("county ") or n.startswith("counties ") or n.endswith(" county")


def aliases(core):
    """A name plus a parenthetical other spelling, such as Benbrook for Ben Brook."""
    names = []
    base = re.sub(r"\s*\([^)]*\)", " ", core).strip()
    if base:
        names.append(base)
    for inner in re.findall(r"\(([^)]+)\)", core):
        if not re.search(r"(?i)\b(?:then|now|formerly|not|opinion)\b", inner):
            names.append(inner.strip())
    if not names:
        names.append(core.strip())
    out, seen = [], set()
    for name in names:
        name = re.sub(r"\s+", " ", name).strip(" ,")
        if name and fold(name) not in seen:
            seen.add(fold(name))
            out.append(name)
    return out


def looks_several(place):
    if ";" in place:
        return True
    if re.search(r"[A-Za-z]\s*/\s*[A-Za-z]", place):
        return True
    if re.search(r"(?i)\bbetween\b.+\band\b", place):
        return True
    tmp = re.sub(r"(?i)\b(?:close|next)\s+to\b", " ", place)
    if re.search(r"(?i)\b(?:to|toward|towards)\b", tmp):
        return True
    if re.search(r"(?i)\bfrom\b", place) and not re.search(
            r"(?i)\b(?:mile|miles|kilometre|kilometres|kilometer|kilometers|km|yard|yards|half)\b"
            r".{0,30}\bfrom\b", place):
        return True
    ands = re.findall(r"(?i)\band\b", place)
    if ands:
        if len(ands) == 1 and re.search(r"(?i)\bmiles?\s+and\s+a\s+(?:half|quarter)\b", place):
            return False
        if len(ands) == 1 and re.search(r"(?i)\band\b.{0,40}\b(?:streets?|avenues?|roads?)\b", place):
            return False
        return True
    return False


def only_region(phrase, gaz):
    n = fold(phrase)
    if not n:
        return False
    if n in gaz.country_names or n in gaz.admin_names or n in REGION_NAMES:
        return True
    m = REGION_LEAD.match(n)
    if m and (m.group(1) in gaz.country_names or m.group(1) in gaz.admin_names):
        return True
    return False


def prox_spans(place):
    kept, end = [], -1
    for m in PROX.finditer(place):
        if m.start() >= end:
            kept.append(m)
            end = m.end()
    return kept


def strip_facility(name):
    """('Jaromer station') -> 'Jaromer'. A bare 'Union depot' has no town left."""
    stripped = FACILITY_TAIL.sub("", name).strip()
    if not stripped or stripped == name:
        return name, False
    if fold(stripped) in {"union", "central", "main", "north", "south", "east", "west", "city", "new", "old"}:
        return "", True
    return stripped, True


def candidate_names(core):
    """Names to look up, and whether a station or depot word was cut off the end."""
    names, stripped = [], False
    for name in aliases(core):
        town, was_facility = strip_facility(name)
        stripped = stripped or was_facility
        if town:
            names.append(town)
        elif not was_facility:
            names.append(name)
    return names, stripped


def unresolved_label(phrase):
    """A trailing word such as Bengal or Vizcaya that is not a town we can check."""
    if RIVERISH.search(phrase):
        return False
    if re.search(r"(?i)\b(?:station|depot|yards?|bridges?|streets?|avenues?|roads?|tunnels?|"
                 r"wharves|wharf|quays?|piers?|junctions?|houses?|hotels?|parks?|squares?|"
                 r"lines?|railways?|railroads?|viaducts?)\b", phrase):
        return False
    words = fold(phrase).split()
    return 1 <= len(words) <= 4


class Parsed:
    def __init__(self, kind, precision="town", names=None, admins=None, exact_only=False):
        self.kind = kind            # "place" or a reason_empty string
        self.precision = precision
        self.names = names or []
        self.admins = admins        # list of (cc, code), or None when the text gave no state
        self.exact_only = exact_only


def parse_simple(phrase, gaz, ccs, admin_locked=False):
    parts = [p.strip() for p in phrase.split(",") if p.strip()]
    if not parts:
        return Parsed("no place named")
    if len(parts) > 3:
        return Parsed("route or several places")
    if only_region(parts[0] if len(parts) == 1 else phrase, gaz) and len(parts) == 1:
        return Parsed("only a country, region, river or line")
    admins = None
    unchecked_county = False
    if len(parts) >= 2 and fold(parts[-1]) in gaz.country_names:
        parts = parts[:-1]
    if len(parts) >= 2:
        found = gaz.admin_codes(parts[-1], ccs)
        if found:
            admins = found
            parts = parts[:-1]
        elif is_county(parts[-1]):
            unchecked_county = admins is None and not admin_locked
            parts = parts[:-1]
    if not parts:
        return Parsed("only a country, region, river or line")
    if len(parts) == 2 and is_county(parts[1]):
        unchecked_county = admins is None and not admin_locked
        parts = parts[:1]
    if len(parts) == 1 and is_county(parts[0]):
        return Parsed("only a country, region, river or line")
    if unchecked_county:
        return Parsed("subdivision not in the gazetteer")
    precision = "town"
    if len(parts) == 2:
        first, _ = candidate_names(parts[0])
        second, _ = candidate_names(parts[1])
        slots = [(cc, None) for cc in ccs]
        def known(names):
            for name in names:
                if gaz.hits(slots, name, "full") or gaz.hits(slots, name, "short") or gaz.hits(slots, name, "alt"):
                    return True
            return False
        first_known, second_known = known(first), known(second)
        if first_known and second_known:
            return Parsed("route or several places")
        if second_known and not first_known:
            # "Coburg, Melbourne" names a suburb we do not have. Do not substitute the city.
            # "Brackenridge Park, San Antonio" does name the town of the park.
            if not FACILITY_WORD.search(parts[0]):
                return Parsed("no matching town")
            parts = [parts[1]]
            precision = "station or street in town"
        elif unresolved_label(parts[1]) and admins is None and not admin_locked:
            return Parsed("subdivision not in the gazetteer")
        else:
            parts = [parts[0]]
    if len(parts) == 2 and is_county(parts[0]):
        return Parsed("only a country, region, river or line")
    if len(parts) != 1:
        return Parsed("route or several places")
    names, stripped = candidate_names(parts[0])
    if not names:
        return Parsed("town not named")
    if any(RIVERISH.search(name) for name in names):
        return Parsed("only a country, region, river or line")
    if any(only_region(name, gaz) for name in names) and admins is None:
        return Parsed("only a country, region, river or line")
    if any(len(fold(name).split()) > 6 for name in names):
        return Parsed("no matching town")
    return Parsed("place", precision, names, admins, exact_only=stripped)


def too_far(fragment):
    """'120 miles north of' is not near that town. A few miles still is."""
    match = re.search(r"(\d[\d,]*)\s*(miles?|kilometres?|kilometers?|km)\b", fragment, re.I)
    if not match:
        return False
    number = int(match.group(1).replace(",", ""))
    return number > 30 if match.group(2).lower().startswith("mile") else number > 50


def parse_place(place, gaz, ccs, admin_locked=False):
    text = NOTE_PAREN.sub(" ", place)
    text = re.sub(r"\s+", " ", text).strip(" ,")
    m = LINE_CLAUSE.match(text)
    if m and not re.search(r"(?i)\b(?:to|between|and)\b", m.group(1)):
        text = m.group(1).strip(" ,")
    if not text:
        return Parsed("no place named")
    if looks_several(text):
        return Parsed("route or several places")
    if only_region(text, gaz):
        return Parsed("only a country, region, river or line")
    marks = prox_spans(text)
    precision_lock = None
    if len(marks) >= 2:
        return Parsed("route or several places")
    if len(marks) == 1:
        before = text[:marks[0].start()].strip(" ,.")
        before = re.sub(r"(?i)^(about|around|just|some)\s+", "", before).strip()
        if before and fold(before) not in {"eastern", "western", "northern", "southern", "central",
                                            "north", "south", "east", "west", "northeast", "northwest",
                                            "southeast", "southwest"}:
            return Parsed("route or several places")
        if too_far(marks[0].group(0)):
            return Parsed("no matching town")
        text = re.sub(r"(?i)^the\s+", "", text[marks[0].end():].strip(" ,"))
        precision_lock = "near town"
        if not text or looks_several(text):
            return Parsed("route or several places" if text else "no place named")
    parsed = parse_simple(text, gaz, ccs, admin_locked)
    if precision_lock and parsed.kind == "place":
        parsed.precision = precision_lock
    return parsed


def narrow(country_slots, place_admins):
    if place_admins is None:
        return list(country_slots)
    want = set(place_admins)
    out = []
    for cc, adm in country_slots:
        if adm is None:
            out.extend(slot for slot in want if slot[0] == cc)
        elif (cc, adm) in want:
            out.append((cc, adm))
    return out


def lookup(gaz, parsed, country_slots):
    slots = narrow(country_slots, parsed.admins)
    if not slots:
        return None, "no matching town"
    found = {}
    how = {}
    for name in parsed.names:
        kinds = ("full",) if parsed.exact_only else ("full", "short", "alt")
        seen = set()
        for kind in kinds:
            for rec in gaz.hits(slots, name, kind):
                if rec[0] in seen:
                    continue
                seen.add(rec[0])
                found[rec[0]] = rec
                how.setdefault(rec[0], set()).add("alternate" if kind == "alt" else "name")
    if not found:
        return None, "no matching town"
    if len(found) > 1:
        return None, "two possible places"
    rec = next(iter(found.values()))
    # "Woosung (Wusong)" gives two spellings. The town's own name has to be one of them,
    # so a stray alternate such as Tongling's "Wusong" does not win.
    if len(parsed.names) > 1:
        official = fold(rec[1])
        short = short_form(rec[1])
        if not any(fold(q) in {official, short} or official.startswith(fold(q) + " ") for q in parsed.names):
            return None, "no matching town"
    stated = all(adm for _, adm in slots)
    alt = how[rec[0]] == {"alternate"}
    where = "the stated state" if stated else "the country"
    rule = f"unique {'alternate name' if alt else 'name'} in {where}"
    return rec, rule


def blank(record_id, place, reason):
    return {"record_id": record_id, "place_as_written": place, "latitude": "", "longitude": "",
            "geonames_id": "", "geonames_name": "", "admin1": "", "country_code": "",
            "precision": "", "match_rule": "", "reason_empty": reason}


def place_row(row, gaz):
    record_id = (row.get("id") or "").strip()
    place = (row.get("place") or "").strip()
    lat, lon = (row.get("latitude") or "").strip(), (row.get("longitude") or "").strip()
    if lat and lon and in_range(lat, lon):
        return {"record_id": record_id, "place_as_written": place, "latitude": lat, "longitude": lon,
                "geonames_id": "", "geonames_name": "", "admin1": "", "country_code": "",
                "precision": "given in record", "match_rule": "given in record", "reason_empty": ""}
    if not place:
        return blank(record_id, place, "no place named")
    slots = gaz.country_slots(row.get("country") or "")
    ccs = list(dict.fromkeys(cc for cc, _ in slots))
    locked = bool(slots) and all(adm for _, adm in slots)
    parsed = parse_place(place, gaz, ccs or [], locked)
    if parsed.kind != "place":
        return blank(record_id, place, parsed.kind)
    if not slots:
        return blank(record_id, place, "country not mapped")
    rec, rule = lookup(gaz, parsed, slots)
    if rec is None:
        return blank(record_id, place, rule)
    return {"record_id": record_id, "place_as_written": place, "latitude": rec[2], "longitude": rec[3],
            "geonames_id": rec[0], "geonames_name": rec[1], "admin1": rec[6], "country_code": rec[4],
            "precision": parsed.precision, "match_rule": rule, "reason_empty": ""}


def write_csv(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def report(rows):
    placed = [r for r in rows if r["latitude"]]
    empty = [r for r in rows if not r["latitude"]]
    reasons = {}
    for r in empty:
        reasons[r["reason_empty"]] = reasons.get(r["reason_empty"], 0) + 1
    print(f"placed {len(placed)}")
    print(f"empty {len(empty)}")
    print(f"total {len(rows)}")
    for reason in sorted(reasons):
        print(f"{reason} {reasons[reason]}")


def main(argv):
    parser = argparse.ArgumentParser(description="Place railroad news stories from a GeoNames gazetteer.")
    parser.add_argument("--gazetteer", required=True, help="folder with cities500.txt, admin1CodesASCII.txt and countryInfo.txt")
    parser.add_argument("--report", action="store_true", help="print how many stories were placed and why the rest were not")
    args = parser.parse_args(argv)
    here = os.path.dirname(os.path.abspath(__file__))
    news = os.path.dirname(here)
    try:
        gaz = Gazetteer(args.gazetteer)
    except OSError as e:
        print(f"cannot read gazetteer: {e}", file=sys.stderr)
        return 2
    rows = [place_row(row, gaz) for row in news_rows(news)]
    write_csv(os.path.join(news, "index", "locations.csv"), rows)
    if args.report:
        report(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
