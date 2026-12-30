"""Checks for the one-scale freight table."""
import csv
import os
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import one_scale as scale


class OneScaleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.units = scale.load_units()
        cls.exchange = scale.load_exchange()

    def test_sterling_8s_8d(self):
        got, _how = scale.to_major("8s 8d", "lsd", [1890])
        self.assertEqual(scale.fmt(got), scale.fmt(Decimal(8) / 20 + Decimal(8) / 240))

    def test_sterling_pounds_shillings_pence(self):
        got, _how = scale.to_major("£9 11s 6d", "lsd", [1890])
        self.assertEqual(got, Decimal("9.575"))

    def test_sterling_106_over_8(self):
        got, _how = scale.to_major("106/8", "lsd", [1890])
        self.assertEqual(scale.fmt(got), scale.fmt(Decimal(106) / 20 + Decimal(8) / 240))

    def test_us_ton_is_2000_lb(self):
        unit = self.units["ton-mile"]
        mass, _why = scale.mass_from_unit(unit, "United States", "RATE-000-000")
        self.assertEqual(mass, Decimal(2000) * scale.LB_KG)

    def test_britain_ton_is_2240_lb(self):
        unit = self.units["ton-mile"]
        mass, _why = scale.mass_from_unit(unit, "Britain", "RATE-000-000")
        self.assertEqual(mass, Decimal(2240) * scale.LB_KG)

    def test_mile_to_kilometre(self):
        # Named check: 1 mile is 1.609344 km, and a one-dollar ton-mile uses that.
        self.assertEqual(scale.MILE_KM, Decimal("1.609344"))
        row = {
            "id": "RATE-TEST-001", "country": "United States", "year": "1950",
            "amount": "1", "currency": "US dollars", "per_unit": "ton-mile",
            "distance": "", "summary": "", "cargo": "", "rate_kind": "",
        }
        out = scale.convert_row(row, self.units, self.exchange, {})
        mass = Decimal(2000) * scale.LB_KG
        dist = Decimal("1.609344")
        expected = scale.fmt(Decimal(1) / (mass / 1000) / dist)
        self.assertEqual(out["distance_km"], "1.609344")
        self.assertEqual(out["usd_per_tonne_km"], expected)
        self.assertEqual(out["reason_not_converted"], "")

    def test_missing_exchange_rate_leaves_reason(self):
        # 1940 has no sterling row. 1919 does, so it is no longer the blank case.
        row = {
            "id": "RATE-TEST-002", "country": "Britain", "year": "1940",
            "amount": "1", "currency": "British pounds", "per_unit": "ton-mile",
            "distance": "", "summary": "", "cargo": "", "rate_kind": "",
        }
        out = scale.convert_row(row, self.units, self.exchange, {})
        self.assertEqual(out["usd_per_tonne_km"], "")
        self.assertIn("no exchange rate", out["reason_not_converted"])

    def test_parcel_without_tons_has_no_mass(self):
        unit = scale.classify_unit("other: package of 112 lbs")
        self.assertEqual(unit["mass_rule"], "none")
        self.assertEqual(self.units["other: package of 112 lbs"]["mass_rule"], "none")

    def test_units_file_matches_classifier(self):
        labels = {row.get("per_unit") or "" for row in scale.iter_rates()}
        self.assertEqual(labels, set(self.units))
        for label in labels:
            got = scale.classify_unit(label)
            stored = self.units[label]
            for key in ("mass_rule", "mass_kg", "mass_n", "distance_unit", "distance_n", "not_a_price"):
                self.assertEqual(stored[key], got[key], "%s %s" % (label, key))

    def test_every_rate_id_once(self):
        built = scale.build_rows()
        ids = [row["id"] for row in built]
        source = [row["id"] for row in scale.iter_rates()]
        self.assertEqual(ids, source)
        self.assertEqual(len(ids), len(set(ids)))
        converted = sum(1 for row in built if row["usd_per_tonne_km"])
        blank = sum(1 for row in built if not row["usd_per_tonne_km"])
        self.assertEqual(converted + blank, len(ids))
        self.assertTrue(all(row["reason_not_converted"] for row in built if not row["usd_per_tonne_km"]))

    def test_one_row_per_currency_and_year(self):
        seen = {}
        for row in self.exchange:
            self.assertTrue(row["source_link"], row["currency"])
            for year in range(int(row["year_from"]), int(row["year_to"]) + 1):
                key = (row["currency"], year)
                self.assertNotIn(key, seen, "%s %s" % key)
                seen[key] = row

    def test_every_label_has_a_name_row(self):
        names = scale.load_currency_names()
        known = {row["currency"] for row in names}
        labels = {(row.get("currency") or "").strip() for row in scale.iter_rates()}
        self.assertEqual(labels - known, set())

    def test_converted_years_have_a_sourced_rate(self):
        covered = {}
        for row in self.exchange:
            for year in range(int(row["year_from"]), int(row["year_to"]) + 1):
                covered[(row["currency"], year)] = row
        built = scale.build_rows()
        source = {row["id"]: row for row in scale.iter_rates()}
        for row in built:
            if not row["usd_per_tonne_km"]:
                continue
            years = scale.years_of(source[row["id"]]["year"])
            self.assertIsNotNone(years, row["id"])
            for year in years:
                hit = covered.get((row["currency_code"], year))
                self.assertIsNotNone(hit, "%s %s" % (row["id"], year))
                self.assertTrue(hit["source_link"], row["id"])

    def test_gap_years_are_not_filled(self):
        """A year on the empty list is not given a rate, and it does not convert.

        The US dollar is the scale itself and needs no yearly average.
        """
        path = os.path.join(scale.DERIVED, "exchange-gaps-empty.csv")
        with open(path, newline="", encoding="utf-8") as fh:
            gaps = list(csv.DictReader(fh))
        by_name = {}
        for row in self.exchange:
            for year in range(int(row["year_from"]), int(row["year_to"]) + 1):
                by_name.setdefault(row["currency_name"], {})[year] = row
        # Names on the gap list that use a different name in the rate table.
        alias = {
            "Mexican peso": ["Mexican peso (before 1993)", "Mexican gold peso"],
            "Chinese yuan": [
                "Chinese yuan (renminbi)",
                "Chinese yuan (national currency)",
                "Chinese yuan (silver dollar)",
            ],
            "Austria-Hungary florin": ["Austrian florin (silver)"],
        }
        for gap in gaps:
            if gap["year"] in ("all",):
                continue
            if gap["currency"] == "every currency":
                continue
            year = int(gap["year"])
            for name in alias.get(gap["currency"], [gap["currency"]]):
                self.assertIsNone(by_name.get(name, {}).get(year), "%s %s" % (name, year))
        for row in self.exchange:
            if row["currency"] == "USD":
                continue
            self.assertFalse(
                int(row["year_from"]) <= 2026 <= int(row["year_to"]),
                row["currency"],
            )
        built = scale.build_rows()
        source = {row["id"]: row for row in scale.iter_rates()}
        code_names = {}
        for row in self.exchange:
            code_names.setdefault(row["currency"], set()).add(row["currency_name"])
        blocked = {}
        for gap in gaps:
            if gap["year"] in ("all",) or gap["currency"] == "every currency":
                continue
            for name in alias.get(gap["currency"], [gap["currency"]]):
                blocked.setdefault(name, set()).add(int(gap["year"]))
        for row in built:
            if not row["usd_per_tonne_km"]:
                continue
            years = scale.years_of(source[row["id"]]["year"]) or []
            if 2026 in years:
                self.assertEqual(row["currency_code"], "USD", row["id"])
            for name in code_names.get(row["currency_code"], ()):
                hit_years = blocked.get(name, set()).intersection(years)
                self.assertEqual(hit_years, set(), row["id"])

    def test_parity_rows_are_dated(self):
        """A gold value is one row for one year, from a table dated in that year."""
        rows = [row for row in self.exchange if row["basis"] == "gold parity"]
        self.assertTrue(rows)
        for row in rows:
            self.assertEqual(row["year_from"], row["year_to"], row["currency"])
            self.assertIn(row["year_from"], row["source_name"], row["currency"])
            self.assertIn(row["year_from"], row["exact_quote"], row["currency"])


if __name__ == "__main__":
    unittest.main()
