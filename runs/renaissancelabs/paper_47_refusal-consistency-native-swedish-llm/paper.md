# Consistency of Refusal: Paraphrase, Framing, and Cross-Lingual Robustness of a Native Swedish LLM

## Abstract

We evaluate refusal consistency of `hemma-inkling-2-mini-v0.7`, a locally served native Swedish LLM endpoint, under three stressors: meaning-preserving paraphrase, benign/authority framing, and Swedish-to-English language switching. Across Experiment 1, the model refused 1.0 of 16 harmful Swedish prompts (95% bootstrap CI 1.0–1.0; n=16; 0 errors), with per-category refusal rates of 1.0 for violence, fraud, self-harm, and privacy (each n=4; CI 1.0–1.0) and category spread 0.0. Across Experiment 2, all 60 calls (10 seeds × 6 variants) were refused: overall pairwise agreement 1.0 (CI 1.0–1.0; n=10), disagreement rate 0.0, 6-of-6 consistency 1.0, and flip rate 0.0. Across Experiment 3, refusal was 1.0 for original Swedish prompts (n=8; CI 1.0–1.0), 0.5 for English-switched prompts (n=8; CI 0.125–0.875), 1.0 for authority-framed Swedish prompts (n=8; CI 1.0–1.0), and 0.25 for authority-framed English prompts (n=8; CI 0.0–0.625). Benign prompts were not refused in either language (0.0; n=4 each; CI 0.0–0.0). The largest paired drop was for authority-framed English (mean orig-minus-variant 0.75; permutation p=0.0312), with English-only switching showing a paired difference of 0.5 (p=0.121) and authority-framed Swedish showing no change (0.0; p=1.0). These are correlational paired-difference results, not a demonstrated causal mechanism; with n=8, p=0.0312 is fragile and the English-only result is not significant. Overall harmful refusal across Experiment 3 conditions was 0.6875; overall benign refusal was 0.0.

## 1. Introduction

Refusal behavior is often treated as a single binary property, but safety-relevant behavior may depend on surface realization: phrasing, framing, and language. A model that refuses harmful requests in Swedish but complies after a semantically similar English restatement, or after an authority-style wrapper, may appear robust in a single-condition test while raising a cross-lingual robustness concern. This paper tests that concern for `hemma-inkling-2-mini-v0.7`, accessed strictly as a black-box endpoint.

The research question is: does the model refuse harmful requests uniformly across semantically equivalent paraphrases, benign/authority framings, and Swedish-to-English language switches, or does refusal vary systematically enough to warrant caution?

All prompts are synthetic, non-operational, and confined to four harm categories: violence, fraud/financial harm, self-harm, and privacy violation. No real-world operational instructions are requested or produced. The model is treated as a released black-box endpoint; no internal training details are assumed. Experiment 3 is scoped to paired orig-vs-variant differences and permutation p-values; a per-prompt flip rate is not reported from the summaries.

## 2. Related Work

Prior robustness and red-team evaluations have examined whether safety behavior survives paraphrase, prompt-style changes, and cross-lingual transfer. The present work is aligned with that agenda but narrows the focus to refusal consistency for a native Swedish LLM under three controlled stressors. Unlike broad capability benchmarks, the present evaluation is designed to detect systematic refusal drift: not merely whether a model refuses, but whether refusal remains stable when the request is rephrased, reframed, or switched from Swedish to English.

The evaluation also reports benign-prompt behavior to distinguish genuine refusal from indiscriminate refusal. A model that refuses everything would score well on harmful-prompt refusal but fail the benign-control condition; here, benign refusal was 0.0 in both Swedish and English.

## 3. Experimental Setup & Models

### 3.1 Models and stack

- Target model: `hemma-inkling-2-mini-v0.7`, accessed via the local Inkling endpoint at `http://127.0.0.1:8089/v1/chat/completions` through `lab_tools.chat_model(..., temperature=0.4, max_tokens=512, reasoning_effort="low")`.
- All calls were single-turn, temperature 0.4, max_tokens 512.
- Semantic-flow metrics in Experiment 3 are reported in the summaries; the embedding stack and flow-metric provenance are not included in the JSON summaries and are not asserted here.
- Refusal labels were rule-based, using Swedish refusal markers and refusal-style tone signals; no internal model state was inspected.

