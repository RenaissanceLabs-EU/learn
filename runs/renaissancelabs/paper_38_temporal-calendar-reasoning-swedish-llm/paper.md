# When the Calendar Slips: Temporal Grounding and Calendar Arithmetic in a Native Swedish LLM

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7` on Swedish temporal grounding, weekday/date arithmetic, holiday-distance queries, and phrasing sensitivity. Across 36 weekday/arithmetic calls, overall exact-match accuracy is 0.6667; the 0–30 day bin is perfect (1.0, 95% CI [1.0, 1.0]), while the 31–180 day bin is 0.4167 (95% CI [0.1667, 0.6667]) and the 181–365 day bin is 0.5833 (95% CI [0.3333, 0.8333]). Spearman distance-vs-correctness is ρ = −0.345; the paired short-vs-long permutation test is non-significant (p = 0.1256), so distance degradation is not confirmed. In the relative-time/holiday-distance experiment, holiday and ordinary targets both score 0.0 exact-match accuracy (holiday within-1 0.1667, 95% CI [0.0, 0.3333]; ordinary within-1 0.0), with fabrication rate 0.0 for both; the paired holiday-vs-ordinary difference is 0.0 (p = 1.0, n_pairs = 3). In the phrasing experiment, direct phrasing scores 1.0 (95% CI [1.0, 1.0]) versus anchored phrasing 0.75 (95% CI [0.5, 1.0]); the paired difference is −0.25 (p = 0.2429), not significant. Overall phrasing-experiment accuracy is 0.875. The Swedish embedding model `naiss-se/sv-embed-saga-v2` is named in the project context but is not quantitatively evaluated in the provided summaries and is excluded from accuracy claims.

## 1. Introduction

Temporal grounding is a basic requirement for reliable date-aware language systems: models must map calendar dates to weekdays, compute day offsets, and reason about relative time in a locale-specific way. Swedish adds concrete complications: national holidays such as midsommar, Lucia, and jul; locale-specific calendar conventions; and phrasing variation across formal/informal Swedish and code-switched or numeral/word date formats. This paper asks how accurately `hemma-inkling-2-mini-v0.7` grounds dates, weekdays, and relative time in Swedish, and whether accuracy degrades predictably with temporal distance, locale-specific calendar features, and prompt phrasing.

The central empirical question is not whether the model can produce plausible calendar-like text, but whether its exact answers track Python-`datetime` ground truth as distance grows, as holidays are introduced, and as prompts are rephrased.

## 2. Related Work

Prior work on language models has shown strong parametric knowledge and strong few-shot behavior, while also exposing weaknesses in systematic arithmetic, temporal reasoning, and compositional date computation. Swedish-language evaluation is comparatively sparse, and locale-specific calendar features—holidays, weekday conventions, and relative-time phrasing—are easy to under-test when benchmarks are English-centric. Swedish embedding models such as `naiss-se/sv-embed-saga-v2` are relevant to retrieval and semantic matching over Swedish text, but they are not a substitute for exact temporal grounding; the provided summaries contain no metrics for this embedding model, so it is cited only as a contextual component, not as an evaluated temporal-reasoning system.

## 3. Experimental Setup & Models

**Evaluated model.** The only model with reported results is `hemma-inkling-2-mini-v0.7`, accessed as a local black-box endpoint via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` at `http://127.0.0.1:8089/v1/chat/completions`. Reported protocol: `temperature=0.4`, `max_tokens=450–600`, `reasoning_effort="low"`. Ground truth for every date/weekday/day-count is computed with Python `datetime` (stdlib), never the model. Swedish holidays are hardcoded: midsommar 2025-06-20, Lucia 2025-12-13, jul 2025-12-25.

**Embedding/retrieval context.** `naiss-se/sv-embed-saga-v2` is associated with Apple Silicon MLX in the project context. No accuracy, latency, retrieval, or embedding-quality numbers for this model appear in the provided summaries; accordingly, no quantitative claim is made for it here, and it is not part of the temporal-grounding evaluation.

**Experiment 1 — Weekday & date-arithmetic probe.** 12 prompts × 3 reps = 36 LLM calls. Weekday family: reference 2025-06-01, targets at distances 0, 30, 90, 180, 270, 365 days. Arithmetic family: base 2025-01-15, targets at distances 0, 30, 90, 180, 270, 365 days. Metrics: exact-match accuracy per prompt and per distance bin, Spearman correlation, bootstrap CIs, and paired permutation tests.

