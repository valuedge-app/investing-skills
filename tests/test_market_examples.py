"""Independent arithmetic checks tied to the published fictional examples."""
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills"


def read(skill, name):
    return (ROOT / skill / "references" / (name + ".md")).read_text(encoding="utf-8")


def pct(x):
    return str((x * 100).quantize(D(".01"), rounding=ROUND_HALF_UP)) + "%"


class MarketExamples(unittest.TestCase):

    def test_bar_vwap(self):
        page = read("technical-analysis", "measurement")
        bars = [tuple(map(int, x)) for x in re.findall(r"\((\d+), (\d+), (\d+), (\d+)\)", page)]
        self.assertEqual(len(bars), 2)
        avg = sum(sum(b[:3]) * b[3] for b in bars) / (3 * sum(b[3] for b in bars))
        self.assertIn(f"weighted result is {avg:.2f}", page)

    def test_relative(self):
        page = read("technical-analysis", "measurement")
        self.assertIn(pct(D(55*100-50*104)/(50*104)), page)
        self.assertIn(pct(D(96-90)/90), page)

    def test_true_range(self):
        page = read("technical-analysis", "measurement")
        tr = max(108-106, abs(108-100), abs(106-100))
        self.assertIn(f"low 106 gives {tr}", page)
        self.assertIn(f"updated value is {5 + (tr-5)/3:g}", page)
        self.assertIn(f"ratio is {300000/200000}", page)

    def test_contractions(self):
        page = read("swing-trading", "setups")
        legs = [(D(p), D(t)) for p,t in re.findall(r"(\d+) to ([0-9.]+)", page)]
        self.assertEqual([100 * (1-t/p) for p,t in legs], [16,8,4])
        self.assertIn("16%, 8% and 4%", page)
        self.assertIn(pct(1-D(112)/115), page)

    def test_gap_risk_hurdles(self):
        page = read("swing-trading", "audit")
        gain, loss, gap = 5400-5000-20, 5000-4800+20, 5000-4400+20
        for amount in (gain, loss, gap, gain-200, loss+200):
            self.assertIn(f"{amount/100:.2f}", page)
        self.assertIn(f"{gain/loss:.2f}", page)
        self.assertIn(pct(D(loss)/(gain+loss)), page)
        mixed = D(9*loss+gap)/10
        self.assertIn(pct(mixed/(gain+mixed)), page)

    def test_session(self):
        page = read("day-trading", "replay")
        self.assertIn(f"{(42-40)/40:.0%}", page)
        self.assertIn(f"give {(4200+3*4240)/400:.2f}", page)
        drag = 8+10+3
        self.assertIn(f"−{(drag-4275+4255)/100:.2f}", page)
        self.assertIn(f"loses {(drag+4255-4235)/100:.2f}", page)
        self.assertIn(f"leaves {(4275-4255-5)/100:.2f}", page)

    def test_float(self):
        page = read("market-manipulation", "evidence")
        self.assertIn(f"turnover is {6/2:g} times", page)
        self.assertIn(f"only {6/8} times", page)
        self.assertIn(f"of {100//5} million per year", page)

    def test_disclosures(self):
        page = read("market-manipulation", "ownership")
        self.assertIn(f"{600000/2000000:.0%} of float", page)
        self.assertIn(f"{600000//150000} volume-equivalent days", page)
        self.assertIn(f"leaves {10000+2000-700:,}", page)
        self.assertIn(f"from {100000*20/1e6:g} million to {100000*30/1e6:g} million", page)
