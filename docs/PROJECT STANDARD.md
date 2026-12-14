# Project standard

Preserve the three established categories and each existing project's source layout. Choose the exact Category/Project destination before building. New workplace problems belong under Modern Workplace Solutions; AI-centred engineering belongs under AI Projects; general application design under Software Development. Do not duplicate a product for each job application.

Each project must describe the problem, intended user, personal contribution, implemented/simulated/planned scope, exact setup, baseline, actual evaluation and limitations. Maintain README.md, LAB.md, EVALUATION.md, DEMO SCRIPT.md, CONTRIBUTIONS.md and an append-only CHANGELOG.md. Add source, meaningful tests and permitted evidence; avoid empty folders and unsupported impact claims.

Two application-specific solutions remain distinct scenarios/projects, with private application requirements tracked outside this public repository. Never commit CV contacts, recruiter notes, credentials, tenant exports or private client data. Preserve upstream licences and third-party rights.

CI belongs at repository-root .github/workflows, with project working directories. Ordinary CI runs fixtures/builds only. Live operations need explicit scope and applicable authorisation; record proposals separately from performed actions. Scope git commits to the actual work and preserve unrelated user changes.

Before release, inspect the diff, run the relevant checks from a clean setup, verify links and inspect public evidence for private data. Record source revision, environment and actual result. Publish only claims supported by that evidence.

## Five-phase evidence requirement · 14 December 2026

Apply to every new or upgraded lab, including each separate scenario. Existing work remains unassessed until reviewed. Retain six standard documents and add OPERATIONS.md and lifecycle.json using the retail example for ordinary software or the release sandbox for agents. Preserve immutable historical results. Keep private reviewer records separate.

1. **Mobilise** — Name the operator, problem, baseline, measurable goal and benefit. Compare impact with implementation and support effort.
2. **Govern** — Define authority, least privilege, synthetic data provenance, foreseeable harm, stop owner and approval boundary. Separate the builder from reviewer. Record exceptions and unresolved risks.
3. **Prototype** — Demonstrate a normal path, failure, refusal where relevant and recovery. Compare against the baseline, preserve redacted outputs and hash the actual source, test, fixture and evidence. Record architecture, environment and versions. Never refresh a digest merely to clear a failure.
4. **Deploy** — Provide a production plan, identity and environment boundaries, pipeline, budget, limited release, fallback, incident owner and recovery test. Rehearse offline. An agent requires an actual simulated canary breach and successful restoration. Distinguish the offline example from all live stages.
5. **Optimise** — Define signals, limits, review cadence, escalation and one retestable improvement. For models and agents record model, policy and data versions, trace, quality, latency, cost and separate data and concept drift checks. For agents include versioned tools, prompt, tool permissions, handoff, refusal and human override. Where no live model exists describe the simulated substitute precisely.

From the repository root run `python3 -B scripts/test_lifecycle.py`, `python3 -B scripts/lifecycle.py --base HEAD "AI Projects/Agent-Release-Sandbox"` (substitute the actual path and comparison revision), repository checks and each relevant test suite from a clean checkout. A non-zero result blocks recommendation. CI checks changed projects when a base is available and registered records otherwise. Replay evidence before release. The agent example uses baseline-v1 and candidate-v2 with a 10% rehearsal and a zero unsafe-event limit. Use the same normalised evidence format for other agents. These are fixture conventions, not live service targets.

Review substantive accuracy, classification, privacy, independent rerun and approval separately. Never treat a green check as permission to publish, deploy or spend.

Reference — [Microsoft, Path to production for AI Agents](https://marketingassets.microsoft.com/gdc/gdcEWVcLL/original), pp. 14–23. The checks and sample thresholds are local engineering decisions.

## Portfolio review

Use the second-level README headings Problem, Quick start, How it works, Results, Limits and Explore in order. Include checksums for all Python, JSON and Bicep files except the lifecycle record itself, plus stack-specific files relevant to the result. Retest changes before updating hashes. Run `python3 -B scripts/lifecycle.py --all` for the retrospective inventory. Missing records block clearance. Routine change checks target the changed labs plus existing lifecycle records. Do not claim retroactive coverage for unreviewed projects.
