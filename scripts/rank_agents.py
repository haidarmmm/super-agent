#!/usr/bin/env python3
"""Rank comparable, eligible candidates from JSON on stdin. No API calls."""
import argparse
import json
import math
import sys

DEFAULT = {"accuracy": 30, "completion": 25, "reasoning": 20, "cost": 15, "speed": 10}


def rank(data):
    weights = data.get("weights", DEFAULT)
    if not isinstance(weights, dict) or set(weights) != set(DEFAULT):
        raise ValueError("weights must contain all five named criteria")
    if any(type(v) not in (int, float) or not math.isfinite(v) or v < 0 for v in weights.values()):
        raise ValueError("weights must be finite nonnegative numbers")
    total = sum(weights.values())
    if total <= 0:
        raise ValueError("weight sum must be positive")
    results = []
    for candidate in data["candidates"]:
        name = candidate["name"]
        eligible = candidate.get("eligible") is True
        scores = candidate.get("scores", {})
        if not isinstance(scores, dict) or not set(scores).issubset(DEFAULT):
            raise ValueError("unrecognized scoring criterion")
        known = {k: v for k, v in scores.items() if v is not None}
        if any(type(v) not in (int, float) or not math.isfinite(v) or not 0 <= v <= 100 for v in known.values()):
            raise ValueError("scores must be null or finite values from 0 to 100")
        samples = candidate.get("verified_samples", 0)
        if type(samples) is not int or samples < 0:
            raise ValueError("verified_samples must be a nonnegative integer")
        coverage = sum(weights[k] for k in known)
        score = sum(weights[k] * v for k, v in known.items()) / coverage if coverage and eligible and samples else None
        measured = eligible and samples >= 3 and coverage / total >= .8
        results.append({"name": name, "eligible": eligible, "score": round(score, 2) if score is not None else None,
                        "coverage_pct": round(100 * coverage / total, 2), "verified_samples": samples,
                        "confidence": "ineligible" if not eligible else "measured" if measured else "provisional" if score is not None else "untested"})
    results.sort(key=lambda v: (v["eligible"], v["confidence"] == "measured", v["score"] is not None, v["score"] or 0), reverse=True)
    return {"candidates": results, "note": "Scores compare supplied evidence only; do not authorize calls or infer unmeasured capability."}


def self_test():
    x = rank({"candidates": [
        {"name": "unavailable", "eligible": False, "scores": {"accuracy": 100}, "verified_samples": 9},
        {"name": "untested", "eligible": True},
        {"name": "measured", "eligible": True, "scores": dict.fromkeys(DEFAULT, 80), "verified_samples": 3},
        {"name": "sparse", "eligible": True, "scores": {"accuracy": 100}, "verified_samples": 1},
    ]})["candidates"]
    assert [a["name"] for a in x] == ["measured", "sparse", "untested", "unavailable"]
    assert x[0]["score"] == 80 and x[1]["coverage_pct"] == 30 and x[2]["score"] is None
    assert x[-1]["confidence"] == "ineligible"
    try:
        rank({"candidates": [{"name": "bad", "eligible": True, "scores": {"accuracy": 110}}]})
    except ValueError:
        pass
    else:
        raise AssertionError("out-of-range score accepted")
    print("Routing checks passed.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
    else:
        try:
            print(json.dumps(rank(json.load(sys.stdin)), indent=2, allow_nan=False))
        except (TypeError, ValueError, KeyError) as exc:
            p.error(str(exc))
