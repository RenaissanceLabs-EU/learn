1. **Length-matched claim is unsupported (H2).** The abstract/intro/§5 claim that abstractive beats extractive “at matched length” is contradicted by the JSON: mean words abstractive **0.8333** vs extractive **23.7333** (Exp 1). This is not a matched-length comparison; the H2 rejection is confounded by length/degenerate generation. Fix: re-run with length-matched extractive controls or drop “matched length” and report the comparison as confounded.

2. **Experiment 1 abstractive word count is degenerate.** Mean words 0.8333 (and Exp 3 mean words 0.0) is implausible for real summaries; the paper flags it but still uses these outputs for entailment/hallucination comparisons. Fix: exclude/flag degenerate generations, report per-source word counts, and state whether entailment/hallucination are computed on empty/near-empty outputs.

3. **Experiment 3 “fluent unfaithful” counts are not interpretable.** JSON shows all means 0.5, std 0.0, words/LIX/velocity 0.0, and fluent_unfaithful = 8/8. Calling these “fluent” is unsupported. Fix: remove “fluent unfaithful” from results or relabel as failed/empty generation; do not use as evidence for fluency–precision decoupling.

4. **Self-correcting/confusing sentence in §5.** “30% (0.3000) is higher than 50% (0.2000) but lower than 70% (0.2750)? No—…” is internally inconsistent (0.3000 > 0.2750). Fix: rewrite as “50% (0.2000) < 70% (0.2750) < 30% (0.3000).”

5. **Missing CIs/uncertainty for key comparisons.** No CI for abstractive vs extractive entailment (0.7417 vs 0.4511, p=0.004) or for the Spearman/KW statistics; only genre/length/overall CIs are reported. Fix: add bootstrap CIs for the entailment difference and for r/H, plus multiple-comparison correction for the six pairwise length contrasts.

6. **Unverifiable/unreported protocol details.** Temperature 0.4, max_tokens 450–600, reasoning_effort “low”, n_boot=2000, n_perm=5000, and the exact extractive-control construction are not present in the JSON. Fix: report them in the JSON/appendix or remove from the reproducibility statement.

7. **Ambiguous n for Experiment 1.** Paper says “30 summaries total” while JSON n_summaries=30 and genre n sums to 30 (9+9+12); it is unclear whether extractive controls are included in the 30 or are a separate 30. Fix: state explicitly whether 30 = abstractive only or abstractive+extractive.

8. **Small samples / wide CIs not fully propagated.** Exp 1 genre n=9/9/12; Exp 2 n=3 per length and n=4 per genre; Exp 3 n=8 per genre. Several CIs span [0,1]. Fix: add power/sensitivity note and avoid strong causal/generalization claims; frame genre/length effects as exploratory.

9. **Causal language.** “H1/H2/H3 falsified/supported” and “topical similarity does not predict entailment” are correlational/descriptive; no causal intervention is performed. Fix: use “consistent with/against” rather than causal language.

10. **Figures missing.** Figure 1/2 are referenced but no images are provided; captions admit this. Fix: either supply figures or remove the required-figure placeholders and state that no figures are available.