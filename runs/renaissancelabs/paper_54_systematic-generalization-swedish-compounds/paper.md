# Systematic Generalization in a Native Swedish LLM: Novel Compounds, Affixes, and Compositional Binding

**Abstract**
We evaluate whether `hemma-inkling-2-mini-v0.7` (local endpoint, `:8089`) can interpret, generate, and bind Swedish expressions whose parts are familiar but whose internal structure is novel, and whether `naiss-se/sv-embed-saga-v2` (Apple Silicon MLX) recovers their compositional meaning better than bag-of-parts and shuffled-definition controls. Across three pre-registered experiments (32 novel-compound definition-matching prompts; 16 productive-morphology prompts; 12 embedding-based definition-matching items), the paper is **falsified** on its primary criteria: novel-compound accuracy (0.375, 95% CI [0.125, 0.625]) is not distinguishable from 25% chance (CI includes chance; novel vs. implausible p = 1.0; novel vs. random p = 1.0), and generated-definition embeddings are significantly *worse* than bag-of-parts (mean 0.3875 vs. 0.6747; paired diff −0.2873, p = 0.0046) and shuffled-parts (0.6901; diff −0.3026, p = 0.006) controls. Productive-affix classification is reported as an above-chance signal, not a clean success: 0.875 accuracy (95% CI [0.625, 1.0]), significantly above chance (p = 0.0182), but not significantly above novel-ungrammatical controls (p = 0.2406). Novel-compound embeddings themselves do beat bag-of-parts (0.7399 vs. 0.6747; p = 0.0008), descriptively indicating that the embedding model encodes compound-level information, while the LLM’s generated definitions do not match the reference definitions as well as part-based controls.

## 1. Introduction

Systematic generalization — the ability to reuse familiar linguistic parts in novel configurations — is a central test of whether language models have acquired compositional structure rather than surface associations. Swedish is a useful testbed because its productive compounding and suffixation systems generate enormous combinatorial space from a small inventory of familiar morphemes. We ask: can a native Swedish LLM correctly interpret, generate, and embed Swedish expressions whose parts are familiar but whose internal structure is novel, and does its companion embedding model recover their compositional meaning better than a bag-of-parts baseline?

Pre-registered falsification criteria: the paper is falsified if (a) novel-compound/affix accuracy is no better than chance (bootstrap 95% CI includes chance), or (b) embedding-based definition matching does not beat part-based and shuffled controls (paired permutation p ≥ 0.05). Both criteria are triggered, and we report this honestly. The affix result does not rescue the primary falsification claim: it is above chance but fails the pre-registered separation criterion against ungrammatical controls.

## 2. Related Work

Compositional generalization has been studied extensively in English (e.g., novel word/phrase interpretation, systematic generalization benchmarks), with mixed evidence that large models genuinely compose rather than retrieve. Swedish-specific evaluation is sparse; productive morphology and compounding provide a natural probe. Embedding-based definition matching has been used to test whether sentence/word representations encode compositional semantics, with bag-of-parts and shuffled controls as standard baselines. We treat all evaluated models strictly as released black-box endpoints; no internal training details are assumed.

## 3. Experimental Setup & Models

**Models evaluated (as recorded in the result summaries):**
- `hemma-inkling-2-mini-v0.7` — local Swedish LLM endpoint (`:8089`), temperature 0.4, max_tokens 450, via `lab_tools.chat_model`.
- `naiss-se/sv-embed-saga-v2` — Swedish sentence embedding model, run on Apple Silicon MLX via `lab_tools.embed` (no LLM calls).

**Experiment 1 — Novel compound definition matching (N=32).** 4-way Swedish multiple choice (“Vad betyder ordet ‘<compound>’?”), with the draft reporting options shuffled per item and correct-option position randomized. Conditions: 16 novel compounds, 8 seen compounds (positive control), 4 implausible compounds (negative control), 4 random strings (floor control). Chance = 0.25. Metrics: per-condition accuracy, bootstrap 95% CI (`lab_tools.bootstrap_ci`), paired permutation tests (`lab_tools.paired_permutation_p`).

