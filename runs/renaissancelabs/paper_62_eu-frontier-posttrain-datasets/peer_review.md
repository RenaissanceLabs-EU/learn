1. **Internal inconsistency in Experiment 1 counts.** JSON reports `n_underrepresented = 2`, but `per_language_ci` shows only `pl` with n=1 (all other languages null) and `underrepresented_mean_ci.n = 1`. The draft's "2 underrepresented-language (both pl)" and "pl group has n = 1" cannot both be true. Fix: report the actual per-language counts and reconcile `n_underrepresented` (2) vs. pooled underrepresented n=1.

2. **License-purity denominator ambiguity.** `license_purity = {pass: 0, total: 2}` while 4 datasets were audited and 3 were excluded in Experiment 2 (2 license + 1 no-score). The draft does not explain why only 2 datasets were license-screened. Fix: state the license-screen denominator and add a binomial 95% CI for 0/2 (e.g., Wilson), which is currently absent.

3. **Overstated causal/directional claim in §5.** "The model is systematically more conservative than the audit tool" — the paired diff CI [−36.2, 0.0] includes 0 and p = 1.0 with n = 2; this is a low-power null, not evidence of a systematic gap. Fix: reword to "point estimate favors audit tool; not statistically significant (n=2)."

4. **"Binding constraint" causal framing.** §5/§6 attribute the pipeline failure to license purity and discovery yield. This is an interpretive ranking, not a measured causal effect; no ablation isolates each constraint. Fix: label as hypothesis, or add a sensitivity/ablation analysis.

5. **Experiment 2 null statistics are unreported as missing, not zero.** `post_score_mean`, `delta_mean`, `delta_ci`, `paired_permutation_p_pre_vs_post`, `gate_precision`, `near_dup_rate_*` are all `null`; the draft correctly notes this but the abstract/§4.2 should not imply a measured lift. Also `readiness_calls = 0` in Experiment 2 is unexplained — the draft never reconciles this with Experiment 1's 4 readiness calls.

6. **Dedup signal never computed.** Draft says embedding-based dedup was used, but `near_dup_rate_pre_mean = null` and `near_dup_rate_post_mean = null`; §5 admits this. Fix: remove the "dedup signal used here" claim from methodology or report the failure explicitly as a pipeline gap.

7. **Carried Iteration 2–5 numbers are unverifiable.** The intro lists many Iteration 2–5 figures (e.g., 135-candidate sweep, −27.1/−17.7/0.0 deltas, p=0.4747, n=8 pairs) with no JSON receipts in this iteration. The draft flags them as context, but they should be clearly separated from this iteration's verified results and excluded from any headline claims.

8. **Figures unverifiable.** Figure 1 and Figure 2 are referenced but no figure files or receipts are provided; the captions assert CI/rate values that match the JSON, but the figures themselves cannot be checked. Fix: attach figures or remove the image references.

9. **Missing CIs / power caveats.** Experiment 1 reports pl n=1 (CI [0.0,0.0] is degenerate) and sv n=2; Experiment 3 n=2. No power analysis or minimum-detectable-effect statement is given. Fix: add explicit low-power caveats and avoid "significant/non-significant" language beyond the reported p-values.

10. **Model identity consistency.** All experiments use `naiss-se/hemma-gemma-4-12b-v0.8-flow`; the draft is consistent, but the abstract/§3 should state once that this is the only model and that no cross-model comparison is performed (the draft does say "black-box endpoints" — keep it, and do not imply generality).

11. **Minor:** Abstract says "only 4 of the planned 12 datasets were audited (2 underrepresented-language, 2 sv controls)" — consistent with `n_underrepresented=2` but contradicted by per-language n=1; fix per item 1. Also "0/3 scored" for ≥80 gate is correct (`score_ge_80.total=3`), but the unscored dataset's identity is never named — add it.