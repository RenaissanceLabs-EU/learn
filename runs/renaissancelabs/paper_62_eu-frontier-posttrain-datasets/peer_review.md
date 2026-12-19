1. **Discovery count unreconciled (still).** Paper reports "253 candidates" from the prior iteration but `exp_02_summary.json` reports discovery counts sft=19, dpo=13, rl=15 (=47). The paper flags this but never reconciles it; the 253 figure should be removed or explicitly attributed to a prior iteration with its own receipt.

2. **LLM-call count unsupported.** Abstract claims "5 LLM calls (Phase B only)". No JSON field supports this; `exp_03` judge uses `naiss-se/hemma-gemma-4-12b-v0.8-flow` with n_raw=6 and n_clean=6 (12 judged rows). Either report the actual count or delete the "5".

3. **Exp 3 ablation contradicts its own hypothesis.** `exp_03` states `h_ablation: "cleaning lifts suite quality and model-judged validity"` but `verdict: "fail"`, clean valid rate 0.0 (CI [0,0]) vs raw 0.3333 (CI [0,0.6667]), paired p=0.4877, and raw/clean audit scores are both null (grades D→B only). Do not present cleaning as lifting quality; report the fail verdict and the null scores.

4. **Suite audit score inconsistency.** `exp_02` `suite_audit.sft.score` and `suite_audit.dpo.score` are `null` (grade D), while the publish receipts report 68.51 (SFT) and 66.76 (DPO). Paper uses the receipt values — fine — but should note the null suite_audit scores and that SFT/DPO gate reasons quote "68.5"/"66.8" (rounded) vs receipt 68.51/66.76.

5. **RL suite audit is an error, not a measurement.** RL score 0.0 / grade F comes from an `IndexError` in `eval_posttrain` (`answers.most_common(1)` on empty list), not from a genuine quality assessment. Do not interpret RL=0.0 as "RL suite is terrible"; report it as a pipeline failure and fix the empty-answers path before re-running.

6. **Derived paired CI not verifiable.** The derived 95% CI ≈ [−22.95, +7.21] for the C1−C2 difference (−7.87, n=5) is not in any JSON; only the point estimate and p=0.2386 are. Either recompute and show the formula or drop the CI.

7. **Missing CIs / limitations.** Suite-level SFT/DPO scores (68.51/66.76) have no CIs; RL audit CI [0.0, 49.0125] (n=4) is reported in `audit_scores` but not propagated to the suite-level claim. The 12-candidate audit (n=6/6) and 5-pair paired design are small; the paper should state this and avoid causal language ("cleaning lifts quality") given p=0.4877 and null scores.

8. **H3 evidence underused.** `exp_02` reports `h3_rlvr_flow_vs_base_p = 1.0` and spot-check accuracy 1.0 for `naiss-se/hemma-gemma-4-12b-v0.8-flow`, `gemma-4-12b-base`, and `naiss-se/hemma-gemma-4-12b-v0.7` (n=9 each). The paper says H3 is not met but never cites these numbers; add them and note the three-model spot check is not a paired comparison.

9. **Fixes:** (a) remove/re-attribute the 253 figure; (b) replace "5 LLM calls" with the actual judged-row count; (c) re-run RL audit after fixing the empty-answers crash; (d) report exp_03 as a failed ablation with null scores, not a quality lift; (e) add CIs or explicitly mark derived quantities; (f) state n and small-sample limits throughout.