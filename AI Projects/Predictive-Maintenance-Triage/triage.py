"""Offline triage over synthetic, time-ordered samples. No external actions."""
import argparse
import json
import math
from pathlib import Path

DEFAULT = Path(__file__).parent / "data" / "motors.json"
THRESHOLD = 5.0


def assess(alert, history, inventory):
    result = {"alert": alert["id"], "motor": alert["motor"], "draft": None}
    samples = alert.get("vibration_mm_s")
    evidence = {"samples_mm_s": samples}
    result["evidence"] = evidence

    def finish(state, reason):
        return dict(result, state=state, reason=reason)

    if not isinstance(samples, list) or len(samples) < 3:
        return finish("unknown", "Three recent readings required")
    recent = samples[-3:]
    if not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in recent):
        return finish("unknown", "Invalid recent reading")
    if min(recent) < THRESHOLD:
        return finish("monitor", "Three successive elevated readings were absent")
    record = history.get(alert["motor"])
    required = ("record", "last_service", "inspection_kit")
    if not isinstance(record, dict) or not all(record.get(key) for key in required) or "open_order" not in record:
        return finish("unknown", "Incomplete maintenance history")
    evidence["maintenance"] = dict(record)
    if record["open_order"]:
        return finish("existing_order", "Route evidence to the existing order for human review")
    kit = record["inspection_kit"]
    item = inventory.get(kit)
    stock = item.get("stock") if isinstance(item, dict) else None
    evidence["inventory"] = {"kit": kit, "stock": stock}
    if type(stock) is not int or stock < 0:
        return finish("unknown", "Kit stock unverified")
    if stock == 0:
        return finish("stock_hold", "Ask the planner to review kit availability")
    result["draft"] = {
        "id": "DRAFT-" + alert["id"],
        "request": "Review motor condition and decide whether an inspection is warranted",
        "status": "pending_human_approval",
        "approver_role": "maintenance supervisor",
        "kit_reference": kit
    }
    return finish("draft_for_approval", "Persistent alert with linked records and an available kit")


def run(dataset):
    return [assess(a, dataset["maintenance"], dataset["inventory"]) for a in dataset["alerts"]]


def evaluate(dataset):
    expected = dataset["expected"]
    after = run(dataset)
    ids = [item["alert"] for item in after]
    if len(set(ids)) != len(ids) or set(ids) != set(expected):
        raise ValueError("Expected labels must cover every unique alert exactly once")
    before = []
    for alert in dataset["alerts"]:
        samples = alert.get("vibration_mm_s")
        if isinstance(samples, list) and samples and type(samples[-1]) in (int, float):
            state = "draft_for_approval" if samples[-1] >= THRESHOLD else "monitor"
        else:
            state = "unknown"
        before.append({"alert": alert["id"], "state": state})
    return {"metric": "exact disposition matches on labelled fictional alerts",
            "total": len(ids),
            "before_correct": sum(expected[row["alert"]] == row["state"] for row in before),
            "after_correct": sum(expected[row["alert"]] == row["state"] for row in after),
            "comparison": [{"id": key, "expected": expected[key], "before": b["state"], "after": a["state"]}
                           for key, b, a in zip(ids, before, after)]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT)
    parser.add_argument("--evaluate", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    print(json.dumps(evaluate(data) if args.evaluate else run(data), indent=2, allow_nan=False))
