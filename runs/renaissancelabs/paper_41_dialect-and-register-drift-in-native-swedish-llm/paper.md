# One Language, Many Swedish Tongues: Dialect and Register Effects in a Native Swedish LLM

**Abstract.** We evaluate whether the native Swedish model `hemma-inkling-2-mini-v0.7` treats standard Swedish and dialectal/informal Swedish as semantically equivalent when meaning is held fixed. Across three experiments (48, 48, and 40 calls), we measure correct-answer rate, pairwise answer agreement, embedding-space cosine geometry with `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX, abstention, and text-level register metrics. The headline result is a null accuracy result: standard, Göteborgska, Skånskan, and informal-spoken prompts all yield 0.9167 mean accuracy in Experiment 1 (95% bootstrap CI [0.75, 1.00], n = 12), with paired permutation p = 1.0 against standard for every dialect condition. Embedding geometry shows a small but statistically significant cross-register separation (mean dialect-minus-standard distance 0.0276, 95% CI [0.0238, 0.0314], permutation p = 0.0008), but it is below the pre-registered 0.05 threshold, so the semantic-drift hypothesis is not supported. In Experiment 3, dialect prompts do not change accuracy; the answer-register condition is associated with output geometry/consistency, although the paired permutation tests for answer condition are null (p = 1.0) and the text-metric gaps are descriptive rather than tested. Abstention is zero in all conditions. These results suggest that, for this model and benchmark, dialect choice is not primarily an accuracy problem; output-register condition and embedding geometry are associated with more variation than accuracy.

## 1. Introduction

Swedish is not a single register. Standard Swedish, Göteborgska, Skånskan, and informal spoken Swedish differ in lexical, phonological, and morphological realization while often preserving the same propositional content. A native Swedish LLM may therefore be expected to behave differently when the same fact is phrased in different registers. This paper asks whether `hemma-inkling-2-mini-v0.7` treats standard and dialectal/informal Swedish as semantically equivalent, or whether dialect choice systematically changes factual accuracy, answer consistency, confidence-like abstention, and embedding-space geometry.

We pre-register three falsifiable hypotheses:

- **H1 (accuracy gap).** Dialectal/informal prompts produce lower correct-answer rate than standard Swedish. Falsified if the standard-vs-dialect accuracy difference is ≤ 5 percentage points with a 95% bootstrap CI including 0 for every dialect condition.
- **H2 (semantic drift).** Dialect paraphrases are farther apart in `sv-embed-saga-v2` cosine space than standard paraphrases of the same claim. Falsified if the mean cross-register cosine-distance excess over within-standard distance is < 0.05 or paired permutation p > 0.05.
- **H3 (register instability).** Asking for a specific output register produces unwanted register drift, tone collapse, and higher refusal/abstention on dialectal inputs. Falsified if drift/abstention rates are within 10 percentage points across registers.

## 2. Related Work

Prior work on multilingual and dialectal language models has shown that performance can vary with language, script, and register, and that embedding spaces may encode sociolinguistic variation rather than pure propositional content. Related studies on paraphrase robustness, register variation, and multilingual embeddings motivate the present design: hold meaning fixed, vary only register, and measure whether the model’s outputs remain invariant. Our contribution is narrower and empirical: a controlled Swedish minimal-pair evaluation of a native Swedish LLM, combining accuracy, agreement, embedding geometry, and register-conditioned output behavior. We treat all models strictly as released black-box endpoints and do not infer internal training methods.

## 3. Experimental Setup & Models

**Model under test.** `hemma-inkling-2-mini-v0.7`, accessed as a local Inkling endpoint at `http://127.0.0.1:8089/v1/chat/completions`. All calls use `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=450–600, reasoning_effort="low")`.

