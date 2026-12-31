#!/usr/bin/env python3
"""Validate approved aggregate prioritisation inputs and calculate exact scores."""
import argparse
import json
import sys
from fractions import Fraction
from math import isfinite

METHODS = {"ice", "wsjf", "impact_effort", "voting"}

def number(x, label):
    if type(x) not in (int, float) or not isfinite(x):
        raise ValueError(f"{label}: finite number required")
    return Fraction(str(x))

def bounds(x, label):
    if not isinstance(x, list) or len(x) != 2:
        raise ValueError(f"{label}: two bounds required")
    lo, hi = (number(v, label) for v in x)
    if lo >= hi:
        raise ValueError(f"{label}: increasing bounds required")
    return lo, hi

def within(x, limits, label):
    v = number(x, label)
    if not limits[0] <= v <= limits[1]:
        raise ValueError(f"{label}: outside approved scale")
    return v

def integer(x, label, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f"{label}: integer >= {minimum} required")
    return x

def exact(v):
    return str(v.numerator) if v.denominator == 1 else str(v)

def score(d):
    if not isinstance(d, dict) or d.get("approved") is not True:
        raise ValueError("explicit approved configuration required")
    method = d.get("method")
    if not isinstance(method, str) or method not in METHODS:
        raise ValueError("unsupported method")
    items = d.get("items")
    if not isinstance(items, list):
        raise ValueError("items list required")
    fields = {"ice": ("impact", "confidence", "ease"), "wsjf": ("value", "time_criticality", "risk_reduction", "job_size"), "impact_effort": ("impact", "effort"), "voting": ("votes",)}[method]
    if method != "voting":
        limits = bounds(d.get("scale"), "scale")
    if method == "ice" and d.get("formula") not in ("product", "mean"):
        raise ValueError("approved ICE formula required")
    if method == "wsjf":
        size_limits = bounds(d.get("size_scale"), "size_scale")
        if size_limits[0] <= 0:
            raise ValueError("job size scale must be positive")
    if method == "impact_effort":
        ih = within(d.get("impact_high"), limits, "impact_high")
        eh = within(d.get("effort_high"), limits, "effort_high")
    if method == "voting":
        eligible = integer(d.get("eligible_count"), "eligible_count", 1)
        participants = integer(d.get("participant_count"), "participant_count", 1)
        budget = integer(d.get("tokens_per_participant"), "tokens_per_participant", 1)
        minimum = integer(d.get("minimum_group"), "minimum_group", 1)
        if participants > eligible:
            raise ValueError("participants exceed eligible population")
        if d.get("privacy_release_approved") is not True or participants < minimum:
            raise ValueError("aggregate voting release not approved or below privacy threshold")
    seen, mandatory, incomplete, scored, quadrants = set(), [], [], [], []
    total = 0
    for row in items:
        if not isinstance(row, dict):
            raise ValueError("item object required")
        ident = row.get("id")
        if not isinstance(ident, str) or not ident.strip() or ident in seen:
            raise ValueError("nonempty unique item ID required")
        seen.add(ident)
        ready = row.get("readiness")
        if type(row.get("mandatory")) is not bool or ready not in ("ready", "blocked", "unknown"):
            raise ValueError(f"{ident}: mandatory Boolean and explicit readiness required")
        base = {"id": ident, "readiness": ready}
        if row["mandatory"]:
            if method == "voting" and row.get("votes") is not None and integer(row["votes"], f"{ident}/votes") != 0:
                raise ValueError("mandatory items cannot receive discretionary votes")
            mandatory.append(base)
            continue
        missing = [f for f in fields if row.get(f) is None]
        vals = {}
        for f in fields:
            if f not in missing:
                vals[f] = integer(row[f], f"{ident}/{f}") if method == "voting" else within(row[f], size_limits if f == "job_size" else limits, f"{ident}/{f}")
        if method == "voting" and "votes" in vals:
            total += vals["votes"]
        if missing:
            incomplete.append(dict(base, missing=missing))
            continue
        if method == "ice":
            a,b,c = (vals[f] for f in fields)
            v = a*b*c if d["formula"] == "product" else (a+b+c)/3
        elif method == "wsjf":
            v = sum(vals[f] for f in fields[:3]) / vals["job_size"]
        elif method == "impact_effort":
            a,b = vals["impact"], vals["effort"]
            quadrants.append(dict(base, impact=exact(a), effort=exact(b), quadrant=("high" if a>=ih else "low")+" impact / "+("high" if b>=eh else "low")+" effort"))
            continue
        else:
            v = Fraction(vals["votes"])
        scored.append((v, base))
    if method == "voting" and total > participants * budget:
        raise ValueError("aggregate votes exceed participant token budget")
    withheld = method == "voting" and bool(incomplete)
    ranked = []
    if not withheld:
        last = None
        for i,(v, base) in enumerate(sorted(scored, key=lambda x:(-x[0], x[1]["id"])),1):
            if v != last:
                rank = i
            ranked.append(dict(base, score=exact(v), rank=rank))
            last = v
    count = len(seen)-len(mandatory)
    return {"method":method, "eligible_discretionary": count, "complete_inputs":len(scored)+len(quadrants), "mandatory":mandatory, "incomplete":incomplete, "ranked":ranked, "quadrants":quadrants, "ranking_withheld":withheld, "scope":"complete cohort only; readiness and authorisation separate", **({"votes_cast":total,"unused_tokens":participants*budget-total} if method=="voting" and not withheld else {})}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", help="JSON file; defaults to stdin")
    a=p.parse_args()
    try:
        if a.input:
            with open(a.input, encoding="utf-8") as f:
                d=json.load(f)
        else:
            d=json.load(sys.stdin)
        print(json.dumps(score(d),indent=2,allow_nan=False))
        return 0
    except (ValueError, TypeError, OSError, OverflowError) as e:
        print(f"Validation error: {e}",file=sys.stderr)
        return 2
if __name__=="__main__":
    sys.exit(main())
