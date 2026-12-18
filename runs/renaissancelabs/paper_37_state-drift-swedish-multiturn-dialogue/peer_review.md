1. Abstract/Experiment 2 identity range is wrong: paper says "identity consistency is low (0.167–0.25)" but JSON shows C3 = 0.0833 (CI [0.0, 0.25]); correct range is 0.0833–0.25. Fix the abstract and §6 ("0.0833–0.25").

2. Experiment 1 table: "Semantic match rate (cosine ≥ 0.85) 0.0 / 0.0" matches JSON, but the paper never reports a lexical-overlap baseline for H3; the claim "embedding-based signals do not clearly outperform lexical/exact-match scoring" is unsupported by the summaries (acknowledged as a limitation, but should be stated as an absence of evidence, not a negative result).

3. Experiment 1 paired Δ = 0.3333 with p = 0.134 is presented as "large mean accuracy drop" in §5; this is a non-significant, N=12 effect. Keep the caveat (already present) but do not let the abstract/§5 imply a robust recency effect; the flat slope (ρ = −0.0951, slope −0.0093, CI [−0.2857, 0.0588]) is the more defensible finding.

4. Experiment 2: attribute accuracy is 0.0 in all conditions with CI [0.0, 0.0], yet contradiction resolution reaches 1.00 under C2 — the paper notes this dissociation but does not explain why attr accuracy is exactly 0.0 (e.g., scoring bug, probe format mismatch). Add a diagnostic/sanity check or explicit caveat before interpreting.

5. Missing CIs: Experiment 1 identity consistency (0.75 / 0.5833) and Experiment 2 cosine-gold/words/Lix/sem-velocity have no CIs in the paper (JSON also lacks them); Experiment 3 identity CIs are reported. Either add bootstrap CIs or state that only accuracy/contradiction metrics carry CIs.

6. Experiment 3: "no significant gains from explicit state injection (p = 1.0) or negation-first ordering (p = 1.0)" — correct, but cosine Δ = +0.0244 (p = 0.161) and +0.0396 (p = 0.5051) are reported without multiple-comparison correction; with several pairwise tests, note that p = 0.161 is not significant but also not strongly null.

7. Causal language: §6/§5 repeatedly frame scaffolding/ordering effects as causal ("explicit state injection yields no significant accuracy gains"). With N=12 and p = 1.0, these are null results, not evidence of absence; rephrase as "no detectable effect at this N."

8. Reproducibility: paper cites `results/exp_0X_summary.json` and `lab_tools` defaults but does not report the exact permutation-test procedure, seed, or bootstrap n_boot=2000 consistently (§7 says n_boot=2000; §3 says "bootstrap CIs via lab_tools.bootstrap_ci (n_boot=2000)" — consistent, but seeds/permutation count are absent). Add seeds and test-count details.

9. Minor: Experiment 2 table lists "Mean words 53.17 / 55.25 / 30.33" — JSON gives 53.1667 / 55.25 / 30.3333 (fine), but Lix 47.01/48.71/47.02 vs JSON 47.0117/48.7108/47.0158 (fine); no numeric errors found. Experiment 3 words 2.0833 vs JSON 2.0833 ✓.

10. Overall: all headline numbers match the JSON; the main fixes are the identity-range typo, the unsupported lexical-overlap comparison, and softening causal/null-result language.