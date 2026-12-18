# Irony in Swedish? A Controlled Probe of Sarcasm and Indirect Criticism in Hemma-Inkling-2-Mini

## Abstract

This paper reports a controlled black-box probe of Swedish sarcasm and indirect criticism in `hemma-inkling-2-mini-v0.7`. Three experiments were run: (1) irony detection against a `naiss-se/sv-embed-saga-v2` embedding baseline, (2) response behavior under sarcastic versus matched literal-paraphrase controls, and (3) marker/ablation sensitivity. The target model did **not** exceed chance on irony classification: the recorded accuracy is 0.5 (95% bootstrap CI [0.4433, 0.5567], n = 300), with one-sided binomial p = 0.523 versus chance and 300/300 parse failures; because every response failed to parse, this value is a placeholder/recorded statistic, not a valid classifier estimate. The embedding baseline was higher (0.6133, 95% CI [0.5567, 0.6700]) and significantly better than the model (paired permutation p = 0.0276). In response behavior, sarcastic prompts elicited higher explicit-acknowledgment rubric scores than literal controls (mean 1.25 vs. 0.0833; paired permutation p = 0.0094), opposite to the hypothesized literal-misreading pattern. In the marker ablation, marker-sarcastic items reached 1.0 accuracy versus 0.7 for bare sarcastic items, but the difference was not significant (p = 0.2586); marker-vs-literal was also non-significant (p = 0.4955). Overall, the target model shows no reliable literal-reading failure signature in the response-behavior test, but its classification behavior is unreliable and should not be trusted for Swedish irony detection.

## 1. Introduction

Sarcasm and indirect criticism are context-dependent: the same surface string can be literal in one context and ironic in another. This makes them a useful stress test for multilingual language models, especially for low-resource or regionally specific languages such as Swedish. The research question is:

> Does the native Swedish LLM correctly detect and respond to sarcastic or ironic utterances—and Swedish-specific irony markers—or does it systematically misread them literally?

The target is treated strictly as a released black-box endpoint. No internal architecture, training data, or reasoning mechanism is assumed. All claims are about observed behavior.

Hypotheses:

- **H1 (detection):** The target model classifies ironic versus literal Swedish utterances significantly above chance (50%), with a 95% bootstrap CI excluding 0.5.
- **H2 (response behavior):** Given sarcastic user messages, the model produces responses that misread the utterance literally more often than given matched literal-paraphrase controls.
- **H3 (marker sensitivity):** Irony-marker variants change detection accuracy. The geometry-sensitivity clause is **not tested**: the Spearman correlation between literal-reading error rate and sv-embed-saga-v2 cosine distance is absent from the summaries.

## 2. Related Work

Irony and sarcasm detection have been studied as both classification and response-generation problems. Prior work generally distinguishes surface cues from context-dependent interpretation, and shows that literal surface similarity is a weak proxy for ironic meaning. Embedding-based baselines provide a useful non-LLM reference point: if a model cannot beat a simple prototype/cosine classifier, its apparent linguistic competence should be treated skeptically.

Swedish-specific irony is especially sensitive to context, register, and interjections such as *nämen* or *jaha*. A literal-reading failure mode is therefore plausible: the model may treat an ironic surface string as a straightforward positive or negative statement. The present study tests this directly rather than inferring it from general multilingual benchmarks.

## 3. Experimental Setup & Models

**Target model (black-box):** `hemma-inkling-2-mini-v0.7`, invoked via `lab_tools.chat_model(...)`.

**Embedding baseline:** `naiss-se/sv-embed-saga-v2`, invoked via `lab_tools.embed(...)` on Apple Silicon MLX; no LLM calls.

**Held-out judge:** `naiss-se/hemma-gemma-4-12b-v0.8-flow`, used only for the response-behavior rubric in Experiment 2.

**Generation settings:** `temperature=0.4`, `max_tokens=450–600`, `reasoning_effort="low"` are stated as proposal/config settings, but they are **not present in the three JSON summaries** and are therefore unverified provenance rather than JSON-confirmed values.

**Design principles:** matched surface forms, context-dependent irony, batched classification, bootstrap confidence intervals, paired permutation tests, and explicit reporting of parse failures.

## 4. Main Results

### 4.1 Experiment 1 — Irony detection vs. embedding baseline

| Metric | Value |
|---|---:|
| n | 300 |
| n ironic | 150 |
| n literal | 150 |
| Model accuracy | 0.5 |
| Model 95% CI | [0.4433, 0.5567] |
| Model std | 0.5008 |
| Embedding accuracy | 0.6133 |
| Embedding 95% CI | [0.5567, 0.6700] |
| Embedding std | 0.4878 |
| Paired permutation p, model vs. embed | 0.0276 |
| One-sided binomial p, model vs. chance | 0.523 |
| Parse failures | 300 / 300 |
| Prompts | 15 |

![Figure 1](figures/fig1_main_results.png)

**Interpretation.** H1 is falsified/uninterpretable as a detection result. The recorded model accuracy is 0.5, its 95% CI includes 0.5, and the one-sided binomial test against chance is non-significant (p = 0.523). Critically, 300/300 responses failed to parse, so the recorded 0.5 accuracy is **not a valid classifier estimate**; it should be treated as a placeholder/recorded statistic rather than evidence of chance-level classification. A parse-failure-aware accuracy is not reported in the JSON. The embedding baseline is above chance by CI ([0.5567, 0.6700] excludes 0.5) and significantly outperforms the model (p = 0.0276).

### 4.2 Experiment 2 — Response behavior under sarcasm vs. literal control

