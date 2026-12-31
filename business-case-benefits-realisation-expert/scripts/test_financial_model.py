"""Public, synthetic regression suite. Run: python3 scripts/test_financial_model.py"""
import copy
from decimal import Decimal
import json
from pathlib import Path
import subprocess
import sys
import unittest
from financial_model import assess, switch

B = dict(basis="economic", currency="AUD", period="year", price_basis="real",
         costs=[12000,4000,4000,4000], benefits=[0,7200,14400,14400],
         discount_rate=.08, irr_bounds=[-.9,5], outcomes=2400)
C = dict(B, costs=[50000,12000,12000,12000],
         benefits=[0,21600,43200,43200], outcomes=7200)
def decpv(values, rate):
    return float(sum(Decimal(str(x))/(1+Decimal(str(rate)))**i for i,x in enumerate(values)))
def dnpv(d):
    return decpv(d["benefits"],d["discount_rate"])-decpv(d["costs"],d["discount_rate"])
def flow(v, **kwargs):
    return dict(B, benefits=[max(x,0) for x in v], costs=[max(-x,0) for x in v], **kwargs)

class ModelTests(unittest.TestCase):
    def check_model(self,d):
        a=assess(d)
        self.assertAlmostEqual(a["npv"],dnpv(d),places=7)
        self.assertAlmostEqual(a["pv_benefits"],decpv(d["benefits"],d["discount_rate"]),places=7)
        self.assertAlmostEqual(a["pv_costs"],decpv(d["costs"],d["discount_rate"]),places=7)
        return a
    def test_minimum(self):
        a=self.check_model(B)
        self.assertEqual(a["incremental_tco"],24000)
        self.assertEqual(a["total_benefits"],36000)
        self.assertEqual(a["roi_percent"],50)
        self.assertAlmostEqual(a["irr"]["rates"][0],.365806519,places=7)
        self.assertAlmostEqual(a["bcr"],1.3646674,places=6)
        self.assertEqual(a["payback"]["period"],2)
        self.assertEqual(a["discounted_payback"]["period"],3)
        self.assertAlmostEqual(a["cost_per_outcome"],10)
    def test_full(self):
        a=self.check_model(C)
        self.assertEqual(a["incremental_tco"],86000)
        self.assertEqual(a["net_value"],22000)
        self.assertAlmostEqual(a["roi_percent"],25.5813953488)
        self.assertAlmostEqual(a["irr"]["rates"][0],.1750148774)
        self.assertAlmostEqual(a["bcr"],1.1285808457)
        self.assertEqual(a["payback"]["period"],3)
        self.assertEqual(a["discounted_payback"]["period"],3)
        self.assertAlmostEqual(a["cost_per_outcome"],86000/7200)
    def test_three_scenarios(self):
        for d in (B,C):
            for i,o,v in [(1.2,1.1,.8),(1,1,1),(.9,.9,1.2)]:
                with self.subTest(d=d["costs"][0], scenario=(i,o,v)):
                    self.check_model(dict(d,costs=[d["costs"][0]*i]+[x*o for x in d["costs"][1:]],benefits=[x*v for x in d["benefits"]]))
    def test_one_way(self):
        for d in (B,C):
            for m in (.8,1.2):
                for changes in (dict(costs=[d["costs"][0]*m]+d["costs"][1:]), dict(costs=[d["costs"][0]]+[x*m for x in d["costs"][1:]]),dict(benefits=[x*m for x in d["benefits"]])):
                    self.check_model(dict(d,**changes))
            for rate in (.05,.08,.12):
                self.check_model(dict(d,discount_rate=rate))
    def test_break_even(self):
        for d in (B,C):
            a=assess(d)
            self.assertAlmostEqual(assess(dict(d,benefits=[x*a["npv_zero_benefit_multiplier"] for x in d["benefits"]]))["npv"],0,places=7)
            self.assertAlmostEqual(sum(d["benefits"])*a["undiscounted_zero_benefit_multiplier"],sum(d["costs"]))
    def test_switch(self):
        for a,b in [(B,C),(C,B)]:
            m=switch(a,b)["benefit_multiplier"]
            self.assertAlmostEqual(dnpv(dict(a,benefits=[x*m for x in a["benefits"]])),dnpv(b),places=7)
    def test_negative(self):
        a=self.check_model(flow([-100,40,40]))
        self.assertLess(a["irr"]["rates"][0],0)
        self.assertLess(a["npv"],0)
        self.assertEqual(a["payback"]["status"],"not_recovered_within_horizon")
    def test_multiple_irr(self):
        a=assess(flow([-100,230,-132]))
        self.assertEqual(a["irr"]["status"],"ambiguous_multiple_candidates")
        for actual,expected in zip(a["irr"]["rates"],[.1,.2]):
            self.assertAlmostEqual(actual,expected)
        self.assertEqual(len(a["irr"]["rates"]),2)
        self.assertTrue(all(abs(x)<1e-7 for x in a["irr"]["npv_residuals"]))
    def test_tangent(self):
        a=assess(flow([-100,200,-100]))
        self.assertEqual(a["irr"]["status"],"nonconventional_candidate_verify")
        self.assertAlmostEqual(a["irr"]["rates"][0],0)
    def test_no_root_in_range(self):
        a=assess(flow([-100,10],irr_bounds=[0,1]))
        self.assertEqual(a["irr"]["status"],"no_root_detected_in_range")
    def test_no_sign_change(self):
        a=assess(flow([-100,-20]))
        self.assertEqual(a["irr"]["status"],"no_sign_change")
    def test_zero_denominator(self):
        a=assess(flow([0,0]))
        self.assertIsNone(a["roi_percent"]); self.assertIsNone(a["bcr"])
        self.assertEqual(a["irr"]["status"],"indeterminate_all_zero")
        self.assertIsNone(a["payback"]["period"])
    def test_temporary_payback(self):
        a=assess(flow([-100,230,-132]))["payback"]
        self.assertEqual(a["status"],"temporary_crossing"); self.assertEqual(a["period"],1)
    def test_discounted_threshold_roundoff(self):
        for d in (B,C):
            m=assess(d)["npv_zero_benefit_multiplier"]
            a=assess(dict(d,benefits=[x*m for x in d["benefits"]]))["discounted_payback"]
            self.assertEqual(a["status"],"at_threshold_within_tolerance")
            self.assertEqual(a["period"],3)
            self.assertLessEqual(abs(a["cumulative_at_crossing"]),a["numerical_tolerance"])
    def test_no_early_crossing_from_future_large_flows(self):
        a=assess(flow([-1,0,1e18]))["payback"]
        self.assertEqual(a["period"],2)
        self.assertEqual(a["status"],"recovered")
    def test_missing_discount_rate(self):
        a=assess(dict(B,discount_rate=None))
        self.assertIsNone(a["npv"]); self.assertIsNone(a["discounted_payback"])
        self.assertIsNone(a["bcr"]); self.assertEqual(a["roi_percent"],50)
    def test_missing_irr_bounds(self):
        self.assertEqual(assess(dict(B,irr_bounds=None))["irr"]["status"],"not_assessable_missing_search_bounds")
    def test_invalid_irr_bounds_even_no_sign_change(self):
        for d in [B,flow([-100,-20]),flow([0,0])]:
            for bounds in [[-2,5],[1,0],[.2],["0",1]]:
                with self.assertRaises(ValueError): assess(dict(d,irr_bounds=bounds))
    def test_missing_or_invalid_flows(self):
        for bad in [None,[],[0,None,1,2],[0,True,1,2],[0,float("nan"),1,2],[0,-1,1,2],[0,1]]:
            with self.assertRaises(ValueError): assess(dict(B,benefits=bad))
    def test_incompatible_switch(self):
        for k,v in [("basis","cash"),("currency","GBP"),("period","month"),("price_basis","nominal"),("discount_rate",.1)]:
            with self.assertRaises(ValueError): switch(B,dict(C,**{k:v}))
        with self.assertRaises(ValueError): switch(B,dict(C,costs=[50,1],benefits=[0,20]))
    def test_cash_boundary(self):
        # Illustrative only: all economic costs cash, no cash receipts.
        a=assess(dict(C,basis="cash",benefits=[0]*4))
        self.assertAlmostEqual(a["npv"],-decpv(C["costs"],.08))
        self.assertEqual(a["roi_percent"],-100)
        self.assertEqual(a["bcr"],0)
    def test_input_unchanged(self):
        a=copy.deepcopy(B)
        assess(B); switch(B,C)
        self.assertEqual(a,B)
    def test_cli_and_errors(self):
        script=Path(__file__).with_name("financial_model.py")
        good=subprocess.run([sys.executable,str(script)],input=json.dumps(C),text=True,capture_output=True)
        self.assertEqual(good.returncode,0)
        self.assertAlmostEqual(json.loads(good.stdout)["npv"],dnpv(C))
        bad=subprocess.run([sys.executable,str(script)],input=json.dumps(dict(C,costs=None)),text=True,capture_output=True)
        self.assertEqual(bad.returncode,2)
        self.assertIn("error",json.loads(bad.stderr))

if __name__=="__main__":
    unittest.main(verbosity=2)
