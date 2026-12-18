1. **Confusion matrix internal inconsistency (Exp 1).** Rows do not sum to the modality counts: obligation row sums to 8 (7+1) vs 16 expected obligation sentences; permission row sums to 24 (3+15+3+3) vs 16 expected; prohibition row sums to 16 (11+5) ✓; neutral 12 ✓. The paper reports this matrix verbatim without flagging the mismatch. Fix: reconcile the matrix against per-modality counts (or state that unparsed/missing cells are omitted) before publication.

2. **Ambiguous "distinguish rate" vs flip rate (Exp 2).** The paper states scope-stress pairs 8–11 are "distinguished at rate 1.00," matching `distinguish_rate_pairs_8_11: 1.0`, but the per-pair records show flip_correct = 0 for pairs 8, 10, 11 (only pair 9 = 1). The paper never defines "distinguished" vs "flip_correct," and H3's falsification rests on this. Fix: define the metric explicitly and reconcile it with per-pair flips; do not claim H3 is falsified on the strength of an undefined rate.

3. **Overstated causal claim (Setup/Design principle).** "Any failure is attributable to deontic-modality handling rather than content difficulty" is a causal attribution not supported by the data (no content-difficulty controls, no ablations). Fix: soften to "minimal-contrast design reduces, but does not eliminate, confounds."

4. **Degenerate CI in Exp 3.** Accuracy 0.0 with CI [0.0, 0.0] and 24/24 unparsed is a parsing failure, not a measurement; reporting it as a 95% CI is misleading. Fix: report unparsed count and drop the CI, or re-run with a fixed parser/prompt before drawing any conclusion.

5. **Missing CIs for per-modality accuracies.** Obligation 0.50, permission 0.8125, prohibition 0.75 are reported without intervals; obligation's 0.50 (n=16) is far from significant vs chance. Fix: add CIs (e.g., Wilson) for each class.

6. **H1 "significantly above chance" is asserted, not tested.** The CI [0.6333, 0.85] excludes 0.25, but no explicit test is reported. Fix: cite the CI or a one-sample test explicitly.

7. **Null paired tests unaddressed.** Negation and politeness paired tests returned n_pairs = 0 (null); the paper notes this but does not explain why (e.g., no paired cells) or what it implies for the negation/politeness claims. Fix: report the reason and avoid claiming negation/politeness effects.

8. **Figures are placeholders.** Both figures are referenced but not generated; the paper admits this. Fix: generate or remove the figure references before submission.

9. **Embedding model planned but absent.** `naiss-se/sv-embed-saga-v2` is listed as "planned Exp 5" with no results; the paper is transparent about this, but the abstract/intro should not imply embedding-based analysis exists. Fix: keep as explicit non-result (already done) and ensure no claim depends on it.

10. **Small-n caveats understated.** n=60 (Exp 1), n=12 pairs (Exp 2), n=24 (Exp 3) with 12/60 neutral controls exceeding the proposal's 8; the paper lists this but the discussion could quantify uncertainty (e.g., flip-rate CI [0.50, 1.00] is wide). Fix: add a short uncertainty/power paragraph.

11. **Exp 3 subgroup claims.** All subgroups (negated/affirmative, register, position, verb, negation form) report 0.0 with degenerate CIs; these are uninformative and should not be presented as subgroup findings. Fix: collapse to a single "0.0, 24/24 unparsed" statement.

12. **Reproducibility gap.** "All numbers reported verbatim" is accurate, but the raw per-sentence outputs and prompts are not included; only summary JSONs are provided. Fix: release raw outputs or a data appendix.