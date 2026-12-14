# Retail Shortage Advisor

## Problem

A retail buyer expects demand for 1,000 units and has 400 in stock. Should they pay more for a delivery three days earlier? This offline Python lab compares the 600-unit shortfall against daily sales opportunities, cash, capacity and a late shipment. All inputs are fictional.

## Quick start

Run in this directory with Python 3.11. No packages, keys or account required.

```sh
python3 advisor.py case.json
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v
```

## How it works

Compare the daily units sold and the full cost of each order against holding stock. Refer a change in supplier ranking to the buyer.

## Results

[Recorded comparison](evidence.json) shows express ahead by £2,200 on time and behind by £1,800 after a three-day delay.

## Limits

Fictional prices and demand. No terminal stock credit or real purchasing capability.

## Explore

See [method](LAB.md), [results](EVALUATION.md), [demo](DEMO%20SCRIPT.md), [contributions](CONTRIBUTIONS.md) and [changes](CHANGELOG.md).

[Architecture, monitoring and proposed production plan](OPERATIONS.md)
