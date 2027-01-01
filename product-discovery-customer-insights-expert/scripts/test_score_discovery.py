import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path
from score_discovery import evaluate

def item(i,**kw):
    return dict(id=i,mandatory=False,readiness="ready",**kw)
def config(method,items,**kw):
    return dict(approved=True,method=method,cohort="synthetic comparable",horizon="next discovery cycle",items=items,**kw)
def opp():
    return config("opportunity",[item(i,importance_sum=a,satisfaction_sum=b,paired_count=40) for i,a,b in [("A",350,160),("B",340,180),("C",320,200),("D",280,220)]],scale=[0,10],cohort_size=40)
def rice():
    return config("rice",[item("A",reach=120,impact=2,confidence=80,effort=4),item("B",reach=80,impact=3,confidence=90,effort=6)],scale=[0,3],reach_unit="employees",effort_unit="person-days",confidence_unit="percent")
def kano(pairs,n=6):
    return config("kano",[item("A",pairs=pairs)],cohort_size=n,matrix="conventional_v1")
def pair(a,b,n):
    return dict(functional=a,dysfunctional=b,count=n)

class Tests(unittest.TestCase):
    def test_opportunity(self):
        r=evaluate(opp())
        self.assertEqual([(x["id"],x["score"],x["rank"]) for x in r["ranked"]],[("A","27/2",1),("B","25/2",2),("C","11",3),("D","17/2",4)])
    def test_opportunity_guardrails(self):
        d=opp();d["items"][0]["readiness"]="blocked"
        d["items"]+=[item("E"),dict(id="M",mandatory=True,readiness="blocked"),item("F",importance_sum=10,satisfaction_sum=8,paired_count=2)]
        r=evaluate(d)
        self.assertEqual(r["eligible_discretionary"],6);self.assertEqual(r["complete_inputs"],4)
        self.assertEqual(r["ranked"][0]["readiness"],"blocked")
        self.assertEqual([x["id"] for x in r["incomplete"]],["E","F"])
        self.assertEqual(r["mandatory"][0]["id"],"M")
    def test_opportunity_invalid(self):
        for k,v in (("paired_count",41),("importance_sum",401),("satisfaction_sum",-1),("paired_count",True),("importance_sum",float("nan"))):
            d=opp();d["items"][0][k]=v
            with self.assertRaises(ValueError):evaluate(d)
        with self.assertRaises(ValueError):evaluate(dict(opp(),cohort_size=0))
    def test_sensitivity_one_way(self):
        d=opp();d["sensitivity"]={"approved":True,"mode":"one_way","shifts":[-1,1]}
        before=copy.deepcopy(d);r=evaluate(d);self.assertEqual(before,d)
        scenarios=r["sensitivity"]["scenarios"];self.assertEqual(len(scenarios),8)
        tie=next(x for x in scenarios if x["id"]=="A:1")
        self.assertEqual([a["rank"] for a in tie["ranked"]],[1,1,3,4])
    def test_sensitivity_joint(self):
        d=opp();d["sensitivity"]={"approved":True,"mode":"joint","scenarios":[{"id":"S1","shifts":{"A":1,"B":-1}},{"id":"S2","shifts":{"A":-5}}]}
        sc=evaluate(d)["sensitivity"]["scenarios"]
        self.assertEqual(sc[0]["ranked"][0]["id"],"B")
        self.assertEqual(sc[1]["status"],"out_of_scale");self.assertFalse(sc[1]["ranked"])
    def test_sensitivity_invalid(self):
        for sc in ({"approved":False,"mode":"one_way","shifts":[1]},{"approved":True,"mode":"joint","scenarios":[{"id":"X","shifts":{"Z":1}}]},{"approved":True,"mode":"one_way","shifts":[1,1]}):
            with self.assertRaises(ValueError):evaluate(dict(opp(),sensitivity=sc))
    def test_rice(self):
        r=evaluate(rice());self.assertEqual([(x["id"],x["score"]) for x in r["ranked"]],[("A","48"),("B","36")])
        d=rice();d["confidence_unit"]="fraction";d["items"][0]["confidence"]=.8;d["items"][1]["confidence"]=.9
        self.assertEqual(evaluate(d)["ranked"],r["ranked"])
    def test_rice_invalid(self):
        for k,v in (("effort",0),("effort",-1),("reach",-1),("confidence",101),("confidence",True),("impact",4),("reach",float("inf"))):
            d=rice();d["items"][0][k]=v
            with self.assertRaises(ValueError):evaluate(d)
    def test_ice(self):
        d=config("ice",[item("A",impact=5,confidence=3,ease=4),item("B",impact=4,confidence=3,ease=5)],scale=[1,5],formula="product")
        self.assertEqual([(r["score"],r["rank"]) for r in evaluate(d)["ranked"]],[("60",1),("60",1)])
        d["formula"]="mean";self.assertEqual([r["score"] for r in evaluate(d)["ranked"]],["4","4"])
    def test_quadrants(self):
        d=config("impact_evidence",[item("A",impact=3,evidence=2),item("B",impact=3,evidence=3),item("C",impact=2,evidence=2),item("D",impact=2,evidence=3),item("E",impact=4)],impact_scale=[1,5],evidence_scale=[1,5],impact_high=3,evidence_high=3)
        r=evaluate(d);self.assertEqual([x["quadrant"] for x in r["quadrants"]],["high impact / low evidence","high impact / high evidence","low impact / low evidence","low impact / high evidence"])
        self.assertFalse(r["ranked"]);self.assertEqual(r["complete_inputs"],4)
    def test_kano_tie(self):
        r=evaluate(kano([pair("like","dislike",2),pair("like","neutral",2),pair("expect","dislike",1),pair("like","like",1)]))
        x=r["classifications"][0];self.assertEqual(x["counts"],dict(A=2,O=2,M=1,I=0,R=0,Q=1));self.assertEqual(x["observed_modes"],["A","O"]);self.assertIsNone(x["classification"])
    def test_kano_incomplete_and_reverse(self):
        x=evaluate(kano([pair("like","dislike",2)]))["classifications"][0];self.assertEqual(x["missing_pairs"],4);self.assertIsNone(x["classification"])
        x=evaluate(kano([pair("dislike","like",6)]))["classifications"][0];self.assertEqual(x["observed_modes"],["R"]);self.assertIsNone(x["classification"])
        x=evaluate(kano([]))["classifications"][0];self.assertEqual(x["valid_pairs"],0);self.assertFalse(x["observed_modes"]);self.assertIsNone(x["classification"])
    def test_kano_valid(self):
        x=evaluate(kano([pair("like","dislike",4),pair("like","neutral",2)]))["classifications"][0];self.assertEqual(x["classification"],"O")
    def test_kano_invalid(self):
        for pairs in ([pair("like","dislike",7)],[pair("like","other",1)],[pair("like","dislike",True)],[pair("like","dislike",1),pair("like","dislike",1)]):
            with self.assertRaises(ValueError):evaluate(kano(pairs))
    def test_config_and_duplicates(self):
        for d in (dict(opp(),approved=False),dict(opp(),method=[]),dict(opp(),scale=[10,0]),dict(opp(),horizon=""),dict(opp(),items=[item("X"),item("X")])):
            with self.assertRaises(ValueError):evaluate(d)
    def test_empty(self):
        d=opp();d["items"]=[];self.assertEqual(evaluate(d)["complete_inputs"],0)
    def test_cli(self):
        path=Path(__file__).with_name("score_discovery.py")
        p=subprocess.run([sys.executable,str(path)],input=json.dumps(opp()),text=True,capture_output=True)
        self.assertEqual(p.returncode,0);self.assertEqual(json.loads(p.stdout)["ranked"][0]["score"],"27/2")
        p=subprocess.run([sys.executable,str(path)],input='{"approved":false}',text=True,capture_output=True)
        self.assertEqual(p.returncode,2);self.assertIn("Validation error",p.stderr)

if __name__=="__main__":
    unittest.main(verbosity=2)