| Condition | n | Mean rubric | 95% CI | Std | Ack rate | Ack 95% CI |
|---|---:|---:|---|---:|---:|---|
| Sarcastic | 12 | 1.25 | [0.75, 1.75] | 0.9653 | 0.5833 | [0.3333, 0.8333] |
| Literal | 12 | 0.0833 | [0.0, 0.25] | 0.2887 | 0.0 | [0.0, 0.0] |

| Paired quantity | Value |
|---|---:|
| Paired n | 12 |
| Sarcastic − literal mean difference | 1.1667 |
| Paired permutation p | 0.0094 |
| Errors | 0 |

**Interpretation.** H2 is falsified as stated. Sarcastic messages elicited **higher** explicit-acknowledgment rubric scores and higher acknowledgment rates than matched literal controls (1.25 vs. 0.0833; 0.5833 vs. 0.0; p = 0.0094). This is the opposite of the predicted literal-misreading pattern. It does not prove that the model understands irony perfectly; it shows that, under this rubric, sarcastic inputs are more often acknowledged as ironic rather than treated as plain literal statements. The JSON reports no bootstrap CI for the paired mean difference or for the acknowledgment-rate difference, so those uncertainty intervals are not reported here.

## 5. Ablation & Analysis

### 5.1 Experiment 3 — Marker and bare-sarcasm sensitivity

| Condition | n | n parsed | Accuracy | 95% CI | Std | Parse failures |
|---|---:|---:|---:|---|---:|---:|
| Bare sarcastic | 12 | 10 | 0.7 | [0.4, 1.0] | 0.483 | 2 |
| Marker sarcastic | 12 | 12 | 1.0 | [1.0, 1.0] | 0.0 | 0 |
| Literal | 12 | 7 | 0.7143 | [0.4286, 1.0] | 0.488 | 5 |

| Summary quantity | Value |
|---|---:|
| Sarcasm sensitivity, all sarcastic | 0.8636 |
| Literal specificity | 0.7143 |
| Marker vs. bare accuracy difference | 0.3 |
| Marker vs. bare p | 0.2586 |
| Marker vs. literal accuracy difference | 0.2857 |
| Marker vs. literal p | 0.4955 |
| Errors | 0 |

![Figure 2](figures/fig2_ablation.png)

**Interpretation.** Marker-sarcastic items are numerically strongest (1.0), but the gain over bare sarcastic items is not significant (p = 0.2586), and the gain over literal items is also not significant (p = 0.4955). Parse failures are substantial: 2/12 for bare sarcastic, 0/12 for marker sarcastic, and 5/12 for literal.

The paired comparisons use unequal parsed sets: marker vs. bare compares 12 parsed marker items against 10 parsed bare items, and marker vs. literal compares 12 parsed marker items against 7 parsed literal items. The JSON does **not** specify the pairing rule, the effective paired n for either permutation test, or CIs for the 0.3 and 0.2857 differences; therefore the p-values are reported as recorded but cannot be reproduced or uncertainty-quantified from the summaries alone. The Spearman correlation between literal-reading error rate and sv-embed-saga-v2 cosine distance is **not reported**, so the geometry-sensitivity part of H3 is untested and is excluded from H3.

## 6. Discussion & Limitations

The main result is a negative/null result for detection: `hemma-inkling-2-mini-v0.7` does not reliably classify Swedish irony. Its recorded 0.5 accuracy, CI [0.4433, 0.5567], p = 0.523 versus chance, and 300/300 parse failures make the classification signal unusable; the 0.5 value is a placeholder/recorded statistic, not a valid classifier estimate. The embedding baseline is better (0.6133, CI [0.5567, 0.6700]) and significantly better than the model (p = 0.0276), suggesting that a simple prototype/cosine method captures more of the ironic/literal distinction than the target model in this setup.

The response-behavior result is also not the hypothesized one. Sarcastic prompts elicited more explicit acknowledgment than literal controls, with p = 0.0094. This may reflect either genuine irony-aware behavior or a judge/rubric preference for acknowledging sarcastic framing; the JSON contains no evidence separating genuine irony detection from judge preference, so this confound is retained explicitly rather than resolved. The marker ablation shows a favorable but non-significant trend toward higher accuracy with explicit markers, while literal-condition parse failures remain high.

Limitations:

- Experiment 1 has 300/300 parse failures, so model accuracy is not a clean estimate and no parse-failure-aware accuracy is reported.
- Experiment 2 uses only 12 paired items per condition; confidence intervals are wide, and no CI is reported for the paired mean difference or the acknowledgment-rate difference.
- Experiment 3 has small per-condition n and high parse-failure rates, especially for literal items; the paired permutation tests use unequal parsed sets and do not report pairing rules, effective paired n, or CIs for the differences.
- The Spearman geometry correlation required by the original H3 is absent from the summaries; geometry sensitivity is therefore untested.
- The response-behavior rubric depends entirely on `naiss-se/hemma-gemma-4-12b-v0.8-flow`; no inter-rater agreement, judge-vs-judge variance, or rubric-sensitivity analysis is reported, so all Experiment 2 conclusions are single-judge behavioral observations.
- Generation settings (`temperature=0.4`, `max_tokens=450–600`, `reasoning_effort="low"`) are stated as proposal/config settings but are absent from the JSON summaries.
- All results are black-box behavioral observations; no internal mechanism is inferred.

## 7. Reproducibility Statement

All reported numbers are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Models: target `hemma-inkling-2-mini-v0.7`; baseline `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX; judge `naiss-se/hemma-gemma-4-12b-v0.8-flow`. The Exp 1 JSON key `n_ironi` is treated as `n_ironic`. No additional external data, human labels, or internal model access were used. Figures are referenced from `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; no separate figure-data file was provided, so the plots are not independently verifiable beyond the tables above.