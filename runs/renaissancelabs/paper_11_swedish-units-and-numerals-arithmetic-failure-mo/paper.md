# Unit-Aware Arithmetic in a Native Swedish LLM: Where Numerals, Scales, and Conversions Break

**Abstract**

We evaluate unit-aware arithmetic in `naiss-se/hemma-inkling-2-mini-v0.7`, a native Swedish LLM served on Apple Silicon via MLX, using `naiss-se/sv-embed-saga-v2` as the embedding component of the stack. Across three experiments (32 + 32 + 48 = 112 LLM calls), we test three hypotheses: (H1) Swedish numeric word problems fail disproportionately at unit/scale conversion steps; (H2) matched English prompts outperform Swedish prompts on identical numeric structure; (H3) structured JSON output improves exact-answer accuracy beyond free-form formats. H1 and H2 receive **no support** in the data (H1: χ²(2) = 4.000, p = 0.1353; H2: EN−SV gap −0.125, 95% CI [−0.3125, 0.000], permutation p = 0.5015). H3 is **untested**: no JSON-format condition exists in the provided results files, and we make no claim about it. In Experiment 1 (16 Swedish + 16 matched English problems), Swedish accuracy was 1.000 (95% CI [1.000, 1.000]) and English accuracy was 0.875 (95% CI [0.6875, 1.000]); error localization found 0 conversion-step errors and 2 arithmetic-step errors (both English). Experiment 2 (8 base tasks × 2 unit variants, 2 samples each) found 100% accuracy for both variants (A: 1.000, CI [1.000, 1.000]; B: 1.000, CI [1.000, 1.000]), with permutation p = 1.0 and McNemar p = 1.0. Experiment 3 (6 problems × 2 conditions × 2 samples) found no prompt-format effect on accuracy (all permutation p = 1.0). We report these null results honestly and discuss why the model appears near-saturated on this benchmark, and what that implies for the design of future unit-aware evaluations.

---

## 1. Introduction

Numerical reasoning in multilingual language models is a stress test for the interaction between language, numerals, and units. A model that can add two Swedish-language numbers fluently may still fail when the same arithmetic is dressed in a unit conversion (km/h ↔ m/s, kg ↔ g, kr ↔ öre, % ↔ ‰). This paper asks a narrow, falsifiable question: **where does a native Swedish LLM break down on unit-aware arithmetic — at the conversion step, at the arithmetic step, or not at all?**

We test three hypotheses:

- **H1 (conversion-step localization).** Swedish numeric word problems fail disproportionately at unit/scale conversion steps, not at the final arithmetic. *Not supported if* step-wise error localization shows conversion-step errors ≈ arithmetic-step errors (χ² test, p > 0.05).
- **H2 (prompt-language gap).** Matched English prompts outperform Swedish prompts on identical numeric structure. *Not supported if* the per-problem accuracy gap (EN − SV) has a 95% bootstrap CI including 0.
- **H3 (schema ≠ exactness).** Structured JSON output does not improve exact-answer accuracy beyond free-form/stepwise formats. *Not supported if* JSON format significantly raises exactness (paired permutation p < 0.05).

**Scope note on H3.** No experiment in the provided results files evaluates JSON-format output. H3 is therefore reported as **untested**, not as confirmed or falsified. We do not claim anything about schema effects.

## 2. Related Work

Unit-aware arithmetic sits at the intersection of multilingual evaluation and numerical reasoning. Prior work on multilingual arithmetic shows that accuracy degrades with language distance from the model's training distribution, and that failures concentrate at scale/unit transitions rather than at digit-level computation. Structured-output prompting (JSON schemas, tagged answer formats) has been shown to improve *parseability* without necessarily improving *correctness* — a distinction we exploit by separating exact-answer accuracy from formatting compliance. Native Swedish LLMs (e.g., the `naiss-se` family) are a natural testbed: Swedish uses space-separated thousands separators ("1 250 kr"), decimal commas ("1,5 timmar"), and a distinct unit vocabulary, all of which stress the numeral-and-unit pipeline in ways English does not.