**Embedding probe.** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`, L2-normalized, on Apple Silicon MLX.

**Metrics.** Correct-answer rate; pairwise answer agreement (cosine similarity and exact match); embedding cosine distance; abstention rate; text-level metrics including word count, Lix, kanslisvenska per 100 words, and English bleed rate.

**Experiments.**
- **Experiment 1:** 12 factual/classification/short-reasoning items × 4 registers (standard, Göteborgska, Skånskan, informal-spoken) = 48 calls.
- **Experiment 2:** 12 items × 4 registers = 48 calls, with embedding-space geometry and semantic-flow summaries.
- **Experiment 3:** 8 items × 5 conditions = 40 calls, comparing standard baseline, Göteborgska/Skånskan prompts answered in standard vs dialect register (standard baseline; Göteborgska→standard; Göteborgska→dialect; Skånskan→standard; Skånskan→dialect).

## 4. Main Results

### 4.1 Experiment 1 — Dialect minimal-pair accuracy and agreement

| Register | Mean accuracy | 95% CI | n |
|---|---:|---:|---:|
| standard | 0.9167 | [0.75, 1.00] | 12 |
| goteborgska | 0.9167 | [0.75, 1.00] | 12 |
| skaenska | 0.9167 | [0.75, 1.00] | 12 |
| informal | 0.9167 | [0.75, 1.00] | 12 |

Paired permutation tests against standard: Göteborgska p = 1.0, mean standard-minus-dialect difference 0.0; Skånskan p = 1.0, mean difference 0.0; informal p = 1.0, mean difference 0.0. The summary’s `h1_verdict.rejected_h1` is `false` for all three dialect conditions. We do not interpret that field as support for H1; applying the pre-registered falsification rule, H1 is falsified/not supported: accuracy drop 0.0 pp, approximate CI [-25.0, 25.0] pp, p = 1.0 for every dialect condition.

Agreement across registers: mean cosine similarity 0.906; mean exact-match rate 0.6667; n = 12 items.

Text metrics per register are descriptive means; no bootstrap CIs are provided in the summary:

| Register | Mean words | Mean Lix | Mean kanslisvenska/100w | EN bleed rate |
|---|---:|---:|---:|---:|
| standard | 3.5833 | 29.6675 | 0.0 | 0.0 |
| goteborgska | 4.1667 | 43.5933 | 0.0 | 0.0 |
| skaenska | 3.4167 | 39.1308 | 0.0 | 0.0 |
| informal | 4.0 | 37.6425 | 0.0 | 0.0 |

![Figure 1](figures/fig1_main_results.png)

### 4.2 Experiment 2 — Embedding geometry and semantic drift

Standard-register accuracy: mean 0.9167, 95% CI [0.75, 1.00], n = 12, std 0.2887.

| Geometry measure | Mean | Std | 95% CI | n |
|---|---:|---:|---:|---:|
| std-to-dialect cosine distance | 0.0347 | 0.0234 | [0.0252, 0.0493] | 12 |
| dialect-to-dialect cosine distance | 0.0623 | 0.0243 | [0.0504, 0.0770] | 12 |
| all-pairwise cosine distance | 0.0485 | 0.0236 | [0.0378, 0.0632] | 12 |

Paired dialect-minus-standard distance: mean 0.0276, std 0.007, 95% CI [0.0238, 0.0314], permutation p = 0.0008. The summary’s `h2_verdict` is `not supported`, with `h2_diff_mean` = 0.0276 and `h2_permutation_p` = 0.0008. Thus the separation is statistically significant but below the pre-registered 0.05 threshold; H2 is not supported.

Semantic-flow summaries are essentially identical across registers:

| Register | sem_velocity mean (CI) | sem_curvature mean (CI) | sem_efficiency mean (CI) |
|---|---:|---:|---:|
| standard | 0.0721 ([0.0, 0.1472]) | 0.1013 ([0.0, 0.2513]) | 0.18 ([0.0, 0.3926]) |
| goteborgska | 0.0722 ([0.0, 0.1475]) | 0.1004 ([0.0, 0.2491]) | 0.1811 ([0.0, 0.3942]) |
| skaenska | 0.0721 ([0.0, 0.1472]) | 0.1013 ([0.0, 0.2513]) | 0.18 ([0.0, 0.3926]) |
| informal | 0.0721 ([0.0, 0.1472]) | 0.1013 ([0.0, 0.2513]) | 0.18 ([0.0, 0.3926]) |

Text metrics by register are descriptive means; no bootstrap CIs are provided in the summary: standard Lix 35.1392, Göteborgska Lix 31.18, Skånskan Lix 35.1392, informal Lix 35.6392; kanslisvenska mean 0.0 and EN bleed rate 0.0 in all registers.

### 4.3 Experiment 3 — Answer-register condition

| Condition | Mean accuracy | 95% CI | n |
|---|---:|---:|---:|
| standard baseline | 0.625 | [0.25, 0.875] | 8 |
| goteborgska → answer standard | 0.75 | [0.375, 1.00] | 8 |
| goteborgska → answer dialect | 0.625 | [0.25, 0.875] | 8 |
| skaenska → answer standard | 0.75 | [0.375, 1.00] | 8 |
| skaenska → answer dialect | 0.625 | [0.25, 0.875] | 8 |

Paired permutation vs standard: Göteborgska p = 1.0; Skånskan p = 1.0. Paired permutation by answer condition: Göteborgska p = 1.0; Skånskan p = 1.0. Abstention rate is 0.0 in every condition. Dialect-vs-standard answer consistency: mean cosine similarity 0.848, std 0.2526, 95% CI [0.7182, 0.9613], n = 16; mean distance 0.152. Text metrics are descriptive means; no bootstrap CIs or tests are provided in the summary: Lix standard 38.5; Göteborgska answer-standard 51.125; Göteborgska answer-dialect 50.875; Skånskan answer-standard 51.0; Skånskan answer-dialect 50.875. Words: standard 1.0; Göteborgska answer-standard 1.125; Göteborgska answer-dialect 0.875; Skånskan answer-standard 1.0; Skånskan answer-dialect 0.875. Semantic velocity is 0.0 in all conditions. The summary verdict is: dialect prompts do not change accuracy; answer-register condition changes output geometry/consistency. We report the answer-register association descriptively: the paired permutation tests are null, and the Lix/consistency differences are not accompanied by CIs or p-values beyond the consistency CI above.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The ablation pattern is consistent across experiments. Accuracy is flat: Experiment 1 shows 0.9167 for all four registers; Experiment 3 shows no significant accuracy difference between standard and dialect prompts (p = 1.0). The only statistically significant geometry effect is the small cross-register cosine-distance excess (0.0276, p = 0.0008), which remains below the 0.05 pre-registered threshold. Output-register condition is associated with consistency and Lix-like text statistics, even when accuracy is unchanged; this is a descriptive association, not a tested causal effect. Abstention never occurs (0.0 across all Experiment 3 conditions), so the abstention component of H3 is not supported. Kanslisvenska and English bleed remain 0.0 in Experiments 1 and 2, indicating no detectable register-contamination or English-code-switching signal in the measured outputs.

## 6. Discussion & Limitations

The central finding is a null accuracy result with a small geometric footprint. For this model and benchmark, standard and dialectal/informal Swedish are treated as semantically equivalent at the level of correct-answer rate: no dialect condition drops accuracy, and no paired permutation test rejects the standard baseline. The embedding probe detects a statistically significant but small cross-register separation, yet it does not meet the pre-registered 0.05 threshold, so we do not claim semantic drift in the strong sense. The more reliable descriptive association is output-register condition: asking for a specific answer register is associated with consistency and text geometry without changing accuracy.

Limitations are important. The item set is small (12 items in Experiments 1–2; 8 in Experiment 3), so CIs are wide and permutation tests have limited power. Accuracy is near ceiling in Experiment 1 (0.9167), leaving little room for a dialect gap. The geometric effect (p = 0.0008) is also based on n = 12 and should not be over-interpreted. The embedding probe measures cosine geometry, not full semantic equivalence. Register labels are operational rather than sociolinguistically exhaustive; Göteborgska and Skånskan are represented by limited renderings, and informal-spoken is a broad category. Text-level metrics are reported as descriptive means because the summaries provide no bootstrap CIs or tests for them. H3 is only partially testable: the summaries report abstention rates (all 0.0) but no register-drift or tone-collapse rate, so we narrow the claim to abstention only. All models are treated as black-box endpoints; no internal training or architecture claims are made.

## 7. Reproducibility Statement

All reported numbers are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Model calls use `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=450–600, reasoning_effort="low")` against the local endpoint `http://127.0.0.1:8089/v1/chat/completions`. Embeddings use `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (L2-normalized) on Apple Silicon MLX. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; the figure files are not independently verified here, and the underlying values are those in the three summary files. No external or unreported measurements are introduced.