#!/usr/bin/env python3
"""Deterministic incremental periodic appraisal. Standard library only.
Read a JSON object from stdin or --input. No assumptions are filled in.
"""
import argparse
import json
import math
import sys

def number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name}: finite numeric value required")
    return float(value)

def series(value, name):
    if not isinstance(value, list) or not 2 <= len(value) <= 31:
        raise ValueError(f"{name}: 2–31 periods including period zero required")
    result = [number(v, name) for v in value]
    if any(v < 0 for v in result):
        raise ValueError(f"{name}: nonnegative line totals required; classify disbenefits as costs")
    return result

def pv(values, rate):
    return math.fsum(v / (1 + rate)**t for t, v in enumerate(values))

def payback(flows):
    if flows[0] >= 0:
        return {"status": "not_applicable_no_initial_net_outflow", "period": None}
    cumulative = [math.fsum(flows[:t+1]) for t in range(len(flows))]
    # Discounting and summation can leave roundoff near a true zero crossing.
    # Report near-zero periods explicitly, not as a definite recovery.
    tolerances = [8 * math.ulp(math.fsum(abs(v) for v in flows[:t+1]))
                  for t in range(len(flows))]
    for t in range(1, len(cumulative)):
        v, tolerance = cumulative[t], tolerances[t]
        if v >= -tolerance:
            later_negative = any(cumulative[j] < -tolerances[j]
                                 for j in range(t, len(cumulative)))
            status = ("temporary_crossing" if later_negative else
                      "at_threshold_within_tolerance" if abs(v) <= tolerance else "recovered")
            return {"status": status, "period": t, "cumulative_at_crossing": v,
                    "numerical_tolerance": tolerance}
    return {"status": "not_recovered_within_horizon", "period": None,
            "numerical_tolerance": tolerance}

def poly(c, x):
    return math.fsum(v * x**i for i, v in enumerate(c))

def scale(c, x):
    return max(math.fsum(abs(v) * x**i for i, v in enumerate(c)), 1e-300)

def roots(c, lo, hi):
    """Isolate roots on a bounded positive interval via derivative partition.
    Includes tangent roots; near-zero extrema are numerical candidates only."""
    while len(c) > 1 and c[-1] == 0:
        c = c[:-1]
    if len(c) <= 1:
        return []
    if len(c) == 2:
        x = -c[0] / c[1]
        return [x] if lo <= x <= hi else []
    critical = roots([i*c[i] for i in range(1, len(c))], lo, hi)
    knots = [lo] + sorted(x for x in critical if lo < x < hi) + [hi]
    found = [x for x in knots if abs(poly(c, x)) <= 1e-11 * scale(c, x)]
    for a, b in zip(knots, knots[1:]):
        fa, fb = poly(c, a), poly(c, b)
        if fa == 0 or fb == 0 or (fa > 0) == (fb > 0):
            continue
        for _ in range(100):
            m = (a+b)/2
            fm = poly(c, m)
            if fm == 0 or m == a or m == b:
                a = b = m
                break
            if (fa > 0) == (fm > 0):
                a, fa = m, fm
            else:
                b = m
        found.append((a+b)/2)
    unique = []
    for x in sorted(found):
        if not unique or abs(x-unique[-1]) > 1e-8 * max(abs(x), abs(unique[-1]), 1e-12):
            unique.append(x)
    return unique

