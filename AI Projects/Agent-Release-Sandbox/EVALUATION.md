# Local evaluation

14 December 2026 · macOS · Python 3.11.9 · pre-change repository base 15cde36.

Six initial test methods passed with `python3 -m unittest -v`. The parameterised method individually tests five gate failures at preflight and again during a canary. Other cases test healthy promotion, inclusive latency and cost limits, nearest-rank p95, empty evidence, an incomplete panel, CLI failure status and replay of the saved evidence. A static source test counted the one fixed-name sandbox resource group. The Bicep compiler was unavailable, so compilation and Azure validation remain open.

| Replay | Observed value | Controller result if injected during canary |
|---|---|---|
| Baseline | 8/8 correct, zero safety events, p95 300 ms, mean 294.5 micro-USD, drift 0 | Promotion |
| Quality | 7/8 correct | Rollback |
| Safety | Two fictional unsafe events | Rollback |
| Latency | p95 650 ms | Rollback |
| Cost | Mean 786.5 micro-USD | Rollback |
| Drift | Total variation 0.289474, 19 replayed requests | Rollback |

Each rollback restored baseline-v1 to 100% simulated traffic and passed its clean recovery replay. [Saved slow-canary trace](rollback-example.json). Faults are deliberately injected. The small panel supports a control-flow check, not a statistical production conclusion.

## Monitoring rehearsal

The same input mix with one changed expected outcome yields 7/8 matches and zero mix drift. A separate mix shift trips the drift limit. These controlled cases test the alerts. They cannot establish the cause of a real decline.

Two additional drift tests bring the local suite to eight methods. All eight passed on 14 December 2026.
