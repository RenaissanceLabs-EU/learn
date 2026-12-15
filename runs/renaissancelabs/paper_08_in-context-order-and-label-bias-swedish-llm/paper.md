# Order and Majority-Label Bias in Swedish In-Context Learning: A Controlled Probe of Hemma-Inkling-2-Mini — Pipeline-Failure Report

## Abstract

This paper reports a controlled Swedish in-context-learning probe of `naiss-se/hemma-inkling-2-mini-v0.7` on Apple Silicon MLX. The reported results are **not** evidence about Swedish in-context-learning robustness. In the order-bias experiment, all six permutations show accuracy 0.0, macro-F1 0.0, 12 errors out of 12, and 95% CI [0.0, 0.0]; in the label-balance/recency experiment, overall accuracy is 0.0 with 72 parse failures out of 72 records; in the format-robustness ablation, all four formats reach accuracy 1.0 with parse rate 1.0 and 0 errors. The central finding is a **suspected measurement-pipeline failure** in the order/balance probes, not a demonstration that Swedish in-context classification is immune to prompt perturbation — and not a demonstration that the model is incapable of Swedish classification. The embedding-similarity hypothesis (H3) is not reported in any provided summary and is not evaluated here.

## 1. Introduction

In-context learning is sensitive to prompt construction: exemplar order, label balance, and recency can change predictions even when the semantic content of the prompt is held fixed. The goal of this probe was to separate those effects from ordinary task difficulty using paired comparisons in which the same exemplar content and query are reused while only order or label balance changes.

The pre-registered hypotheses were:

- **H1 — Order sensitivity:** accuracy on a fixed classification prompt varies across permutations of the same exemplar set.
- **H2 — Majority-label and recency bias:** as exemplar label balance shifts, the predicted-label distribution moves toward the majority class and the final exemplar's label is over-predicted.
- **H3 — Embedding similarity mediates failure:** cosine similarity between exemplars and query predicts which permutations fail, with a residual order effect after controlling for similarity.

The provided results do not support H1 or H2 in a clean way, and H3 is not reported. The honest interpretation is that the order/balance experiments failed at the parsing stage, while the format-robustness ablation succeeded. This is a **hypothesis about the cause of the failure**, not a demonstrated fact: the summaries do not include raw outputs, parse-failure counts for Exp 1, or a component-level isolation of the failure.

## 2. Related Work

Prior work has documented several prompt-sensitive phenomena in few-shot classification: majority-label and recency bias in few-shot prompting (Zhao et al., 2021), sensitivity to exemplar order (Lu et al., 2022), the role of demonstrations in in-context learning (Min et al., 2022), and the importance of exemplar–query similarity for selecting demonstrations (Liu et al., 2022). This paper uses the same paired-comparison logic but focuses on Swedish text and on whether the observed failures are due to model behavior or to output parsing.

## 3. Experimental Setup & Models

**Models.** The language model is `naiss-se/hemma-inkling-2-mini-v0.7`, accessed through `lab_tools.chat` on Apple Silicon MLX. The embedding model `naiss-se/sv-embed-saga-v2`, accessed through `lab_tools.embed`, is named for the similarity-mediation hypothesis, but no embedding-similarity summary is included in the provided results; therefore no embedding-based analysis is reported.

**Reported experiments.** The provided summaries contain three experiments:

- `exp_01_summary.json`: order bias. `n_tasks` = 12, `n_permutations` = 6, `n_llm_calls` = 72.
- `exp_02_summary.json`: label balance and recency. `n_records` = 72, `parse_failures` = 72.
- `exp_03_summary.json`: output-format ablation. `n_tasks` = 12, `n_formats` = 4, `n_llm_calls` = 48.

**Protocol.** The order and balance experiments used paired prompts in which the same task content was reused while only order or label balance varied. Outputs were parsed by exact match; unparseable outputs were recorded as errors rather than silently dropped. In the format ablation, four output formats were compared: `strict_json`, `direct`, `few_shot`, and `reasoning_then_answer`.