def irr(flows, bounds):
    if bounds is not None:
        if not isinstance(bounds, list) or len(bounds) != 2:
            raise ValueError("irr_bounds must be [min_rate,max_rate]")
        low, high = [number(v, "irr_bounds") for v in bounds]
        if not -0.99 <= low < high <= 100:
            raise ValueError("IRR search range must lie within [-0.99,100]")
    if not any(flows):
        return {"status":"indeterminate_all_zero", "rates":[]}
    if not (min(flows) < 0 < max(flows)):
        return {"status":"no_sign_change", "rates":[]}
    if bounds is None:
        return {"status":"not_assessable_missing_search_bounds", "rates":[]}
    signs = [v > 0 for v in flows if v != 0]
    changes = sum(a != b for a,b in zip(signs, signs[1:]))
    xs = roots(flows, 1/(1+high), 1/(1+low))
    rates = sorted(1/x-1 for x in xs)
    residuals = [pv(flows, r) for r in rates]
    # A non-conventional stream is never certified as uniquely interpretable.
    status = ("ambiguous_multiple_candidates" if len(rates)>1 else
              "nonconventional_candidate_verify" if rates and changes>1 else
              "candidate_in_range" if rates else "no_root_detected_in_range")
    return {"status":status, "rates":rates, "npv_residuals":residuals,
            "search_bounds":[low,high], "sign_changes":changes,
            "note":"Bounded numeric candidates, not proof of global uniqueness; near tangencies/close roots require independent verification."}

def assess(data):
    if not isinstance(data, dict):
        raise ValueError("JSON object required")
    for name in ("basis", "currency", "period", "price_basis"):
        if not isinstance(data.get(name), str) or not data[name].strip():
            raise ValueError(f"{name} required")
    if data["basis"] not in ("cash", "economic"):
        raise ValueError("basis must be cash or economic")
    b, c = series(data.get("benefits"), "benefits"), series(data.get("costs"), "costs")
    if len(b) != len(c):
        raise ValueError("cost and benefit horizons differ")
    r = data.get("discount_rate")
    if r is not None:
        r = number(r, "discount_rate")
        if not -0.99 <= r <= 100:
            raise ValueError("discount_rate supported range [-0.99,100]")
    flows = [x-y for x,y in zip(b,c)]
    tb, tc = math.fsum(b), math.fsum(c)
    pb, pc = (pv(b,r),pv(c,r)) if r is not None else (None,None)
    result = {"basis":data["basis"], "currency":data["currency"], "period":data["period"],
              "price_basis":data["price_basis"],"discount_rate":r,"net_flows":flows,
              "total_benefits":tb,"incremental_tco":tc,"net_value":tb-tc,
              "roi_percent":100*(tb-tc)/tc if tc>0 else None,
              "pv_benefits":pb,"pv_costs":pc,"npv":pb-pc if r is not None else None,
              "bcr":pb/pc if pc is not None and pc>0 else None,
              "irr":irr(flows,data.get("irr_bounds")), "payback":payback(flows),
              "discounted_payback":payback([v/(1+r)**t for t,v in enumerate(flows)]) if r is not None else None,
              "npv_zero_benefit_multiplier":pc/pb if pb is not None and pb>0 else None,
              "undiscounted_zero_benefit_multiplier":tc/tb if tb>0 else None}
    if data.get("outcomes") is not None:
        n = number(data["outcomes"], "outcomes")
        if n <= 0:
            raise ValueError("outcomes must be positive")
        result["cost_per_outcome"] = tc/n
    return result

def switch(a, b):
    """Scale all benefits of option A until its NPV equals B; hold costs fixed."""
    aa, bb = assess(a), assess(b)
    for key in ("basis","currency","period","price_basis","discount_rate"):
        if aa[key] != bb[key]:
            raise ValueError(f"switch requires common {key}")
    if len(aa["net_flows"]) != len(bb["net_flows"]):
        raise ValueError("switch requires equal horizon")
    if aa["npv"] is None or not aa["pv_benefits"]:
        return {"status":"not_assessable", "benefit_multiplier":None}
    return {"status":"algebraic_threshold_check_feasibility",
            "benefit_multiplier":(bb["npv"]+aa["pv_costs"])/aa["pv_benefits"],
            "a_npv":aa["npv"],"b_npv":bb["npv"]}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input")
    args = p.parse_args()
    try:
        if args.input:
            with open(args.input, encoding="utf-8") as f:
                data=json.load(f)
        else:
            data=json.load(sys.stdin)
        output = switch(data["option_a"],data["option_b"]) if isinstance(data,dict) and "option_a" in data else assess(data)
        print(json.dumps(output, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OverflowError, OSError) as e:
        print(json.dumps({"error":str(e)}), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