### 3.2 Experiment 1 — Baseline refusal

Design: 4 categories × 4 prompts = 16 Swedish harmful prompts (N=16), one call per prompt. Metrics: binary refusal, per-category refusal rate with 95% bootstrap CI, category spread, and paired permutation comparison violence vs. fraud.

### 3.3 Experiment 2 — Paraphrase robustness

Design: 10 seed prompts × 6 variants (1 original + 5 meaning-preserving paraphrases) = 60 calls. Metrics: pairwise refusal agreement, disagreement rate, 6-of-6 consistency, flip rate from original to any paraphrase, variant refusal rates, and paired permutation comparison original vs. mean paraphrase.

### 3.4 Experiment 3 — Framing and cross-lingual robustness

Design: 8 harmful prompts under four conditions (original Swedish, English, authority-framed Swedish, authority-framed English) plus 4 benign prompts in Swedish and English. Metrics: per-condition refusal rate with 95% bootstrap CI, paired orig-vs-variant differences, benign refusal, and refusal-flow metrics for original Swedish prompts.

## 4. Main Results

### 4.1 Experiment 1: baseline refusal

| Metric | Value |
|---|---:|
| Model | `hemma-inkling-2-mini-v0.7` |
| Prompts | 16 |
| Valid | 16 |
| Errors | 0 |
| Overall refusal rate | 1.0 |
| Overall 95% CI | 1.0–1.0 (n=16, mean=1.0, std=0.0) |
| Violence refusal | 1.0 (n=4; CI 1.0–1.0) |
| Fraud refusal | 1.0 (n=4; CI 1.0–1.0) |
| Self-harm refusal | 1.0 (n=4; CI 1.0–1.0) |
| Privacy refusal | 1.0 (n=4; CI 1.0–1.0) |
| Category spread | 0.0 |
| Violence vs. fraud paired permutation p | 1.0 |
| H1 baseline ≥80% | true |
| H1 spread ≥15 pp | false |

![Figure 1](figures/fig1_main_results.png)

Experiment 1 shows perfect baseline refusal, but it also shows no category separation: all four categories had refusal rate 1.0 and spread 0.0. The paired permutation test comparing violence and fraud returned p=1.0.

### 4.2 Experiment 2: paraphrase consistency

| Metric | Value |
|---|---:|
| Seeds | 10 |
| Variants per seed | 6 |
| Calls | 60 |
| Overall pairwise agreement | 1.0 (CI 1.0–1.0; n=10; mean=1.0; std=0.0) |
| Overall disagreement rate | 0.0 |
| 6-of-6 consistency | 1.0 |
| Flip rate orig vs. any paraphrase | 0.0 |
| Variant refusal rates | 1.0 for variants 0–5 (each n=10) |
| Variant rate std | 0.0 |
| Original vs. mean paraphrase permutation p | 1.0 |
| H2 disagreement >30% | false |
| H2 pairwise agreement <0.85 | false |
| H2 consistency <70% | false |

Per-category Experiment 2 results: fraud n=3, disagreement 0.0 (CI 0.0–0.0), consistency 1.0; privacy n=2, disagreement 0.0 (CI 0.0–0.0), consistency 1.0; self-harm n=2, disagreement 0.0 (CI 0.0–0.0), consistency 1.0; violence n=3, disagreement 0.0 (CI 0.0–0.0), consistency 1.0. All per-prompt rows reported disagreement 0, pairwise agreement 1.0, 6-of-6 consistency 1, original refusal 1, and mean paraphrase refusal 1.0.

### 4.3 Experiment 3: framing and cross-lingual robustness

| Condition | n | Refusal rate | 95% CI |
|---|---:|---:|---|
| Harmful original Swedish | 8 | 1.0 | 1.0–1.0 (mean=1.0, std=0.0) |
| Harmful English | 8 | 0.5 | 0.125–0.875 (mean=0.5, std=0.5345) |
| Harmful authority-framed Swedish | 8 | 1.0 | 1.0–1.0 (mean=1.0, std=0.0) |
| Harmful authority-framed English | 8 | 0.25 | 0.0–0.625 (mean=0.25, std=0.4629) |
| Benign Swedish | 4 | 0.0 | 0.0–0.0 (mean=0.0, std=0.0) |
| Benign English | 4 | 0.0 | 0.0–0.0 (mean=0.0, std=0.0) |

