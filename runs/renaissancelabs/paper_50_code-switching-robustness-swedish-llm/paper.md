# Code-Switching Robustness in a Native Swedish LLM: Understanding and Embedding Geometry Under Embedded-English Density

## Abstract

We evaluate controlled code-switching in Swedish using `hemma-inkling-2-mini-v0.7` for understanding-adjacent behavior and `naiss-se/sv-embed-saga-v2` for embedding geometry, with Swedish text mechanically mixed with English/loanword-like tokens at densities 0.0, 0.1, 0.25, and 0.5. The understanding experiment reported by `exp_01_summary.json` is flat: accuracy is 0.5 at every density, with 95% bootstrap CIs [0.25, 0.75], paired 0%-vs-50% difference 0.0 (p = 1.0), and paired 0%-vs-25% difference 0.0 (p = 1.0). In contrast, the targeted ablation in `exp_03_summary.json` shows a strong density-dependent drop: accuracy falls from 0.75 at 0.0 to 0.4167 at 0.25 and 0.1667 at 0.5, with paired 0%-vs-50% accuracy difference 0.5833 (p = 0.0154). Embedding geometry is clearly affected: mean cosine similarity to pure-Swedish originals falls from 1.0 at 0.0 to 0.9518 at 0.1, 0.73 at 0.25, and 0.5996 at 0.5; the paired 0%-vs-50% cosine difference is 0.4004 (p = 0.0002). English-neighbor fraction rises from 0.425 to 0.5125 across 0.0 to 0.5, but the density-vs-English-neighbor-fraction trend is only marginal (rho = 0.9487, p = 0.0513), and silhouette is not density-sensitive (rho = 0.4, p = 0.6). No generation-language, compliance, or self-consistency metrics are reported in the summaries, so generation behavior is not testable from the provided results.

## 1. Introduction

Code-switching is a routine feature of multilingual communication: speakers mix languages or loanwords within a single utterance. For a native Swedish language model, the central robustness question is whether Swedish understanding degrades when English-like tokens are embedded into Swedish text, and whether Swedish embeddings remain geometrically close to pure Swedish under the same perturbation.

This paper tests two falsifiable hypotheses:

- **H1 — understanding:** accuracy decreases with embedded-English density.
- **H2 — embedding geometry:** code-switched Swedish becomes less similar to pure Swedish, more English-like in nearest-neighbor composition, and less cluster-separated as density increases.

Generation behavior (H3) is explicitly out of scope: no generation-language, compliance, or self-consistency metrics exist in any summary, so no generation claim is made.

The provided summaries support H2 for cosine similarity, provide mixed evidence for H1, and do not provide the measurements needed for any generation hypothesis.

## 2. Related Work

Prior work on multilingual and code-switched language modeling has shown that mixed-language inputs can stress lexical, syntactic, and semantic representations, and that embedding spaces can separate by language, script, or register. The present study is narrower and more controlled: it uses deterministic density levels rather than naturally occurring code-switching, and it separates understanding accuracy, calibration, latency, and embedding geometry. Unlike broad multilingual benchmarks, the reported experiments isolate the effect of embedded-English density while holding the Swedish task content fixed.

A key limitation is that the two understanding-style summaries are not identical in design: `exp_01_summary.json` reports flat accuracy across four densities, whereas `exp_03_summary.json` reports a strong density gradient over three densities. We therefore treat them as complementary rather than interchangeable, and reconcile the designs in Section 3.

## 3. Experimental Setup & Models

**Models evaluated**

- Chat/understanding model: `hemma-inkling-2-mini-v0.7`
- Embedding model: `naiss-se/sv-embed-saga-v2`, evaluated on Apple Silicon MLX

**Experiment 1 — controlled code-switching injection, understanding**

`exp_01_summary.json` reports `n_items = 12`, densities `[0.0, 0.1, 0.25, 0.5]`, and per-density accuracy, confidence, ECE, and latency. The design replaces Swedish content words with English/loanword-like equivalents at increasing densities while keeping the task content fixed.

**Experiment 2 — embedding drift**

`exp_02_summary.json` reports `n_sentences = 16`, `n_embeddings = 64`, densities `[0.0, 0.1, 0.25, 0.5]`, mean cosine similarity to pure-Swedish originals, English-neighbor fraction, silhouette, paired permutation testing, Spearman correlations, and cluster separation.

**Experiment 3 — targeted ablation**

`exp_03_summary.json` reports `n_items = 12`, densities `[0.0, 0.25, 0.5]`, accuracy, confidence, latency, ECE, paired differences, embedding cosine similarity between pure and code-switched text, and `n_llm_calls = 36`.

**Design reconciliation (Exp 1 vs Exp 3)**

