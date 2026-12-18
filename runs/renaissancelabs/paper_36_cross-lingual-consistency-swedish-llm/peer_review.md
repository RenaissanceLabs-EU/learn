1. **Exp 3 call-count inconsistency (internal).** Paper says "32 calls (14 pairs, 16 SV / 16 EN)" and JSON reports n_calls=32, n_sv=16, n_en=16, but 16 SV + 16 EN = 32 implies 16 pairs, while JSON confidence.n_pairs=14 and by_category n=4+4=8. Either the pair count or the per-language counts are wrong; fix the design description and reconcile.

2. **Exp 3 agreement arithmetic.** Paper/JSON report agreement mean 0.625 with per_item_count 8. 8/14 ≈ 0.571, not 0.625; 0.625 implies n=12.8. Clarify the denominator (pairs vs items vs calls) and recompute.

3. **Brier score internally inconsistent.** Exp 2 reports mean confidence SV 83.0 / EN 87.75 with mean correct 1.0, yet Brier = 0.0004 in both languages. With confidence ~0.83–0.88 and correctness 1.0, Brier should be ≈ (0.83−1)² ≈ 0.029, not 0.0004. Likely a scaling/definition bug (e.g., 0–100 vs 0–1, or wrong sign/reference). Recompute and document the Brier definition.

4. **Exp 3 semantic velocity EN = 0.0 exactly.** SV 0.0559 vs EN 0.0 with p=0.5047 is suspicious (a point mass at exactly 0.0). Report the underlying per-item values and the test used; do not present this as a meaningful comparison without it.

5. **Missing CIs / uncertainty.** Exp 1 per-category agreement (factual_swedish 0.00 n=2, etc.) has no CIs; Exp 3 agreement (0.625), abstention (0.0/0.0), and semantic velocity have no CIs; Exp 3 per-category agreement (0.5, 0.75) lacks CIs. Add bootstrap CIs or state why omitted.

6. **Causal/interpretive overreach.** "The dominant cross-lingual effect is surface/format drift rather than semantic or behavioral drift" and "confirming the model does not switch languages mid-response" are interpretive claims; the data only show no significant difference. Rephrase as null-leaning/descriptive, and note English-bleed=0.0 is a single-metric observation, not proof of no mid-response switching.

7. **H1 secondary prediction mismatch.** Paper states H1 predicts lower agreement for Swedish-specific items; the permutation test (p=1.0) does not support it, and the paper acknowledges this — but the abstract/intro framing should not imply H1 is partially supported. Also note Swedish-specific n=2 is not statistically meaningful (already noted; keep it prominent).

8. **Calibration claim unsupported.** "Calibration is near-perfect" rests on Brier 0.0004, which is inconsistent with the reported confidence/correctness (see #3), and corr_conf_correct is null for both languages. Either fix Brier or downgrade the claim to "no significant confidence difference."

9. **Small-sample caveats understated.** 12–14 pairs, N=2 repeats, no seed control, 4 out-of-scope items, single model — all noted, but the paper should add a power/precision statement (e.g., agreement CI [0, 0.417] is wide) and avoid "near-perfect"/"confirming" language.

10. **Reproducibility gap.** Raw summaries are cited but no per-pair/per-item raw outputs, prompts, or seeds are provided; temperature 0.0 does not guarantee determinism (no seed parameter). Provide the full per-pair JSON and state the exact normalization used for exact-match agreement.