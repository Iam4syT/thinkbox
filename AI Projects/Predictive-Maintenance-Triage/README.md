# Predictive maintenance triage

A maintenance planner needs to decide which motor alerts warrant a supervisor’s attention. This offline Python lab joins fictional vibration readings, maintenance history and inspection-kit stock, then prepares a reviewable work-order draft. A draft includes the evidence and named approval role. There is no dispatch or inventory-write interface.

## Run locally

From this directory with Python 3.11 or later, run:

```sh
python3 -B triage.py
python3 -B triage.py --evaluate
python3 -B -m unittest discover -s tests -v
```

No dependencies or credentials are required. [Lab steps](LAB.md) explain the rules and fixture. See [evaluation](EVALUATION.md), [demo](<DEMO SCRIPT.md>), [contributions](CONTRIBUTIONS.md) and [changes](CHANGELOG.md).

The signal rule is deliberately deterministic. Its threshold is a fictional teaching parameter. It has no validated predictive performance, plant-specific safety authority or live maintenance integration.
