# Research Proposal: `sv-kommun-finans-rl-v1` (Autonomous Swedish RLVR Dataset Round 1)

**Date:** 2026-12-16

## Gap Identified
Multi-step Swedish municipal finance & policy-threshold RLVR grounded in live CC0 Kolada v3 statistics requiring exact arithmetic deltas, ranking, and policy eligibility decisions with deterministic Python verification and zero synthetic hallucination.

## Verification & Evaluation Plan
1. Construct 200 train + 30 held-out eval tasks from live CC0 Kolada API v3 municipal KPIs.
2. Audit the Python verifier against 6 adversarial exploit baselines (`grader-audit`).
3. Evaluate `naiss-se/hemma-inkling-2-mini-v0.7` (`pass@1` vs `pass@4`) to quantify RL headroom.
4. Publish privately to `RenaissanceLabsEU/sv-kommun-finans-rl-v1`.
