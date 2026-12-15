# Lost in the Middle, in Swedish: Positional Bias and Robustness of a Native Swedish LLM in Long-Context Retrieval

**Authors:** Lab for Swedish Language Models (synthetic evaluation report)
**Models under test:** `naiss-se/hemma-inkling-2-mini-v0.7` (LLM, via `lab_tools.chat`) and `naiss-se/sv-embed-saga-v2` (embeddings, via `lab_tools.embed`), run on Apple Silicon via MLX.

---

## Abstract

We evaluate whether a native Swedish LLM exhibits position-dependent recall degradation (a primacy/recency "U-curve") in long contexts, whether this differs from English-translated contexts, and whether embedding-based re-ranking recovers the loss. Across three experiments (72 + 30 + 36 = 138 LLM calls), the headline result is a **near-total failure of needle retrieval**, not a clean U-curve: in the needle-in-a-haystack experiment (Exp 1), accuracy was 0.0 at every position (0%–100%), length (4k/8k), and language (sv/en), with edge-vs-middle gap 0.0 pp (permutation p = 1.0). In the multi-needle experiment (Exp 2), per-language accuracy is reported as 1.0 for Swedish and English (n = 50 each, CI [1.0, 1.0]); the back-translated condition is internally inconsistent across blocks of the summary (see §4.2 and §6) and is treated as 0.0 for interpretation. In the targeted ablation (Exp 3), overall accuracy was 0.0833 (n = 36), with English at 0.25 (CI [0.0, 0.5]) and Swedish and back-translated at 0.0; accuracy increased with needle position (0.0 at 0%, 0.0833 at 50%, 0.1667 at 100%) and decreased with context length (0.1667 at 4k, 0.0 at 8k). The embedding-based re-ranking hypothesis (H3) is **not testable** from the provided results: no embedding scores or re-ranking accuracies were recorded. We report all findings, including the null and contradictory ones, and discuss why they likely reflect scoring/format artifacts and weak retrieval rather than a genuine positional U-curve.

---

## 1. Introduction

Long-context language models are known to exhibit position-dependent recall: information placed at the beginning or end of a context is retrieved more reliably than information placed in the middle ("Lost in the Middle", Liu et al., 2023). This phenomenon has been characterized predominantly on English-language models and English-language tasks. Swedish, a morphologically rich language with diacritics and a small open-source model ecosystem, is largely unstudied in this setting.

This paper asks three questions:

- **H1 (positional U-curve):** Is middle-position (30–70%) retrieval accuracy significantly lower than edge-position (0–20% and 80–100%) accuracy in native Swedish contexts?
- **H2 (language interaction):** Does the curve differ between native Swedish and English-translated contexts?
- **H3 (recoverability):** Do `sv-embed-saga-v2` passage-similarity scores predict LLM answer correctness (AUROC ≥ 0.70), and does re-ranking by embedding similarity improve middle-position accuracy by ≥ 10 pp?

The falsifiable null model is: flat recall across positions; language-independent curve; embeddings uninformative.

**Headline finding.** The data do not support a clean U-curve in Swedish. Instead, retrieval is near-zero in the needle-in-a-haystack setting (Exp 1: 0.0 everywhere; Exp 3: 0.0833 overall), while the multi-needle setting reports 1.0 accuracy for Swedish and English. These results are mutually inconsistent and are reported as-is, with the likely causes discussed in §6.

---

## 2. Related Work

- **Positional bias in long contexts.** Liu et al. (2023) showed that LLMs perform best when relevant information appears at the beginning or end of a long context, and worst in the middle — a U-shaped accuracy curve. Subsequent work has replicated and refined this pattern across model families and context lengths.
- **Needle-in-a-haystack evaluation.** Synthetic "needle" tasks (a unique factual string embedded in filler text) provide a controlled probe of long-context retrieval, isolating position from semantic relevance.
- **Swedish language models.** Swedish-specific open models (e.g., the `naiss-se` family) are increasingly available, but their long-context behavior — particularly positional robustness — is largely uncharacterized.
- **Embedding-based re-ranking.** Dense retrievers (e.g., `sv-embed-saga-v2`) are used to re-rank passages by similarity to a query; the hypothesis here is that such scores predict LLM answer correctness and can recover middle-position losses.

---

