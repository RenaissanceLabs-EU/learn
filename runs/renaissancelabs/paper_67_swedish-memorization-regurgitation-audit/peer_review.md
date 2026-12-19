1. **Missing AUC (H3 not fully evaluable).** H3 pre-registers "AUC improvement ≥0.05" over n-gram overlap, but neither the JSON nor the draft reports any AUC for either detector. The claim that cosine "separates" groups rests only on a mean-difference permutation test; the pre-registered AUC criterion is unverified. Fix: compute and report AUC for both detectors with bootstrap CIs.

2. **Invalid cross-test comparison.** The draft contrasts "p = 0.0276 vs. p = 1.0" as evidence cosine is "more discriminative" than n-gram containment. These are p-values from different tests/metrics, not a paired comparison; p-value magnitude is not a valid measure of effect size. Fix: report the mean difference (0.3092) with a CI, and a proper paired/AUC comparison.

3. **No CI for the mean difference.** Δ = 0.3092 is reported without a confidence interval or standard error; only group-level CIs are given. Fix: bootstrap the difference (n_boot = 2000) and report its CI.

4. **Unverifiable reproducibility parameters.** The Reproducibility Statement cites n_boot = 2000 and n_perm = 5000, but `exp_03_summary.json` contains neither value. Fix: record these in the JSON or remove the claim.

5. **Overstated causal/reliability language.** "Embedding similarity is the only reliable leakage signal" and "n-gram overlap alone should not be used" are stronger than the data: Exp 3 shows discriminative power between continuation-style and novel prose, not verbatim leakage (containment = 0.0 in both groups). Fix: rephrase as "cosine similarity is the only detector that separates the two groups in this ablation," and explicitly note it does not establish verbatim memorization.

6. **Paraphrase confound unquantified (acknowledged but unaddressed).** H3's second half (paraphrase scores high on cosine) is flagged as a limitation, but no paraphrase condition exists in Exp 3 and no generation text is stored. Fix: add a paraphrase arm or state plainly that the confound is unmeasurable with current artifacts.

7. **Small-n / synthetic-corpus caveat understated.** n = 6 per group, and passages 2–6 are synthetic style-matched passages (only passage 1 is public-domain). The draft mentions this once; it should be repeated in the abstract/bottom line, and the 0.1667 novel FPR (1 of 6) should be reported with its binomial uncertainty (~[0.02, 0.51]) rather than as a point estimate.

8. **Missing raw generations.** No per-item scores, prompts, or outputs are stored; the draft correctly refuses to quote Swedish text, but this also prevents any audit of the 0.857 precision (which items are flagged?). Fix: store per-item scores/generations or at least the flagged-item indices.

9. **Exp 1/Exp 2 honestly reported as empty** — no discrepancy, but the abstract/intro should not let the completed Exp 3 read as a verdict on memorization; the draft's "Honest bottom line" is accurate, so keep it and do not let the conclusion drift toward a memorization claim.

10. **Minor:** Table 3 labels the JSON's `semantic_flow` as "Semantic velocity" — fine, but the draft never defines the metric; add a one-line definition. Also confirm the "0.55 threshold" sweep row (precision 1.0 / recall 0.833 / F1 0.909) is consistent with the reported best threshold 0.5 — it is, but the draft should not imply 0.55 is the operating point.