**Experiment 2 — Productive morphology (N=16).** 4-way multiple choice on novel base+affix forms (productive suffixes, unseen pairings) vs. novel ungrammatical forms vs. seen forms. Chance = 0.25. Metrics: per-condition accuracy, bootstrap CI, paired permutation vs. ungrammatical and vs. chance.

**Experiment 3 — Embedding-based definition matching (N=12).** For 12 novel compounds, we compare cosine similarity between (a) the generated definition’s embedding and the reference definition, (b) the bag-of-parts embedding and the reference, (c) shuffled-parts embedding and the reference, and (d) the compound’s own embedding and the reference. Also reported: multiple-choice accuracy of generated definitions (0.0), and semantic velocity/efficiency/curvature of generated definitions. The summaries do not report whether Experiment 3 MC options were shuffled or position-randomized; this is not assumed.

## 4. Main Results

**Experiment 1 (novel compounds).** Novel accuracy 0.375 (95% CI [0.125, 0.625]); seen 0.625 ([0.25, 1.0]); implausible 0.25 ([0.0, 0.75]); random 0.25 ([0.0, 0.75]). Novel vs. implausible: diff 0.125, p = 1.0. Novel vs. random: diff 0.125, p = 1.0. Novel vs. seen: diff −0.25, p = 0.3905. `novel_ci_includes_chance` = true.

| Condition | n | Accuracy | 95% CI |
|---|---|---|---|
| Novel | 16 | 0.375 | [0.125, 0.625] |
| Seen | 8 | 0.625 | [0.25, 1.0] |
| Implausible | 4 | 0.25 | [0.0, 0.75] |
| Random | 4 | 0.25 | [0.0, 0.75] |

**Experiment 2 (productive morphology).** Novel productive 0.875 (95% CI [0.625, 1.0]); novel ungrammatical 0.25 ([0.0, 0.75]); seen 1.0 ([1.0, 1.0]). Paired permutation novel-productive vs. ungrammatical: p = 0.2406. Novel-productive vs. chance: p = 0.0182. `novel_ci_includes_chance` = false.

| Condition | n | Accuracy | 95% CI |
|---|---|---|---|
| Novel productive | 8 | 0.875 | [0.625, 1.0] |
| Novel ungrammatical | 4 | 0.25 | [0.0, 0.75] |
| Seen | 4 | 1.0 | [1.0, 1.0] |

**Experiment 3 (embeddings).** MC accuracy of generated definitions: 0.0 (CI [0.0, 0.0]), p vs. chance = 0.0008. Embedding similarities to reference definition: generated 0.3875 ([0.2519, 0.536]); bag-of-parts 0.6747 ([0.6602, 0.6888]); shuffled parts 0.6901 ([0.661, 0.7203]); compound itself 0.7399 ([0.7298, 0.7507]). Paired diffs: gen vs. bag −0.2873 (p = 0.0046); gen vs. shuffled −0.3026 (p = 0.006); compound vs. bag +0.0652 (p = 0.0008). Mean semantic velocity/efficiency/curvature of generated definitions: 0.1224 / 0.2727 / 0.0943. All 12 MC items had `chosen: null` (no parseable answer).

| Similarity target | Mean | 95% CI |
|---|---|---|
| Generated def vs. ref | 0.3875 | [0.2519, 0.536] |
| Bag-of-parts vs. ref | 0.6747 | [0.6602, 0.6888] |
| Shuffled parts vs. ref | 0.6901 | [0.661, 0.7203] |
| Compound vs. ref | 0.7399 | [0.7298, 0.7507] |

![Figure 1](figures/fig1_main_results.png)

## 5. Ablation & Analysis

The affix result is the strongest signal, but it is not a clean success: novel productive forms are classified above chance (p = 0.0182), while the separation from novel-ungrammatical controls is not significant (p = 0.2406). A productive-suffix interpretation is therefore a hypothesis, not a finding; the data are also consistent with surface-cue exploitation (e.g., suffix presence) rather than genuine semantic role assignment. The seen-form ceiling (1.0) and novel-compound floor (0.375, CI includes chance) bracket the difficulty gap.

