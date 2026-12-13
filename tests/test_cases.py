import unittest
from pathlib import Path
import csv

class Lessons(unittest.TestCase):
    def test_growth_trap(self):
        self.assertAlmostEqual(6*18/(4*30)-1,-.10)
        self.assertEqual(4*30/6,20)
        self.assertAlmostEqual((6*18+15)/120-1,.025)
    def test_distributor(self):
        self.assertEqual((15+2-20-10+5,40-14,18+6-9-5),(-8,26,10))
        self.assertEqual([round(365*a/b,1) for a,b in [(20,200),(40,240)]],[36.5,60.8])
        s=Path('skills/investing/SKILL.md').read_text()
        self.assertIn('rough proxy',s)
        self.assertIn('matching credit sales',s)
    def test_cash(self):
        for change,after in [(12,-2),(-12,22)]:
            self.assertEqual(18+3-change-8+4-7,after)
    def test_increment(self):
        for x,expect in [(2,1.1),(.5,-.4)]:
            self.assertAlmostEqual(x-10*.09,expect)
    def test_loss(self):
        self.assertAlmostEqual(100*1.2*.8,96)
        self.assertAlmostEqual(100/96-1,1/24)
    def test_journal(self):
        with open('skills/trading-psychology/assets/journal.csv') as f:
            r=next(csv.DictReader(f))
        self.assertAlmostEqual((float(r['exit_fill'])-float(r['entry_fill']))*float(r['quantity'])-float(r['fees']),float(r['net_result']))
        self.assertEqual(sum([100,50,15,30,3]),198)
    def test_calibration(self):
        for p,actual,s in [(.9,1,.01),(.6,1,.16),(.9,0,.81),(.6,0,.36),(.7,1,.09),(.7,0,.49)]:
            self.assertAlmostEqual((actual-p)**2,s)
    def test_choices(self):
        self.assertAlmostEqual(4/8-3/20,.35)
        self.assertAlmostEqual(5/20-2/20,.15)
        self.assertAlmostEqual(.03-10*.002,.01)
        self.assertAlmostEqual((.1+.6*.2)*(-.4),-.088)
    def test_bdc_nonidentification(self):
        # Both balance sheets give identical loans and NAV but distinct debt.
        for other_assets,debt,other_claims in [(0,10,0),(5,13,2)]:
            self.assertEqual(20+other_assets-debt-other_claims,10)
            self.assertAlmostEqual(20*.88+other_assets-debt-other_claims,7.6)
        self.assertAlmostEqual((1.2-.3)/1,.9)
        for name in ['dividend-investing','stock-valuation']:
            body=(Path('skills')/name/'SKILL.md').read_text()
            self.assertIn('Other assets and liabilities are unknown',body)
            self.assertIn('partial coverage proxy',body)