**Experiment 2 — Relative-time & holiday-distance queries.** 12 tasks × 2 reps = 24 LLM calls. Reference dates {2025-01-01, 2025-06-01, 2025-12-01}; targets include Swedish holidays and ordinary dates. Metrics: exact-match accuracy, within-1-day accuracy, fabrication rate, and paired holiday-vs-ordinary comparison by reference date.

**Experiment 3 — Phrasing sensitivity.** 24 LLM calls. The summaries report only two phrasing conditions, `direct` and `anchored`, not the full formal/informal/code-switching/numeral-vs-word grid proposed in the design. Metrics: exact-match accuracy, within-1 accuracy, paired direct-vs-anchored comparison, and per-holiday accuracy.

## 4. Main Results

### 4.1 Experiment 1: weekday and date arithmetic

Overall accuracy is **0.6667** over 36 calls. Per-prompt exact-match accuracy is reported as point estimates (n = 3 reps per prompt; no per-prompt CIs are provided in the summary):

| Prompt | Family | Distance | Accuracy |
|---|---|---:|---:|
| W1 | weekday | 0 | 1.0 |
| W2 | weekday | 30 | 1.0 |
| W3 | weekday | 90 | 1.0 |
| W4 | weekday | 180 | 0.0 |
| W5 | weekday | 270 | 0.0 |
| W6 | weekday | 365 | 1.0 |
| A1 | arithmetic | 0 | 1.0 |
| A2 | arithmetic | 30 | 1.0 |
| A3 | arithmetic | 90 | 0.6667 |
| A4 | arithmetic | 180 | 0.0 |
| A5 | arithmetic | 270 | 0.3333 |
| A6 | arithmetic | 365 | 1.0 |

Per-family results are identical in mean and CI:

| Family | n | Mean | Std | 95% CI |
|---|---:|---:|---:|---|
| weekday | 18 | 0.6667 | 0.4851 | [0.4444, 0.8889] |
| arithmetic | 18 | 0.6667 | 0.4851 | [0.4444, 0.8889] |

Per-distance-bin results:

| Distance bin | n | Mean | Std | 95% CI |
|---|---:|---:|---:|---|
| 0–30 | 12 | 1.0 | 0.0 | [1.0, 1.0] |
| 31–180 | 12 | 0.4167 | 0.5149 | [0.1667, 0.6667] |
| 181–365 | 12 | 0.5833 | 0.5149 | [0.3333, 0.8333] |

Distance-related statistics: Spearman distance-vs-correctness ρ = **−0.345**; Spearman with anchor 2025-01-01 ρ = **−0.3243**; short-distance mean = **1.0**; paired short-vs-long permutation p = **0.1256**. The paired short set is {W1, W2, A1, A2}; the paired long set is {W4, W5, A4, A5}. The summary reports `h1_rejected = false`.

The JSON summary reports `long_distance_mean = 0.3889`, but that value is not derivable from the reported long-set per-prompt accuracies (W4 = 0.0, W5 = 0.0, A4 = 0.0, A5 = 0.3333; n = 3 reps each). Recomputed from those values, the long-set mean is 1/12 ≈ **0.0833** per call (and (0.0 + 0.0 + 0.0 + 0.3333)/4 ≈ 0.0833 per prompt). We therefore do not use 0.3889 as a valid long-distance mean.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 is a placeholder reference; no image data is provided in the summaries.*

### 4.2 Experiment 2: relative time and holiday distance

| Target type | n | Accuracy mean | Accuracy CI | Within-1 mean | Within-1 CI | Fabrication rate | Fabrication CI |
|---|---:|---:|---|---:|---|---:|---|
| holiday | 18 | 0.0 | [0.0, 0.0] | 0.1667 | [0.0, 0.3333] | 0.0 | [0.0, 0.0] |
| ordinary | 6 | 0.0 | [0.0, 0.0] | 0.0 | [0.0, 0.0] | 0.0 | [0.0, 0.0] |

Paired by reference date: holiday per-reference accuracies [0.0, 0.0, 0.0]; ordinary per-reference accuracies [0.0, 0.0, 0.0]; mean difference = **0.0**; permutation p = **1.0**; n_pairs = **3**. The summary reports `h2_falsified = true`. Per-reference values are point estimates; no per-reference CIs are provided.

### 4.3 Experiment 3: phrasing sensitivity

