"""Independent toy examples with closed-form answers and bad inputs."""
import json
import runpy
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills'
RS = ROOT / 'risk-management/scripts/risk.py'
TS = ROOT / 'trading-strategies/scripts/research.py'
risk = runpy.run_path(str(RS))
quant = runpy.run_path(str(TS))
size, ruin, atr, binary = [risk[x] for x in ['size','ruin','atr','binary']]
perf, trades, folds, boot = [quant[x] for x in ['performance','trades','folds','bootstrap']]


class Scenarios(unittest.TestCase):
    def test_binding(self):
        r = size(50000,.01,50,48,45,.1,2,10000,120)
        self.assertEqual(r['limits'],dict(stop=237,stress=97,notional=200,liquidity=120))
        self.assertEqual((r['shares'],r['stop_loss'],r['stress_loss']),(97,205.7,496.7))

    def test_short(self):
        self.assertEqual(size(1000,.05,40,42,45,0,0,400,99,'short')['shares'],10)

    def test_wrong_direction(self):
        self.assertRaises(ValueError,size,1000,.05,40,42,45,0,0,400,99)

    def test_zero_units(self):
        r=size(1000,.001,50,49,49,0,5,400,99)
        self.assertEqual((r['shares'],r['stress_loss']),(0,0))

    def test_rounding(self):
        self.assertEqual(size(100,.02,10,9.9,9.9,0,0,500,99)['shares'],20)

    def test_atr(self):
        self.assertEqual(atr([[105,101,100],[104,102,103],[110,109,103]],2)['atr'],5.25)

    def test_bad_atr(self):
        self.assertRaises(ValueError,atr,[[10,20,10]],1)

    def test_absorption(self):
        self.assertEqual(ruin(2,4,.5)['touch_zero'],6/16)

    def test_boundary(self):
        self.assertEqual(ruin(10,9,0)['touch_zero'],0)
        self.assertEqual(ruin(10,10,0)['touch_zero'],1)
        self.assertEqual(ruin(1,20,1)['touch_zero'],0)

    def test_kelly(self):
        self.assertEqual(binary(.55,1),dict(kelly=.1,expectancy_per_unit=.1))
        self.assertEqual(binary(.49,1)['kelly'],-.02)
        self.assertEqual(binary(.5,2)['kelly'],.25)

    def test_bad_probability(self):
        self.assertRaises(ValueError,binary,1.1,1)

    def test_wins(self):
        r = trades([1,1,1,1,-6])
        self.assertEqual((r['win_rate'],r['mean_net_r'],r['profit_factor_r']),(.8,-.4,2/3))

    def test_losers(self):
        r = trades([4,4,-1,-1,-1,-1])
        self.assertEqual((r['win_rate'],r['mean_net_r'],r['avg_loss_magnitude']),(1/3,2/3,1))

    def test_flat(self):
        r=trades([0,1])
        self.assertIsNone(r['profit_factor_r'])
        self.assertEqual(r['win_rate'],.5)

    def test_cagr(self):
        r=perf([.2,-.1,.2,-.1],[0]*4,4,0,0,[.5]*4)
        for key, expected in dict(total=.1664,cagr=.1664,max_drawdown=.1,recovery=1/9,
                                  sharpe_iid=1/(3**.5),sortino_scaled=2**.5,calmar=1.664,
                                  excess_per_unit_time=.1).items():
            self.assertAlmostEqual(r[key],expected)

    def test_severe_drawdown(self):
        r=perf([1,-.6,.5],[.1,.1,0],12,0,0,[1]*3)
        self.assertAlmostEqual(r['max_drawdown'],.6)
        self.assertAlmostEqual(r['total'],.2)
        self.assertAlmostEqual(r['benchmark_total'],.21)
        self.assertIsNone(r['cagr'])

    def test_initial_peak(self):
        self.assertAlmostEqual(perf([-.4,.2],[0,0],2,0,0,[1,1])['recovery'],2/3)

    def test_constant(self):
        r=perf([0,0],[0,0],1,0,0,[0,0])
        for key in ['sharpe_iid','sortino_scaled','calmar','excess_per_unit_time']:
            self.assertIsNone(r[key])

    def test_audit_inputs(self):
        for rs in [[-1,1],[float('nan'),0],[0,1,2],[True,False],[]]:
            self.assertRaises(ValueError,perf,rs,[0,0],2,0,0,[1,1])

    def test_walk(self):
        self.assertEqual(folds(16,6,2,4),[{'train':[0,6],'test':[8,12]},
                                             {'train':[4,10],'test':[12,16]}])
        self.assertRaises(ValueError,folds,11,6,2,4)

    def test_bootstrap_pairing(self):
        r=boot([.25,.5,-.25],[.125,.375,-.375],2,100,14)
        self.assertEqual(r,dict(mean_spread=.125,p05=.125,p95=.125))

    def test_sample_bootstrap(self):
        args=([.02,-.01,.04,-.03,.02,.03],[.01,0,.03,-.02,.01,.02],2,2000,17)
        r=boot(*args)
        self.assertEqual(r,boot(*args))
        self.assertAlmostEqual(r['mean_spread'],1/300)

    def test_budget(self):
        self.assertRaises(ValueError,boot,[0,1],[0,0],1,5000000,1)

    def test_local_entrypoints(self):
        for script,payload,field,expected in [(TS,dict(mode='trades',net_r=[1,-1]),'mean_net_r',0),
                                              (RS,dict(mode='ruin',start_units=1,steps=1,p=.4),'touch_zero',.6)]:
            answer=subprocess.check_output([sys.executable,'-I',str(script)],input=json.dumps(payload),text=True)
            self.assertAlmostEqual(json.loads(answer)[field],expected)


if __name__ == '__main__':
    unittest.main()
