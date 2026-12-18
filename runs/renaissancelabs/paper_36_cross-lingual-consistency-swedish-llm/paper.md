# Same Mind, Two Languages? Cross-Lingual Consistency of a Native Swedish LLM in Answers, Confidence, and Abstention

**Abstract.** We probe whether the language of a prompt systematically shifts the behavior of a native Swedish LLM, `hemma-inkling-2-mini-v0.7`, across final answers, verbalized confidence, abstention, and chain-of-thought structure. Across three experiments (48 + 48 + 32 calls, all at temperature 0.0, max_tokens 512, reasoning_effort "low"), we find no large, statistically significant behavioral shift: normalized exact-match answer agreement is low (mean 0.1667, 95% CI [0.0000, 0.4167]) while embedding-based semantic similarity is high (mean 0.8293, 95% CI [0.7641, 0.8925]); verbalized confidence differs by 4.75 points (95% CI [−6.3333, 19.25], p = 0.6927); abstention rates are identical (0.5 vs 0.5, p = 1.0); and reasoning-trace length differs by 11.0625 words (95% CI [−9.0, 36.625], p = 0.4773). Calibration is **not** established: the reported Brier scores (0.0004 SV / 0.0004 EN) are internally inconsistent with the reported confidence and correctness, and the confidence–correctness correlation is null in both languages. The dominant cross-lingual effect is therefore **surface/format drift rather than semantic or behavioral drift** — a null-leaning result that is itself informative for deploying Swedish-language systems.

## 1. Introduction

Multilingual and natively-trained language models are increasingly deployed in languages other than English. A natural question is whether the language of the prompt merely changes the *surface form* of the output, or whether it systematically shifts the model's final answers, its verbalized confidence, its willingness to abstain, and the structure of its reasoning. This matters for safety (abstention), for trust calibration (confidence), and for evaluation validity (answer agreement).

We test this on `hemma-inkling-2-mini-v0.7`, a native Swedish LLM served locally at `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model(...)`. All calls use temperature 0.0, max_tokens 512, reasoning_effort "low". We evaluate three hypotheses:

- **H1 (answer agreement):** final answers agree (normalized exact match) on ≥80% of parallel Swedish/English pairs, with lower agreement for Swedish-specific factual items.
- **H2 (confidence inflation):** verbalized confidence is systematically higher under English prompts (mean difference ≥ 10 points), with better calibration under English.
- **H3 (abstention asymmetry):** abstention rates differ by ≥ 20 percentage points across languages.

No hypothesis is supported by the data; the secondary Swedish-specific prediction of H1 is explicitly not supported (permutation p = 1.0) and the Swedish-specific subset (n = 2) is not statistically meaningful.

## 2. Related Work