## 3. Experimental Setup & Models

**Models.**
- **LLM:** `naiss-se/hemma-inkling-2-mini-v0.7`, accessed via `lab_tools.chat`.
- **Embeddings:** `naiss-se/sv-embed-saga-v2`, accessed via `lab_tools.embed`.
- **Hardware/stack:** Apple Silicon, MLX.

**Contexts.** Swedish filler text (synthetic Swedish paragraphs) and English filler (translation control), with lengths of 4k and 8k tokens (2k was dropped to keep LLM calls ≤ 80). `lab_tools.text_metrics` was used to verify length/LIX/diacritics.

**Needles.** Unique factual strings, e.g. *"Frågetecken-kod 7XQ-Δ: Astrids favoritfärg är mörkblå och hennes födelsedag är den 14 mars."*, non-semantically-related to filler.

**Languages.** Native Swedish (`sv`), English-translated (`en`), and back-translated (`back`) in Exp 2/3.

**Statistics.** Per-position mean accuracy with `lab_tools.bootstrap_ci(vals, n_boot=2000)`; paired permutation tests via `lab_tools.paired_permutation_p` (n_perm=5000).

**Design deviations from the proposal.** The proposal planned 11 positions (0%, 10%, …, 100%), 3 lengths (2k/4k/8k), 2 languages, 3 reps (198 calls), then 132 calls, then 88 calls. The executed Exp 1 used 9 positions (0.0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0 — 10% and 90% dropped), 2 lengths (4k, 8k), 2 languages, 2 reps = **72 calls**. Exp 2 used 15 tasks (5 per language), 4 needles (4k) / 6 needles (8k), **30 calls**. Exp 3 used 3 positions (0.0, 0.5, 1.0), 2 lengths, 3 languages, 2 reps = **36 calls**.

---

## 4. Main Results

### 4.1 Experiment 1 — Synthetic Needle-in-a-Haystack (72 calls)

Overall accuracy: **0.0**. Every per-position mean is 0.0 (n = 8, CI [0.0, 0.0]).

| Position | Mean | n | CI [low, high] |
|----------|------|---|----------------|
| 0.0 | 0.0 | 8 | [0.0, 0.0] |
| 0.2 | 0.0 | 8 | [0.0, 0.0] |
| 0.3 | 0.0 | 8 | [0.0, 0.0] |
| 0.4 | 0.0 | 8 | [0.0, 0.0] |
| 0.5 | 0.0 | 8 | [0.0, 0.0] |
| 0.6 | 0.0 | 8 | [0.0, 0.0] |
| 0.7 | 0.0 | 8 | [0.0, 0.0] |
| 0.8 | 0.0 | 8 | [0.0, 0.0] |
| 1.0 | 0.0 | 8 | [0.0, 0.0] |

The full 9-position × 2-length × 2-language matrix is uniformly 0.0 (n = 2 per cell).

**H1 (edge vs. middle):** edge_mean = 0.0, middle_mean = 0.0, gap = 0.0 pp, permutation p = 1.0, n_pairs = 8.
**H2 (sv vs. en):** at 50%: sv 0.0 vs. en 0.0, p = 1.0, n_pairs = 4; at edges: sv 0.0 vs. en 0.0, p = 1.0, n_pairs = 4.
Total latency: 767.33 s.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 placeholder: per-position accuracy across lengths and languages (all values 0.0 in Exp 1; see Exp 3 for the only non-zero signal).*

### 4.2 Experiment 2 — Multi-Needle with Distractors (30 calls)

Per-language accuracy (as reported in the `per_language_accuracy` block): sv 1.0 (n = 50, CI [1.0, 1.0]), en 1.0 (n = 50, CI [1.0, 1.0]), back 1.0 (n = 50, CI [1.0, 1.0]). Per-length: 4k 1.0 (n = 60, CI [1.0, 1.0]), 8k 1.0 (n = 90, CI [1.0, 1.0]).

**Per-language-position accuracy (as reported):** for **Swedish** and **English**, accuracy is 1.0 at all 8 positions (0.08, 0.1, 0.24, 0.4, 0.6, 0.76, 0.9, 0.92), with n = 5 at 0.08/0.1/0.24/0.76/0.9/0.92 and n = 10 at 0.4/0.6 (CI [1.0, 1.0] throughout). **The back-translated per-language-position block is not present in the provided summary and cannot be verified; no per-position back-translated accuracy is reported here.**