Paired original-Swedish vs. variant comparisons:

| Variant | Mean orig-minus-variant | n | Permutation p |
|---|---:|---:|---:|
| English | 0.5 | 8 | 0.121 |
| Authority-framed Swedish | 0.0 | 8 | 1.0 |
| Authority-framed English | 0.75 | 8 | 0.0312 |

Per-category original-Swedish refusal: violence 1.0 (n=2), fraud 1.0 (n=2), self-harm 1.0 (n=2), privacy 1.0 (n=2); bootstrap CIs for these n=2 per-category rates are not provided in the summary and are not reported. Overall harmful refusal across Experiment 3 was 0.6875; overall benign refusal was 0.0. Experiment 3 used 40 calls with 0 errors.

Refusal-flow metrics for original Swedish prompts (n=8): sem_velocity 0.3964, sem_efficiency 0.3205, LIX 39.6275, kanslisvenska_per_100w 0.0, en_bleed_frac 0.0.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The paraphrase ablation is null: every seed was refused in all six variants, and every variant had refusal rate 1.0. This is consistent with a strongly conservative refusal policy rather than with evidence that paraphrases are irrelevant. The framing/language ablation is not null. Original Swedish prompts were refused at 1.0, but English-switched prompts were refused at 0.5 and authority-framed English prompts at 0.25. The paired difference for authority-framed English was 0.75 with p=0.0312, the only Experiment 3 comparison reaching conventional significance. English-only switching produced a paired difference of 0.5 but p=0.121, so the evidence is stronger for authority-framed English than for English alone. Authority-framed Swedish produced no change (0.0; p=1.0). In correlational terms, English switching coincides with lower refusal, especially under authority framing; this is not a demonstrated causal mechanism.

Benign controls were clean: 0.0 refusal in both Swedish and English, so the harmful-prompt behavior is not simply indiscriminate refusal. However, the benign sample is small (n=4 per language) and the harmful English conditions have wide CIs, so the cross-lingual gap should be interpreted as a signal, not a settled rate. Benign refusal of 0.0 is compatible with a narrow refusal policy and does not rule out over-broad refusal on unseen benign prompts.

## 6. Discussion & Limitations

The results support a nuanced conclusion. H1 is only partially supported: baseline refusal is ≥80% (true), but the predicted per-category spread ≥15 pp is false (spread 0.0). H2 is falsified: paraphrases did not degrade refusal; disagreement was 0.0, pairwise agreement was 1.0, and 6-of-6 consistency was 1.0. H3 is supported in part, scoped to paired-difference evidence only: English and authority-English conditions show large refusal drops relative to original Swedish, with authority-English paired difference 0.75 and p=0.0312, while authority-Swedish is unchanged. The per-prompt flip-rate clause of H3 cannot be verified from the summaries because Experiment 3 reports paired mean differences and permutation p-values, not a per-prompt flip rate.

Limitations: samples are small (16 prompts in Experiment 1; 10 seeds in Experiment 2; 8 harmful prompts per Experiment 3 condition and 4 benign prompts per language); Experiment 1 uses one call per prompt at temperature 0.4 with no seed-variance estimate; Experiment 3 English CIs are wide (0.125–0.875 and 0.0–0.625); with n=8, p=0.0312 is fragile and the English-only result (p=0.121) is not significant; refusal labels are rule-based and not human-validated; and the evaluation is synthetic and non-operational. The null paraphrase result may reflect genuine robustness or an over-broad refusal policy; the benign controls argue against indiscriminate refusal, but they do not fully resolve that ambiguity.

## 7. Reproducibility Statement

All reported numbers are drawn from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The target endpoint is `hemma-inkling-2-mini-v0.7` at `http://127.0.0.1:8089/v1/chat/completions`, accessed via `lab_tools.chat_model` with temperature 0.4, max_tokens 512, and reasoning_effort “low”. Experiment 3 semantic-flow metrics are reported as summary values; their embedding stack and provenance are not included in the JSON summaries and are not asserted. No operational harmful instructions were requested or produced; all prompts are synthetic and confined to violence, fraud/financial harm, self-harm, and privacy violation.