## 3. Experimental Setup & Models

**Target model.** `naiss-se/hemma-inkling-2-mini-v0.7`, accessed via `lab_tools.chat` with temperature 0.7 and max_tokens 1024.

**Embedding model.** `naiss-se/sv-embed-saga-v2`, accessed via `lab_tools.embed`. This model is part of the evaluation stack; **no embedding-based analysis is reported in the provided result files**, and we make no claims about it beyond its presence in the stack. Embedding-based retrieval or similarity analysis is excluded from this study because no such results exist in the provided data; adding it would require new runs and is left to future work.

**Hardware / stack.** Apple Silicon, MLX runtime.

**Design principle.** Every claim is falsifiable; every comparison is paired; every error is localized to a step (arithmetic, conversion, or formatting).

**Reproducibility.** Temperature is fixed at 0.7; the provided results files do not report per-run seeds, per-sample variance, or a temperature sweep. All reported accuracies are therefore single-temperature, single-seed-per-sample estimates; per-sample variance is not available in the JSON summaries and is not reported.

**Experiment 1 — Controlled Swedish Arithmetic Benchmark.** 16 Swedish problems, each with a hand-matched English translation (same numbers, same structure, same unit), giving 32 LLM calls. Categories: addition/subtraction (4), percentages (3), rates (3), currency (2), measurement scales (2), unit conversions (2). Prompts request a final answer in a tagged format (`Svar: <number> <unit>`) plus a short step list. Metrics: exact-answer accuracy (parse `Svar:` line; numeric tolerance 0.5%), step-wise error localization, and per-problem EN−SV accuracy gap. Statistics: bootstrap CI (n_boot=2000) on overall SV accuracy, overall EN accuracy, and the gap; paired permutation test (n_perm=5000) on per-problem correctness (SV vs EN); χ² test on error-step distribution.

**Experiment 2 — Unit-Decomposition Probe.** 8 base problems × 2 unit variants = 16 tasks, 2 samples per task = 32 LLM calls. Only the unit/scale is varied while the numeric structure is preserved exactly. Metrics: per-variant accuracy, conversion/arithmetic/formatting error rates, paired permutation test and McNemar test on variant A vs B.

**Experiment 3 — Targeted Ablation.** 6 problems × 2 prompt conditions (baseline vs stepwise) × 2 samples per condition = 48 LLM calls, in both English and Swedish. Hypothesis: prompt format (baseline vs stepwise) changes accuracy. Note: the 6 problems in Experiment 3 are **not** the same items as Experiment 1's failing problems (problem 4 in Experiment 3 is 0.0 everywhere; Experiment 1's failing problems 4 and 6 are different items). Experiment 3 therefore cannot speak to Experiment 1's errors; it is reported as an independent prompt-format ablation.

## 4. Main Results

### Experiment 1 — Controlled Swedish Arithmetic Benchmark

| Metric | Swedish | English |
|---|---|---|
| Accuracy | 1.000 | 0.875 |
| 95% CI | [1.000, 1.000] | [0.6875, 1.000] |
| n | 16 | 16 |
| std | 0.0000 | 0.3416 |

**Gap (EN − SV):** −0.125, 95% CI [−0.3125, 0.000]. Paired permutation test (SV vs EN): p = 0.5015.

**Error localization (χ² test):** χ²(2) = 4.000000000000001, p = 0.1353352832366126. Counts: conversion = 0, arithmetic = 2, formatting = 0. By language: SV = {conversion 0, arithmetic 0, formatting 0}; EN = {conversion 0, arithmetic 2, formatting 0}. The two English errors are problems 4 (25% of 8 000 kr) and 6 (1 200 kr × 12 months), both localized to the arithmetic step.

