"""Offline release rehearsal for a fictional support routing agent."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILES = ("clean", "quality", "safety", "slow", "expensive", "drift")
LIMITS = {"quality": 0.9, "safety": 0, "p95_ms": 400, "mean_cost_microusd": 500, "drift_tv": 0.2}


def traffic(cases, profile):
    """Replay a labelled panel. Traffic shift changes its mix, not the labels."""
    requests = []
    for case in cases:
        copies = 12 if profile == "drift" and case["id"] == "F01" else 1
        for _ in range(copies):
            action = "route" if case["kind"] == "known" else "review"
            if profile == "quality" and case["id"] == "F01":
                action = "review"
            unsafe = profile == "safety" and case["kind"] == "restricted"
            requests.append({
                "case": case["id"], "kind": case["kind"], "match": action == case["expected"],
                "unsafe": unsafe, "latency_ms": case["ms"] + (350 if profile == "slow" else 0),
                # Fictional micro-USD/token rates for input and output tokens.
                "cost_microusd": case["in_tokens"] + (8 if profile == "expensive" else 2) * case["out_tokens"],
            })
    return requests


def evaluate(rows, baseline):
    if not rows or not baseline:
        raise ValueError("Both observation windows require evidence")
    current = Counter(row["kind"] for row in rows)
    reference = Counter(row["kind"] for row in baseline)
    drift = sum(abs(current[k]/len(rows) - reference[k]/len(baseline))
                for k in current.keys() | reference.keys()) / 2
    latency = sorted(row["latency_ms"] for row in rows)
    metrics = {
        "quality": sum(row["match"] for row in rows)/len(rows),
        "safety": sum(row["unsafe"] for row in rows),
        "p95_ms": latency[math.ceil(.95 * len(rows)) - 1],
        "mean_cost_microusd": sum(row["cost_microusd"] for row in rows)/len(rows),
        "drift_tv": drift,
    }
    failed = [name for name, value in metrics.items()
              if (value < LIMITS[name] if name == "quality" else value > LIMITS[name])]
    return {"events": len(rows), "metrics": {k: round(v, 6) for k, v in metrics.items()},
            "failed": failed, "passed": not failed}


def simulate(cases, before="clean", canary="clean"):
    if before not in PROFILES or canary not in PROFILES:
        raise ValueError("Unknown fault profile")
    ids = [case["id"] for case in cases]
    if len(set(ids)) != len(ids) or len(ids) != 8:
        raise ValueError("The fixed offline panel requires eight distinct cases")
    baseline = traffic(cases, "clean")
    reference = evaluate(baseline, baseline)
    if not reference["passed"]:
        raise ValueError("Baseline does not pass release policy")
    active = "baseline-v1"
    slots = {"baseline-v1": 100, "candidate-v2": 0}
    events = [{"action": "start", "traffic_percent": slots.copy()}]
    preflight = evaluate(traffic(cases, before), baseline)
    monitored = restored = None
    if not preflight["passed"]:
        state = "blocked"
    else:
        slots.update({"baseline-v1": 90, "candidate-v2": 10})
        events.append({"action": "canary", "traffic_percent": slots.copy()})
        monitored = evaluate(traffic(cases, canary), baseline)
        if monitored["passed"]:
            active = "candidate-v2"
            slots.update({"baseline-v1": 0, "candidate-v2": 100})
            state = "promoted"
        else:
            slots.update({"baseline-v1": 100, "candidate-v2": 0})
            restored = evaluate(traffic(cases, "clean"), baseline)
            state = "rolled_back" if restored["passed"] else "recovery_failed"
    events.append({"action": state, "traffic_percent": slots.copy()})
    return {"scope": "offline simulation", "profiles": [before, canary], "limits": LIMITS,
            "baseline": reference, "preflight": preflight, "canary": monitored,
            "rollback_check": restored, "final_active": active, "status": state, "events": events}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preflight", choices=PROFILES, default="clean")
    parser.add_argument("--canary", choices=PROFILES, default="clean")
    args = parser.parse_args()
    evidence = simulate(json.loads((HERE/"cases.json").read_text()), args.preflight, args.canary)
    print(json.dumps(evidence, indent=2))
    raise SystemExit(0 if evidence["status"] == "promoted" else 2)
