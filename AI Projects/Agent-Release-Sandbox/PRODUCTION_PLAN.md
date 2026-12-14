# Proposed production path

| Stage | Accountable role | Evidence to advance |
|---|---|---|
| Define the task | Product owner and risk reviewer | Specify correct/unsafe actions, exclusions, impact of mistakes, manual takeover and sign-off. |
| Establish the baseline | Evaluation lead | Sample permitted representative traffic, separate tuning and held-out cases, label disputed cases independently, document privacy limits and request cohorts. Determine sample size, percentiles, error budgets and drift windows from observed use. |
| Instrument | Platform operator | Record immutable release ID, model/prompt/tool/policy versions, request trace IDs, timing, billing units and safety event types. Validate redaction, access, retention and unit conversions against provider billing and traces. |
| Isolate and validate | Security and platform owners | Compile the Bicep template offline and review changes in a dedicated authorised subscription. Make any further compute, network, identity, monitoring and budget designs separately. Require human approval before provisioning or granting access. |
| Run in shadow | Evaluation lead | Compare the candidate and accepted baseline over an approved sample without performing customer-visible actions. Flag missing telemetry and hold when sample coverage is insufficient. |
| Canary and restore | Release owner and on-call operator | Authorise the traffic split, objectives, abort thresholds and staffed observation window. Version every dependency and rehearse actual router rollback, data compatibility, idempotent writes and reconciliation of in-flight actions. |
| Release and monitor | Release owner | Promote after approved checks, maintain backout access, alerts, cost ceilings, cohort dashboards and incident contacts. Record who authorised release and results after the observation window. |

The local 10% canary is illustrative. A production controller needs concurrency safeguards, durable release state, canary attribution, health checks, version pinning and a recovery-failed escalation. Rollback of traffic alone cannot undo prior external actions. A financial estimate requires real regional pricing, volumes and retention choices. The lab creates no resources and incurs no cloud charges.
