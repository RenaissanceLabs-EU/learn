1. **Exp 1 accuracy with 300/300 parse failures is uninterpretable as reported.** The paper flags this, but it never states how the 0.5000 accuracy was computed when every response failed to parse. If accuracy is derived from unparseable outputs, the number is not a valid classifier estimate; the paper should either report the parse-failure-aware accuracy or explicitly label 0.5000 as a placeholder.

2. **H3 geometry-sensitivity claim is unsupported and should be removed or marked untested.** The paper correctly notes the Spearman correlation is absent, but H3 still lists it as a hypothesis and the abstract/intro frame marker/geometry sensitivity as a tested axis. Fix: delete the geometry clause from H3 or state explicitly that it was not tested.

3. **Exp 3 paired comparisons use unequal parsed n.** Marker vs. bare compares 12 parsed (marker) vs. 10 parsed (bare); marker vs. literal compares 12 vs. 7. The paper does not explain how the paired permutation p-values (0.2586, 0.4955) were computed under unequal parsed sets, and the 0.3000/0.2857 differences are not accompanied by CIs. Fix: report the pairing rule, the effective n, and CIs for the differences.

4. **Exp 2 lacks a CI for the paired mean difference.** The paper reports 1.1667 and p = 0.0094 but no CI for the difference; with n = 12 the effect size is uncertain. Fix: add a bootstrap CI for the paired difference and for the ack-rate difference.

5. **Interpretive overreach in the abstract/discussion.** "Opposite to the hypothesized literal-misreading pattern" and "more often acknowledged as ironic" are behavioral observations, but the paper repeatedly implies irony-awareness ("genuine irony-aware behavior"). The JSON contains no evidence separating genuine irony detection from judge preference; the paper should keep this explicitly as a confound (it partially does—strengthen it).

6. **Generation settings are unverifiable from the JSON.** The paper states temperature=0.4, max_tokens=450–600, reasoning_effort="low", but none of this appears in the three summaries. Fix: either add these to the JSON provenance or cite the proposal/config file explicitly.

7. **Figures are referenced but not verifiable.** `figures/fig1_main_results.png` and `fig2_ablation.png` are cited; no figure data or captions are provided, so the plotted values cannot be checked against the JSON. Fix: include figure data or verify the plots match the tables.

8. **Minor provenance nits.** Exp 1 JSON key is `n_ironi` (typo for `n_ironic`)—cosmetic but worth normalizing; Exp 2 JSON omits the paired-difference CI and the ack-rate difference CI; Exp 3 JSON omits the effective paired n for the two permutation tests.

9. **No judge-reliability analysis.** The response-behavior rubric depends entirely on `naiss-se/hemma-gemma-4-12b-v0.8-flow`; no inter-rater agreement, judge-vs-judge variance, or rubric sensitivity is reported. Fix: add a judge-agreement check or a limitation noting single-judge dependence.

10. **Overall verdict.** Numbers in the tables match the JSON exactly (Exp 1: 0.5000/0.6133, CIs, p-values; Exp 2: 1.25 vs 0.0833, p = 0.0094; Exp 3: 1.0000/0.7000/0.7143, p-values). The main substantive issues are the uninterpretable Exp 1 accuracy under 300/300 parse failures, the untested H3 geometry clause, and missing CIs/pairing details for the Exp 2/3 differences—not numerical mismatches.