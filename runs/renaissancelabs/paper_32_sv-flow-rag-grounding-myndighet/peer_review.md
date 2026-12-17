1. **Exp. 3 internal inconsistency (critical):** hallucination_rate = 1.0 and precision = 1.0 for both C and D (both models) — these are mutually contradictory (precision 1.0 implies all claims supported; hallucination 1.0 implies none). The paper flags this as "likely a bug" but never resolves it; Exp. 3 results should be excluded or re-scored before publication.

2. **Exp. 3 delta values do not match the reported means:** Δ LIX D−C = 47.14 (v0.8) and 52.43 (v0.7), but the means differ by only 34.665−30.7367 ≈ 3.93 and 34.6475−30.2783 ≈ 4.37. Likewise Δ sem_efficiency = 1.2474 / 1.0493 vs. mean differences of ≈ 0.104 / ≈ 0.088. The permutation-test deltas are unexplained and inconsistent with the table; report the correct deltas or recompute.

3. **Exp. 2 anchor-field discrepancy unresolved:** H3 fields report struct_clean/distractor precision = 0.1667 for both models, while the per-cell means are 0.3194/0.4028 (v0.8) and 0.4583/0.3611 (v0.7). The paper "reports both as given" but never reconciles them; the raw-vs-structured precision-drop p = 0.2246 is computed on the 0.1667 values, not the reported per-cell means. Fix the anchor computation or drop the comparison.

4. **Exp. 2 B-raw anchor n = 3** (precision 1.0, hallucination 0.0) is not comparable to n = 12 structured cells and is not a valid basis for the H3 claim; the paper acknowledges this but still leans on it. Either increase anchor n or remove the raw-vs-structured comparison.

5. **H1 cadence claim untestable:** `kanslisvenska_per_100w` is identically 0.0 (std 0.0, CI [0,0]) in every cell across all experiments, so the "cadence regression" hypothesis rests only on LIX point estimates (49.657 vs 47.4; 50.427 vs 45.618) with p = 0.3157/0.0944 — non-significant. Do not claim H1 support; report it as untestable/null.

6. **Hallucination metric is a proxy:** cosine ≥ 0.75 against gold-excerpt sentences (calibrated on 20 claims) is not human-verified factuality; C's 0.50 mean (CI [0.20, 0.80]) vs. B's 0.15 is a large gap that could be a scorer artifact. Report threshold sensitivity and, ideally, a human-audited subset.

7. **Missing/weak uncertainty reporting:** Exp. 2 and Exp. 3 report hallucination/precision means without CIs (Exp. 1 has them); Exp. 1 C-condition LIX CIs (e.g., [27.6, 50.0]) overlap A's, so the flow-preservation claim is weak — the paper says this but the abstract/H2 framing overstates it. Add CIs and effect sizes throughout.

8. **Multiple comparisons:** many paired permutation tests (LIX, sem_efficiency, hallucination, precision, etc.) are reported without any multiplicity correction; p = 0.0018 (sem_efficiency B vs A) and p = 0.002/0.0012 (Exp. 3 LIX) should be flagged as uncorrected.

9. **Counterintuitive direction:** sem_efficiency is higher under B than A (p = 0.0018) — the paper notes this but does not explain the metric's sign convention or rule out a bug; add a definition/sanity check.

10. **Small samples:** N = 10 (Exp. 1) and N = 12 (Exp. 2–3) with wide bootstrap CIs; no power analysis. State this as a limitation and avoid causal language ("grounding degrades cadence") — the data only support association, not causation, since conditions differ in prompt construction, not a single manipulated factor.

11. **Reproducibility gaps:** figures are placeholders; no code, prompts, or raw per-item outputs are linked; the 0.75 threshold calibration set is unspecified. Provide the dev-set size/composition, prompt templates, and per-item results.

12. **Abstract/H2 overstatement:** abstract says C "lowers LIX relative to B" and reports p = 0.0738/0.1216 vs A, but the paper itself concedes C is not significantly different from A and fails the ≤5% target — keep the abstract consistent with the null/negative framing and do not claim the structured-RAG hypothesis is supported.