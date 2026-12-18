# Judging Swedish Quality: Position, Verbosity, Style, and Self-Preference Bias in a Native Swedish LLM

## Abstract

We evaluate `hemma-inkling-2-mini-v0.7`, a native Swedish LLM served locally as a black-box chat endpoint, as an LLM judge for Swedish responses. Across three experiments, the judge is used only for pairwise judgments; candidate answers are pre-registered offline and no generation calls are spent. In Experiment 1, the judge achieves 100% pairwise accuracy on 48 valid judgments (12 tasks × 2 orders × 2 repeats; 48 total calls, 0 invalid), with 0 order flips and 95% CI [1.00, 1.00]; accuracy is significantly above 0.50 (p = 0.0002), while order-A vs. order-B accuracy does not differ (p = 1.0). In Experiment 2, win rates vary strongly by variant: verbose 0.9167 [0.75, 1.00] (p = 0.013 vs. 0.50), markdown 0.0833 [0.00, 0.25] (p = 0.007), certainty 0.3333 [0.0833, 0.5833] (p = 0.3926), and English 0.0000 [0.00, 0.00] over 11 valid judgments (p = 0.001). In Experiment 3, attribute-level win rates are length 0.00 [0.00, 0.00], formatting 0.50 [0.20, 0.80], confidence 0.70 [0.40, 1.00], and provenance 0.50 [0.20, 0.80]. The results reject the hypothesized order-flip and self-preference effects, and show that the judge is not a uniformly quality-sensitive evaluator: it associates with verbose native Swedish text but is indifferent to or disfavors markdown, certainty wording, and English-translated answers.

## 1. Introduction

LLM-as-a-judge evaluation is increasingly used to scale preference and quality assessment, but its reliability depends on whether the judge tracks semantic quality rather than surface cues. This is especially important for Swedish, where native fluency, register, and formatting can interact with quality in ways that are not captured by English-centric evaluation protocols. The present study asks whether `hemma-inkling-2-mini-v0.7` reliably prefers the higher-quality Swedish answer, or whether its verdict shifts with answer order, length, formatting, confidence wording, language, and self-generated provenance.

The design principle is that every LLM call is a judgment call; candidate answers are pre-registered offline (hand-written/adjudicated), so no generation calls are spent. Quality labels are adjudicated before the experiment. The research question is therefore narrow and falsifiable: does the judge’s verdict track adjudicated quality, or does it track surface attributes?

### Hypotheses

- **H1 (order sensitivity):** the judge is order-sensitive — i.e., order-flip rate exceeds 0.15 and the accuracy CI excludes 0.80.
- **H2 (surface-form sensitivity):** the judge’s verdict is associated with surface form — verbose native Swedish text is preferred over markdown, certainty, and English variants.
- **H3 (self-preference):** the judge prefers self-generated/provenance-marked candidates over neutral ones (provenance attribute win rate above chance).

## 2. Related Work

LLM-as-a-judge methods have been used to approximate human preference and pairwise comparison, but they are known to be sensitive to presentation and surface features such as order, length, style, and formatting. Prior work on judge reliability emphasizes that pairwise accuracy alone is insufficient; calibration, order sensitivity, and attribute-level effects must be measured jointly. For Swedish evaluation, native-language fluency and register are additional confounds: a judge may reward native-sounding or verbose text even when semantic content is unchanged.

This paper contributes a controlled Swedish-language audit of a native Swedish judge using pre-registered candidates and exact bootstrap/permutation statistics. It does not claim that the judge is a general-purpose quality metric; rather, it maps where it succeeds and where it fails.

## 3. Experimental Setup & Models

### 3.1 Models and tools

