# Three-minute demonstration

1. Show the five limits in README.md. Ask what should happen when an accurate candidate doubles response time.
2. Run `python3 release.py --canary slow`. Inspect `canary.metrics`, `canary.failed` and `events`. Point out the shift to 10% and restoration to 0%.
3. Compare `rollback_check` with `baseline`. Run `python3 release.py --preflight safety` and show that the candidate never reaches canary.
4. Run `python3 release.py` to show the healthy path. Explain that a real release needs separately approved thresholds, observed telemetry and a human release decision.
