1. **Causal overreach (Exp 2):** The claim that "relative framing introduces the discrepancy rather than the underlying estimate" (§5) is not supported by a Spearman correlation (0.7439) or by mean abs err = 0.0; correlation/error magnitudes do not establish mechanism. Rephrase as descriptive ("relative framing coincides with the only nonzero error") or add a causal design.

2. **Missing CIs / tests:** Exp 3's loss−neutral (+2.92) and gain−neutral (−5.83) deltas are reported without bootstrap CIs or permutation p-values, despite being highlighted as "the most informative" ablation. Exp 2's Spearman (0.7439) and Exp 1's agreement rate (0.75) lack CIs. Add them or label as descriptive.

3. **Numbers check (all verified against JSON):** Exp 1 flip 0.25 [0.00, 0.50], Δconf +0.8333 [−2.50, 4.17], p=0.842, χ²=2.6667 (p=0.2636), domain flips 0/4, 2/4, 1/4 — all match. Exp 2 flip 0.30 [0.00, 0.60], err diff +4.6 [0.0, 13.8], p=1.0, conf diff +6.5 [−5.0, 17.0], p=0.3411, Spearman 0.7439 — all match. Exp 3 risk Δ +8.75 [−1.25, 18.33], p=0.1608, conf Δ −0.4167 [−7.08, 6.67], p=1.0 — all match. No numeric mismatches found.

4. **Hypothesis reporting nuance:** H3 is reported as "mean Δconfidence > 0 true" while the permutation test is false — this is correctly stated but easy to misread as H3 supported; consider explicitly labeling H3 as "directionally positive but not significant."

5. **Limitations (mostly acknowledged, but strengthen):** Small N (12 scenarios; 10 valid Exp 2 pairs), single model, single decoding config, no human baseline, self-reported uncalibrated confidence — all listed. Add: no multiple-comparison correction across the three experiments/hypotheses, no power analysis (the null results may be underpowered), and no per-domain CIs for Exp 2/3 domain summaries.

6. **Control model:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` is described as "optional" and not reported; state explicitly that the main result rests on a single model and that cross-model generalization is untested (already partially noted — make it a headline limitation).

7. **Reproducibility:** Raw summaries are cited; add the exact per-experiment JSON paths/hashes and the bootstrap/permutation seed handling, since CIs and p-values depend on them.