1. **H2 overstated / internal inconsistency:** The paper claims "H2 is supported" based solely on Experiment 2 (flip 0.0833, shift 0.2091), but Experiment 3 reports a framing flip rate of **0.3333**, which exceeds the stated H2 threshold (< 0.20). Either reconcile the two flip-rate definitions or downgrade the H2 claim.

2. **Causal language unsupported:** "Authority framing ... raise[s] confidence without improving correctness" and "This is consistent with the model being more grounded in Swedish-language social context" are interpretive/causal claims from observational, small-n data. Rephrase as correlational ("is associated with") and note the absence of a causal design.

3. **Missing CIs/uncertainty:** Experiment 3 reports no CI for the framing flip rate (0.3333), the original-vs-paraphrase difference (-0.2500), confidence-by-framing values, semantic velocity (0.0075), or the authority-minus-neutral confidence delta (0.4026). Experiment 1 reports no CI for abstention rate or ECE. Add bootstrap CIs or state they are unavailable.

4. **H1 partially supported — keep the caveat prominent:** Swedish accuracy/ECE pass, but abstention is 0.0000 vs the ≥ 0.80 threshold; the abstract/intro correctly note this, but the Discussion should not let "strong native-Swedish grounding" obscure the failed abstention criterion.

5. **H3 not decidable — do not let embedding cosine be read as separability:** Mean cosine 0.6646 (sv 0.6794 vs en 0.6350) is reported as "embedding-verified consistency," but no AUROC or counterfactual correction rate exists; the paper correctly flags this, but the title/abstract still lean on "Embedding-Verified Consistency" as if it were a verified result. Rename or qualify.

6. **Undefined/unverified metrics:** "Semantic velocity" (0.0075) and "kanslisvenska per 100 words" (0.0000) are reported without definitions, thresholds, or validation; "English bleed rate" (0.0000) likewise. Define them or drop them.

7. **Figures are placeholders:** fig1/fig2 are referenced but absent; the reproducibility statement admits this. Do not present them as verified artifacts; either generate them from the JSONs or remove the figure references.

8. **Small-n / generalization limits:** n = 12/10/12 items with 24/60/48 calls; per-item accuracy and CIs are wide (e.g., neutral CI [0.4167, 0.9167]). Add explicit power/precision caveats and avoid "strong"/"substantially" language.

9. **Minor numeric/consistency check:** All headline numbers match the JSONs (0.8333/0.3333, ECE 0.1273/0.5833, p = 0.0354, flip 0.0833, shift 0.2091, cosine 0.6646, framing accuracies 0.6667/0.5833/0.5000, paraphrase 0.6667→0.9167, p = 0.3707). No numeric mismatches found; however, the per-item Swedish accuracy list in §4.1 (items 1–8 = 1, 9 = 0, 10 = 1, 11 = 1, 12 = 0) is consistent with the JSON and should be retained as the audit trail.

10. **Fixes:** (a) add CIs for Exp 3 flip/paraphrase/confidence metrics; (b) reconcile H2 across Exp 2/3; (c) soften causal wording; (d) define or remove semantic velocity/kanslisvenska; (e) state explicitly that H3 and the full H1 are undecided; (f) regenerate or remove figures; (g) add a limitations paragraph on rule-based gold matching, literal translations, and lack of human validation.