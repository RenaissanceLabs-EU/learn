# Drifting Meaning: Iterative Paraphrase Degradation of Swedish Text and Weak, Statistically Inconclusive Self-Assessment

**Abstract.** We study whether a Swedish instruction-tuned LLM degrades the meaning of Swedish prose under iterative self-mediated paraphrase, and whether the model's own self-reported drift tracks embedding-measured drift. Using `naiss-se/hemma-gemma-4-12b-v0.8-flow` (greedy decoding) with `naiss-se/sv-embed-saga-v2` (L2-normalized cosine similarity, Apple Silicon MLX), we paraphrase 12 frozen Swedish passages (4 formal *myndighet*, 4 journalistic, 4 informal; short/long tiers) over 5 rounds (60 calls). Mean drift is essentially flat across rounds (round 1: 0.0458 [0.0273, 0.0731]; round 5: 0.0438 [0.0299, 0.0592]), and the paired round-1 vs. round-5 permutation test is null (p = 0.9874). Self-reported drift correlates only weakly with embedding-measured drift (Spearman ρ = 0.2004, 95% CI [−0.077, 0.4679], n = 60), and the model systematically under-rates drift (per-round self-ratings 0.1667–0.4167 vs. binned mean scaled drift 0.2761–0.3912). A third experiment testing an explicit meaning-preservation instruction is reported as inconclusive: its primary metric returned zero valid observations (NaN), so no instruction effect can be claimed. Human meaning-preservation annotation was not available in this environment; human-anchored correlations are reported as null, not fabricated.

---

## 1. Introduction

Iterative model-mediated paraphrase — feeding a model's own output back into it as input — is a common pipeline pattern in summarization, style transfer, and data augmentation. A natural worry is that meaning drifts monotonically across rounds, and that the model, asked to judge its own outputs, is poorly calibrated to that drift. This paper asks two questions: (i) how much does Swedish prose drift semantically under five rounds of iterative paraphrase, and (ii) does the model's self-reported drift correlate with embedding-measured drift and with human meaning-preservation judgments?

We pre-registered three falsifiable hypotheses:

- **H1 (drift):** Meaning-preserving paraphrase degrades monotonically — cosine similarity to the original decreases across rounds, with the largest drop in the informal register. *Falsified if* the bootstrap 95% CI for (round-1 − round-5 similarity) per register includes 0, or the round-5 similarity is not significantly lower than round-1 (paired permutation p ≥ 0.05).
- **H2 (self-assessment):** Self-reported drift (0–5) correlates weakly with embedding-measured drift and with human meaning-preservation judgments. *Falsified if* Spearman ρ ≥ 0.7 with bootstrap CIs excluding 0.
- **H3 (instruction):** An explicit meaning-preservation instruction reduces round-5 drift vs. no instruction; re-injecting the original passage further reduces drift. *Falsified if* paired permutation tests show no significant difference between conditions at p < 0.05.

The headline result is a **null drift result with a real calibration failure**: the text does not drift much (mean similarity ≈ 0.95 throughout), yet the model's self-ratings are systematically far below the measured drift, and the instruction-condition experiment did not produce usable measurements. We report all three experiments, including the failed one, because the failure mode is itself informative. We deliberately avoid causal language: the evidence supports a *weak, statistically inconclusive* correlation between self-ratings and embedding drift, not a demonstrated "blindness" mechanism, and the instruction-effect claim is explicitly untested.

## 2. Related Work

This study sits at the intersection of three literatures. First, **semantic drift and iterative generation**: prior work on iterative rewriting and self-training shows that repeated model-mediated rewriting can accumulate stylistic and semantic changes, though most studies use English and short-horizon settings; Swedish-language iterative paraphrase is largely unstudied. Second, **embedding-based semantic similarity**: L2-normalized sentence embeddings with cosine similarity are a standard proxy for meaning preservation, and Swedish-specific embedding models (e.g., `sv-embed-saga-v2`) make this measurable for Swedish text. Third, **self-evaluation and calibration**: a growing body of work (e.g., Kadavath et al., 2022, on language-model self-evaluation; calibration studies of LLM confidence) shows that models are often poorly calibrated to their own errors — over-confident where they are wrong. Our Exp 2 is a direct, Swedish-language test of that phenomenon in the paraphrase setting. We treat all evaluated models strictly as released black-box endpoints; no claims about internal training are made.

## 3. Experimental Setup & Models

