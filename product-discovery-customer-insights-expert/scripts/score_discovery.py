#!/usr/bin/env python3
"""Deterministic discovery scoring for approved comparable aggregate inputs."""
import argparse
import json
import sys
from fractions import Fraction
from math import isfinite

METHODS = {"opportunity", "rice", "ice", "impact_evidence", "kano"}
ANSWERS = ("like", "expect", "neutral", "live_with", "dislike")
KANO = (("Q","A","A","A","O"), ("R","I","I","I","M"),
        ("R","I","I","I","M"), ("R","I","I","I","M"), ("R","R","R","R","Q"))

def num(x, label):
    if type(x) not in (int, float) or not isfinite(x):
        raise ValueError(f"{label}: finite number required")
    return Fraction(str(x))

def integer(x, label, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f"{label}: integer >= {minimum} required")
    return x

def scale(x, label):
    if not isinstance(x, list) or len(x) != 2:
        raise ValueError(f"{label}: two bounds required")
    lo,hi=(num(v,label) for v in x)
    if lo < 0 or lo >= hi:
        raise ValueError(f"{label}: nonnegative increasing bounds required")
    return lo,hi

def within(x, limits, label):
    n=num(x,label)
    if not limits[0] <= n <= limits[1]:
        raise ValueError(f"{label}: outside approved scale")
    return n

def string(d,k):
    v=d.get(k)
    if not isinstance(v,str) or not v.strip():
        raise ValueError(f"{k}: nonempty string required")
    return v

def exact(v):
    return str(v)

def ranked(vals):
    out=[]
    last=None
    for ix,(v,base) in enumerate(sorted(vals,key=lambda x:(-x[0],x[1]["id"])),1):
        if v != last:
            rank=ix
        out.append(dict(base,score=exact(v),rank=rank))
        last=v
    return out

def opportunity(i,s):
    return i+max(i-s,0)

