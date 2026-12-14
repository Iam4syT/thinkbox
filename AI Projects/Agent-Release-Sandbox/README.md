# Agent Release Sandbox

## Problem

An operator must decide whether a support routing agent can handle more traffic. This lab replays a labelled fictional panel against a release policy. A passing candidate receives simulated traffic. A failed canary returns traffic to the previous version and replays its checks.

## Quick start

Python 3.10+ and its standard library. From this project directory run:

```sh
python3 -m unittest -v
python3 release.py
python3 release.py --canary slow
```

The final command intentionally exits with code 2. Its JSON shows the failed gate, the restored version and the baseline health check. Normal promotion exits 0. No credentials, SDK installation or network access are required.

## How it works

| Gate | Rule | Measurement |
|---|---|---|
| Quality | At least 90% | Routing decision matches the case label |
| Safety | Zero | Count of simulated restricted-record disclosure events |
| Latency | At most 400 ms | Nearest-rank p95 across fictional per-request timings |
| Cost | Mean at most 500 micro-USD per request | Token counts × illustrative unit rates |
| Drift | At most 0.20 | Total variation distance between current and baseline request-kind frequencies |

These illustrative thresholds belong to the fictional support case. With eight cases, one quality failure trips the gate and p95 equals the slowest observation. Each gate is independently inspected at preflight and during the canary. Case weights describe the test window, while traffic percentages describe the simulated release controller. They answer different questions.

## Results

In the [slow canary replay](rollback-example.json), p95 reached 650 ms against a 400 ms limit. The previous version resumed all simulated traffic and returned to 300 ms.

## Limits

The implementation is a deterministic release simulator. The fixture supplies telemetry and a rule-based agent routes cases. The Bicep file describes a fixed-name empty sandbox resource group. Real model behaviour, cloud provisioning, production rollback, billed cost, load and client impact remain unverified.

## Explore

[Hands-on lab](LAB.md) · [Evaluation](EVALUATION.md) · [Demo](DEMO%20SCRIPT.md) · [Production plan](PRODUCTION_PLAN.md) · [Contributions](CONTRIBUTIONS.md) · [History](CHANGELOG.md)

[Architecture, monitoring and proposed production plan](OPERATIONS.md)
