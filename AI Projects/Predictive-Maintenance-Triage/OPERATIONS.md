# Predictive Maintenance Triage operations

Prevent inappropriate work drafts. The maintenance supervisor owns the decision.

```mermaid
flowchart LR
    Alert --> History --> Stock --> Supervisor
```

## Offline verification

Run `python3 -B -m unittest discover -s tests -q` from this directory. 8 of 8 matched. Two drafts require approval.. [Review the five stages and evidence references](lifecycle.json). All inputs are fictional. No cloud spend or real transactions.

## Production plan

Proposed only. Establish access, retention, redacted event logs, an agreed spend cap and an accountable reviewer before any pilot. Use a read-only shadow run alongside the current workflow. Compare results with the baseline of 3 of 8 correct with basic threshold. Require approval before widening.

Monitor disposition mismatches per run. Trigger — Any mismatch. Reconcile inventory and open orders. Stop dispatch and require manual review. Check for unresolved work and verify the previous version with the same cases before resuming. Record the incident and require a fresh decision.

## Next improvement

Test an unseen alert with conflicting stock data. Compare with this version on the same inputs and report any regression.
