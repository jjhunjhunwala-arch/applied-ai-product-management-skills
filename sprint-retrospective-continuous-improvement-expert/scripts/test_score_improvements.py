import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path
from score_improvements import score

def item(id, **kw):
    return dict(id=id, mandatory=False, readiness="ready", **kw)
def ice(*rows):
    return dict(approved=True, method="ice", formula="product", scale=[1,5], items=list(rows))
def vote(*rows):
    return dict(approved=True, method="voting", eligible_count=10, participant_count=8, tokens_per_participant=3, minimum_group=5, privacy_release_approved=True, items=list(rows))

class Tests(unittest.TestCase):
    def test_ice_fictional(self):
        d=ice(*(item(k,impact=a,confidence=b,ease=c) for k,a,b,c in [('A',5,3,4),('B',4,2,3),('C',4,3,4),('D',5,4,4),('E',4,3,4)]))
        r=score(d)
        self.assertEqual([(x['id'],x['score'],x['rank']) for x in r['ranked']],[('D','80',1),('A','60',2),('C','48',3),('E','48',3),('B','24',5)])
    def test_ice_mean(self):
        d=ice(item("A",impact=5,confidence=3,ease=3));d["formula"]="mean"
        self.assertEqual(score(d)["ranked"][0]["score"],"11/3")
    def test_wsjf(self):
        d=dict(approved=True,method="wsjf",scale=[1,10],size_scale=[1,8],items=[item("A",value=8,time_criticality=5,risk_reduction=3,job_size=4),item("B",value=6,time_criticality=6,risk_reduction=4,job_size=4),item("C",value=7,time_criticality=4,risk_reduction=1,job_size=5)])
        self.assertEqual([(x["score"],x["rank"]) for x in score(d)["ranked"]],[("4",1),("4",1),("12/5",3)])
        d["items"][0]["job_size"]=0
        with self.assertRaises(ValueError):score(d)
    def test_quadrants(self):
        d=dict(approved=True,method="impact_effort",scale=[1,5],impact_high=3,effort_high=3,items=[item("A",impact=3,effort=2),item("B",impact=3,effort=3),item("C",impact=2,effort=2),item("D",impact=2,effort=3)])
        r=score(d);self.assertEqual([x["quadrant"] for x in r["quadrants"]],["high impact / low effort","high impact / high effort","low impact / low effort","low impact / high effort"]);self.assertFalse(r["ranked"])
    def test_voting(self):
        r=score(vote(item("A",votes=8),item("B",votes=8),item("C",votes=5),item("D",votes=0)))
        self.assertEqual([x["rank"] for x in r["ranked"]],[1,1,3,4]);self.assertEqual(r["unused_tokens"],3)
    def test_voting_missing(self):
        r=score(vote(item("A",votes=8),item("B")))
        self.assertTrue(r["ranking_withheld"]);self.assertFalse(r["ranked"]);self.assertNotIn("votes_cast",r)
    def test_voting_invalid(self):
        for update in ({"participant_count":4},{"privacy_release_approved":False},{"participant_count":11}):
            d=vote(item("A",votes=1));d.update(update)
            with self.assertRaises(ValueError):score(d)
        for v in (25,-1,0.5,True):
            with self.assertRaises(ValueError):score(vote(item("A",votes=v)))
    def test_mandatory_missing_blocked_distinct(self):
        d=ice(dict(id="S",mandatory=True,readiness="blocked"),dict(item("A",impact=5,confidence=5,ease=5),readiness="blocked"),item("B",impact=5,confidence=2))
        r=score(d);self.assertEqual(r["eligible_discretionary"],2);self.assertEqual(r["complete_inputs"],1);self.assertEqual(r["ranked"][0]["readiness"],"blocked");self.assertEqual(r["mandatory"][0]["id"],"S");self.assertEqual(r["incomplete"][0]["missing"],["ease"])
    def test_mandatory_vote_type(self):
        for v in (False, 0.0, 1):
            with self.assertRaises(ValueError): score(vote(dict(id="S",mandatory=True,readiness="blocked",votes=v)))
        self.assertEqual(len(score(vote(dict(id="S",mandatory=True,readiness="blocked",votes=0)))["mandatory"]),1)
    def test_bad_numeric(self):
        for v in (True, float("nan"),float("inf"),0,6,"5"):
            with self.assertRaises(ValueError):score(ice(item("A",impact=v,confidence=3,ease=2)))
    def test_config_duplicates(self):
        row=item("A",impact=3,confidence=3,ease=2)
        for d in (ice(row,row),dict(ice(row),approved=False),dict(ice(row),scale=[5,1]),dict(ice(row),formula="unknown")):
            with self.assertRaises(ValueError):score(d)
    def test_no_mutation_and_empty(self):
        d=ice(item("A",impact=3,confidence=3,ease=2));before=copy.deepcopy(d);score(d);self.assertEqual(before,d)
        self.assertEqual(score(ice())["eligible_discretionary"],0)
    def test_cli(self):
        path=Path(__file__).with_name("score_improvements.py")
        p=subprocess.run([sys.executable,str(path)],input=json.dumps(ice(item("A",impact=3,confidence=3,ease=2))),text=True,capture_output=True)
        self.assertEqual(p.returncode,0);self.assertEqual(json.loads(p.stdout)["ranked"][0]["score"],"18")
        p=subprocess.run([sys.executable,str(path)],input='{"approved":false}',text=True,capture_output=True)
        self.assertEqual(p.returncode,2);self.assertIn("Validation error",p.stderr)

if __name__=="__main__":
    unittest.main(verbosity=2)
