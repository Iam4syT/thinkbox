# Lab procedure

1. Read data/motors.json. Alerts carry ordered vibration samples in mm/s. Maintenance records are keyed by motor and link to a kit in inventory. The expected outcomes are evaluation labels, independent of the run path.
2. Run the commands in README.md. Inspect the last three samples for A01. All meet the fictional threshold of 5. Its history has no open order and the required kit is available.
3. Find DRAFT-A01 in the JSON. The maintenance supervisor reviews the evidence before any operational action. Procurement, dispatch, sign-in and equipment control are outside this local exercise.
4. Inspect A02. Existing order WO77 takes precedence over creating a draft. A03 returns to monitoring. A04 holds for stock. Missing history, short samples and missing inventory produce explicit unknowns.
5. Run the tests. Compare the generated outputs against evidence/triage.json and evidence/comparison.json. Experiment on a temporary fixture with the --input option. A changed expected label affects evaluation only.