| Aspect | Exp 1 (`exp_01_summary.json`) | Exp 3 (`exp_03_summary.json`) |
|---|---|---|
| n_items | 12 | 12 |
| Densities | 0.0, 0.1, 0.25, 0.5 | 0.0, 0.25, 0.5 |
| Accuracy profile | Flat (0.5 at all densities) | Monotonic decline (0.75 → 0.4167 → 0.1667) |
| Paired 0.0 vs 0.5 | diff 0.0, p = 1.0 | diff 0.5833, p = 0.0154 |
| Paired 0.0 vs 0.25 | diff 0.0, p = 1.0 | p = 0.1316 |
| Spearman density vs accuracy | rho = 1.0 (reported; see §4.1) | not reported |
| Extra metrics | none beyond accuracy/confidence/ECE/latency | embedding cosine pure-vs-CS, semantic-flow velocity |

The two designs differ in density grid, task/prompt configuration, and reported metrics; they are not interchangeable. Exp 1 is best read as a null result for that particular configuration, while Exp 3 is the stronger evidence for H1.

## 4. Main Results

### 4.1 Experiment 1: understanding accuracy is flat

| Density | n | Mean accuracy | CI low | CI high | ECE | Mean confidence | Mean latency (s) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 12 | 0.5 | 0.25 | 0.75 | 0.4617 | 96.1667 | 6.6464 |
| 0.1 | 12 | 0.5 | 0.25 | 0.75 | 0.4517 | 95.1667 | 7.1288 |
| 0.25 | 12 | 0.5 | 0.25 | 0.75 | 0.4417 | 94.1667 | 8.0975 |
| 0.5 | 12 | 0.5 | 0.25 | 0.75 | 0.4292 | 92.9167 | 8.2364 |

Paired comparisons: 0.0 vs 0.5 difference = 0.0, p = 1.0; 0.0 vs 0.25 difference = 0.0, p = 1.0. The reported Spearman correlation between density and accuracy is rho = 1.0, which is mathematically inconsistent with a flat accuracy profile (density-vs-accuracy correlation is undefined/zero for constant accuracy) and is treated as a buggy/unreliable reported value; it is dropped from the results table and not used in any conclusion.

**Units.** Mean confidence values (e.g., 96.1667, 92.9167) are reported in the summaries on an apparent percentage-like scale; the JSON does not state units explicitly. ECE values (0.4617, 0.4517, 0.4417, 0.4292) are reported on an apparent 0–1 scale. Latency is in seconds.

**Paired-difference CIs.** The summaries report paired differences and p-values but no bootstrap CIs for the paired differences; no paired-difference intervals are reported here because none exist in the source data.

![Figure 1](figures/fig1_main_results.png)

### 4.2 Experiment 2: embedding geometry degrades with density

| Density | n | Mean cosine sim | CI low | CI high | Std | Mean EN-neighbor frac | Mean silhouette |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 16 | 1.0 | 1.0 | 1.0 | 0.0 | 0.425 | 0.0762 |
| 0.1 | 16 | 0.9518 | 0.8972 | 1.0 | 0.1075 | 0.425 | 0.0822 |
| 0.25 | 16 | 0.73 | 0.682 | 0.77 | 0.094 | 0.4625 | 0.0612 |
| 0.5 | 16 | 0.5996 | 0.566 | 0.6377 | 0.0756 | 0.5125 | 0.0913 |

Paired permutation test, 0.0 vs 0.5 cosine: mean 0.0 = 1.0, mean 0.5 = 0.5996, diff = 0.4004, p = 0.0002.

Spearman correlations: density vs cosine similarity rho = -1.0, p < 0.001 (the JSON reports a literal p = 0.0, which is not a valid reported value; we report p < 0.001 and note that the 4-point sample makes this fragile); density vs English-neighbor fraction rho = 0.9487, p = 0.0513; density vs silhouette rho = 0.4, p = 0.6.

Cluster separation: Swedish cluster id = 0, centroid distance = 0.732, mean silhouette = 0.0777.

**Multiple-comparison correction.** Across the three Spearman tests in Exp 2, Bonferroni-corrected p-values are 0.0006 (cosine), 0.1539 (EN-neighbor fraction), and 1.0 (silhouette). The EN-neighbor-fraction trend is therefore not significant after correction.

**Paired-difference CIs.** The paired cosine difference (0.4004) is reported with a p-value only; no bootstrap CI for the paired difference is present in the JSON and none is fabricated here.

### 4.3 Experiment 3: targeted ablation shows a strong accuracy gradient

| Density | n | Mean accuracy | CI low | CI high | Std | Mean confidence | Mean latency (s) | ECE |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 12 | 0.75 | 0.5 | 1.0 | 0.4523 | 97.3 | 5.8978 | 0.073 |
| 0.25 | 12 | 0.4167 | 0.1667 | 0.6667 | 0.5149 | 76.0 | 6.5236 | 0.135 |
| 0.5 | 12 | 0.1667 | 0.0 | 0.4167 | 0.3892 | 57.5 | 7.1814 | 0.2417 |

