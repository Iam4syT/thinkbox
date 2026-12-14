# Lab exercise

**Goal.** Explain why a specific release failed and verify what would receive the next request.

1. Read one allowed and one restricted entry in `cases.json`. Run `python3 release.py`. Compare the baseline and canary metrics. The final event points all simulated traffic at candidate-v2.
2. Run `python3 release.py --preflight quality`. Check the exit code immediately with `echo $?`. An accuracy of 7/8 blocks the release before any canary receives a share.
3. Run `python3 release.py --canary slow`. Read the three event snapshots. The candidate share goes from 0 to 10 to 0. The resulting active version is baseline-v1. Compare the rollback health check with the original baseline.
4. Repeat step 3 with `safety`, `expensive` and `drift`. Explain why a clean quality score alone is insufficient. Drift measures a change in request mix. Investigate that shift before deciding whether the model itself needs changing.
5. Run `python3 -m unittest -v`. The suite checks all five isolated faults at both points and replays the saved rollback example. Compare your results with EVALUATION.md.

**Extension.** On a temporary copy, revise a proposed bound and rerun before comparing the saved evidence. Keep the original fixture and policy alongside each evaluation. Read the production plan before proposing infrastructure changes.
