# Predictive maintenance triage

## Problem

A maintenance planner needs to decide which motor alerts warrant a supervisor’s attention. This offline Python lab joins fictional vibration readings, maintenance history and inspection-kit stock, then prepares a reviewable work-order draft. A draft includes the evidence and named approval role. There is no dispatch or inventory-write interface.

## Quick start

From this directory with Python 3.11 or later, run:

```sh
python3 -B triage.py
python3 -B triage.py --evaluate
python3 -B -m unittest discover -s tests -v
```

No dependencies or credentials are required.

## How it works

Check previous orders, missing records and inspection stock before suggesting a draft.

## Results

[Eight labelled cases](evidence/comparison.json) matched eight reference decisions versus three for the baseline. Two drafts require human review.

## Limits

The signal rule is deliberately deterministic. Its threshold is a fictional teaching parameter. It has no validated predictive performance, plant-specific safety authority or live maintenance integration.

## Explore

[Lab steps](LAB.md) explain the rules and fixture. See [evaluation](EVALUATION.md), [demo](<DEMO SCRIPT.md>), [contributions](CONTRIBUTIONS.md) and [changes](CHANGELOG.md).

[Architecture, monitoring and proposed production plan](OPERATIONS.md)