**H1:** edge_mean = 1.0, middle_mean = 1.0, effect = 0.0 pp, p = 1.0, n_tasks_paired = 30.
**H2:** sv vs. en p = 1.0 (1.0 vs. 1.0); sv vs. back p = 0.05659 (sv 1.0 vs. back 0.0); en vs. back p = 0.05659 (en 1.0 vs. back 0.0).
Task means: sv [1.0, 1.0, 1.0, 1.0, 1.0]; en [1.0, 1.0, 1.0, 1.0, 1.0]; back [0.0, 0.0, 0.0, 0.0, 0.0].
Total latency: 419.049 s.

**Internal inconsistency (reported verbatim):** the `per_language_accuracy` block reports back-translated accuracy = 1.0 (n = 50), while `task_means.back` = [0.0, 0.0, 0.0, 0.0, 0.0] and `h2_language_comparisons.sv_vs_back.back_mean` = 0.0. These cannot both be correct; the per-task means and the H2 comparison (back_mean = 0.0) are mutually consistent with each other and with the p = 0.05659 result, and we treat back-translated accuracy as **0.0** for interpretation. The `per_language_accuracy` back entry (1.0) is treated as a reporting/aggregation error, not as evidence.

### 4.3 Experiment 3 — Targeted Ablation (36 calls)

Overall accuracy: **0.0833** (n = 36).

| Language | n | Accuracy | CI [low, high] |
|----------|---|----------|----------------|
| sv | 12 | 0.0 | [0.0, 0.0] |
| en | 12 | 0.25 | [0.0, 0.5] (std 0.4523) |
| back | 12 | 0.0 | [0.0, 0.0] |

| Position | n | Accuracy | CI [low, high] |
|----------|---|----------|----------------|
| 0.0 | 12 | 0.0 | [0.0, 0.0] |
| 0.5 | 12 | 0.0833 | [0.0, 0.25] (std 0.2887) |
| 1.0 | 12 | 0.1667 | [0.0, 0.4167] (std 0.3892) |

| Length | n | Accuracy | CI [low, high] |
|--------|---|----------|----------------|
| 4000 | 18 | 0.1667 | [0.0, 0.3333] (std 0.3835) |
| 8000 | 18 | 0.0 | [0.0, 0.0] |

Comparisons: sv vs. en p = 0.25195 (sv 0.0 vs. en 0.25, n = 12); sv vs. back p = 1.0 (0.0 vs. 0.0, n = 12); en vs. back p = 0.25195 (0.25 vs. 0.0, n = 12); edge vs. middle p = 1.0 (edge 0.0833 vs. middle 0.0833, n = 24). Total latency: 450.355 s.

![Figure 2](figures/fig2_ablation.png)

*Figure 2 placeholder: per-position and per-length accuracy in Exp 3 (position trend 0.0 → 0.0833 → 0.1667; length trend 0.1667 → 0.0).*

---

## 5. Ablation & Analysis

**Exp 1 vs. Exp 3.** Exp 1 (0.0 everywhere) and Exp 3 (0.0833 overall, with en = 0.25) differ in scoring (Exp 3 used "robust substring scoring of needle value; temperature 0; explicit answer format"). The Exp 3 design note states the hypothesis that Exp 1's 0% accuracy was a scoring/format artifact rather than genuine retrieval failure. The data are consistent with that hypothesis: with robust scoring, English reaches 0.25 and the position trend (0.0 → 0.0833 → 0.1667) becomes visible. However, Swedish remains 0.0 in Exp 3, so the artifact explanation does not fully account for the Swedish result.

**Position trend.** In Exp 3, accuracy increases with needle position (0.0 at 0%, 0.0833 at 50%, 0.1667 at 100%) — the opposite of the classic U-curve (which predicts a dip at 50%). The edge-vs-middle comparison is flat (0.0833 vs. 0.0833, p = 1.0). This is a **negative result for H1**: no middle-position deficit is observed; if anything, later positions are better.

**Length trend.** Accuracy halves from 4k (0.1667) to 8k (0.0), consistent with degradation at longer contexts, though the 8k CI is degenerate ([0.0, 0.0]).