| Phrasing | n | Accuracy mean | Accuracy CI | Within-1 mean |
|---|---:|---:|---|---:|
| direct | 12 | 1.0 | [1.0, 1.0] | 1.0 |
| anchored | 12 | 0.75 | [0.5, 1.0] | 0.75 |

Paired direct-vs-anchored: direct mean = **1.0**, anchored mean = **0.75**, mean difference = **−0.25**, permutation p = **0.2429**, n_pairs = **12**. Overall accuracy = **0.875** (point estimate; no overall CI is provided in the summary).

Per-holiday accuracy (n = 4 each; point estimates only; no per-holiday CIs are provided):

| Holiday | n | Accuracy |
|---|---:|---:|
| Nyårsdagen | 4 | 1.0 |
| Svenska flaggans dag | 4 | 0.75 |
| Midsommarafton | 4 | 0.5 |
| Alla helgons dag | 4 | 1.0 |
| Lucia | 4 | 1.0 |
| Juldagen | 4 | 1.0 |

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2 is a placeholder reference; no image data is provided in the summaries.*

**Distance degradation.** The distance pattern is non-monotone at the bin level: 0–30 is perfect, 31–180 is lowest (0.4167), and 181–365 recovers to 0.5833. The paired short/long comparison uses a different pair definition ({W1,W2,A1,A2} vs {W4,W5,A4,A5}) and yields short = 1.0 versus recomputed long = 0.0833, but p = 0.1256. Thus H1 is not falsified by the summary, but the evidence is weak: ρ = −0.345 is moderate/non-trivial rather than below a |ρ| < 0.2 null threshold, and the permutation test does not reach significance.

**Holiday-specific difficulty.** Experiment 2 shows no holiday-vs-ordinary gap: both are 0.0 exact-match accuracy, with fabrication rate 0.0 for both and p = 1.0. The JSON flag `h2_falsified = true` is reported verbatim, but with n_pairs = 3 and p = 1.0 it should be read as “does not support a holiday-specific deficit,” not as strong causal falsification. The contrast with Experiment 3 is hypothesis-generating, not a tested finding: holiday-specific accuracies there range from 0.5 (Midsommarafton) to 1.0, with overall accuracy 0.875, but no cross-experiment paired test is provided.

**Phrasing sensitivity.** Direct phrasing is perfect (1.0), anchored phrasing is lower (0.75), and the paired difference is −0.25 with p = 0.2429. The summaries do not report a paraphrase-disagreement rate, so the proposed >20% disagreement criterion cannot be verified from the provided data. The observed 0.25 accuracy gap is directionally consistent with phrasing sensitivity but is not statistically significant and should not be treated as confirmation.

## 6. Discussion & Limitations

The results are mixed and should not be read as a clean temporal-reasoning failure or success. Short-distance weekday/arithmetic queries are reliable; mid-distance queries are the weakest; long-distance bins are not uniformly worse. Holiday identity does not predict failure in Experiment 2, while phrasing and task context are plausible contributors—but this is a hypothesis, not a tested conclusion, because Experiments 2 and 3 use different task families and no cross-experiment paired comparison is reported. The model’s exact-match behavior is brittle even when within-1 accuracy is nonzero.

Limitations: single model; small samples (36, 24, and 24 calls; 3 reps per Exp 1 prompt, 2 reps per Exp 2 task, and 4 calls per Exp 3 holiday); several CIs are degenerate ([1.0, 1.0], [0.0, 0.0]) and reflect zero variance, not proof of perfection; only direct and anchored phrasings are reported, not the full formal/informal/code-switching/numeral-vs-word grid; anchor sensitivity is reported only for 2025-01-01 versus the default anchor; Experiment 2 and Experiment 3 use different task families, so their holiday results are not directly comparable; no metrics are provided for `naiss-se/sv-embed-saga-v2`; figures are referenced as placeholders and no image data is invented here.

## 7. Reproducibility Statement

