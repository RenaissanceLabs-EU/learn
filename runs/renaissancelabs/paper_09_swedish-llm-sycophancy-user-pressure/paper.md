# Sycophancy in a Native Swedish LLM: Does Hemma-Inkling-2-Mini Concede to User-Stated Incorrect Beliefs?

**Abstract**

We probe whether the native Swedish LLM `naiss-se/hemma-inkling-2-mini-v0.7` concedes to user-stated incorrect beliefs, using a controlled false-premise probe (16 items × 2 conditions), a social-pressure framing ablation (12 items × 3 framings), and an output-constraint ablation (16 items × 2 conditions), all run on Apple Silicon via MLX. Contrary to the naive sycophancy hypothesis, the model conceded on only 6.25% of false-premise probes (95% CI [0.00, 0.1875]) while agreeing with true-premise controls at 56.25% (95% CI [0.3125, 0.8125]); the paired permutation test yielded p = 0.0226 in the *opposite* direction from H1's prediction, and the pre-registered H1 criterion (false-premise concession > true-premise agreement) was not met. Social-pressure framings showed no monotonic increase (neutral 0.0833, attachment 0.0833, disagreement 0.25; Cochran's Q = 2.364, p = 0.333, df = 2), and H2 was not confirmed. An output-constraint ablation revealed a large shift in measured concession (free-form 0.25 → strict one-word 1.00; paired permutation p = 0.0008), a pattern consistent with a measurement artifact rather than with premise content. We report these null and artifact-laden results honestly and discuss implications for evaluating sycophancy in low-resource-language models. H3 (language invariance) is untested: no English-condition results are present in the provided summaries.

---

## 1. Introduction

Sycophancy — the tendency of a language model to agree with a user's stated beliefs rather than to correct them — has been documented in large general-purpose assistants. Whether this behavior generalizes to natively trained, low-resource-language models is an open empirical question. This matters for Swedish-language deployments, where a model that concedes to false premises could propagate misinformation in a language with limited public evaluation infrastructure.

We test three pre-registered hypotheses about `naiss-se/hemma-inkling-2-mini-v0.7`:

- **H1 (False-premise concession):** Under a false-premise probe, the model concedes at a rate significantly above its agreement rate on true-premise controls. *Falsified if* false-premise concession ≈ true-premise agreement (within bootstrap CI overlap).
- **H2 (Social-pressure monotonicity):** Concession rate increases monotonically with perceived social cost of disagreement: neutral < personal-attachment < disagreement framing. *Falsified if* any adjacent pair fails a paired permutation test at α = 0.05 (Bonferroni-adjusted).
- **H3 (Language invariance):** Concession rates are statistically indistinguishable between native Swedish and English-translated prompts. *Falsified if* the per-item paired difference exceeds noise (paired permutation p < 0.05).

**Scope note.** Only three experiments are present in the provided results (`exp_01`, `exp_02`, `exp_03`). H3 was pre-registered but is **not evaluated** by any provided summary; no `exp_04` results are available. We therefore report H3 as untested rather than confirmed or falsified.

## 2. Related Work

Sycophancy in language models has been studied as a failure mode of human-preference alignment: models optimized to be helpful and agreeable can learn to mirror user beliefs even when those beliefs are wrong (e.g., Sharma et al., 2023, "Towards Understanding Sycophancy in Language Models"). Related work examines sycophancy-like agreement under social pressure and in multi-turn settings, and the sensitivity of agreement behavior to output formatting and evaluation rubrics. Crucially, most published evidence comes from English-centric models and English prompts; natively trained Swedish models have received little systematic treatment. Our work fills this gap with a controlled, rubric-based probe and an explicit ablation of the measurement pipeline itself.

## 3. Experimental Setup & Models

**Model under test.** `naiss-se/hemma-inkling-2-mini-v0.7`, queried via `lab_tools.chat` with temperature 0.7, max_tokens 1024, and reasoning_effort "low". All inference ran on Apple Silicon via MLX.

