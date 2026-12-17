1. **Unsupported "inverted-U" / causal framing in Exp 3.** The paper states purity-instructed prompts yield "higher composite flow (and higher semantic efficiency)" and flow-instructed show "higher semantic velocity but lower efficiency — an inverted-U pattern." No paired test is reported for efficiency or velocity (only purity and flow), and "inverted-U" is not a defined/supported pattern. Fix: report paired tests for velocity/efficiency or drop the claim; describe as descriptive.

2. **Causal language.** "Purity-instructed prompts yield higher flow" implies an instruction effect; with n=5 and p=0.0566 (T=0.7) this is suggestive only. Fix: remove causal wording; state it as a non-significant association.

3. **No multiple-comparison correction.** Dozens of paired tests across temperatures/metrics are reported without FDR/Bonferroni; the two near-significant results (p=0.0654, p=0.0566) are especially fragile. Fix: add correction or explicitly frame all as exploratory.

4. **Missing CIs for paired differences.** All paired-diff tables report only mean diff and p; no CI or effect-size interval. Fix: add CIs (e.g., bootstrap) for Δ purity/flow/velocity.

5. **English bleed is identically 0.0 everywhere** (n=4/7/5). The paper acknowledges this but never describes the detection method/sensitivity, so "0.0" cannot be interpreted as proof of purity. Fix: document the English-bleed detector, its false-negative risk, and report it as a floor effect.

6. **Missing generation/reproducibility details.** No max tokens, sampling seed, prompt text, or exact decoding config beyond T; figures are referenced but not regenerated. Fix: add generation config, seeds, and verify figures match JSON.

7. **Minor table omissions.** Exp 3 rows for purity T=0.4 and flow T=0.4/0.7/0.9 show "1.000" without CI (JSON has CI [1.000,1.000]); Exp 3 purity T=0.4 flow CI is shown but purity CI omitted. Fix: include full CIs consistently.

8. **Small-sample/power caveat is understated.** n=4–7 with wide CIs and saturation near purity=1.0 is acknowledged, but no power analysis or minimum detectable effect is given. Fix: add MDE/power statement and avoid any "no trade-off" conclusion beyond "not detected."

9. **No human validation.** All metrics are automatic; no human judgments of purity/flow. Fix: state explicitly that results are purely automatic and descriptive.

10. **Numbers otherwise check out.** All reported means, CIs, and paired-diff p-values in Exp 1/2/3 match the JSON summaries (spot-checked across all cells); no numeric mismatches found.