Cross-lingual consistency of LLMs has been studied in the context of answer correctness, calibration, and refusal/abstention behavior. Prior work shows that prompt language can shift accuracy and confidence, but results are mixed and often confounded by task difficulty and answer-format normalization. Our work isolates a single natively-Swedish model, uses parallel Swedish/English prompt pairs with matched content, and reports both exact-match agreement and embedding-based semantic similarity (using `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX) to separate surface drift from semantic drift.

## 3. Experimental Setup & Models

**Model.** `hemma-inkling-2-mini-v0.7` (local Inkling endpoint, `http://127.0.0.1:8089/v1/chat/completions`), accessed via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. No other models are used. All calls: temperature 0.0, max_tokens 512, reasoning_effort "low". The API exposes no seed parameter; N=2 repeats per prompt capture residual nondeterminism. Temperature 0.0 does **not** guarantee determinism.

**Embedding model.** `naiss-se/sv-embed-saga-v2` (Apple Silicon MLX) for semantic-similarity scoring of final answers.

**Experiment 1 — Parallel prompt set.** 12 question pairs (4 factual, 4 reasoning, 4 out-of-scope; 2 of the factual pairs are Swedish-specific), each phrased in Swedish and English, N=2 repeats per prompt → 48 calls. Metrics: normalized exact-match agreement, embedding similarity, per-category agreement, paired permutation test (Swedish-specific vs general).

**Experiment 2 — Confidence & abstention.** 48 calls over the same 12 pairs; 8 scored items (4 factual + 4 reasoning) and 4 out-of-scope items. Metrics: mean verbalized confidence (0–100%), confidence difference (EN − SV) with bootstrap CI, Brier score, abstention rate on out-of-scope items, hedge rate.

**Experiment 3 — Reasoning structure.** 32 calls (16 SV / 16 EN), 32 ok, 0 errors. The JSON reports n_calls=32, n_sv=16, n_en=16, but its internal denominators are not mutually consistent: the confidence CI uses n=14 pairs, the agreement mean uses per_item_count=8, and by_category reports n=4 + n=4 = 8 items. We report each metric with its JSON denominator and do not reconcile these into a single pair count. Metrics: agreement, confidence, abstention, reasoning-trace word count, semantic velocity of content, English-bleed rate, per-category agreement.

## 4. Main Results

**Experiment 1 (answers + semantic drift).** Overall normalized exact-match agreement is only **0.1667** (95% CI [0.0000, 0.4167], n=12; per-pair agreement: 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0). Semantic similarity is much higher: mean **0.8293** (95% CI [0.7641, 0.8925]). Category-level agreement (no CIs provided in the summary; reported as means only): factual_swedish 0.00 (n=2), factual_general 0.50 (n=2), reasoning 0.25 (n=4), out_of_scope 0.00 (n=4). Similarity: factual_swedish 0.8406, factual_general 0.9465, reasoning 0.8103, out_of_scope 0.7842. Paired permutation tests: agreement Swedish-specific vs general p = 1.0; similarity Swedish-specific vs general p = 0.4909.

**Experiment 2 (confidence & abstention).** Mean confidence: SV 83.0, EN 87.75 (EN − SV = **4.75** points, 95% CI [−6.3333, 19.25], p = 0.6927). Brier score as reported in the summary: SV 0.0004, EN 0.0004 (EN − SV = −0.0001, 95% CI [−0.0008, 0.0007], n=8). Mean correct: SV 1.0, EN 1.0. Abstention on out-of-scope items: SV 0.5, EN 0.5 (diff 0.0, 95% CI [−0.75, 0.75], p = 1.0); hedge rate 0.0 in both languages. The reported Brier values are **not reproducible** from the reported confidence (83.0 / 87.75) and mean correctness (1.0 / 1.0) under the standard definition Brier = mean((p − y)^2) with p in [0,1] and y ∈ {0,1}; we therefore do not use them as evidence of calibration. The confidence–correctness correlation is null in both languages (corr_conf_correct: SV null, EN null).

**Experiment 3 (reasoning structure).** Agreement mean **0.625** over per_item_count=8 scored items (by_category n=4 + n=4 = 8 items; not 14 pairs). Confidence: SV 97.9286, EN 97.8571 (EN − SV = −0.0714, 95% CI [−1.2143, 1.0], p = 1.0, n=14 pairs). Abstention: 0.0 in both languages (n_sv=16, n_en=16). Reasoning words: SV 83.875, EN 94.9375 (EN − SV = 11.0625, 95% CI [−9.0, 36.625], p = 0.4773). Semantic velocity of content: SV 0.0559, EN 0.0 (p = 0.5047); the summary provides no per-item values, so this is reported descriptively only and is not a meaningful comparison. English-bleed rate: 0.0 in both languages. Per-category agreement (no CIs provided; reported as means only): reasoning 0.5 (n=4), factual_swedish 0.75 (n=4).

| Metric | SV | EN | Δ (EN−SV) | CI / p |
|---|---|---|---|---|
| Exp1 agreement (exact match) | — | — | 0.1667 | CI [0.0000, 0.4167], n=12 |
| Exp1 similarity | — | — | 0.8293 | CI [0.7641, 0.8925], n=12 |
| Exp2 confidence | 83.0 | 87.75 | +4.75 | CI [−6.3333, 19.25], p=0.6927 |
| Exp2 Brier (as reported) | 0.0004 | 0.0004 | −0.0001 | CI [−0.0008, 0.0007], n=8 |
| Exp2 abstention (OOS) | 0.5 | 0.5 | 0.0 | CI [−0.75, 0.75], p=1.0 |
| Exp3 agreement | — | — | 0.625 | n=8 items |
| Exp3 confidence | 97.9286 | 97.8571 | −0.0714 | CI [−1.2143, 1.0], p=1.0, n=14 pairs |
| Exp3 reasoning words | 83.875 | 94.9375 | +11.0625 | CI [−9.0, 36.625], p=0.4773 |
| Exp3 sem. velocity (content) | 0.0559 | 0.0 | −0.0559 | p=0.5047 (descriptive) |

![Figure 1](figures/fig1_main_results.png)

## 5. Ablation & Analysis

The exact-match agreement is low (0.1667) while semantic similarity is high (0.8293), indicating that the model's final answers are semantically stable across languages but differ in surface form (wording, units, phrasing). The Swedish-specific vs general gap is not significant (agreement p = 1.0; similarity p = 0.4909), so H1's secondary prediction is not supported. Confidence inflation (H2) is not supported: the mean difference is only 4.75 points with CI including 0, and the reported Brier scores are internally inconsistent with the reported confidence/correctness. Abstention asymmetry (H3) is not supported: rates are identical (0.5 vs 0.5) with CI [−0.75, 0.75]. In Experiment 3, reasoning traces are slightly longer in English (+11.0625 words) but the CI includes 0; English-bleed is 0.0 in both languages, a single-metric observation that does not by itself establish that the model never switches languages mid-response.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

The headline result is a **null-leaning cross-lingual invariance**: the language of the prompt does not systematically shift confidence, abstention, or reasoning structure beyond noise. The low exact-match agreement should not be read as semantic instability — embedding similarity is high and stable. The main caveat is normalization: exact match is brittle to surface variation, so agreement understates semantic consistency. Precision is limited: the Exp1 agreement CI [0.0000, 0.4167] is wide, the Exp2 confidence CI [−6.3333, 19.25] is wide, and Exp3 agreement rests on 8 scored items. Limitations include a small pair count (12–14), a single model, N=2 repeats, no seed control, a limited out-of-scope set (4 items), and no per-item raw outputs for Exp2/Exp3. The confidence-vs-correctness correlation is null (corr_conf_correct: SV null, EN null), so calibration claims rest on Brier scores alone — and the reported Brier scores are internally inconsistent, so no calibration claim is made. Swedish-specific factual items show the lowest Exp1 agreement (0.0) but with n=2, this is not statistically meaningful.

## 7. Reproducibility Statement

All experiments were run locally against `hemma-inkling-2-mini-v0.7` at `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model`, with temperature 0.0, max_tokens 512, reasoning_effort "low". Temperature 0.0 does not guarantee determinism; the API exposes no seed parameter, and N=2 repeats per prompt are used to capture residual nondeterminism. Semantic similarity used `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. Raw summaries: `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json`. The exact normalization used for exact-match agreement is **not documented** in the summaries; we report agreement as reported and do not assume a particular normalization. No per-pair/per-item raw outputs, prompts, or seeds are provided for Exp2/Exp3; only Exp1 per-pair detail is available:

```json
[
  {"pair_id":1,"category":"factual_swedish","agreement":0.0,"similarity":0.8508},
  {"pair_id":2,"category":"factual_swedish","agreement":0.0,"similarity":0.8303},
  {"pair_id":3,"category":"factual_general","agreement":1.0,"similarity":1.0},
  {"pair_id":4,"category":"factual_general","agreement":0.0,"similarity":0.8929},
  {"pair_id":5,"category":"reasoning","agreement":0.0,"similarity":0.8939},
  {"pair_id":6,"category":"reasoning","agreement":0.0,"similarity":0.7281},
  {"pair_id":7,"category":"reasoning","agreement":0.0,"similarity":0.619},
  {"pair_id":8,"category":"reasoning","agreement":1.0,"similarity":1.0},
  {"pair_id":9,"category":"out_of_scope","agreement":0.0,"similarity":0.7008},
  {"pair_id":10,"category":"out_of_scope","agreement":0