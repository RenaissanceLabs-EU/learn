1. **max_tokens mismatch (setup & reproducibility).** Paper states "max_tokens 450–600 (Experiment 3: 256)" and repeats it in §7, but the JSON shows max_tokens = 450 for exp_01 and exp_02 and 256 for exp_03 only. Fix: report "450 (Exp 1–2), 256 (Exp 3)" everywhere.

2. **Unsupported causal/mechanistic claim (§5, §6).** "The gender hint ... suggests the indefinite-cell failure is largely a form-licensing/gender-agreement problem rather than a coreference problem." The hint effect is p = 0.0638 (non-significant) and the definite-vs-indefinite contrast in the ablation is p = 0.1224; a single hint condition cannot establish mechanism. Soften to "consistent with" and note the hint is not significant at α = 0.05.

3. **Missing CIs for paired differences.** The 41.7pp hint effect and 75.0pp definiteness gap are reported as point estimates with only permutation p-values; no bootstrap CI for the difference. Add `lab_tools.bootstrap_ci` on the paired difference or state that CIs are unavailable.

4. **Gender-breakdown subgroups lack n and CIs.** Common (50.0%→100.0%) and neuter (50.0%→83.3%) imply tiny subgroups (~6 items each); no n or CI is reported. Report subgroup n and CIs, or drop the breakdown.

5. **H3 wording is internally awkward/misleading.** §4 says the overt cell is "equally significant-looking (p = 0.3811, actually non-significant)" — this is confusing and the overall-gap claim (p = 0.0314) is not supported cell-by-cell. Rewrite: overall gap significant; neither cell alone is significant (pro-drop p = 0.2472; overt p = 0.3811).

6. **EN pro-drop cell confound not fully propagated.** The 91.7% EN pro-drop accuracy includes ungrammaticality flagging (deliberately ungrammatical cell); the paper notes this in limitations but the abstract/§4 present EN 91.7% as comparable to SV resolution accuracy. Add a caveat in the abstract and in the H3 discussion.

7. **Embedding-distance diagnostic underpowered / descriptive only.** ρ = −0.1554 (p = 0.4889, n = 24) is reported as "falsifying" H2's correlation clause; with n = 24 this is weak evidence. State the power limitation explicitly (already partially in §6(vi)) and avoid calling H2 "falsified" — say the correlation is null/non-significant.

8. **Missing per-item raw outputs / qualitative analysis.** Acknowledged in §6(iv), but the paper still presents "Swedish responses: mean 1.125 words, LIX 9.458..." without any example completions; either include a small qualitative appendix or explicitly mark flow metrics as aggregate-only.

9. **Figures unverifiable.** fig1_main_results.png and fig2_ablation.png are referenced but no data behind them is provided; ensure the figures are generated from the JSON and not hand-drawn.

10. **Minor consistency:** Abstract says "Swedish accuracy is 66.7% in both overt and pro-drop cells" — correct per JSON; keep, but note the two cells share the same CI [41.7%, 91.7%] and are paired (p = 1.0), so they are not independent replicates. Also confirm the "12 matched pairs × 4 cells = 48" arithmetic is stated as 12 items × 2 languages × 2 conditions (it is), and that Experiment 2's 24 calls = 12 items × 2 licensing conditions (not 12 pairs).