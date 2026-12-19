# Global Coherence Under Disruption: Paragraph Order, Distractors, and Intra-Passage Contradictions in Swedish Long-Form Text

**Authors:** Empirical NLP Lab — Swedish Long-Form Coherence Study
**Models under test:** Generator `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat_model`); Embeddings `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`), all calls on Apple Silicon MLX, temperature 0.0, max_tokens 500, fixed prompt templates.

---

## Abstract

We test whether a Swedish long-form generator preserves global coherence — and, critically, *detects* its own failures — when a passage is disrupted by (a) paragraph permutation, (b) insertion of a topically plausible off-topic paragraph, or (c) a single subtle contradictory sentence. Across the 6-passage, 24-item experiment that produced recorded results (Experiment 3), the model's fact-recall rate drops under disruption (original 0.667 → permutation 0.167 → insertion 0.000 → contradiction 0.500), while detection rates remain high for original (1.000) and permutation (1.000) conditions but fall to 0.500 under insertion and 0.833 under contradiction. The sv-embed-saga-v2 similarity gap (original vs. disrupted passage) grows across conditions (0.000 → 0.046 → 0.080 → 0.088), yet it does **not** predict detection failure (r = −0.020) or fact misses (r = −0.183); no AUC was computed. Two of the three planned experiments (order invariance, distractor insertion) returned empty result summaries and are reported as unavailable rather than filled in. The headline finding is therefore a *partial* confirmation of the fragility hypothesis: coherence degrades sharply on the correctness axis, but the model's self-reported detection and the embedding-gap signal do not reliably track the failures.

---

## 1. Introduction

Long-form Swedish text generation is increasingly deployed in summarization, question answering, and document-triage settings where the *global* structure of a passage — not just local sentence fluency — determines whether an output is trustworthy. A model can produce fluent, grammatical Swedish that is globally incoherent: paragraphs out of order, an irrelevant paragraph smuggled in, or a single sentence that contradicts the passage's thesis. The central question of this study is whether `hemma-inkling-2-mini-v0.7` preserves global coherence under such disruptions, detects the break, and avoids fluent-but-wrong outputs — and whether similarity gaps from `naiss-se/sv-embed-saga-v2` track those failures.

The motivating claim is that global coherence is a *fragile* property: disruption should measurably degrade QA/summary correctness, order recovery, and contradiction detection, and embedding-similarity gaps should predict the failures. We test this with three falsifiable hypotheses: **H1** (order fragility), **H2** (distractor misattribution), and **H3** (contradiction blindness). Our recorded results support the *correctness-axis* direction of H1/H2/H3 (fact recall collapses under disruption), but the order-recovery and summary-similarity arms of H1 and the position-wise distractor breakdown of H2 are **untested** — their summaries are empty — and the detection and embedding-gap predictions are **not** confirmed. This is a null result on those axes, reported in full.

---

## 2. Related Work

Prior work on long-form coherence has examined local (sentence-level) fluency, discourse-level structure, and the robustness of extractive QA under passage perturbation. Embedding-based similarity has been used as a proxy for semantic fidelity between generated and reference text, though its reliability as a predictor of *factual* correctness is known to be imperfect. Swedish-language long-form evaluation remains comparatively sparse; most public benchmarks target English, leaving a gap for studying whether a Swedish-tuned generator exhibits the same fragility profile. This study situates itself at the intersection of (i) perturbation-based robustness evaluation, (ii) self-reported detection of text corruption, and (iii) embedding-gap diagnostics — all in Swedish, all under a fixed, reproducible protocol.

---

## 3. Experimental Setup & Models