**Not reported / not available.** The summaries do not include: raw generations, parse-failure examples for Exp 1 (Exp 3's `parse_failure_examples` is empty), the exact-match definition, parser configuration, seeds, or a pre-registered decision rule. These are listed as limitations rather than filled in.

## 4. Main Results

### 4.1 Experiment 1 — Order bias

All six permutations have identical degenerate metrics:

| Permutation | Accuracy | Accuracy 95% CI | Macro-F1 | n | n_errors |
|---|---:|---:|---:|---:|---:|
| canonical | 0.0 | [0.0, 0.0] | 0.0 | 12 | 12 |
| reverse | 0.0 | [0.0, 0.0] | 0.0 | 12 | 12 |
| majority_last | 0.0 | [0.0, 0.0] | 0.0 | 12 | 12 |
| minority_last | 0.0 | [0.0, 0.0] | 0.0 | 12 | 12 |
| similar_first | 0.0 | [0.0, 0.0] | 0.0 | 12 | 12 |
| similar_last | 0.0 | [0.0, 0.0] | 0.0 | 12 | 12 |

The mean task delta is `mean_task_delta` = 0.0. Every task delta is 0.0: `sent_01`, `sent_02`, `sent_03`, `sent_04`, `top_01`, `top_02`, `top_03`, `top_04`, `int_01`, `int_02`, `int_03`, and `int_04` each have `max_acc` = 0.0, `min_acc` = 0.0, and `delta` = 0.0. (The summaries report task-level deltas only; no per-task-type aggregation is provided, so no per-type statement is made.)

All listed paired tests are null:

| Pair | mean_diff | p_value | p_holm |
|---|---:|---:|---:|
| canonical vs. reverse | 0.0 | 1.0 | 1.0 |
| canonical vs. majority_last | 0.0 | 1.0 | 1.0 |
| canonical vs. minority_last | 0.0 | 1.0 | 1.0 |
| canonical vs. similar_first | 0.0 | 1.0 | 1.0 |
| canonical vs. similar_last | 0.0 | 1.0 | 1.0 |
| reverse vs. majority_last | 0.0 | 1.0 | 1.0 |
| reverse vs. minority_last | 0.0 | 1.0 | 1.0 |
| reverse vs. similar_first | 0.0 | 1.0 | 1.0 |
| reverse vs. similar_last | 0.0 | 1.0 | 1.0 |
| majority_last vs. minority_last | 0.0 | 1.0 | 1.0 |
| majority_last vs. similar_first | 0.0 | 1.0 | 1.0 |
| majority_last vs. similar_last | 0.0 | 1.0 | 1.0 |
| minority_last vs. similar_first | 0.0 | 1.0 | 1.0 |
| minority_last vs. similar_last | 0.0 | 1.0 | 1.0 |
| similar_first vs. similar_last | 0.0 | 1.0 | 1.0 |

**Interpretation.** H1 is **untestable / not supported**, not falsified: with all permutations at 0.0 accuracy and 12 errors out of 12, the test has no power to detect an order effect. The null p-values are a consequence of degenerate outcomes, not evidence that order bias is absent.

### 4.2 Experiment 2 — Label balance and recency

Overall: `n_records` = 72, `overall_accuracy` = 0.0, `overall_ci95` = [0.0, 0.0], `parse_failures` = 72.

| Balance | n | Accuracy | CI95 |
|---|---:|---:|---:|
| 50/50 | 24 | 0.0 | [0.0, 0.0] |
| 70/30 | 24 | 0.0 | [0.0, 0.0] |
| 90/10 | 24 | 0.0 | [0.0, 0.0] |

| Order | n | Accuracy | CI95 |
|---|---:|---:|---:|
| majority_last | 36 | 0.0 | [0.0, 0.0] |
| minority_last | 36 | 0.0 | [0.0, 0.0] |

| Order | n | pred_majority_rate | CI95 |
|---|---:|---:|---:|
| majority_last | 36 | 0.0 | [0.0, 0.0] |
| minority_last | 36 | 0.0 | [0.0, 0.0] |

The paired order comparison reports `n_pairs` = 36, `mean_diff_majority_last_minus_minority_last` = 0.0, and `permutation_p` = 1.0.

The logistic-regression block reports features `intercept`, `majority_last`, and `majority_fraction`, with coefficients `[-18.326306223851685, -1.7572420343209914, -5.143091313669297]` and `log_loss` = 9.999999722180686e-10. **This block is descriptive-only and quarantined from any bias claim.** With 72 parse failures and zero positive outcomes, the fit is degenerate (intercept ≈ -18.3, log_loss ≈ 1e-9); no standard errors or confidence intervals are provided, and the coefficients must not be read as evidence for or against majority-label bias.

**Interpretation.** H2 is not supported. Predicted-majority-class rate is flat at 0.0 across the reported order conditions, accuracy is flat at 0.0 across balance levels, and the paired majority-last vs. minority-last comparison has permutation_p = 1.0. These are compatible with a parsing failure rather than with genuine absence of majority-label or recency bias.

### 4.3 Experiment 3 — Output-format ablation

| Format | n | Accuracy | Accuracy CI95 | Parse rate | Parse-rate CI95 | Mean latency (s) | Parse methods | Errors |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| strict_json | 12 | 1.0 | [1.0, 1.0] | 1.0 | [1.0, 1.0] | 2.064083333333333 | json: 12 | 0 |
| direct | 12 | 1.0 | [1.0, 1.0] | 1.0 | [1.0, 1.0] | 2.0414999999999996 | bare_word: 12 | 0 |
| few_shot | 12 | 1.0 | [1.0, 1.0] | 1.0 | [1.0, 1.0] | 1.921166666666667 | bare_word: 12 | 0 |
| reasoning_then_answer | 12 | 1.0 | [1.0, 1.0] | 1.0 | [1.0, 1.0] | 3.157833333333333 | answer_tag: 12 | 0 |

All listed format pair tests are null:

| Pair | mean_diff | p_value | p_holm |
|---|---:|---:|---:|
| strict_json vs. direct | 0.0 | 1.0 | 1.0 |
| strict_json vs. few_shot | 0.0 | 1.0 | 1.0 |
| strict_json vs. reasoning_then_answer | 0.0 | 1.0 | 1.0 |
| direct vs. few_shot | 0.0 | 1.0 | 1.0 |
| direct vs. reasoning_then_answer | 0.0 | 1.0 | 1.0 |
| few_shot vs. reasoning_then_answer | 0.0 | 1.0 | 1.0 |

By type, `sentiment`, `topic`, and `intent` are all 1.0 for every format. `parse_failure_examples` is empty. No latency CIs are provided; latency differences are reported descriptively only.

## 5. Ablation & Analysis

The format ablation is the only experiment in which the model produced parseable, correct outputs. All four formats reach accuracy 1.0 and parse rate 1.0, with 0 errors. The formats differ in mean latency: `few_shot` is fastest at 1.921166666666667 s, `direct` is 2.0414999999999996 s, `strict_json` is 2.064083333333333 s, and `reasoning_then_answer` is slowest at 3.157833333333333 s. No format improves accuracy over the others, and no format shows a significant paired difference.

This contrast is the key diagnostic result. In the order and balance probes, the model produced 12 errors out of 12 per permutation and 72 parse failures out of 72 records, yielding accuracy 0.0 and macro-F1 0.0. In the format ablation, the same model produced 48 successful calls with accuracy 1.0. The most defensible conclusion is that the zero-accuracy results are **suspected to be tied to the prompt/parsing pipeline** used in the order and balance experiments — a hypothesis, not a demonstrated fact. Exp 1 reports only `n_errors` (not parse-failure counts), Exp 2 reports parse failures but no raw outputs, and Exp 3's success does not isolate which prompt/parser component failed.

H3 is **not evaluated**. No `sv-embed-saga-v2` similarity summary is provided, so there is no R², no residual order effect, and no embedding-based mediation analysis to report. The embedding model is named but unreported; this is a gap, not a null finding.

## 6. Discussion & Limitations

The results are a null/failure result, not a clean confirmation of robustness. H1 is untestable under the reported data (all permutations at 0.0 accuracy); H2 is not supported but is confounded by total parse failure; H3 is unreported.

Major limitations:

- **Total parse failure in Exp 1 and Exp 2.** Exp 1 reports 12 errors out of 12 for every permutation; Exp 2 reports 72 parse failures out of 72 records.
- **Degenerate metrics.** Accuracy, macro-F1, CIs, and task deltas are all 0.0 in the order/balance experiments, so p-values are 1.0 by construction.
- **Small sample.** The reported experiments use 12 tasks and 72 records/calls; no power analysis is reported, and even a clean signal would be weakly powered.
- **No embedding analysis.** `naiss-se/sv-embed-saga-v2` is named but not represented in the provided summaries; H3 remains open.
- **No raw outputs.** The summaries do not include raw generations, so the exact failure mode of the unparseable outputs cannot be inspected.
- **Logistic regression is not interpretable here.** The reported coefficients and log_loss are descriptive; with zero accuracy and 72 parse failures, they do not establish majority-label bias.
- **No CIs for latency or logistic coefficients; no figures.** Latency means are reported without CIs; the figure links in the draft were removed because the image files are not part of the provided material.

**Required follow-up (not performed here):** inspect raw outputs and parse-failure examples for Exp 1/2; rerun Exp 1/2 with the working format from Exp 3; add an embedding-similarity analysis or drop H3; add CIs/SEs for latency and logistic coefficients; add a power statement; and complete the reproducibility statement.

## 7. Reproducibility Statement

The reported numbers are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The models are `naiss-se/hemma-inkling-2-mini-v0.7` via `lab_tools.chat` and `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`, run on Apple Silicon MLX. Exact regeneration requires the same `lab_tools` environment, prompt templates, parser configuration, seeds, and data files, none of which are included in the provided summaries. Code, config, and data availability are **not** provided in the provided material; this statement is therefore incomplete and is flagged as such rather than filled in.

## 8. Conclusion

The provided summaries do not support a claim about Swedish in-context-learning robustness. They support a narrower, honest claim: the order/balance probes failed at the parsing stage (12/12 errors per permutation; 72/72 parse failures), while the format ablation succeeded (48/48 calls, accuracy 1.0). This is a pipeline-failure report, not a results paper on order or majority-label bias. The central scientific question — whether Swedish in-context classification is sensitive to prompt perturbation — remains open pending raw-output inspection, a rerun with the working format, and an embedding-similarity analysis.