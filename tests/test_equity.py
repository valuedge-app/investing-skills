"""Independent arithmetic checks on the published, hypothetical case exhibits."""
from pathlib import Path
from unittest import TestCase
import csv
import re


class EquityExhibits(TestCase):
    folders = [Path(__file__).resolve().parents[1] / "skills" / n
               for n in ("investing", "value-investing", "growth-investing")]

    def exhibit(self, name):
        return next((p / "references" / (name + ".md")).read_text(encoding="utf-8")
                    for p in self.folders if (p / "references" / (name + ".md")).exists())

    def test_multiple_table(self):
        rows = re.findall(r"\| (\d+)× \| (\d+) \| (−?[.\d]+)% \|", self.exhibit("price"))
        self.assertEqual(len(rows), 3)
        for pe, final, gross in rows:
            p0 = 1000 * .10 / 50 * 40
            p1 = 1400 * .12 / 56 * int(pe)
            self.assertAlmostEqual(p1, float(final))
            self.assertAlmostEqual(((p1 + 3) / p0 - 1) * 100, float(gross.replace("−", "-")))
        self.assertAlmostEqual((p0 - 3) / 22 * 56 / 1400, .14)
        self.assertAlmostEqual((p0 - 3) / 3, 25.67, places=2)

    def test_committee(self):
        self.assertIn("6.7%", self.exhibit("committee"))
        self.assertAlmostEqual(2 / 30 * 100, 6.7, places=1)
        self.assertEqual(112 - 9 - 100, 3)
        self.assertEqual((90 - 65, 120 / 12, 120 / 8, 15 - 6), (25, 10, 15, 9))
        self.assertEqual([(120 - adds) / 100 for adds in (15, 10)], [1.05, 1.10])

    def test_failure(self):
        self.assertIn("equity 50", self.exhibit("failure"))
        for ebitda, multiple, debt in [(15, 10, 100), (20, 7.5, 100), (20, 10, 150)]:
            self.assertEqual(ebitda * multiple - debt, .5 * (20 * 10 - 100))

    def test_packaging_company(self):
        self.assertIn("15×", self.exhibit("traps"))
        self.assertEqual([120 / (24 - x) for x in (0, 4, 12, 16)], [5, 6, 10, 15])
        self.assertEqual([16 - x - 9 for x in (10, 5)], [-3, 2])

    def test_claims(self):
        self.assertIn("19.5", self.exhibit("claims"))
        for ar, inventory, residual in ((.8, .5, 2), (.95, .75, 19.5)):
            self.assertAlmostEqual(20 + 50 * ar + 40 * inventory - (65 + 5 + 8), residual)
        self.assertAlmostEqual(10 / (10 + 6), .625)
        self.assertEqual(18 - 4 * 2 - 5, 5)
        self.assertEqual([(24 - 3 - 4) * x - 80 for x in (7, 5)], [39, 5])
        self.assertEqual(.75 * 52 + .25 * 36, 48)

    def test_shared_economies(self):
        self.assertIn("decline by 250", self.exhibit("moat"))
        self.assertEqual([(11.5 - 7) * 1100 - (12 - 8) * 1000 - x
                          for x in (1200, 300)], [-250, 650])

    def test_runway(self):
        self.assertIn("−0.24", self.exhibit("runway"))
        self.assertAlmostEqual((2.1 * 10 + 3) / 20 - 1, .20)
        self.assertAlmostEqual(2.1 / 2 - 1, .05)
        self.assertAlmostEqual((21.2 - 20) / 12, .10)
        self.assertAlmostEqual((21.2 - 20) - 12 * .12, -.24)
        self.assertAlmostEqual(.60 * .10, .06)
        self.assertEqual([(100 - x) / 8 for x in (24, 16)], [9.5, 10.5])

    def test_tenfold(self):
        for factor, rate in [(10, 25.89), (12.5, 28.73)]:
            self.assertIn(f"{rate}%", self.exhibit("runway"))
            self.assertAlmostEqual((factor ** .1 - 1) * 100, rate, places=2)
        self.assertEqual(12.5 * (.16 / .08) / 1.25 * (20 / 40), 10)

    def test_csv_and_references(self):
        for folder in self.folders:
            for file in (folder / "templates").glob("*.csv"):
                with file.open(encoding="utf-8", newline="") as stream:
                    rows = list(csv.reader(stream))
                self.assertGreater(len(rows), 1)
                self.assertEqual(len(set(map(len, rows))), 1, file)
            for link in re.findall(r"\]\(([^)]+)\)", (folder / "SKILL.md").read_text(encoding="utf-8")):
                if not link.startswith("https://"):
                    self.assertTrue((folder / link.split("#")[0]).is_file(), link)
