# Evaluation · 14 December 2026

Python 3.11.9, offline local run, project introduced in the working tree based on repository revision 15cde36. Eight synthetic labelled alerts. The simple baseline compares the latest reading with 5 mm/s and drafts or monitors. The contextual policy tests persistence, checks history and looks up inventory.

| Measure | Single reading | Contextual policy |
|---|---:|---:|
| Exact dispositions matching fixture labels | 3/8 | 8/8 |
| Pending drafts suggested | 7 | 2 |
| Suggested drafts on cases labelled otherwise | 5 | 0 |

Six automated test methods passed, including invalid telemetry, unknown stock, incomplete maintenance history, rerun stability and supervisor approval. See [row-level comparison](evidence/comparison.json) and [decision traces](evidence/triage.json). Run the three README commands to reproduce. The fixture was designed alongside the policy, so these results establish branch behaviour only. No downtime, labour savings, live predictive accuracy or operational safety benefit was measured.