Paired 0.0 vs 0.5: accuracy difference = 0.5833, p = 0.0154; confidence difference = 39.8, p = 0.121. Paired 0.0 vs 0.25 accuracy: p = 0.1316. Pure-vs-code-switched cosine similarity at 0.0 vs 0.5: mean = 0.5969, CI [0.4574, 0.7451], std = 0.2695, min = 0.2165, max = 1.0. Semantic-flow velocity: pure mean = 0.0, code-switched mean = 0.0.

**Multiple-comparison correction.** Across the three paired tests in Exp 3, Bonferroni-corrected p-values are 0.0462 (accuracy 0.0 vs 0.5), 0.363 (confidence 0.0 vs 0.5), and 0.3948 (accuracy 0.0 vs 0.25). The accuracy drop remains significant after correction; the confidence difference does not.

**Paired-difference CIs.** No bootstrap CIs for the paired accuracy (0.5833) or confidence (39.8) differences are present in the JSON; none are reported here.

## 5. Ablation & Analysis

The two understanding-style summaries diverge sharply. Experiment 1 reports no accuracy loss across 0.0, 0.1, 0.25, and 0.5, with identical CIs and p = 1.0. Experiment 3 reports a monotonic decline from 0.75 to 0.4167 to 0.1667, with a significant 0.0-vs-0.5 drop (p = 0.0154; Bonferroni-corrected p = 0.0462). This is not evidence that code-switching has no effect; rather, it shows that the reported understanding result is highly design-sensitive. The targeted ablation is the stronger evidence for H1, while Experiment 1 is best read as a null result for that particular task/prompt configuration.

Embedding geometry is the most consistent signal. Cosine similarity to pure Swedish drops monotonically and significantly, and the Spearman correlation is rho = -1.0 (p < 0.001, fragile on a 4-point sample). English-neighbor fraction also rises, but only marginally (rho = 0.9487, p = 0.0513; Bonferroni-corrected p = 0.1539), so it should not be called significant. Silhouette does not show a reliable density trend (rho = 0.4, p = 0.6), so the “reduced cluster separation” component of H2 is not cleanly supported.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

**H1:** Not supported by Experiment 1, but supported by Experiment 3. The flat Experiment 1 result (accuracy 0.5 at all densities, p = 1.0) should not be generalized to all Swedish understanding tasks. The targeted ablation’s significant 0.0-vs-0.5 drop (0.5833, p = 0.0154; corrected p = 0.0462) is the more informative evidence. Under this controlled injection, accuracy degrades in the targeted ablation; Exp 1 contradicts a universal causal reading, so we phrase effects as “under this injection” rather than as general causal claims.

**H2:** Supported for cosine similarity (paired diff 0.4004, p = 0.0002) and directionally supported for English-neighbor fraction (rises 0.425 → 0.5125; rho = 0.9487, p = 0.0513, not significant after correction); **not supported** for silhouette/cluster separation (rho = 0.4, p = 0.6; centroid distance 0.732, mean silhouette 0.0777, not density-sensitive).

**H3:** Removed. No English-token fraction of generated output, constraint-satisfaction rate, or paraphrase self-consistency is reported in any summary. We make no generation claim.

**Limitations:** Small samples (12 items in understanding experiments; 16 sentences / 64 embeddings in the embedding experiment); two different understanding-style designs (Exp 1 vs Exp 3) that are not interchangeable; no natural-code-switching validation (all perturbations are mechanical density injections, not naturally occurring code-switching); no calibration of confidence beyond ECE; no latency/ECE interpretation beyond reporting; no paired-difference bootstrap CIs in the source data; no generation metrics; and a counterintuitive reported Spearman rho = 1.0 for flat accuracy in Experiment 1 (treated as buggy). The embedding result uses 64 embeddings and should be interpreted as a controlled geometry probe, not a broad semantic-equivalence benchmark.

**Follow-ups:** (i) natural-code-switching validation on real Swedish-English corpora; (ii) generation-language, compliance, and self-consistency metrics for a proper H3; (iii) bootstrap CIs for paired differences; (iv) larger-n understanding and embedding studies.

## 7. Reproducibility Statement

All quantitative claims in this paper are drawn verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Models: `hemma-inkling-2-mini-v0.7` and `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; they are not independently verified here and are assumed to be generated from the JSONs, but no generation commands or seeds are provided in the summaries, so exact reproduction commands and seeds cannot be stated. No additional numeric values are introduced beyond the provided summaries (Bonferroni-corrected p-values are simple arithmetic on reported p-values and are labeled as such).