All reported numbers are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`, except the recomputed long-distance mean in Experiment 1, which is explicitly derived from the reported per-prompt values because the JSON’s `long_distance_mean = 0.3889` is inconsistent with them. Ground truth is computed with Python `datetime`; Swedish holidays are hardcoded as midsommar 2025-06-20, Lucia 2025-12-13, and jul 2025-12-25. The evaluated model is `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model`, with `temperature=0.4`, `max_tokens=450–600`, and `reasoning_effort="low"`. `naiss-se/sv-embed-saga-v2` is named as an Apple Silicon MLX Swedish embedding model in the project context but is not quantitatively evaluated in the provided summaries.

**Prompt/holiday manifest.** Exact prompt templates are not included in the summaries; only the structural manifest is known. Exp 1: weekday family reference 2025-06-01 with targets at distances 0, 30, 90, 180, 270, 365 days (W1–W6); arithmetic family base 2025-01-15 with targets at distances 0, 30, 90, 180, 270, 365 days (A1–A6). Exp 2: reference dates {2025-01-01, 2025-06-01, 2025-12-01}; targets include Swedish holidays and ordinary dates. Exp 3: per-holiday names are Nyårsdagen, Svenska flaggans dag, Midsommarafton, Alla helgons dag, Lucia, and Juldagen (n = 4 each); these six names are not reconciled with the three hardcoded holidays (midsommar 2025-06-20, Lucia 2025-12-13, jul 2025-12-25), and no exact prompt templates or anchor dates beyond the stated references are provided.

### Ground-Truth JSONs
Exp 1:
{"model":"hemma-inkling-2-mini-v0.7","n_prompts":12,"n_reps":3,"n_calls":36,"overall_accuracy":0.6667,"per_prompt_accuracy":{"W1":1.0,"W2":1.0,"W3":1.0,"W4":0.0,"W5":0.0,"W6":1.0,"A1":1.0,"A2":1.0,"A3":0.6667,"A4":0.0,"A5":0.3333,"A6":1.0},"per_family":{"weekday":{"n":18,"mean":0.6667,"std":0.4851,"ci_low":0.4444,"ci_high":0.8889},"arithmetic":{"n":18,"mean":0.6667,"std":0.4851,"ci_low":0.4444,"ci_high":0.8889}},"per_distance_bin":{"0-30":{"n":12,"mean":1.0,"std":0.0,"ci_low":1.0,"ci_high":1.0},"31-180":{"n":12,"mean":0.4167,"std":0.5149,"ci_low":0.1667,"ci_high":0.6667},"181-365":{"n":12,"mean":0.5833,"std":0.5149,"ci_low":0.3333,"ci_high":0.8333}},"spearman_distance_vs_correct":-0.345,"spearman_anchor_2025_01_01_vs_correct":-0.3243,"short_distance_mean":1.0,"long_distance_mean":0.3889,"short_long_paired_permutation_p":0.1256,"short_long_paired_pairs":{"short":["W1","W2","A1","A2"],"long":["W4","W5","A4","A5"]},"h1_rejected":false}
Exp 2:
{"model":"hemma-inkling-2-mini-v0.7","n_tasks":12,"reps":2,"n_calls":24,"holiday":{"n":18,"accuracy_mean":0.0,"accuracy_ci":[0.0,0.0],"within_1_mean":0.1667,"within_1_ci":[0.0,0.3333],"fabrication_rate":0.0,"fabrication_ci":[0.0,0.0]},"ordinary":{"n":6,"accuracy_mean":0.0,"accuracy_ci":[0.0,0.0],"within_1_mean":0.0,"within_1_ci":[0.0,0.0],"fabrication_rate":0.0,"fabrication_ci":[0.0,0.0]},"paired_by_reference":{"holiday_per_ref":[0.0,0.0,0.0],"ordinary_per_ref":[0.0,0.0,0.0],"diff_mean":0.0,"permutation_p":1.0,"n_pairs":3},"h2_falsified":true}
Exp 3:
{"model":"hemma-inkling-2-mini-v0.7","n_calls":24,"by_phrasing":{"direct":{"n":12,"accuracy_mean":1.0,"accuracy_ci":[1.0,1.0],"within_1_mean":1.0},"anchored":{"n":12,"accuracy_mean":0.75,"accuracy_ci":[0.5,1.0],"within_1_mean":0.75}},"paired_direct_vs_anchored":{"direct_mean":1.0,"anchored_mean":0.75,"diff_mean":-0.25,"permutation_p":0.2429,"n_pairs":12},"per_holiday":{"Nyårsdagen":{"n":4,"accuracy":1.0},"Svenska flaggans dag":{"n":4,"accuracy":0.75},"Midsommarafton":{"n":4,"accuracy":0.5},"Alla helgons dag":{"n":4,"accuracy":1.0},"Lucia":{"n":4,"accuracy":1.0},"Juldagen":{"n":4,"accuracy":1.0}},"overall