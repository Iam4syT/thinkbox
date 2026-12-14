"""Offline, deterministic stock-shortage decision support. Money is in pence."""
import argparse
import json
from pathlib import Path


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def simulate(demand, opening, price, quantity=0, arrival=None, unit_cost=0):
    stock = opening
    sold = 0
    for day, requested in enumerate(demand, 1):
        if day == arrival:
            stock += quantity
        filled = min(stock, requested)
        sold += filled
        stock -= filled
    return {"sold": sold, "lost": sum(demand) - sold,
            "ending_stock": stock, "in_transit": quantity if arrival and arrival > len(demand) else 0,
            "contribution_pence": sold * price - quantity * unit_cost}


def assess(case):
    opening = integer(case["opening_stock"], "opening_stock")
    price = integer(case["selling_price_pence"], "selling_price_pence", 1)
    budget = integer(case["cash_limit_pence"], "cash_limit_pence")
    demand = case["demand_by_day"]
    if not isinstance(demand, list) or not demand:
        raise ValueError("provide daily demand for the selling window")
    for units in demand:
        integer(units, "daily demand")
    baseline = simulate(demand, opening, price)
    gap = max(0, sum(demand) - opening)
    options = []
    names = set()
    for offer in case["offers"]:
        name = offer["name"]
        if not isinstance(name, str) or not name.strip() or name in names:
            raise ValueError("offer names must be non-empty and unique")
        names.add(name)
        cost = integer(offer["unit_cost_pence"], "unit cost", 1)
        capacity = integer(offer["capacity"], "capacity")
        day = integer(offer["arrival_day"], "arrival day", 1)
        delay = integer(offer["possible_delay_days"], "possible delay")
        quantity = min(gap, capacity, budget // cost)
        outcomes = {}
        for label, arrival in [("on_time", day), ("delayed", day + delay)]:
            outcome = simulate(demand, opening, price, quantity, arrival, cost)
            outcome["increment_vs_hold_pence"] = (
                outcome["contribution_pence"] - baseline["contribution_pence"])
            outcomes[label] = outcome
        options.append({"name": name, "quantity": quantity, "cost_pence": quantity * cost,
                        "unfunded_or_unavailable_units": gap - quantity, **outcomes})

    def winners(key):
        gains = [o[key]["increment_vs_hold_pence"] for o in options]
        best = max([0] + gains)
        if best == 0:
            return ["hold"]
        return [o["name"] for o in options if o[key]["increment_vs_hold_pence"] == best]

    nominal, stressed = winners("on_time"), winners("delayed")
    if gap == 0:
        decision = "no_shortage"
    elif nominal == ["hold"] and stressed == ["hold"]:
        decision = "hold"
    elif nominal != stressed or len(nominal) != 1:
        decision = "buyer_review"
    else:
        decision = "propose_for_buyer_approval"
    return {"forecast_units": sum(demand), "opening_stock": opening, "gap": gap,
            "baseline_hold": baseline, "options": options, "on_time_leaders": nominal,
            "delay_stress_leaders": stressed, "decision": decision,
            "execution": "advisory_only"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    args = parser.parse_args()
    try:
        result = assess(json.loads(args.case.read_text()))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(2, f"Invalid case: {error}\n")
    print(json.dumps(result, indent=2))