def evaluate(d):
    if not isinstance(d,dict) or d.get("approved") is not True:
        raise ValueError("explicit approved configuration required")
    method=d.get("method")
    if not isinstance(method,str) or method not in METHODS:
        raise ValueError("unsupported method")
    for k in ("cohort","horizon"):
        string(d,k)
    items=d.get("items")
    if not isinstance(items,list):
        raise ValueError("items list required")
    if method in ("opportunity","ice","rice"):
        limits=scale(d.get("scale"),"scale")
    if method in ("opportunity","kano"):
        n=integer(d.get("cohort_size"),"cohort_size",1)
    if method=="ice" and d.get("formula") not in ("product","mean"):
        raise ValueError("approved ICE formula required")
    if method=="rice":
        string(d,"reach_unit"); string(d,"effort_unit")
        if d.get("confidence_unit") not in ("fraction","percent"):
            raise ValueError("confidence_unit must be fraction or percent")
    if method=="impact_evidence":
        il=scale(d.get("impact_scale"),"impact_scale"); el=scale(d.get("evidence_scale"),"evidence_scale")
        ih=within(d.get("impact_high"),il,"impact_high"); eh=within(d.get("evidence_high"),el,"evidence_high")
    if method=="kano" and d.get("matrix")!="conventional_v1":
        raise ValueError("approved conventional_v1 matrix required")
    fields={"opportunity":("importance_sum","satisfaction_sum","paired_count"),"rice":("reach","impact","confidence","effort"),"ice":("impact","confidence","ease"),"impact_evidence":("impact","evidence"),"kano":("pairs",)}[method]
    ids=set(); mandatory=[]; incomplete=[]; scores=[]; quadrants=[]; classifications=[]; means={}
    for item in items:
        if not isinstance(item,dict):
            raise ValueError("item object required")
        ident=string(item,"id")
        if ident in ids:
            raise ValueError(f"duplicate ID: {ident}")
        ids.add(ident)
        readiness=item.get("readiness")
        if type(item.get("mandatory")) is not bool or readiness not in ("ready","blocked","unknown"):
            raise ValueError(f"{ident}: mandatory Boolean and readiness required")
        base={"id":ident,"readiness":readiness}
        if item["mandatory"]:
            mandatory.append(base)
            continue
        missing=[f for f in fields if item.get(f) is None]
        if missing:
            incomplete.append(dict(base,missing=missing))
            continue
        if method=="opportunity":
            cnt=integer(item["paired_count"],ident+"/paired_count",0)
            if cnt > n: raise ValueError(f"{ident}: paired count exceeds approved cohort")
            if cnt != n:
                incomplete.append(dict(base,reason="incomplete matched cohort",paired_count=cnt))
                continue
            i=within(item["importance_sum"],(limits[0]*cnt,limits[1]*cnt),ident+"/importance_sum")/cnt
            s=within(item["satisfaction_sum"],(limits[0]*cnt,limits[1]*cnt),ident+"/satisfaction_sum")/cnt
            means[ident]=(i,s)
            scores.append((opportunity(i,s),dict(base,importance=exact(i),satisfaction=exact(s))))
        elif method=="rice":
            r=num(item["reach"],ident+"/reach"); e=num(item["effort"],ident+"/effort")
            if r<0 or e<=0: raise ValueError(f"{ident}: reach nonnegative and effort positive required")
            impact=within(item["impact"],limits,ident+"/impact")
            confidence=within(item["confidence"],(0,100 if d["confidence_unit"]=="percent" else 1),ident+"/confidence")
            if d["confidence_unit"]=="percent": confidence/=100
            scores.append((r*impact*confidence/e,base))
        elif method=="ice":
            a,b,c=(within(item[f],limits,ident+"/"+f) for f in fields)
            scores.append((a*b*c if d["formula"]=="product" else (a+b+c)/3,base))
        elif method=="impact_evidence":
            i=within(item["impact"],il,ident+"/impact"); e=within(item["evidence"],el,ident+"/evidence")
            quadrants.append(dict(base,impact=exact(i),evidence=exact(e),quadrant=("high" if i>=ih else "low")+" impact / "+("high" if e>=eh else "low")+" evidence"))
        else:
            counts=dict.fromkeys("AOMIRQ",0); seen=set(); total=0
            if not isinstance(item["pairs"],list): raise ValueError(f"{ident}: pairs list required")
            for pair in item["pairs"]:
                if not isinstance(pair,dict): raise ValueError("pair object required")
                f=pair.get("functional"); g=pair.get("dysfunctional")
                if f not in ANSWERS or g not in ANSWERS: raise ValueError(f"{ident}: unknown Kano answer")
                if (f,g) in seen: raise ValueError(f"{ident}: duplicate aggregate pair")
                seen.add((f,g))
                count=integer(pair.get("count"),ident+"/count")
                counts[KANO[ANSWERS.index(f)][ANSWERS.index(g)]]+=count; total+=count
            if total>n: raise ValueError(f"{ident}: valid pairs exceed cohort")
            modes=[k for k,v in counts.items() if v==max(counts.values())] if total else []
            classifications.append(dict(base,counts=counts,valid_pairs=total,missing_pairs=n-total,observed_modes=modes,classification=(modes[0] if total==n and len(modes)==1 and modes[0] not in ("R","Q") else None)))
            if total<n: incomplete.append(dict(base,reason="missing valid Kano pairs",missing_pairs=n-total))
    eligible=len(ids)-len(mandatory)
    result={"method":method,"eligible_discretionary":eligible,"complete_inputs":eligible-len(incomplete),"mandatory":mandatory,"incomplete":incomplete,"ranked":ranked(scores),"quadrants":quadrants,"classifications":classifications,"scope":"complete cohort only; scores do not confer readiness, evidence quality or authority"}
    sens=d.get("sensitivity")
    if sens is not None:
        if method!="opportunity" or not isinstance(sens,dict) or sens.get("approved") is not True or sens.get("mode") not in ("one_way","joint"):
            raise ValueError("only explicitly approved opportunity satisfaction sensitivity supported")
        mode=sens["mode"]
        cases=[]
        if mode=="one_way":
            shifts=sens.get("shifts")
            if not isinstance(shifts,list) or not shifts: raise ValueError("shifts list required")
            shift_values=[num(x,"shift") for x in shifts]
            if len(set(shift_values))!=len(shift_values):raise ValueError("duplicate shift")
            cases=[(f"{i}:{exact(v)}",{i:v}) for i in sorted(means) for v in shift_values]
        else:
            scenarios=sens.get("scenarios")
            if not isinstance(scenarios,list) or not scenarios: raise ValueError("joint scenarios list required")
            names=set()
            for sc in scenarios:
                if not isinstance(sc,dict):raise ValueError("scenario object required")
                label=string(sc,"id"); changes=sc.get("shifts")
                if label in names or not isinstance(changes,dict) or not changes:raise ValueError("unique scenario ID and nonempty shifts required")
                names.add(label)
                if any(i not in means for i in changes):raise ValueError("joint scenario references incomplete or unknown item")
                cases.append((label,{i:num(v,"shift") for i,v in changes.items()}))
        out=[]
        for name,changes in cases:
            if any(not limits[0]<=means[i][1]+delta<=limits[1] for i,delta in changes.items()):
                out.append({"id":name,"status":"out_of_scale","shifts":{i:exact(v) for i,v in changes.items()},"ranked":[]})
                continue
            scenarios=[]
            for _,base in scores:
                i,s=means[base["id"]]; ns=s+changes.get(base["id"],0)
                scenarios.append((opportunity(i,ns),dict(base,satisfaction=exact(ns))))
            out.append({"id":name,"status":"calculated","shifts":{i:exact(v) for i,v in changes.items()},"ranked":ranked(scenarios)})
        result["sensitivity"]={"mode":mode,"scenarios":out}
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",help="JSON file; default stdin")
    args=p.parse_args()
    try:
        if args.input:
            with open(args.input,encoding="utf-8") as f: d=json.load(f)
        else: d=json.load(sys.stdin)
        print(json.dumps(evaluate(d),indent=2,allow_nan=False));return 0
    except (ValueError,TypeError,OSError,OverflowError) as e:
        print(f"Validation error: {e}",file=sys.stderr);return 2
if __name__=="__main__":
    sys.exit(main())
