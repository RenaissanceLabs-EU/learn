1. **Arm A inconsistency across exp_01/exp_02 (unflagged):** exp_01 reports arm A n=0 (paired_n=0, p=null), while exp_02 reports `arm_a_scores` with 12 values and `arm_a_ci.n=14`. The paper flags the 12-vs-14 audited/passing conflict but never reconciles the arm-A n=0 vs. 12-score discrepancy. Fix: state explicitly that exp_01 and exp_02 use different arm definitions/pools, or re-run a single discovery pass.

2. **exp_02 passing-count arithmetic does not match:** `n_candidates_passing=12`, but the 12 listed `arm_a_scores` contain only 10 values ≥80 (0.0 and 60.28 fail). Fix: recompute or quote the raw receipt; do not present "12/14 passing" as verified.

3. **`arm_a_ci.n=14` vs. 12 scores listed** in exp_02 — internal inconsistency in the JSON itself; the paper should report the CI as n=14/mean 82.2371 with the caveat that the score list has 12 entries.

4. **Missing post-clean CI:** exp_02 reports `post_clean_score_ci` (n=2, mean 0.0, CI [0.0, 0.0]) — absent from the paper. Either report it or mark it unverified; a 0-row post-clean suite with n=2 is a material limitation.

5. **No limitations/failure-mode section:** the paper never states that DPO/RL suites are empty (0 rows), that H1/H2/H3 all fail, or that no model-judged rows exist, as an explicit limitations block. Fix: add a Limitations subsection; do not let the abstract's "pushed SFT" headline imply overall success.

6. **Unsupported causal claim risk:** the ablation section frames explicit-vs-auto dtype as a hypothesis ("explicit dtype recovers rows/scores") and reports h_ablation_pass=false — fine — but the paper never states the direction/magnitude of the failure (wflying drops 65.35→0.0; others unchanged). Report per-dataset deltas, not just the mean Δ=−8.1687.

7. **No confidence intervals for suite-level SFT score 89.25** (single receipt, no CI) and no CI for the exp_02 arm-A mean beyond the reported [67.4493, 92.0586]; paper should not imply suite-level precision.

8. **Prior-iteration numbers (253 candidates; 400/210/248 rows; C1/C2 design; 68.51/66.76/0.0)** are retained as attributions — acceptable — but the abstract still lists "400 SFT / 210 DPO / 248 RL rows" in a sentence that reads as current results; re-label strictly as prior-iteration.

9. **Judge/spot-check claims are accurate** (n_llm_calls=0, preference_judge n=0, rl_judge n=0, spot_check_n=0) — keep, but add that the exp_03 judge model `naiss-se/hemma-gemma-4-12b-v0.8-flow` was never invoked, so no model-judged agreement exists.

10. **Fixes:** (a) reconcile exp_01 vs exp_02 counts in one table; (b) add post_clean_score_ci and per-dataset ablation deltas; (c) add explicit Limitations + negative-result summary; (d) remove any implication that the suite is publishable beyond SFT.