1. **Ranking claim overstated (Insertion "most damaging").** The paper states insertion is "the most damaging condition for fact recall" (§5), but the paired comparison permutation vs. insertion is +0.500 with p = 0.247 (not significant), and insertion vs. contradiction is −0.333, p = 0.629. The ranking is descriptive, not statistically resolved at n = 6 — soften to "lowest observed fact recall" and note the non-significance.

2. **"Monotone" fact-recall claim is internally inconsistent.** §4 says fact recall "degrades monotonically with disruption severity (0.667 → 0.167 → 0.000 → 0.500 …)" — this is not monotone (contradiction recovers to 0.500). The parenthetical acknowledges the recovery, but the word "monotonically" should be removed.

3. **AUC claim unsupported/unverifiable.** §4/§6 say "AUC > 0.7 is not supported by the recorded correlations." The JSON contains only two correlations (r = −0.020, r = −0.183), no AUC. The statement is defensible as a negative, but the paper should say explicitly that no AUC was computed, rather than implying one was tested and rejected.

4. **Figures referenced but absent.** Figure 1 and Figure 2 are referenced in §4/§5 and the captions claim they show the recorded data, but the files are not present in the artifacts (the paper admits this only in §7). Either remove the figure references or mark them as placeholders; do not present them as evidence.

5. **Empty Experiments 1–2.** exp_01 and exp_02 summaries are `{}`; the paper correctly reports them as unavailable, but §1/§6 still frame H1/H2 as "partially confirmed" — H1's order-recovery component and H2's position-wise breakdown have zero recorded support. State clearly that H1/H2 are untested on those arms, not "partially confirmed."

6. **Detection-vs-correctness decoupling is a joint-distribution claim.** §5 says "the model detects the shuffled passage but answers poorly — detection and correctness decouple." The JSON records only marginal means (detection 1.000, fact recall 0.167), not per-item joint distributions, so the decoupling is an inference, not a measured correlation. Flag as such.

7. **Similarity-gap "severity meter" framing.** The gap ordering (0.000 → 0.046 → 0.080 → 0.088) is monotone across conditions, but this is a 4-point condition-level trend, not per-item evidence; the paper itself notes r ≈ 0. Keep the "coarse indicator" wording but avoid implying per-item monotonicity.

8. **Minor numeric/precision notes (all verified correct):** Table 1/2/3 values, correlations (−0.0197 → −0.020; −0.1828 → −0.183), contra-hit 1.000, and velocity CIs all match the JSON verbatim; no numeric mismatches found. The one rounding nit: original similarity gap is recorded as −0.0, reported as 0.000 — harmless but worth a footnote.

9. **Determinism caveat is under-weighted.** `chat_model` exposes no seed; temperature 0 + frozen prompts is asserted but not verified. Add a reproducibility note that results may vary across MLX versions/hardware, and that the 24 LLM calls are the only recorded evidence.

10. **Fixes:** (a) re-run/record Experiments 1–2 or delete their claims; (b) add per-item outputs and a proper AUC/logistic model for gap vs. error; (c) report paired CIs for the fact-recall deltas rather than only p-values; (d) remove or clearly mark the two figures; (e) restate H1/H2 as untested on order-recovery/position-wise arms.