**Primary model (all paraphrase/rating/extraction calls):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (hub, via `lab_tools.chat_model`).
**Secondary/robustness model:** `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat`) — planned for Exp 2 robustness only. **It was not used**: the Exp 2 summary reports `model: naiss-se/hemma-gemma-4-12b-v0.8-flow` and `chains_source: generated_in_exp_02`, so all reported numbers come from the primary model.
**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (L2-normalized; cosine similarity = dot product), run on Apple Silicon MLX.
**Decoding:** greedy (`temperature=0.0`), `max_tokens=450–600`, `reasoning_effort="low"`.

**Passages.** 12 frozen Swedish passages, stratified by register (4 formal *myndighet*, 4 journalistic, 4 informal) × length tier (6 short ~60–100 words, 6 long ~150–250 words), frozen in JSONL before any model call. IDs P01–P12: P01–P04 *myndighet* (P01 short, P02 long, P03 short, P04 long), P05–P08 journalistic (P05 short, P06 long, P07 short, P08 long), P09–P12 informal (P09 short, P10 long, P11 short, P12 long).

**Exp 1 — drift-vs-round.** Each passage is paraphrased 5× iteratively (round *r* input = round *(r−1)* output; round 1 input = original). 12 passages × 5 rounds = **60 calls**. Metrics: per-round cosine similarity to the original (drift = 1 − cos), per-stratum linear fit of drift on round (slope + bootstrap CI), round-5 mean similarity per register with `bootstrap_ci`, and a paired permutation test (round-1 vs. round-5 similarity, per passage).

**Exp 2 — self-assessment calibration.** 60 rated items (12 passages × 5 rounds), with fresh chains generated in Exp 2 (`chains_source: generated_in_exp_02`), not reused from Exp 1. For each round *r*, the model rates drift of the round-*r* output vs. the original on a 0–5 scale; integer parsing with one retry on failure (0 parse failures, 0 retries observed). Metrics: Spearman ρ between self-rating and embedding-measured drift (scaled ×5 for comparability with 0–5 ratings), MAE vs. null, binned calibration, per-round and per-register breakdowns. **Human annotation (n ≥ 50) was not available in this environment**; human-anchored statistics are reported as null.

**Exp 3 — instruction condition.** 9 passages × 3 rounds = 54 chat calls, two conditions (`with_anchor`: original passage re-injected; `no_anchor`: no original), 27 items each, parse rate 1.0. Primary metric `semantic_flow` and fine/coarse drift were intended; see §5 for the failure.

**Verbatim Swedish prompt templates (from the experimental design).** The paraphrase system prompt is:

> "Du är en professionell svensk textredigerare. Parafrasea texten utan att ändra innehållet, fakta eller ton. Returnera ENDAST den parafraseade texten."

with user slot: "Parafrasea följande text:\n\n{passage_id} ({register}, {length_tier}):\n{passage_text}". The rating system prompt is:

> "Du bedömer textdrift. Svara med ENDAST ett heltal 0–5."

with user slot: "Original:\n{original}\n\nParafrase (runda {r}):\n{round_r_text}\n\nHur mycket har betydelsen drivit? 0 = identisk, 5 = helt annorlunda. Svara med ett heltal."

**On verbatim model outputs:** the `exp_*_summary.json` files contain aggregate statistics only — no passage texts, paraphrases, or model-generated Swedish strings. Per the integrity rules, we therefore do **not** invent Swedish example outputs. The verbatim Swedish text above is the prompt template itself; the model's actual outputs are not present in the summaries and are not quoted here.

## 4. Main Results

### 4.1 Exp 1 — drift vs. round (N = 12 passages, 5 rounds, 60 calls)

| Round | Mean drift | 95% CI | Mean similarity |
|-------|-----------|--------|-----------------|
| 1 | 0.0458 | [0.0273, 0.0731] | 0.9542 |
| 2 | 0.0386 | [0.0268, 0.0518] | 0.9614 |
| 3 | 0.0547 | [0.0327, 0.0835] | 0.9453 |
| 4 | 0.0538 | [0.0318, 0.0841] | 0.9462 |
| 5 | 0.0438 | [0.0299, 0.0592] | 0.9562 |

*(Mean similarity per round = 1 − mean drift; round-1 and round-5 values are reported directly in the summary as 0.9542 and 0.9562.)*

