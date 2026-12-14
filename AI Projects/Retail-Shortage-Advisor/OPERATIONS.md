# Retail Shortage Advisor operations

Choose between two delivery promises. The buyer owns the decision.

```mermaid
flowchart LR
    Offers --> Comparison --> DelayTest --> Buyer
```

## Offline verification

Run `python3 -B -m unittest -q` from this directory. Express leads on time and standard leads after a delay. [Review the five stages and evidence references](lifecycle.json). All inputs are fictional. No cloud spend or real transactions.

## Production plan

Proposed only. Establish access, retention, redacted event logs, an agreed spend cap and an accountable reviewer before any pilot. Use a read-only shadow run alongside the current workflow. Compare results with the baseline of hold existing 400 units. Require approval before widening.

Monitor winning supplier under delay per run. Trigger — Any ranking change. Request confirmed delivery dates. Do not order. Hand the comparison to a buyer. Check for unresolved work and verify the previous version with the same cases before resuming. Record the incident and require a fresh decision.

## Next improvement

Compare split orders against the same forecast. Compare with this version on the same inputs and report any regression.