Experiment 3 is the most informative negative result. The compound’s own embedding (0.7399) beats bag-of-parts (p = 0.0008), descriptively indicating that `sv-embed-saga-v2` encodes compound-level compositional information. But the LLM’s *generated* definitions are far worse than bag-of-parts and shuffled controls (p = 0.0046 and p = 0.006 respectively), and MC accuracy is 0.0 with all items unparseable (`chosen: null`). This is a correlational/descriptive pattern between generated definitions and reference definitions; it does not establish that the generation pipeline is the sole cause of the MC failure.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

The paper is falsified on both pre-registered criteria: (a) novel-compound accuracy is not better than chance (CI [0.125, 0.625] includes 0.25; p = 1.0 vs. implausible and random), and (b) generated-definition matching does not beat part-based and shuffled controls (it is significantly worse). The affix result is above chance but fails to separate from ungrammatical controls, so it is not a clean success. Limitations: small samples (n = 4–16 per condition), single model, single embedding model, temperature 0.4, and MC items unparseable in Experiment 3 (chosen = null). The n = 4 implausible/random/ungrammatical/seen controls have wide CIs (e.g., [0.0, 0.75]); p = 1.0 should not be interpreted as evidence of equivalence. These are black-box endpoints; no internal training details are assumed. Null results here are informative: compositional interpretation and generation in Swedish remain unreliable even when the embedding model encodes the compound form.

**Uncertainty and multiplicity.** The summaries report marginal bootstrap CIs and paired-permutation p-values, but do not report bootstrap CIs for the paired differences (−0.2873, −0.3026, +0.0652) or for the Experiment 1/2 paired contrasts. Accordingly, paired-diff effect sizes are reported as point estimates only. No multiple-comparison correction is reported in the summaries; with roughly eight paired permutation tests across the three experiments, p = 0.0008 and p = 0.0182 should be treated as nominal, not definitive.

**Experiment 3 parse failure.** All 12 MC items have `chosen: null`; the 0.0 accuracy and p = 0.0008 vs. chance reflect “no parseable answers,” not necessarily wrong answers. A robust re-score cannot be performed from the summaries because raw outputs are not included; we therefore do not report a corrected MC accuracy.

**Descriptive-only metrics.** Semantic velocity/efficiency/curvature (0.1224 / 0.2727 / 0.0943) are reported as descriptive means with no comparison condition or CI and are not tied to any decision.

## 7. Reproducibility Statement

All numbers above are reported verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Models: `hemma-inkling-2-mini-v0.7` (local `:8089`, temperature 0.4, max_tokens 450) and `naiss-se/sv-embed-saga-v2` (Apple Silicon MLX). Prompts, conditions, and metrics are as specified in the proposal; bootstrap CIs via `lab_tools.bootstrap_ci`; paired permutation tests via `lab_tools.paired_permutation_p`. The summaries do not record seeds, exact bootstrap resample counts, exact permutation counts, prompt text, per-item raw outputs, or whether Experiment 3 MC options were shuffled/position-randomized; these are not invented here. Figures referenced: `figures/fig1_main_results.png`, `figures/fig2_ablation.png`; captions are limited to JSON-reported values and the image files were not independently re-rendered here.

### Experiment 3 per-item MC details (from JSON)

| Item | Compound | Chosen | Correct |
|---|---|---|---|
| 0 | fiskkaffe | null | 1 |
| 1 | molnsocker | null | 0 |
| 2 | vindbröd | null | 0 |
| 3 | stjärnsalt | null | 1 |
| 4 | fjällsmör | null | 1 |
| 5 | havskaffe | null | 3 |
| 6 | skogssalt | null | 1 |
| 7 | vindsocker | null | 3 |
| 8 | molnbröd | null | 1 |
| 9 | stjärnsmör | null | 0 |
| 10 | fjällkaffe | null | 0 |
| 11 | havssalt | null | 0 |