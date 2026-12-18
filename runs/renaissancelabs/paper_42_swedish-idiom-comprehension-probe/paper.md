# Do Native Swedish Models Understand Swedish Idioms? A Controlled Probe of Idiomatic and Proverbial Comprehension in `hemma-inkling-2-mini-v0.7`

**Scope note up front.** The only summary that directly probes Swedish idiomatic/proverbial comprehension is `results/exp_03_summary.json`. The other two summaries—`results/exp_01_summary.json` and `results/exp_02_summary.json`—evaluate `hemma-gemma-4-12b-v0.8-flow` and `hemma-gemma-4-12b-v0.7` on flow/text-style metrics, not idioms. They are reported here as scope/context, not as evidence for the idiom research question.

## Abstract

We evaluate `hemma-inkling-2-mini-v0.7` on a controlled Swedish literal-vs-idiomatic disambiguation probe. Reported idiomatic accuracy is 0.8333 (95% CI [0.5833, 1.0], n=12), and literal accuracy is also 0.8333 (95% CI [0.5833, 1.0], n=12); the paired per-item difference is 0.0 with permutation p=1.0, and no CI for that difference is provided. Geometry metrics report mean literal-paraphrase similarity 0.9272, mean idiomatic-paraphrase similarity 0.7047, mean gap −0.2225, and a gap-vs-error correlation of 0.5069. Semantic-flow velocity is higher for idiomatic than literal items (0.2966 vs 0.2097, n=12 each), but this is descriptive only: no CI or paired test is reported. The probe does not discriminate idiomatic from literal accuracy; it is above the 50% binary chance level in point estimate and CI lower bound, but the identical condition accuracies and p=1.0 paired difference mean the result is fragile and should not be read as evidence of idiomatic comprehension beyond above-chance accuracy. Native-vs-translated and cross-lingual consistency hypotheses are not directly testable from the provided summaries.

## 1. Introduction

Swedish idioms and proverbs require non-literal interpretation: “is i magen” is not about ice in the stomach, and “bita ihop” is not about biting together. A model can produce fluent Swedish while still failing to distinguish intended idiomatic readings from literal readings. This paper asks whether `hemma-inkling-2-mini-v0.7` retrieves and applies idiomatic meanings rather than literal readings, and whether embedding geometry relates to errors.

The central empirical question is narrow: does the model classify intended idiomatic vs literal readings above chance, and does similarity geometry relate to errors? The provided results support only a partial answer: accuracy is above chance, but the two conditions do not differ significantly, and the geometry/velocity findings are descriptive rather than established predictive evidence.

## 2. Related Work

Idiomatic comprehension has long been treated as a stress test for language models because literal compositionality fails: the meaning of an idiom is not the sum of its parts. Proverbs add a further layer of conventionalized, culturally anchored interpretation. Embedding models are often used to test whether semantic neighborhoods separate literal from figurative uses; however, high similarity between literal and figurative paraphrases can also reflect lexical overlap rather than true idiomatic understanding.

In this work, the relevant comparison is not generic fluency but controlled disambiguation: the same idioms are used in idiomatic-context and literal-context items, and the model is asked to choose the intended reading. The provided summaries do not include a separate proverb-situation-matching experiment, so proverbial matching is discussed as a proposed extension rather than an evaluated result.

## 3. Experimental Setup & Models

**Primary model evaluated in the idiom summary:** `hemma-inkling-2-mini-v0.7`.

**Embedding endpoint:** no embedding model identity, hardware, or runtime is explicitly identified in `results/exp_03_summary.json`; accordingly, no unverified embedding-model name or hardware claim is made here.

**Other models named in the provided summaries:** `hemma-gemma-4-12b-v0.8-flow` and `hemma-gemma-4-12b-v0.7`. These appear in `exp_01_summary.json` and `exp_02_summary.json`, which concern flow/text-style metrics and are not idiom-comprehension evidence.

**Idiom-experiment configuration:** n_items=12, n_llm_calls=24. Generation settings (temperature 0.4, max_tokens 500, reasoning_effort “low”) are proposal-only and are not independently restated in the summary JSON; they are not presented as a verified reported configuration.

**Metrics reported:** per-condition accuracy with bootstrap CI; paired per-item accuracy difference with permutation p-value; geometry similarities and gap-vs-error correlation; semantic-flow velocity by condition.

## 4. Main Results

### 4.1 Idiomatic vs literal accuracy

| Metric | Value |
|---|---:|
| Idiomatic accuracy mean | 0.8333 |
| Idiomatic accuracy CI | [0.5833, 1.0] |
| Idiomatic accuracy n | 12 |
| Literal accuracy mean | 0.8333 |
| Literal accuracy CI | [0.5833, 1.0] |
| Literal accuracy n | 12 |
| Paired diff accuracy mean_diff | 0.0 |
| Paired diff accuracy permutation_p | 1.0 |
| Paired diff accuracy CI | not provided |

![Figure 1](figures/fig1_main_results.png)

The idiomatic and literal accuracy estimates are identical (0.8333 each), with bootstrap CIs [0.5833, 1.0]. The paired per-item comparison shows no difference (mean_diff=0.0, permutation_p=1.0); no CI for this paired difference is provided in the summary. Thus, the model is above the 50% binary chance level in point estimate and in CI lower bound, but the two conditions do not differ significantly.

