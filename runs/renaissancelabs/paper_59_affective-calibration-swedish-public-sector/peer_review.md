1. **ECE direction mislabeled (§5):** The draft says ECE "worsens (0.3912 → 0.2812)". ECE decreased by 0.11, i.e., calibration *improved*; the correct statement is "remains above the 0.20 H1 threshold despite improvement." Fix wording.

2. **Unsupported causal/improvement claim (§5):** "One-shot calibration improves ECE (−0.11)" — the JSON reports no paired p-value for the ECE difference (only judge p = 0.2473 and accuracy p = 0.6225). Report the ECE diff as descriptive, or add a paired permutation test.

3. **Unexplained call count (Exp 3):** JSON `n_calls = 48`, but 8 items × 2 conditions = 16 prompt-condition calls. Either 3 calls/item (undocumented) or an error. Reconcile and state the sampling scheme.

4. **Missing CIs:** Exp 2 template cosine (0.6041) has no CI; Exp 3 per-emotion judge means (joy 4.75/4.25, sadness 5.00/4.75) and per-emotion recalls (n = 4 each) have no CIs; Exp 1 per-emotion recall (joy 0.5) has no CI. Add bootstrap CIs or flag as descriptive.

5. **Causal overreach:** "The model is therefore fluent and empathic-sounding while misreading the affect" — the dissociation is descriptive (accuracy vs. judge score), not causal; soften to "is associated with." Also note the judge is the same family/style as the generator (`hemma-gemma-4-12b-v0.8-flow`), so shared-bias caveat is under-weighted.

6. **H1 verdict vs. joy recall:** Draft says H1 "not falsified" (macro-F1 0.9206, ECE 0.1331) but joy recall 0.5 and macro-F1 CI lower bound 0.6333 are flagged only in passing; state explicitly that H1 is not falsified *on the stated thresholds*, not that the model is reliable.

7. **H3 honestly untested — keep it that way:** No Exp 4 exists; do not let the title/abstract imply register-invariance results. The draft does this correctly; ensure the abstract/title do not overstate (title says "across registers" — soften to "across registers (untested)").

8. **Minor numeric check (all verified OK):** Exp 1 accuracy/macro-F1/ECE/mean-confidence/paraphrase consistency/formal-vs-informal p = 1.0/ECE diff −0.0456 (p = 0.7435); Exp 2 judge 3.75 vs 0.5833, diff +3.1667, p = 0.002, ρ = 0.4804, cosine 0.6419 [0.5806, 0.6952], LIX 35.49, words 58.75; Exp 3 accuracy 0.25/0.50, ECE 0.3912/0.2812, judge 4.875/4.50, SEM velocity 0.4267/0.4708 — all match the JSON. No fabricated numbers found.

9. **Template cosine comparison:** Paper reports generated cosine 0.6419 (CI) vs. template 0.6041 (no CI, no paired test). Either add a paired permutation test for cosine difference or state it is descriptive only.

10. **Small-N caveat:** N = 16/12/8 with wide CIs (e.g., Exp 3 accuracy CI [0.000, 0.625]); add a sentence that no Exp 3 conclusion is statistically significant and that the "dissociation" is a descriptive pattern, not a confirmed effect.