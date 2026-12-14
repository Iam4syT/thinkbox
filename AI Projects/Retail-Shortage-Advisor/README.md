# Retail Shortage Advisor

A retail buyer expects demand for 1,000 units and has 400 in stock. Should they pay more for a delivery three days earlier? This offline Python lab compares the 600-unit shortfall against daily sales opportunities, cash, capacity and a late shipment. All inputs are fictional.

Run in this directory with Python 3.11. No packages, keys or account required.

```sh
python3 advisor.py case.json
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v
```

The deterministic decision engine returns a comparison for human approval. It cannot purchase stock. See [method](LAB.md), [results](EVALUATION.md), [demo](DEMO%20SCRIPT.md), [contributions](CONTRIBUTIONS.md) and [changes](CHANGELOG.md).