### 4.2 Geometry and semantic-flow velocity

| Metric | Value |
|---|---:|
| Mean sim idiom→idiomatic | 0.7047 |
| Mean sim idiom→literal | 0.9272 |
| Mean gap | −0.2225 |
| Gap vs error correlation | 0.5069 |
| Gap-vs-error CI / p-value | not provided |
| Semantic-flow velocity, idiomatic | 0.2966 |
| Semantic-flow velocity, literal | 0.2097 |
| Semantic-flow velocity n | 12 each |
| Semantic-flow velocity CI / paired test | not provided |

![Figure 2](figures/fig2_ablation.png)

The literal paraphrase is much closer to the idiom than the idiomatic paraphrase (0.9272 vs 0.7047), yielding a mean gap of −0.2225 under the reported sign convention. The reported gap-vs-error correlation is 0.5069, but no bootstrap CI or p-value is provided; it is therefore an associational descriptive statistic, not a causal or predictive claim. Semantic-flow velocity is higher for idiomatic items (0.2966) than literal items (0.2097), but with n=12 each and no CI or paired test, this is descriptive only.

### 4.3 Out-of-scope summaries

| Summary | Models | Reported quantities |
|---|---|---|
| `exp_01_summary.json` | `hemma-gemma-4-12b-v0.8-flow` | plain vs flow; semantic_flow 0.4116 [0.2919, 0.4802] vs 0.4853 [0.4586, 0.5167]; paired mean_diff 0.0737, p=0.2364; text_metrics 260.25 [221.625, 289.875] vs 283.875 [269.625, 296.75]; paired mean_diff 23.625, p=0.2264 |
| `exp_02_summary.json` | `hemma-gemma-4-12b-v0.8-flow`, `hemma-gemma-4-12b-v0.7` | text-style metrics only; e.g. LIX 38.408 [32.456, 47.362] vs 37.238 [33.789, 40.474]; words 248.5 [187.0, 297.2] vs 245.3 [188.2, 291.3]; kanslisvenska_count 0.0 for both; semantic_flow null |

These results do not bear on idiomatic comprehension and are included only to document what was actually evaluated.

## 5. Ablation & Analysis

The idiom summary supports only a limited ablation: idiomatic vs literal condition accuracy and geometry. There is no native-vs-translated condition, no English idiom stratum, no Cohen’s κ, and no proverb-situation matching result. Therefore:

- **H1 (idiomatic retrieval):** partially supported. Accuracy is 0.8333 with CI [0.5833, 1.0], above chance, but native-vs-translated superiority is not tested.
- **H2 (embedding geometry relates to errors):** descriptive/associational only. The reported gap-vs-error correlation is 0.5069, with no CI or p-value, and the exact literal-vs-idiomatic paraphrase similarity correlation is not provided.
- **H3 (cross-lingual consistency):** not tested. No English judgments, κ, or inconsistency-vs-geometry correlation are reported.

The identical accuracy across conditions and p=1.0 paired difference suggest that the model is not systematically better at one intended-reading type than the other. The higher semantic-flow velocity for idiomatic items (0.2966 vs 0.2097) is descriptive and should not be over-interpreted without a significance test.

## 6. Discussion & Limitations

The strongest defensible conclusion is that `hemma-inkling-2-mini-v0.7` performs above binary chance on the reported idiomatic/literal disambiguation probe, but with a small sample (n=12) and no significant idiomatic-vs-literal accuracy gap. The geometry result is suggestive but incomplete: literal paraphrases are much closer to the idiom than idiomatic paraphrases, and the reported gap-vs-error correlation is positive (0.5069). This does not establish that the model truly “understands” idioms; it shows that the probe and geometry are informative enough to flag failure modes.

Major limitations: small n=12 (n_llm_calls=24); identical condition accuracies and p=1.0 paired difference; no CI for the paired accuracy difference; no CI/p-value for the gap-vs-error correlation; no CI or paired test for semantic-flow velocity; no native-vs-translated comparison; no English cross-lingual consistency; no proverb-situation matching; no exact literal-vs-idiomatic paraphrase similarity correlation; no verified embedding endpoint/hardware/runtime; figures are placeholders and must be produced from raw data before publication.

## 7. Reproducibility Statement

All quantitative claims above are taken verbatim from `results/exp_03_summary.json`, with `exp_01_summary.json` and `exp_02_summary.json` used only to document evaluated models and scope. Raw files referenced by the summaries are `results/exp_03_raw.jsonl`, `results/exp_01_raw.jsonl`, and `results/exp_02_raw.jsonl`. Figures `figures/fig1_main_results.png` and `figures/fig2_ablation.png` are referenced as required but are placeholders, not generated outputs; they must be produced from the raw JSONL/summary data before submission. No numbers beyond those in the provided summaries are introduced.

## 8. Future Work

A larger n and a pre-registered paired test are needed before claiming idiomatic comprehension. Recommended additions include native-vs-translated and English strata, Cohen’s κ for cross-lingual consistency, proverb-situation matching, bootstrap CIs/p-values for the gap-vs-error correlation and semantic-flow velocity, a CI for the paired accuracy difference, and generation of the two figures from raw JSONL before submission.