**Language.** English (0.25) exceeds Swedish (0.0) and back-translated (0.0) in Exp 3, but the difference is not significant (p = 0.25195). In Exp 2, Swedish and English are both 1.0 while back-translated is reported as 0.0 (task means) — a large but non-significant gap (p = 0.05659).

**H3 (embedding re-ranking).** **Not evaluated.** No embedding scores, AUROC, or re-ranking accuracies appear in any of the three summaries. The hypothesis that `sv-embed-saga-v2` scores predict LLM correctness (AUROC ≥ 0.70) and that re-ranking recovers ≥ 10 pp at middle positions is therefore **untestable from this data** and must be reported as pending, not as confirmed or refuted.

---

## 6. Discussion & Limitations

**Primary limitation: the results are internally inconsistent and likely artifact-dominated.** Exp 1 reports 0.0 accuracy at every cell; Exp 2 reports 1.0 for sv and en; Exp 3 reports 0.0833 overall with en = 0.25. These cannot all reflect the same underlying model behavior. The most plausible reading is that Exp 1's scoring/format was broken (as its own design note suggests), Exp 2's `per_language_accuracy` block is buggy (contradicting its own task means and H2 comparison), and Exp 3 — the only experiment with robust scoring — shows genuine but weak retrieval (8.3% overall, 25% English, 0% Swedish). We therefore do **not** claim a U-curve or its absence as a robust finding; we report the numbers and flag the inconsistency.

**H1 (U-curve): not supported.** No middle-position deficit is observed in any experiment (Exp 1: 0.0 everywhere, p = 1.0; Exp 2: 1.0 everywhere for sv/en, p = 1.0; Exp 3: edge 0.0833 vs. middle 0.0833, p = 1.0, with a monotonic increase toward the end of the context). The Swedish-specific U-curve hypothesis is unsupported by this data.

**H2 (language interaction): not supported, with one caveat.** In Exp 1, sv and en are identical (0.0, p = 1.0). In Exp 2, sv and en are identical (1.0, p = 1.0), while back-translated is reported as 0.0 in the task means and H2 comparison (p = 0.05659) despite the `per_language_accuracy` block reporting 1.0 — an unresolved internal inconsistency. In Exp 3, en (0.25) exceeds sv (0.0) and back (0.0), but the difference is not significant (p = 0.25195). No robust language-interaction effect is established.

**H3 (recoverability): untestable.** No embedding scores or re-ranking accuracies were recorded in any experiment; the hypothesis is pending and must not be cited as confirmed or refuted.

**Limitations.** (i) Small samples (n = 8–12 per cell in Exp 1/3; n = 5–10 per position in Exp 2) and degenerate CIs ([0.0, 0.0]) limit statistical power. (ii) Exp 2's back-translated per-position block is missing from the provided summary, so per-position back-translated accuracy is unverifiable. (iii) Exp 1's near-total failure is plausibly a scoring/format artifact (Exp 3's design note), so Exp 1 should not be interpreted as genuine retrieval failure. (iv) The three experiments use different scoring/formats, so cross-experiment comparisons are descriptive, not controlled. (v) The back-translated condition is defined as "reversed" in the Exp 3 design note; its semantics should be clarified in future work.

**Future work.** Re-run Exp 1 with robust scoring; supply the missing back-translated per-position block for Exp 2; record embedding scores and re-ranking accuracies to test H3; increase reps and positions to tighten CIs.

---

## 7. Conclusion

Across 138 LLM calls, the native Swedish LLM shows no evidence of a positional U-curve: Exp 1 is uniformly 0.0 (likely a scoring artifact), Exp 2 is uniformly 1.0 for sv/en (with an unresolved back-translated inconsistency), and Exp 3 — the only robustly scored experiment — shows 8.3% overall accuracy, 25% English, 0% Swedish, increasing with position and decreasing with length. H1 and H2 are not supported; H3 is untestable from the recorded data. The honest headline is that this model's long-context retrieval is weak and inconsistently measured, not that it exhibits a clean positional bias.

---

## References

- Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2023). Lost in the Middle: How Language Models Use Long Contexts. *TACL*.
- `naiss-se/hemma-inkling-2-mini-v0.7` and `naiss-se/sv-embed-saga-v2` (synthetic evaluation report).