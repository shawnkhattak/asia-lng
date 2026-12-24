import json
import unittest
from pathlib import Path

from asia_lng.trade import snapshot

DATA = Path(__file__).resolve().parents[1] / "examples/trade.json"


class TradeTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_cutoffs(self):
        self.assertIsNone(snapshot(self.data, "2026-01-01T00:00:00Z"))
        self.assertEqual(snapshot(self.data, "2026-02-01T00:00:00Z"), (400, 30000000, 75000))
        self.assertEqual(snapshot(self.data[::-1], "2026-02-20T09:00:00Z"), (300, 24000000, 80000))

    def test_replay(self):
        self.assertEqual(snapshot(self.data * 2, "2026-03-01T00:00:00Z"), (300, 24000000, 80000))

    def test_zero_tonnes(self):
        self.data[1]["rows"][0]["tonnes"] = 0
        self.assertIsNone(snapshot(self.data, "2026-03-01T00:00:00Z")[2])

    def test_duplicate_origin(self):
        self.data[1]["rows"] *= 2
        with self.assertRaisesRegex(ValueError, "Duplicate origin"):
            snapshot(self.data, "2026-03-01T00:00:00Z")
