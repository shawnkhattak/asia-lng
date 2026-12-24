import json
import tempfile
import unittest
from pathlib import Path
from asia_lng.markets import sources, totals

# Fictional markets exercise the same reporting month with different conventions.
A = dict(market="XX", month="2025-12", flow="export", partner_basis="destination", currency="USD")
B = dict(A, market="XY", currency="EUR", flow="import", partner_basis="origin")
TIME = "2026-01-01T00:00:00Z"


def release(scope, value):
    return dict(scope, approved=TIME, rows=[dict(partner="ZZ", tonnes=2, value_local=value)])


class MarketTest(unittest.TestCase):
    def test_independent_series(self):
        entries = [release(A, 80), release(B, 60)]
        self.assertEqual(totals(entries, TIME, **A), (2, 80, 40))
        self.assertEqual(totals(entries, TIME, **B), (2, 60, 30))
        for key, value in B.items():
            if value != A[key]:
                self.assertIsNone(totals(entries, TIME, **dict(A, **{key: value})))

    def test_suppressed_and_conflicting(self):
        e = release(B, 0)
        self.assertEqual(totals([e], TIME, **B)[2], 0)
        with self.assertRaises(ValueError):
            totals([e, release(B, 5)], TIME, **B)
        e["rows"][0]["flag"] = "withheld"
        with self.assertRaises(ValueError):
            totals([e], TIME, **B)

    def test_multiple_catalogs(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            for key in ("XX", "XY"):
                (path / (key + ".json")).write_text(json.dumps([dict(market=key, id=key)]))
            self.assertEqual(len(list(sources(path))), 2)
            self.assertEqual(list(sources(path, "XY")), [{"market": "XY", "id": "XY"}])