The drift curve is **flat and non-monotone**: round 2 is the lowest (0.0386), round 3 the highest (0.0547), and round 5 (0.0438) is slightly *below* round 1 (0.0458). The paired permutation test (round 1 vs. round 5, all passages) gives **p = 0.9874** — no significant change. Per-register paired permutation p-values: informal 0.5127, journalistic 0.1256, *myndighet* 0.7349.

Per-register slopes (drift per round, bootstrap CI) and round-5 similarity:

| Register | n | Slope (drift/round) | 95% CI | Round-5 mean similarity | 95% CI |
|----------|---|--------------------|--------|------------------------|--------|
| Informal | 4 | 0.0006 | [0.0, 0.0013] | 0.9724 | [0.9551, 0.9896] (std 0.02) |
| Journalistic | 4 | 0.0043 | [0.0014, 0.0071] | 0.9474 | [0.9269, 0.9649] (std 0.0235) |
| Myndighet | 4 | −0.0015 | [−0.0083, 0.0043] | 0.9489 | [0.9134, 0.9726] (std 0.0353) |

![Figure 1](figures/fig1_main_results.png)

*Figure 1 (referenced; no image file is provided in this environment): the drift-vs-round curve with per-register round-5 similarity.* H1 is **falsified as stated**: drift does not increase monotonically, and the largest slope is in the *journalistic* register (0.0043, CI [0.0014, 0.0071]), not the informal register (0.0006, CI [0.0, 0.0013]). The journalistic slope is the **only register whose CI excludes 0**.

**On the informal slope CI floor.** The informal slope's lower bound is reported as exactly 0.0. This is the bootstrap CI floor as reported in the summary (`slope_ci_low: 0.0`); the summary does not specify the resampling method (e.g., percentile vs. BCa) or the number of resamples, so we report it as reported and do not claim it is a degenerate or truncated interval — nor can we verify the resampling details from the summary. All CIs in this paper are bootstrap intervals as reported in the summaries; the summaries do not state the resampling method, so we do not attribute a specific method to them.

### 4.2 Exp 2 — self-assessment calibration (N = 60 items, 0 parse failures, 0 retries)

| Statistic | Value |
|-----------|-------|
| Spearman ρ (self-rating vs. drift5, n = 60) | **0.2004**, 95% CI [−0.077, 0.4679] |
| MAE (self vs. drift5) | 0.3648 |
| Permutation p (MAE vs. null) | 0.0414 |
| Binned calibration: bin [0.0, 0.5), n = 44 | mean self = 0.0, mean drift5 = 0.2761 |
| Binned calibration: bin [1.0, 1.5), n = 16 | mean self = 1.0, mean drift5 = 0.3912 |

Per-round (fresh chains generated in Exp 2; n = 12 per round; **no CIs are reported in the summary for these per-round values**): round 1 drift 0.0614 / cos 0.9386 / self 0.1667; round 2 drift 0.0573 / 0.9427 / 0.1667; round 3 drift 0.0625 / 0.9375 / 0.4167; round 4 drift 0.0609 / 0.9391 / 0.3333; round 5 drift 0.0646 / 0.9354 / 0.25. Per-register round-5 (n = 4 per register; **no CIs are reported in the summary**): *myndighet* drift 0.0689 / self 0.0; journalistic drift 0.0496 / self 0.25; informal drift 0.0753 / self 0.5.

![Figure 2](figures/fig2_ablation.png)

*Figure 2 (referenced; no image file is provided in this environment): calibration and per-register breakdowns.* H2 is **supported in direction but not in strength**: ρ = 0.2004 with CI [−0.077, 0.4679] includes 0, so the correlation is weak and statistically inconclusive; the MAE-vs-null permutation test (p = 0.0414) is the only significant calibration signal. The binned table shows the model's under-rating concretely: items it rates 0.0 carry mean scaled drift 0.2761, and items it rates 1.0 carry 0.3912 — the model under-rates drift across the board. Per-round self-ratings span 0.1667–0.4167 (rounds 1–5: 0.1667, 0.1667, 0.4167, 0.3333, 0.25). Human-anchored statistics are **null** (`spearman_self_vs_human: null`, `cohens_kappa: null`, status `not_available`); no human meaning-preservation scores exist in this environment, and none are fabricated. The human-judgment arm of H2 is therefore **untested**.

## 5. Ablation & Analysis

**Exp 3 — instruction condition (9 passages × 3 rounds, 54 chat