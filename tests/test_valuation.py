"""Hand-calculated examples, independent identities and failure cases."""
from pathlib import Path
import csv
import runpy
import unittest

root = Path(__file__).resolve().parents[1]/"skills"
s = root/"stock-valuation"
f = root/"financial-forensics"
v = runpy.run_path(str(s/"scripts/valuation.py"))
a = runpy.run_path(str(f/"scripts/reconcile.py"))


class Valuation(unittest.TestCase):
    def test_capital(self):
        ke,wacc = v["capital"](.04,1.2,.06,.065,.2,80,20)
        self.assertAlmostEqual(ke,.112)
        self.assertAlmostEqual(wacc,.10)

    def test_cash_flow(self):
        self.assertEqual(v["operating"](30,.2,4,10,2,120,5,-1),
                         dict(nopat=24,roic=.2,reinvestment=8,fcff=16,fcfe=11))

    def test_terminal(self):
        self.assertAlmostEqual(v["present"]([10],.1,.02,8)[0],100)
        self.assertAlmostEqual(v["perpetuity"](3,.10,.04),50)

    def test_reject(self):
        for key,args in [('present',([], .12,.02,1)),('perpetuity',(1,.1,.1)),
                         ('perpetuity',(0,.1,.02)), ('perpetuity',(1,.08,.10)),
                         ('capital',(.04,1,.05,.06,.25,0,20)),
                         ('operating',(-1,.25,2,2,0,100,1,2)),
                         ('project',(100,[(.05,.1)],.3,2,.1,.02,.02)),
                         ('project',(100,[(.05,-.1)],.3,2,.1,.02,.15)),
                         ('implied',(22,lambda x:x,0,1)),
                         ('implied',(0,lambda x:x*x,-1,1)),
                         ('implied',(.5,lambda x:x+(1 if x>.3 else 0),0,1)),
                         ('perpetuity',(float('nan'),.10,.02))]:
            with self.subTest(key=key,args=args),self.assertRaises(ValueError):
                v[key](*args)

    def test_bridge(self):
        self.assertEqual(v["bridge"](200,12,8,40,5,4,6,5,20,2,1.25),(160,20))
        with self.assertRaises(ValueError):
            v["bridge"](200,12,8,40,5,4,6,5,0,2,1.25)

    def test_cedar(self):
        def model(h=.1,m=.2,r=.1,roc=.12):
            return v['project'](100,[(h,m)]*5,.25,2,r,.02,roc)['ev']
        # Five discounted flows each equal 11.5 / 1.1. Level normalized terminal PV.
        self.assertAlmostEqual(model(),5*11.5/1.1+159.375)
        self.assertAlmostEqual(v['implied'](200,model,0,.35),.0818,places=4)
        self.assertAlmostEqual(v['implied'](200,lambda m:model(m=m),.1,.3),.1901,places=4)
        self.assertAlmostEqual(v['implied'](200,lambda k:model(roc=k),.05,.3),.087885,places=5)
        for m,row in zip((.16,.20,.24),((225.7,164.8,128.5),(288.2,211.6,166.1),(350.6,258.5,203.6))):
            for r,target in zip((.08,.10,.12),row):
                self.assertAlmostEqual(model(m=m,r=r),target,delta=.051)

    def test_sheet(self):
        with (s/'assets/scenarios.csv').open() as source:
            for row in csv.DictReader(source):
                _,sales,n,g,m,t,c,r,term,roc,ev,_=row.values()
                actual=v['project'](float(sales),[(float(g),float(m))]*int(n),*map(float,(t,c,r,term,roc)))
                self.assertAlmostEqual(actual['ev'],float(ev),delta=.051)

    def test_cash(self):
        self.assertEqual(a["cash"](50,[12,8,-5,-35,-20,10],20,12,18,[-15,40,-10,7]),(20,0,8,-10,12))
        self.assertEqual(a["cash"](20,[3],21,4,0,[])[1],-2)
        with self.assertRaises(ValueError):
            a["cash"](20,[None],20,4,0,[])

    def test_liquidity(self):
        for line,gap in [(30,-10),(0,-40)]:
            self.assertEqual(a["liquidity"](100,60,10,10,line,-8,5,7,40),gap)
        with self.assertRaises(ValueError):
            a["liquidity"](100,80,40,0,0,0,0,0,0)

    def test_sectors(self):
        self.assertAlmostEqual((.12-.03)/(.11-.03),1.125)
        self.assertAlmostEqual((.08-.03)/(.11-.03),.625)
        self.assertEqual(12+18-5-7-2,16)
        self.assertAlmostEqual(10-20*.12,7.60)
        self.assertAlmostEqual(48/(48+12),.8)
        self.assertEqual(150-30+40-25-15-5,115)
        self.assertAlmostEqual((133.1*.2/11*25+3)/80-1,-.20625)
        self.assertAlmostEqual((133.1*.2/11*35+3)/80-1,.09625)


if __name__=='__main__':
    unittest.main()