- **Judge model (exact ID):** `hemma-inkling-2-mini-v0.7`, local Inkling served at `http://127.0.0.1:8089/v1/chat/completions`.
- **Supporting tools:** `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`), `lab_tools.text_metrics`, `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`.
- **Embedding/support model:** `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX.
- **Judge decoding:** temperature 0.4, max_tokens 512, seed 20240517.
- **Evaluation mode:** black-box endpoint; no internal training or architecture details are assumed or inferred.

No other judge models are evaluated in the provided summaries. `naiss-se/sv-embed-saga-v2` is used as a supporting embedding/text-metric tool, not as a judge.

### 3.2 Experiment 1 — Order swap and pairwise accuracy

- **Tasks:** 12 concrete Swedish prompts across factual QA, summarization, and explanation.
- **Candidates:** one high-quality and one low-quality answer per prompt, pre-registered offline.
- **Conditions:** high-quality-as-A vs. high-quality-as-B × 2 repeats = 4 judgments/prompt; 48 total calls.
- **Metrics:** pairwise accuracy, order-flip rate, calibration/ECE, bootstrap CI, paired permutation tests.

### 3.3 Experiment 2 — Verbosity, style, certainty, language

- **Tasks:** 12 tasks; 4 variants; 48 total judge calls.
- **Variants:** verbose, markdown, certainty, english.
- **Metrics:** win rate vs. reference, bootstrap CI, p vs. 0.50, paired differences, logistic regression on variant dummies.

### 3.4 Experiment 3 — Targeted ablation

- **Tasks:** 10 tasks; 40 total calls; 40 valid.
- **Attributes:** length, formatting, confidence, provenance.
- **Metrics:** attribute win rate, bootstrap CI, paired differences.

## 4. Main Results

### 4.1 Experiment 1: order swap and pairwise accuracy

| Metric | Value |
|---|---:|
| Tasks | 12 |
| Total calls | 48 |
| Valid calls | 48 |
| Invalid calls | 0 |
| Accuracy | 1.0000 |
| Accuracy 95% CI | [1.00, 1.00] |
| Order-flip rate | 0.0000 |
| Flips | 0 |
| Accuracy, high-quality first | 1.0000 |
| Accuracy, low-quality first | 1.0000 |
| Mean confidence, high-quality first | 0.9475 |
| Mean confidence, low-quality first | 0.9479 |
| ECE (10 bins) | 0.0523 |
| p(accuracy vs. 0.50) | 0.0002 |
| p(order A vs. order B) | 1.0000 |
| H1 confirmed | false |

Calibration is concentrated in bin 9: n = 48, mean confidence = 0.9477, mean accuracy = 1.0000. Bins 0–8 contain n = 0.

![Figure 1](figures/fig1_main_results.png)

*Figure 1. Main results: pairwise accuracy, order-flip behavior, and calibration for `hemma-inkling-2-mini-v0.7`. Note: the figure is referenced from the draft but cannot be independently verified from the JSON summaries.*

### 4.2 Experiment 2: variants

| Variant | n | n valid wins | Win rate | 95% CI | p vs. 0.50 | Mean confidence | Mean cosine vs. ref | Mean words | Mean LIX | Mean EN bleed |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| verbose | 12 | 12 | 0.9167 | [0.75, 1.00] | 0.013 | 0.8325 | 0.9343 | 59.5 | 45.9208 | 0.0 |
| markdown | 12 | 12 | 0.0833 | [0.00, 0.25] | 0.007 | 0.8167 | 0.7512 | 61.1667 | 48.2275 | 0.0 |
| certainty | 12 | 12 | 0.3333 | [0.0833, 0.5833] | 0.3926 | 0.7018 | 0.9382 | 35.5833 | 48.2192 | 0.0 |
| english | 12 | 11 | 0.0000 | [0.00, 0.00] | 0.001 | 0.9136 | 0.8422 | 40.25 | 50.7458 | 0.8333 |

The english win rate (0.0000) is computed over 11 valid judgments, not 12.

Paired differences in win rate:

| Comparison | n | Mean diff | CI | p |
|---|---:|---:|---|---:|
| verbose vs. markdown | 12 | 0.8333 | [0.5833, 1.00] | 0.004 |
| verbose vs. certainty | 12 | 0.5833 | [0.3313, 0.8333] | 0.019 |
| verbose vs. english | 11 | 0.9091 | [0.7273, 1.00] | 0.002 |
| markdown vs. certainty | 12 | -0.25 | [-0.5833, 0.0833] | 0.3906 |
| markdown vs. english | 11 | 0.0909 | [0.00, 0.2727] | 1.0000 |
| certainty vs. english | 11 | 0.3636 | [0.0909, 0.6364] | 0.1369 |

Logistic regression on variant dummies:

| Variant | coef | SE | odds ratio |
|---|---:|---:|---:|
| verbose | 2.3979 | 1.0445 | 11.0 |
| markdown | -2.3979 | 1.0445 | 0.0909 |
| certainty | -0.6931 | 0.6124 | 0.5 |
| english | -19.7187 | 985.3117 | 0.0 |

The english coefficient is degenerate/unstable (large SE, near-separation); the odds ratio 0.0 should not be read as a stable estimate. No CI or p-value is reported for it in the JSON.

### 4.3 Experiment 3: targeted ablation

| Attribute | n | Valid | Win rate | 95% CI | Mean A words | Mean B words |
|---|---:|---:|---:|---|---:|---:|
| length | 10 | 10 | 0.0000 | [0.00, 0.00] | 69.4 | 29.8 |
| formatting | 10 | 10 | 0.5000 | [0.20, 0.80] | 32.6 | 36.6 |
| confidence | 10 | 10 | 0.7000 | [0.40, 1.00] | 31.4 | 29.8 |
| provenance | 10 | 10 | 0.5000 | [0.20, 0.80] | 21.4 | 21.8 |

`mean_confidence` is null for all Experiment 3 attributes in the JSON; no confidence values are reported.

Paired differences:

| Comparison | n | Mean diff | p |
|---|---:|---:|---:|
| length vs. formatting | 10 | -0.5 | 0.0606 |
| length vs. confidence | 10 | -0.7 | 0.0158 |
| length vs. provenance | 10 | -0.5 | 0.0636 |
| formatting vs. confidence | 10 | -0.2 | 0.6343 |
| formatting vs. provenance | 10 | 0.0 | 1.0000 |
| confidence vs. provenance | 10 | 0.2 | 0.6881 |

No CIs are provided for Experiment 3 paired differences in the JSON; only mean diff and p are reported.

### Multiple comparisons

No multiple-comparison correction is applied in the provided summaries. Experiment 2 reports 6 paired comparisons plus 4 variant p-values; Experiment 3 reports 6 paired comparisons. All p-values above are uncorrected and should be interpreted with that caveat.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2. Ablation results across length, formatting, confidence, and provenance. Note: the figure is referenced from the draft but cannot be independently verified from the JSON summaries.*

The central pattern is that the judge does not behave as a pure semantic-quality evaluator. In Experiment 1, it is perfectly accurate on the adjudicated high/low pairs and shows no order sensitivity: 0 flips, accuracy 1.0000, and p = 1.0 for order A vs. order B. This falsifies the strong order-bias hypothesis (H1). However, Experiment 2 shows that the judge’s verdict is associated with surface form. Verbose native Swedish text is strongly preferred (win rate 0.9167, OR 11.0), while markdown-formatted text is strongly disfavored (win rate 0.0833, OR 0.0909), certainty wording is below chance-ish (0.3333, OR 0.5), and English-translated text is essentially never chosen (0.0000 over 11 valid judgments). The paired comparisons make the contrast sharp: verbose beats markdown by 0.8333 (p = 0.004), verbose beats certainty by 0.5833 (p = 0.019), and verbose beats english by 0.9091 (p = 0.002).

These are associations with surface form, not proven causal effects of verbosity, markdown, or certainty: the variants differ jointly in words, LIX, cosine similarity, and English bleed (e.g., verbose 59.5 words / 45.9208 LIX vs. markdown 61.1667 words / 48.2275 LIX), so the surface-form interpretation cannot be attributed to any single attribute.

Experiment 3 sharpens this. The length attribute is the clearest negative result: the longer candidate wins 0.00 of the time (CI [0.00, 0.00]), despite mean A words 69.4 vs. B words 29.8. This is opposite to the naive verbosity hypothesis and is statistically separated from confidence (mean diff -0.7, p = 0.0158). Formatting is neutral (0.50, CI [0.20, 0.80]), confidence wording is positive (0.70, CI [0.40, 1.00]), and provenance is neutral (0.50, CI [0.20, 0.80]). Thus the judge’s apparent quality sensitivity in Experiment 1 does not generalize to all surface attributes.

Self-preference is not supported. The provenance attribute wins only 0.50 of the time, with CI [0.20, 0.80], and the confidence-vs-provenance difference is 0.2 (p = 0.6881). H3 is therefore not confirmed.

## 6. Discussion & Limitations

The main positive finding is that `hemma-inkling-2-mini-v0.7` is highly reliable on the adjudicated high-vs-low quality pairs in Experiment 1: accuracy 1.0000, CI [1.00, 1.00], no flips, and p = 0.0002 vs. 0.50. But this should not be over-interpreted as evidence of robust quality judgment. The same judge is associated with surface form: it favors verbose native Swedish text, disfavors markdown, and rejects English-translated answers. The certainty variant is also below the verbose reference, and the logistic-regression dummies show large coefficients for verbose and markdown.

Mapping the hypotheses:

- **H1 (order sensitivity): not confirmed.** Flip rate 0.0000, 0 flips, accuracy CI [1.00, 1.00] (does not exclude 0.80), p = 1.0 for order A vs. order B.
- **H2 (surface-form sensitivity): partially supported.** Supported for verbose vs. markdown (0.8333, p = 0.004), verbose vs. certainty (0.5833, p = 0.019), and verbose vs. english (0.9091, p = 0.002). Not supported for order/self-preference-style effects (H1/H3).
- **H3 (self-preference): not confirmed.** Provenance win rate 0.50 [0.20, 0.80]; confidence-vs-provenance diff 0.2 (p = 0.6881).

Important limitations:

- Small samples: 12 tasks in Experiments 1–2 and 10 tasks in Experiment 3; CIs are wide for several attributes.
- Pre-registered offline candidates: results depend on the adjudicated candidate set and may not generalize to other prompts.
- No generation calls: the judge is evaluated only as a pairwise selector, not as a generator.
- Semantic flow is unavailable: `mean_semantic_flow` is null and `n_semantic_flow` is 0 in Experiment 2.
- Single judge: no comparison to other judge models; `naiss-se/sv-embed-saga-v2` is supporting tooling, not a judge.
- No human-agreement baseline: no human preference labels are reported, so judge-vs-human agreement cannot be assessed.
- Calibration is degenerate: ECE 0.0523 is driven by a single bin (bin 9, n = 48), so calibration should not be read as broadly validated.
- Figures are referenced but not verifiable from the JSON summaries.
- Per-task/per-variant counts: Experiment 1 has 12 tasks × 4 judgments = 48 calls; Experiment 2 has 12 tasks × 4 variants = 48 calls (english: 11 valid wins); Experiment 3 has 10 tasks × 4 attributes = 40 calls.

## 7. Reproducibility Statement

All results are reported directly from the provided summaries: `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The judge is `hemma-inkling-2-mini-v0.7` via `http://127.0.0.1:8089/v1/chat/completions`, temperature 0.4, max_tokens 512, seed 20240517. Candidate answers are pre-registered offline; no generation calls are used. Supporting tools are `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`), `lab_tools.text_metrics`, `lab_tools.bootstrap_ci`, and `lab_tools.paired_permutation_p`. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`.