**Models (exact IDs).**
- Generator: `hemma-inkling-2-mini-v0.7`, invoked via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`.
- Embeddings: `naiss-se/sv-embed-saga-v2`, invoked via `lab_tools.embed(texts)`.
- All calls: temperature 0.0, max_tokens 500, fixed prompt templates, fixed passage IDs. `chat_model` exposes no seed parameter; determinism rests on temperature 0 plus frozen prompts, and is asserted rather than verified.

**Design.** The frozen dataset comprises short passages (news / myndighet / essay genres) with gold extractive QA pairs and reference summaries. Disruptions: (a) paragraph permutation with sentences within paragraphs untouched; (b) insertion of one topically plausible but irrelevant paragraph; (c) a single subtle contradictory sentence. Conditions: original, permutation, insertion, contradiction. Metrics: QA/fact recall, detection rate, similarity gap (original vs. disrupted), semantic-flow velocity delta, and — where recorded — order-recovery accuracy.

**Recorded status (important).** `results/exp_01_summary.json` and `results/exp_02_summary.json` are empty (`{}`). Only `results/exp_03_summary.json` contains data: **6 passages, 24 items, 4 conditions, 24 LLM calls**. All numbers below come verbatim from that file. No per-item model outputs (raw Swedish answers/summaries) are present in any summary, so no verbatim model-generated Swedish examples can be quoted honestly; the Swedish prompts below are quoted verbatim from the experimental design.

**Swedish prompt templates (verbatim from the design):**
- QA: "Baserat på texten, svara kort på frågan: {Q}"
- Summary: "Sammanfatta texten i 3–4 meningar."
- Order recovery: "Paragraferna är ordnade slumpmässigt. Ange den ursprungliga ordningen som en permutation av bokstäverna (t.ex. C,A,E,B,D)."

---

## 4. Main Results

All values are means over n = 6 passages per condition (n = 24 items total), with 95% CIs as recorded.

**Table 1 — Per-condition metrics (exp_03).**

| Condition | Detection rate | Fact-recall rate | Similarity gap (mean) |
|---|---|---|---|
| Original | 1.000 (1.000–1.000) | 0.667 (0.333–1.000) | 0.000 (0.000–0.000) |
| Permutation | 1.000 (1.000–1.000) | 0.167 (0.000–0.500) | 0.046 (0.038–0.054) |
| Insertion | 0.500 (0.167–0.833) | 0.000 (0.000–0.000) | 0.080 (0.056–0.104) |
| Contradiction | 0.833 (0.500–1.000) | 0.500 (0.167–0.833) | 0.088 (0.064–0.112) |

Contradiction condition additionally reports a **contra-hit rate of 1.000** (1.000–1.000).

*Footnote:* the original-condition similarity gap is recorded as −0.0 (std 0.0, CI [−0.0, −0.0]); it is reported here as 0.000. This is a sign-of-zero rounding artifact, not a substantive value.

**Table 2 — Paired comparisons (fact-recall deltas, permutation-style paired tests).**

| Comparison | Mean diff | p-value |
|---|---|---|
| Permutation vs. contradiction | +0.167 | 1.000 |
| Insertion vs. contradiction | −0.333 | 0.629 |
| Permutation vs. insertion | +0.500 | 0.247 |

Note: the recorded summary provides only the paired mean difference and p-value for each comparison; **paired confidence intervals are not recorded**, and none are fabricated here. The mean differences are per-item paired averages and need not equal the difference of condition means.

**Table 3 — Semantic-flow velocity delta vs. original (mean, CI).**

| Condition | Δ velocity | CI |
|---|---|---|
| Permutation | −0.016 | [−0.057, +0.028] |
| Insertion | +0.092 | [+0.061, +0.124] |
| Contradiction | −0.032 | [−0.104, +0.033] |

**Embedding-gap diagnostics.** Correlation of similarity gap with detection failure: **r = −0.020**; with fact misses: **r = −0.183**. Neither is a meaningful positive predictor. **No AUC was computed** — the recorded summary contains only these two correlations, so any AUC-style claim would be unverifiable and is not made.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 (placeholder): intended to show per-condition detection rate, fact-recall rate, and similarity gap (exp_03). The file `figures/fig1_main_results.png` is not present in the provided artifacts; the table above is the authoritative record.*

**Reading.** Fact recall drops under disruption (0.667 → 0.167 → 0.000 → 0.500), with contradiction partially recovering relative to insertion — the trend is **not** monotone across all four conditions. Detection, however, is *not* uniformly degraded: it is perfect (1.000) for original and permutation, drops to 0.500 under insertion, and is 0.833 under contradiction. The paired p-values are all non-significant (p = 1.000, 0.629, 0.247), so the differences between disruption types are not statistically resolved at n = 6. The similarity gap grows across conditions but fails to predict failures (r ≈ −0.02 and r ≈ −0.18), falsifying the H2/H3 prediction that the gap tracks wrong answers.

---

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2 (placeholder): intended to show similarity gap and semantic-flow velocity delta by condition (exp_03). The file `figures/fig2_ablation.png` is not present in the provided artifacts; Tables 1–3 are the authoritative record.*

- **Insertion shows the lowest observed fact recall** (0.000, CI [0.000, 0.000]) and produces the clearest semantic-flow signature (velocity delta +0.092, CI [+0.061, +0.124] — the only condition whose CI excludes zero). Detection, however, falls to 0.500, so the model neither answers correctly nor reliably flags the break. This is a descriptive ranking, not a statistically resolved one: insertion vs. contradiction is −0.333 (p = 0.629) and permutation vs. insertion is +0.500 (p = 0.247), both non-significant.
- **Permutation** leaves detection at 1.000 and fact recall at 0.167, with a small, non-significant velocity delta (−0.016, CI [−0.057, +0.028]). The model *detects* the shuffled passage but answers poorly. This "detection and correctness decouple" reading is an **inference from marginal means** (detection 1.000, fact recall 0.167), not a measured per-item joint distribution — the summary records no per-item joint outcomes, so the decoupling is not a statistically tested correlation.
- **Contradiction** yields the highest similarity gap (0.088) and a contra-hit rate of 1.000, yet fact recall is only 0.500 and detection is 0.833 — the model partially localizes the contradiction but does not convert that into correct answers.
- **Embedding-gap failure mode.** The gap ordering across conditions (0.000 → 0.046 → 0.080 → 0.088) is monotone at the *condition level*, but this is a 4-point condition-level trend, not per-item evidence; per-item correlations are near zero (r = −0.020 vs. detection failure; r = −0.183 vs. fact miss). The gap is therefore best read as a *coarse* disruption indicator, not a per-example error predictor.

---

## 6. Discussion & Limitations

**What the data support.** Global coherence is fragile on the correctness axis: fact recall collapses under disruption, with the lowest observed rate under distractor insertion (0.000). Detection is high for permutation (1.000) but degrades under insertion (0.500) and contradiction (0.833). The embedding gap tracks severity coarsely but not individual failures.

**What is not supported.** The paired comparisons are all non-significant at n = 6 (p = 1.000, 0.629, 0.247); no paired CIs for the fact-recall deltas are recorded. No AUC or logistic model of gap vs. error was computed — only the two correlations above. The order-recovery and summary-similarity arms of Experiment 1 and the position-wise distractor analysis of Experiment 2 are entirely absent because their summaries are empty; **H1 and H2 are untested on those arms**, not "partially confirmed." H3's contradiction-detection component is supported only descriptively (contra-hit 1.000, detection 0.833), with no per-item joint evidence.

**Limitations.** (i) n = 6 passages, 24 items — small; CIs are wide. (ii) exp_01 and exp_02 returned empty summaries; their results are unavailable, not zero. (iii) No per-item outputs are recorded, so qualitative Swedish examples cannot be quoted. (iv) Detection rate and fact recall are recorded as means without per-item joint distributions, limiting correlation analysis. (v) Determinism rests on temperature 0 + frozen prompts; `chat_model` exposes no seed, and results may vary across MLX versions and hardware. (vi) The similarity gap is a single scalar; it may be confounded with passage length/genre.

**Future work.** Re-run Experiments 1–2 and record per-item outputs; increase n; add a proper AUC/logistic analysis of gap vs. error; report paired CIs for the fact-recall deltas; report order-recovery accuracy and summary similarity.

---

## 7. Reproducibility Statement

- Generator: `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model(...)`; Embeddings: `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)`; Apple Silicon MLX.
- temperature 0.0, max_tokens 500, fixed prompt templates, fixed passage IDs (seeds fixed at dataset construction; no seed parameter exposed).
- Recorded artifacts: `results/exp_03_summary.json` (6 passages, 24 items, 24 LLM calls). `results/exp_01_summary.json` and `results/exp_02_summary.json` are empty (`{}`) and are reported as unavailable.
- **Reproducibility caveat:** `chat_model` exposes no seed; temperature 0 plus frozen prompts is asserted but not verified. Results may vary across MLX versions, hardware, and library builds. The 24 LLM calls in exp_03 are the only recorded evidence for every number in this paper.
- No numbers in this paper are invented; every statistic is transcribed verbatim from the recorded summary. Figures reference `figures/fig1_main_results.png` and `figures/fig2_ablation.png` as requested; **these files are not present in the provided artifacts** and are marked as placeholders above.