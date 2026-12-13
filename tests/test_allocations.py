"""Offline tests of look-through code and arithmetic in the three case guides."""
import importlib.util
from pathlib import Path
import statistics
import unittest

_FILE = Path(__file__).resolve().parents[1] / "skills/portfolio-analysis/scripts/overlap.py"
_SPEC = importlib.util.spec_from_file_location("investing_overlap", _FILE)
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)
audit = _MOD.audit


class AllocationTests(unittest.TestCase):
    def test_partial_holdings(self):
        known, rest = audit({"broad": .50, "theme": .30, "A": .10, "cash": .10},
                            {"broad": {"A": .08, "B": .04}, "theme": {"A": .30, "B": .10}})
        self.assertAlmostEqual(known["A"], .23)
        self.assertAlmostEqual(known["B"], .05)
        self.assertAlmostEqual(rest, .62)
        self.assertAlmostEqual(sum(known.values()) + rest, 1)
        self.assertAlmostEqual(known["A"] * -.4, -.092)

    def test_fully_mapped(self):
        known, rest = audit({"fund": .75, "A": .25}, {"fund": {"A": .5, "B": .5}})
        self.assertEqual(known, {"A": .625, "B": .375})
        self.assertEqual(rest, 0)

    def test_opaque(self):
        self.assertEqual(audit({"X": 1}, {"X": {}}), ({}, 1))

    def test_negative_and_nonfinite(self):
        for bad in [-.2, float("nan"), float("inf"), True, "0"]:
            with self.assertRaises(ValueError):
                audit({"X": 1}, {"X": {"A": bad}})

    def test_reconciliation(self):
        for weights, funds in [({"X": .98}, {}), ({"X": 1}, {"Y": {}}),
                                ({"X": 1}, {"X": {"B": .6, "A": .5}})]:
            with self.assertRaises(ValueError):
                audit(weights, funds)

    def test_nested_or_circular(self):
        with self.assertRaises(ValueError):
            audit({"X": .4, "Y": .6}, {"X": {"Y": 1}, "Y": {"X": 1}})

    def test_fund_case_arithmetic(self):
        self.assertAlmostEqual(.10 * (.30 - .08), .022)
        self.assertAlmostEqual(sum(map(min, [.6, .4, 0], [.2, 0, .8])), .2)
        self.assertAlmostEqual(statistics.mean([-2, -1, 0]), -1)
        self.assertAlmostEqual(statistics.stdev([-2, -1, 0]), 1)
        self.assertAlmostEqual((100.10 - 99.90) / 100 * 10000, 20)
        self.assertAlmostEqual(120 * (1 - 2 / 11), 98.18, places=2)
        self.assertAlmostEqual(statistics.stdev([-.02, 0, .02]) / statistics.stdev([-.01, 0, .01]), 2)
        self.assertAlmostEqual((2 * (.5 * .2)**2)**.5, .1414, places=4)

    def test_liquidity_stress(self):
        for stocks, bonds, cash, endings in [(60, 30, 10, [83.5, 85]), (55, 30, 15, [85, 86])]:
            self.assertAlmostEqual(stocks * .7 + bonds * 1.05 + cash, endings[0])
            self.assertAlmostEqual(stocks * .8 + bonds * .9 + cash, endings[1])
        self.assertAlmostEqual(2/.99, 2.02, places=2)
        self.assertAlmostEqual((18 - .1*30)/60, .25)
        self.assertAlmostEqual(66 / (66 + 34 + 10), .6)

    def test_dividend_case_arithmetic(self):
        self.assertAlmostEqual((4 * .5 + 1) / 40, .075)
        self.assertAlmostEqual((.4 + 3*.25) * 200, 230)
        self.assertAlmostEqual(((100*2*.30-9)*1.1-1)/29, 1.9)
        self.assertAlmostEqual((37+2)/40 - 1, -.025)
        self.assertAlmostEqual(1.03/1.05 - 1, -.019, places=4)
        self.assertAlmostEqual((140 - 35 - 40 - 10) / 60, .92, places=2)
        self.assertAlmostEqual((100 - 12 - 18) / 80, .875)
        self.assertAlmostEqual(1.2-.25, .95)
        self.assertAlmostEqual((.12-.11)*1000-8, 2)

    def test_macro_case_arithmetic(self):
        self.assertAlmostEqual(1.01**4-1, .0406, places=4)
        self.assertAlmostEqual((200-80)*.01*.5-20*.01, .4)
        self.assertAlmostEqual(50*(.07-.04), 1.5)
        self.assertAlmostEqual(-6*(50+40)/10000, -.054)
        self.assertAlmostEqual(.045-.02, .025)
        self.assertAlmostEqual(.4*.15, .06)
        self.assertAlmostEqual(1.06/1.04-1, .0192, places=4)
        self.assertAlmostEqual(.15/7, .0214, places=4)


if __name__ == "__main__":
    unittest.main()
