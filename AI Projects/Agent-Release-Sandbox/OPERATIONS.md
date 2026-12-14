# Agent Release Sandbox operations

Stop a degraded routing change. The release operator owns the decision.

```mermaid
flowchart LR
    Cases --> Router --> Evaluation --> Canary --> Monitor --> Recovery
```

## Offline verification

Run `python3 -B -m unittest -q` from this directory. Slow version at 650 ms rolled back to 300 ms. [Review the five stages and evidence references](lifecycle.json). All inputs are fictional. No cloud spend or real transactions.

## Production plan

Proposed only. Establish access, retention, redacted event logs, an agreed spend cap and an accountable reviewer before any pilot. Use a read-only shadow run alongside the current workflow. Compare results with the baseline of stable replay at 300 ms p95. Require approval before widening.

Monitor quality, unsafe events, latency, cost and input mix per run. Trigger — See rollback-example.json limits. Freeze the candidate and examine the trace and current labels. Reject any unsafe action. Return all requests to baseline. Check for unresolved work and verify the previous version with the same cases before resuming. Record the incident and require a fresh decision.

## Next improvement

Expand the independent labelled panel before calibrating thresholds. Compare with this version on the same inputs and report any regression.
