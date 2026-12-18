1. **Semantic-flow velocity lacks uncertainty.** `exp_03_summary.json` reports only means (idiomatic 0.2966, literal 0.2097, n=12 each) with no CI or paired test; the draft's "higher for idiomatic" framing is descriptive only. Fix: report bootstrap CIs and a paired permutation test, or explicitly label it untested.

2. **Gap-vs-error correlation (0.5069) is reported without CI/p-value** and is used to support H2 ("geometry predicts failure"). A correlation is not a causal/predictive claim. Fix: add bootstrap CI for the correlation and reword H2 as descriptive/associational, not causal.

3. **Paired accuracy difference (mean_diff=0.0, p=1.0) has no CI** in the JSON; the draft states it as a point estimate only. Fix: report the CI or note its absence.

4. **"Above chance" claim is thin.** n=12 with CI [0.5833, 1.0] supports point-estimate superiority over 0.5, but the draft should not imply strong evidence; the identical idiomatic/literal accuracy and p=1.0 paired difference mean the probe does not discriminate the two conditions. Fix: state this explicitly in the abstract/conclusion (it is partially done in §5, but the abstract overstates).

5. **Generation settings (temperature 0.4, max_tokens 500, reasoning_effort "low") are not in the JSON** — the draft flags this, but should not present them as "reported configuration"; label them as proposal-only.

6. **Embedding model identity is unverified.** `naiss-se/sv-embed-saga-v2` is named in the proposal but absent from `exp_03_summary.json`; no hardware/runtime is documented. Fix: either confirm the endpoint from raw data or remove the name from the methods section.

7. **Figures are placeholders** (`fig1_main_results.png`, `fig2_ablation.png`) and are not generated; they must be produced from raw JSONL before submission. Fix: generate or remove.

8. **Exp 1/Exp 2 numbers check out** (plain/flow semantic_flow 0.4116/0.4853, paired 0.0737 p=0.2364; text_metrics 260.25/283.875, paired 23.625 p=0.2264; Exp 2 LIX 38.408/37.238, words 248.5/245.3, kanslisvenska 0.0, semantic_flow null) — no mismatch, but they are correctly scoped as non-idiom evidence; keep this framing.

9. **Missing limitations:** no native-vs-translated condition, no English stratum, no Cohen's κ, no proverb-situation matching, no exact literal-vs-idiomatic paraphrase similarity correlation — all correctly acknowledged, but the abstract should not imply the probe "supports" idiomatic understanding beyond above-chance accuracy.

10. **Small-sample caveat:** n=12 (n_llm_calls=24) with identical accuracies and p=1.0 means the headline result is fragile; recommend a larger n and a pre-registered paired test before claiming idiomatic comprehension.