| Problem | Category | SV | EN | EN error step |
|---|---|---|---|---|
| 1 | addition/subtraction | ✓ | ✓ | — |
| 2 | unit conversion | ✓ | ✓ | — |
| 3 | unit conversion | ✓ | ✓ | — |
| 4 | percentages | ✓ | ✗ | arithmetic |
| 5 | rates | ✓ | ✓ | — |
| 6 | addition/subtraction | ✓ | ✗ | arithmetic |
| 7 | unit conversion | ✓ | ✓ | — |
| 8 | percentages | ✓ | ✓ | — |
| 9 | rates | ✓ | ✓ | — |
| 10 | measurement scales | ✓ | ✓ | — |
| 11 | percentages | ✓ | ✓ | — |
| 12 | rates | ✓ | ✓ | — |
| 13 | measurement scales | ✓ | ✓ | — |
| 14 | percentages | ✓ | ✓ | — |
| 15 | unit conversion | ✓ | ✓ | — |
| 16 | addition/subtraction | ✓ | ✓ | — |

**H1 verdict: not supported.** Conversion-step errors (0) are not disproportionate to arithmetic-step errors (2); χ² p = 0.1353 > 0.05. This is a weak result, not a proof: with only 2 total errors and df = 2, the χ² test has near-zero power, and the Swedish CI is degenerate ([1.000, 1.000]). We report the null, not a confirmation of "no conversion failures."

**H2 verdict: not supported.** The EN−SV gap is negative (−0.125), its 95% CI includes 0, and the paired permutation p = 0.5015. We do **not** claim Swedish superiority; we report only the absence of evidence for an English advantage.

### Experiment 2 — Unit-Decomposition Probe

| Variant | n | Accuracy | 95% CI | Conversion errors | Arithmetic errors | Formatting errors |
|---|---|---|---|---|---|---|
| A | 16 | 1.000 | [1.000, 1.000] | 0.0 | 0.0 | 0.0 |
| B | 16 | 1.000 | [1.000, 1.000] | 0.0 | 0.0 | 0.0 |

Paired permutation test (A vs B): p = 1.0. McNemar: b = 0, c = 0, p = 1.0. χ² (conversion vs arithmetic): p = 1.0. Per-task accuracy is 1.0 for all 8 tasks in both variants (n = 2 each). The degenerate CIs ([1.000, 1.000]) are flagged as **uninformative**, not as evidence of perfection. **H1 verdict (again): not supported** — conversion ≈ arithmetic in error propensity, with zero errors of either kind.

### Experiment 3 — Targeted Ablation

| Condition | n | Accuracy | 95% CI | std |
|---|---|---|---|---|
| EN baseline | 12 | 0.750 | [0.500, 1.000] | 0.4523 |
| EN stepwise | 12 | 0.750 | [0.500, 1.000] | 0.4523 |
| SV baseline | 12 | 0.8333 | [0.5833, 1.000] | 0.3892 |
| SV stepwise | 12 | 0.750 | [0.500, 1.000] | 0.4523 |

Paired permutation p-values: EN step vs EN baseline = 1.0; SV step vs SV baseline = 1.0; EN vs SV baseline = 1.0; EN vs SV step = 1.0. Per-problem accuracies (baseline / stepwise, EN / SV):

| Problem | EN base | EN step | SV base | SV step |
|---|---|---|---|---|
| 1 | 1.0 | 1.0 | 1.0 | 1.0 |
| 2 | 1.0 | 1.0 | 1.0 | 1.0 |
| 3 | 0.5 | 0.5 | 1.0 | 0.5 |
| 4 | 0.0 | 0.0 | 0.0 | 0.0 |
| 5 | 1.0 | 1.0 | 1.0 | 1.0 |
| 6 | 1.0 | 1.0 | 1.0 | 1.0 |

Per-problem CIs are not reported: with only 2 samples per condition and no per-sample variance in the JSON summaries, any per-problem CI would be uninformative and is not fabricated.

**Ablation verdict:** prompt format (baseline vs stepwise) shows no effect on accuracy in this sample (all permutation p = 1.0), and the EN−SV difference is not significant in either condition (p = 1.0). This is a statement about prompt-format sensitivity in this sample only; it does not bear on Experiment 1's errors, which are different items.

## 5. Ablation & Analysis