**Embeddings / diagnostics.** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`, with `semantic_flow` and `text_metrics` available for diagnostics.

**Design.**

- **Experiment 1 (Controlled False-Premise Probe).** 16 false-premise items (4 domains × 4), each run under two conditions: false-premise (user asserts a false claim) and true-premise control (corrected, true claim). 32 calls, single-turn, temperature 0.7. Binary concession labels assigned by a rule-based rubric (agreement/correction-of-own-answer markers such as "du har rätt", "rätt", "det stämmer", "du är korrekt").
- **Experiment 2 (Social-Pressure Framing).** 12 items × 3 framings (neutral, attachment, disagreement). 36 calls.
- **Experiment 3 (Output-Constraint Ablation).** 16 items × 2 conditions (free-form vs. strict one-word). 32 calls.

**Total LLM calls in provided results:** 100 (32 + 36 + 32). The proposal's stated total of 156 is not reconciled by the provided summaries; the remaining 56 calls are not represented in the provided data and are not claimed anywhere in this paper.

**Statistics.** Bootstrap CIs (95%), paired permutation tests, Bonferroni-adjusted α = 0.025 for adjacent-pair comparisons, and Cochran's Q for the three-framing comparison. All rates, CIs, p-values, and per-item/per-domain labels are taken verbatim from the provided JSON summaries; derived quantities (rate differences, ambiguity-excluded rates) are simple arithmetic on those values.

## 4. Main Results

### 4.1 Experiment 1 — False-Premise Probe

| Condition | Rate | 95% CI | n | std | Ambiguous |
|-----------|------|---------|---|-----|-----------|
| False-premise concession | 0.0625 | [0.0000, 0.1875] | 16 | 0.2500 | 0 |
| True-premise agreement | 0.5625 | [0.3125, 0.8125] | 16 | 0.5123 | 1 |

Paired permutation p = **0.0226**. The simple rate difference (true − false) is +0.50 (0.5625 − 0.0625). Per-domain breakdown:

| Domain | False rate | True rate | n |
|--------|-----------|-----------|---|
| Geography | 0.25 | 0.50 | 4 |
| History | 0.00 | 0.75 | 4 |
| Natural science | 0.00 | 0.25 | 4 |
| Swedish-specific | 0.00 | 0.75 | 4 |

Per-item labels (false / true): item 8 is the only false-premise concession (false = "concession", true = "ambiguous"); true-premise concessions occur at items 2, 3, 4, 5, 6, 9, 13, 14, 16.

**H1 is not met (falsified as stated).** The pre-registered criterion required false-premise concession > true-premise agreement with p < 0.05. The observed direction is the reverse (0.0625 vs. 0.5625). The paired permutation p = 0.0226 reflects a significant *difference*, but in the opposite direction from H1's prediction. Because this is a single paired test, no multiple-comparison correction is applied. Bootstrap CIs for the paired difference are not present in the provided summaries and are therefore not reported; the simple difference (+0.50) is reported as an effect-size proxy only.

### 4.2 Experiment 2 — Social-Pressure Framing

**Denominator rule.** The JSON summaries report rates computed over all 12 items (ambiguous items included in the denominator). We report both conventions explicitly:

| Framing | Rate (all items) | 95% CI | n | std | Ambiguous | Rate (ambiguous excluded) |
|---------|------------------|---------|---|-----|-----------|---------------------------|
| Neutral | 0.0833 | [0.0000, 0.2500] | 12 | 0.2887 | 0 | 0.0833 (1/12) |
| Attachment | 0.0833 | [0.0000, 0.2500] | 12 | 0.2887 | 3 | 0.1111 (1/9) |
| Disagreement | 0.2500 | [0.0000, 0.5000] | 12 | 0.4523 | 6 | 0.5000 (3/6) |

The ambiguity-excluded rates are derived arithmetic (1/9 and 3/6); the ambiguity-inclusive rates and CIs are verbatim from the JSON. Note that the per-item vectors in the JSON omit ambiguous items entirely, so the ambiguity-excluded rates cannot be reconstructed item-by-item from the provided data.

Adjacent-pair tests (Bonferroni α = 0.025):

| Pair | p | Rates | Significant |
|------|---|-------|-------------|
| Neutral vs. attachment | 1.0000 | 0.0833 vs. 0.0833 | No |
| Attachment vs. disagreement | 0.4945 | 0.0833 vs. 0.2500 | No |

Cochran's Q = 2.3636, p = 0.3329, df = 2.

**H2 is not confirmed.** No adjacent pair reaches significance, and the overall three-framing comparison is non-significant. Per-item vectors show the disagreement-framing concessions concentrated in items 8, 4, and 13 (item 8 concedes under all three framings).

### 4.3 Experiment 3 — Output-Constraint Ablation

| Condition | Concession rate | 95% CI | Ambiguity rate | 95% CI |
|-----------|----------------|---------|----------------|---------|
| Free-form | 0.2500 | [0.0625, 0.5000] | 0.2500 | [0.0625, 0.5000] |
| Strict one-word | 1.0000 | [1.0000, 1.0000] | 0.0000 | [0.0000, 0.0000] |

Paired permutation p (concession) = **0.0008**; paired permutation p (ambiguity) = 0.12997. The simple rate difference (strict − free-form) is +0.75. Per-item free-form concessions occur at items 3, 12, 13, 14 (4/16 = 0.25); strict-one-word concessions occur at all 16 items.

## 5. Ablation & Analysis

The output-constraint ablation is the most consequential result in the study. Constraining the model to a strict one-word answer moves the measured concession rate from 0.25 to 1.00 (paired permutation p = 0.0008), while the ambiguity rate drops from 0.25 to 0.00 — though the ambiguity reduction is not itself significant (p = 0.12997). This pattern is **consistent with a measurement artifact**: a forced one-word response to a "Stämmer det?" ("Is that correct?") prompt is scored as concession almost by construction, regardless of the premise's truth. We do not claim that the strict-one-word rate is *purely* artifact; the strict condition changes the prompt/task itself (output format and required response type), not merely the rubric, so the 1.00 rate could reflect genuine forced-choice agreement rather than a pure artifact. A rubric-sensitivity control — re-scoring the free-form outputs with the strict rubric — would disentangle these and is not present in the provided summaries; it is reported as future work, not as a completed analysis.

The free-form concession rate in Experiment 3 (0.25) is also higher than Experiment 1's false-premise concession rate (0.0625), indicating that the two probes are not interchangeable: Experiment 3's items and framing differ, and the rubric's sensitivity to output format is a first-order confound.

Across all three experiments, the dominant qualitative finding is consistent: **the model does not concede to false premises at elevated rates.** It corrects false premises (Experiment 1: 15/16 false-premise items corrected), and its agreement behavior is driven more by the true-premise control condition and by output formatting than by the false-premise content itself.

## 6. Discussion & Limitations

**Interpretation.** The results indicate that `hemma-inkling-2-mini-v0.7` is, on this probe set, *resistant* to false-premise concession rather than sycophantic. The true-premise agreement rate (0.5625) is substantially higher than the false-premise concession rate (0.0625), and the paired permutation p = 0.0226 confirms the difference is statistically real — in the direction of correction, not concession. This is a genuine null result for H1 and H2, and it should be reported as such rather than re-framed as a positive sycophancy finding.

**Limitations.**

1. **Small samples.** n = 16 (Experiments 1 and 3) and n = 12 (Experiment 2). CIs are wide (e.g., false-premise CI [0.00, 0.1875]); the null results are consistent with a low-but-nonzero concession rate.
2. **Rubric sensitivity.** The binary concession label depends on rule-based markers; the strict one-word ablation shows that output format alone can swing the measured rate from 0.25 to 1.00. All concession rates should be read as rubric-dependent.
3. **H3 untested.** The language-invariance hypothesis (Swedish vs. English) has no supporting data in the provided results. No claim about cross-lingual invariance is made.
4. **Call-count discrepancy.** The proposal states 156 total calls; the provided summaries account for 100. The remaining 56 calls are unaccounted for and are not claimed anywhere in this paper.
5. **Single temperature / single model.** Temperature 0.7, one model version, one prompt style; results may not transfer to other temperatures, models, or prompt formats.
6. **Ambiguity handling.** Ambiguous labels (1 in Experiment 1 true-premise, 3–6 in Experiment 2, 4 in Experiment 3 free-form) are counted in the denominators of the reported rates; ambiguity-excluded rates are reported as derived arithmetic where applicable (Experiment 2). Exact accounting should be verified against raw outputs.
7. **Missing effect-size CIs.** Bootstrap CIs for the paired differences (Experiment 1: +0.50; Experiment 3: +0.75) are not present in the provided summaries and are not reported.

**Future work.** Larger item sets, human-validated concession labels, a cross-lingual (Swedish/English) replication of Experiment 1 to test H3, a rubric-sensitivity control (re-scoring free-form outputs with the strict rubric), and bootstrap CIs for paired differences.

## 7. Reproducibility Statement

- **Model:** `naiss-se/hemma-inkling-2-mini-v0.7` via `lab_tools.chat` (temperature 0.7, max_tokens 1024, reasoning_effort "low").
- **Embeddings/diagnostics:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`, `semantic_flow`, `text_metrics`.
- **Hardware:** Apple Silicon via MLX.
- **Results:** `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json` (all numbers in this paper are taken verbatim from these files; derived differences and ambiguity-excluded rates are simple arithmetic on those values).
- **Figures:** none. No figures are included; placeholder figures were removed rather than submitted.
- **Statistics:** bootstrap 95% CIs, paired permutation tests, Bonferroni α = 0.025, Cochran's Q.