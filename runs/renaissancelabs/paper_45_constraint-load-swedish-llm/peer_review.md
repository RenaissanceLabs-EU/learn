1. **Exp 2 predicted-rate formula appears wrong (methodological).** The JSON shows predicted all-satisfied rates such as length+tone = 1.0000 and tone+required = 0.9702, which equal 1−(1−a)(1−b) (at-least-one), not the product of marginal rates (length+tone should be 1.0×0.2857 ≈ 0.2857; tone+required ≈ 0.2738). The reported "independence-predicted" mean 0.9985 and the interaction −0.2652 are therefore computed against an incorrect null. Fix: recompute predicted = product of marginal obey rates per combo and re-run the paired permutation test.

2. **Exp 1 paired tests vs. narrative.** L6 vs L8 and L1 vs L8 are reported as p = 1.0 despite mean_b = 0.9 vs mean_a = 1.0 (and Spearman ρ = −0.6547). The paper's "cliff at 8 constraints" framing is an interpretation, not a tested result; the paired tests do not reject equality. Fix: state explicitly that the cliff is descriptive, and report the Spearman ρ with a CI/p-value (currently none is given).

3. **Exp 3 lacks a significance test.** The tone-vs-generic contrast (0.45 vs 1.00) is reported with CIs but no paired permutation p-value, unlike Exp 1/2. Fix: add a paired permutation test or state it is descriptive.

4. **Exp 1 Swedish-specific vs. generic n is ambiguous.** The paper says "(n=10)" for both, but the JSON's per-constraint n's (morphology 10, lexical 20, tone 10 → 40 Swedish-specific constraint instances) suggest the contrast is per-prompt (n=10), not per-constraint. Fix: clarify the unit of analysis and report per-constraint Swedish-specific rates.

5. **Missing CIs/tests in Exp 1 per-constraint table.** Per-constraint rates (e.g., tone 0.9, n=10) are reported without CIs, while other tables include them. Fix: add bootstrap CIs.

6. **Causal/interpretive overreach.** "Degradation is not a smooth monotone function... concentrated in a single, hard-to-satisfy constraint type" and "driven almost entirely by the tone/register constraint" are supported descriptively, but "hard-to-satisfy" is an untested causal/psychological claim. Fix: soften to "the only constraint with sub-1.0 marginal rates" and note the tone checker may be coarse (already acknowledged).

7. **Replication/base-model gaps are honestly disclosed** (v0.7 and gemma-4-12b-base absent), but the abstract/intro still frame the study as a full sweep; ensure the abstract does not imply English/base-model comparisons were performed. Fix: keep the "not evaluated" caveat in the abstract, not only in §6.

8. **Exp 2 marginal n's are inconsistent with combo counts?** Tone n=21 = 7 tone-bearing combos × 3 prompts ✓; length n=21 = 7 combos × 3 ✓; format n=24 = 8 combos × 3 ✓; banned n=24 ✓; required n=24 ✓; punctuation n=21 ✓. No error, but the paper does not state these n's per marginal — minor.

9. **No CIs for Spearman ρ or for the Exp 2 per-combo interactions** (only the mean interaction CI). Fix: report per-combo CIs or a permutation test per combo.

10. **Reproducibility:** temperature=0.4, max_tokens=512, reasoning_effort="low" are stated; raw summaries are cited. Missing: exact constraint-battery definitions, checker code, and the independence-null formula (see item 1). Fix: document the null model and checker implementations.