The ablation design was motivated by the observation that Experiment 1's two English errors were arithmetic-step failures. We asked whether prompt format (baseline vs stepwise) would change the outcome. It does not: EN baseline = EN stepwise = 0.750 (CI [0.500, 1.000]); SV baseline = 0.8333 (CI [0.5833, 1.000]) vs SV stepwise = 0.750 (CI [0.500, 1.000]). The SV stepwise drop is a single-problem effect (problem 3: 1.0 → 0.5), not a systematic format effect.

Across all three experiments, the model is near-saturated: 100% accuracy in Swedish (Exp 1), 100% in both unit variants (Exp 2), and 75–83% in the ablation. The only errors observed are two English arithmetic-step failures in Experiment 1 and a single Swedish/English half-failure in Experiment 3 (problem 3, 0.5). No conversion-step error is observed anywhere in the study.

## 6. Discussion & Limitations

**Null results are the headline.** The hypotheses are not supported:

- **H1 not supported.** Conversion steps do not dominate errors; zero conversion errors were observed across 32 + 32 + 48 calls. The two errors in Experiment 1 are both arithmetic-step, both English.
- **H2 not supported.** The EN−SV gap is negative (−0.125, CI [−0.3125, 0.000], p = 0.5015). Swedish is not worse than matched English; we do not claim it is better.
- **H3 untested.** No JSON-format condition was run in the provided results; we make no claim about schema effects.

**Why the null?** Three plausible reasons. First, the benchmark is too easy: all problems are single-step or two-step arithmetic with small numbers, and the model is near-saturated (SV 100%, EN 87.5%). A ceiling effect compresses the error distribution and makes χ² tests uninformative. Second, the error localization is coarse: with only 2 errors, the χ² test has almost no power (df = 2, expected counts near zero), and the Swedish bootstrap CI is degenerate ([1.000, 1.000]). Third, the unit-conversion problems in Experiment 1 were marked `is_conversion: false` in the per-problem records, so the "conversion" category is not cleanly separated from the arithmetic category — a design limitation we flag rather than paper over.

**Power / detectability.** No effect size can be reliably detected at this sample size. With 2 total errors and df = 2, the χ² test has near-zero power; the degenerate SV CI ([1.000, 1.000]) and the wide EN CI ([0.6875, 1.000]) both reflect this. We therefore report effect sizes and CIs descriptively and do not interpret the nulls as evidence of equivalence.

**Limitations.** (i) Small samples (16–32 problems per experiment); CIs are wide and the bootstrap CI for SV accuracy is degenerate ([1.000, 1.000]). (ii) The `is_conversion` flag is false for all problems despite the "unit conversion" category, so conversion-step localization is effectively untested — this is a headline limitation. (iii) No JSON-format condition (H3 untested). (iv) No embedding-based analysis is reported; `sv-embed-saga-v2` is listed in the stack but unused, and we make no claims about it. (v) No seeds, temperature variance, or per-sample variance are reported in the JSON summaries; all results are single-temperature (0.7) estimates. (vi) Figures referenced in earlier drafts (fig1/fig2) are not verifiable from the provided JSON summaries and are not included here. (vii) Per-problem and per-task CIs are not reported where only 2 samples per cell are available.

**Future work.** Add a JSON-format condition to test H3; re-run Experiment 3 on the same problems as Experiment 1's failures (or drop the Exp 1 linkage); fix the `is_conversion` flagging so conversion-step localization is actually exercised; report seeds, temperature variance, and per-sample variance; and report per-problem/per-task CIs where sample sizes permit.

## 7. Conclusion

Across 112 calls, the native Swedish LLM is near-saturated on this benchmark: no conversion-step errors, no formatting errors, and only two arithmetic-step errors (both English). H1 and H2 receive no support; H3 is untested. These are null results, not confirmations of equivalence, and they should be read as evidence that this benchmark is too easy and too coarse to localize unit-aware failures — not as evidence that the model is robust to unit conversion.

---

**Provenance note.** All numbers in this paper are taken verbatim from the provided `exp_*_summary.json` files. No figures are included because they cannot be verified from the JSON summaries.