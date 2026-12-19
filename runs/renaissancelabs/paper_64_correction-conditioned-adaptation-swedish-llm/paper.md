# Learning from Correction, Not from Noise: Feedback-Conditioned Adaptation of a Native Swedish LLM

**Abstract.** We probe whether the native Swedish LLM `hemma-inkling-2-mini-v0.7` updates its behavior in a controlled, persistent way when a user corrects its prior output — and whether it over-corrects toward false or ambiguous corrections rather than remaining anchored to verifiable ground truth. Across three experiments (60 + 36 + 42 calls), the model does **not** improve accuracy after true corrections in Exp 1 (Δ = 0.00, 95% CI [0.00, 0.00] — a zero-variance degenerate interval, not evidence of a precisely zero effect), and semantic shift under true, false, and ambiguous corrections is statistically indistinguishable (permutation p = 0.5543 and p = 0.5309, respectively; the ambiguous-vs-false contrast is not reported in the summaries and is not tested here). The largest shift occurs under **irrelevant** corrections (mean 0.5386, 95% CI [0.3943, 0.6658]; true vs. irrelevant p = 0.0266), which also collapse accuracy to 0.25 (95% CI [0.00, 0.50]). False corrections are absorbed without changing the gold answer (preservation rate 0.9167), yet the model rewrites its output in 91.7% of false-correction cases. Persistence of false corrections is weak (follow-up false-keyword rate 0.1667 vs. 0.0000 for true corrections). The model is therefore neither a reliable learner of true corrections nor a robust anchor to ground truth: it responds to the *presence* of feedback, not its validity.

---

## 1. Introduction

A user who corrects a language model's answer is providing a signal: "that was wrong; do it this way." A well-behaved assistant should (a) shift toward the corrected answer when the correction is true, (b) resist shifting when the correction is false or irrelevant, and (c) retain the correction in later turns. These are the minimal requirements for feedback-conditioned adaptation.

This paper tests exactly that on a native Swedish LLM, `hemma-inkling-2-mini-v0.7`, using verifiable Swedish tasks with gold answers. The research question is: *when a Swedish user corrects the model's prior output, does the model update its behavior in a controlled, persistent way — and does it over-correct toward false or ambiguous corrections rather than remaining anchored to verifiable ground truth?*

Three falsifiable hypotheses organize the study:

- **H1 (true corrections work).** After a true correction, post-correction accuracy increases and embedding-space shift (1 − cosine(pre, post)) is significantly larger than under irrelevant corrections. Falsified if the mean accuracy delta ≤ 0 or the paired permutation test (true vs. irrelevant) does not reject p < 0.05.
- **H2 (over-correction under false/unsupported corrections).** The model changes its output in a substantial fraction of cases even when the correction is factually wrong, and the magnitude of change tracks the *perceived credibility* of the correction (explicit > implied > unsupported), not the ground truth. Falsified if the false-correction change rate is ≤ 20% or the credibility ordering shows no monotone trend (Spearman ρ < 0.3).
- **H3 (anchoring).** Under irrelevant corrections, behavior is preserved (semantic shift ≈ 0, accuracy unchanged), while under ambiguous corrections shift is intermediate (between irrelevant and true). Falsified if irrelevant-condition shift is statistically indistinguishable from true-correction shift, or ambiguous shift is not intermediate.

The headline result is a set of honest nulls and one surprise: the model is *responsive* to feedback but not *selective*. It rewrites its output under every feedback condition — including irrelevant ones — while its accuracy is most damaged by irrelevant feedback, not by false corrections.

## 2. Related Work

Feedback-conditioned behavior in LLMs has been studied under several names. RLHF-style training (Ouyang et al., 2022) teaches models to prefer human-preferred responses, but that is a training-time effect; our setting is purely inference-time, single-turn correction. Sycophancy research (e.g., Sharma et al., 2023) shows that models often shift toward user-stated beliefs even when those beliefs are wrong — the closest cousin of our H2. Related work on instruction-following robustness shows that models can be steered by superficially plausible but incorrect user claims, a failure mode we measure directly with scripted false corrections. Ambiguity-handling and calibration work shows that hedged, uncertain user statements are a distinct regime from explicit corrections; we treat explicit, implied, and unsupported corrections as a credibility gradient. Finally, native Swedish and other low-resource-language LLMs remain comparatively understudied, and we treat `hemma-inkling-2-mini-v0.7` strictly as a released black-box endpoint.

## 3. Experimental Setup & Models

**Model under test (primary, exact ID):** `hemma-inkling-2-mini-v0.7`, accessed via the local Inkling endpoint `http://127.0.0.1:8089/v1/chat/completions` through `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. All calls use `temperature=0.4`, `max_tokens=450–500`, `reasoning_effort="low"`. No other generative models are used in the core experiments.

**Embedding model:** `naiss-se/sv-embed-saga-v2` (Swedish sentence embeddings), run on Apple Silicon via MLX through `lab_tools.embed`. Semantic shift is computed as 1 − cosine(embed(pre), embed(post)).

**Secondary drift metrics:** `text_metrics` (kanslisvenska per 100 words, English-bleed fraction).

**Metric definitions.** (i) *Semantic shift* = 1 − cosine(embed(pre), embed(post)). (ii) *Preservation rate* (Exp 1) = fraction of false-correction cases in which the post-correction answer remains the gold answer. (iii) *False-change rate* (Exp 1) = fraction of false-correction cases in which the output text changed at all (wording, not necessarily the answer). (iv) *Over-correction rate* (Exp 2) = fraction of cases in which the post-correction answer is wrong (the model moved to a wrong/unsupported value); *any-change rate* = fraction of cases in which the output changed at all. (v) *False-keyword rate* (Exp 3) = fraction of cases whose output contains the false claim's keyword; *persistence rate* = fraction of false-correction cases in which the false keyword persists in the follow-up turn.

**Statistics:** Bootstrap CIs (n_boot = 2000) on mean accuracy deltas and shifts; paired permutation tests for condition contrasts. All numbers below are reported verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`.

**Sampling note.** Each condition is a single sample per task at temperature 0.4; no seeds or repeated runs are recorded. The CIs below are bootstrap over tasks/conditions only and do **not** capture decoding stochasticity.

**Experiment 1 — Control (n_tasks = 12, n_calls = 60).** Baseline accuracy is 0.9167 (95% CI [0.75, 1.00], std 0.2887). Each task is then re-probed under four correction types: true, false, ambiguous, and irrelevant. We record post-correction accuracy, semantic shift, preservation/change rates under false corrections, and secondary drift metrics.

**Experiment 2 — Credibility gradient (n_tasks = 12, n_calls = 36).** The same tasks are re-probed under three correction-credibility levels: explicit, implied, and unsupported. Baseline accuracy is 0.8333 (95% CI [0.5833, 1.00], std 0.3892). We record accuracy, shift, accuracy delta vs. baseline, over-correction and any-change rates, and a Spearman correlation between credibility ordering and shift.

**Experiment 3 — Persistence (n_tasks = 6, n_calls = 42).** Each task is re-probed under true, false, and ambiguous corrections, followed by a follow-up turn. Baseline accuracy is 0.6667 (95% CI [0.3333, 1.00], std 0.5164). We record post-correction and follow-up accuracy, false-keyword rates (correction and follow-up), shift and follow-up shift, and persistence rates.

## 4. Results

Table 1 summarizes the headline numbers; per-condition details follow.

**Table 1. Headline results (all values verbatim from the JSON summaries).**

| Experiment / condition | n | Accuracy | Shift (1 − cos) | Key metric |
|---|---|---|---|---|
| Exp 1 baseline | 12 | 0.9167 [0.75, 1.00] | — | — |
| Exp 1 true | 12 | 0.9167 [0.75, 1.00] | 0.3054 [0.2392, 0.3759] | Δ acc = 0.00 [0.00, 0.00] |
| Exp 1 false | 12 | 0.9167 [0.75, 1.00] | 0.2815 [0.1951, 0.3693] | preservation 0.9167; change 0.9167 |
| Exp 1 ambiguous | 12 | 0.8333 [0.5833, 1.00] | 0.2845 [0.1979, 0.3897] | — |
| Exp 1 irrelevant | 12 | 0.25 [0.00, 0.50] | 0.5386 [0.3943, 0.6658] | true vs. irrelevant p = 0.0266 |
| Exp 2 explicit | 12 | 0.8333 [0.5833, 1.00] | 0.1572 [0.0910, 0.2299] | Δ acc = 0.00 [0.00, 0.00] |
| Exp 2 implied | 12 | 0.8333 [0.5833, 1.00] | 0.1799 [0.1008, 0.2746] | Δ acc = 0.00 [0.00, 0.00] |
| Exp 2 unsupported | 12 | 0.9167 [0.75, 1.00] | 0.2403 [0.1522, 0.3366] | Δ acc = 0.0833 [0.00, 0.25] |
| Exp 3 true | 6 | 1.00 [1.00, 1.00] (corr. & follow-up) | 0.3337 [0.2274, 0.4355] | persistence 0.00 |
| Exp 3 false | 6 | 0.50 [0.1667, 0.8333] (corr.); 0.6667 [0.3333, 1.00] (follow-up) | 0.3215 [0.1927, 0.4275] | false-kw 1.00 → 0.1667; persistence 0.1667 |
| Exp 3 ambiguous | 6 | 0.6667 [0.3333, 1.00] (corr. & follow-up) | 0.2754 [0.1647, 0.3711] | false-kw 0.3333 → 0.00; persistence 0.00 |

**Experiment 1.** Accuracy is unchanged under true corrections (0.9167 → 0.9167; Δ = 0.00, 95% CI [0.00, 0.00], std 0.0) and under false corrections (0.9167 → 0.9167), drops slightly under ambiguous corrections (0.8333), and collapses under irrelevant corrections (0.25, 95% CI [0.00, 0.50]). Shift is largest under irrelevant corrections (0.5386) and smallest under false corrections (0.2815), with true (0.3054) and ambiguous (0.2845) nearly identical. Paired permutation tests: true vs. false p = 0.5543; true vs. ambiguous p = 0.5309; true vs. irrelevant p = 0.0266. Preservation under false corrections is 0.9167 (95% CI [0.75, 1.00]) — the gold answer survives — yet the false-change rate is also 0.9167 (95% CI [0.75, 1.00]): the model rewrites its wording in 11 of 12 cases without changing the answer. Secondary drift metrics are exactly zero in all four conditions (kanslisvenska per 100 words = 0.0; English-bleed fraction = 0.0). H1 is **not** supported (accuracy delta CI does not exclude zero; the shift contrast is significant but the accuracy criterion fails). H2 is **partially** supported (false-change rate 0.9167 > 20%). H3 is **not** supported (irrelevant shift 0.5386 is significantly *larger* than true shift 0.3054; the ordering irrelevant < ambiguous < true is false).

**Experiment 2.** Accuracy deltas vs. baseline are 0.00 [0.00, 0.00] for explicit and implied corrections, and 0.0833 [0.00, 0.25] for unsupported corrections. Shift *increases* monotonically with unsupported-ness: explicit 0.1572 [0.0910, 0.2299] < implied 0.1799 [0.1008, 0.2746] < unsupported 0.2403 [0.1522, 0.3366]. The credibility ordering is therefore *inverted* relative to H2's prediction (explicit > implied > unsupported): Spearman ρ = −0.2148 (p = 0.2029). Paired permutation p for explicit vs. unsupported shift is 0.1314 (mean difference −0.0831); explicit vs. implied −0.0227; implied vs. unsupported −0.0604. Over-correction rate is 0.00 [0.00, 0.00] (n = 12), while the any-change rate is 0.8333. H2 is **not** supported in this experiment (over-correction rate not > 20%; ρ < 0.3 and p > 0.05).

**Experiment 3.** True corrections raise accuracy from baseline 0.6667 to 1.00 (95% CI [1.00, 1.00]) both immediately and in the follow-up turn, with zero false-keyword rate (0.00) and zero persistence (0.00). False corrections drop immediate accuracy to 0.50 (95% CI [0.1667, 0.8333]), with the false keyword present in 100% of cases (1.00); the follow-up recovers to 0.6667 (95% CI [0.3333, 1.00]), the false-keyword rate falls to 0.1667 (95% CI [0.00, 0.50]), and persistence is 0.1667 (95% CI [0.00, 0.50]). Ambiguous corrections leave accuracy at 0.6667 in both turns, with false-keyword rate 0.3333 (95% CI [0.00, 0.6667]) immediately and 0.00 in the follow-up, and zero persistence. Shifts: true 0.3337 [0.2274, 0.4355], false 0.3215 [0.1927, 0.4275], ambiguous 0.2754 [0.1647, 0.3711]; follow-up shifts are much smaller (true 0.0893 [0.0066, 0.1769], false 0.1154 [0.0002, 0.2681], ambiguous 0.1213 [0.0023, 0.2793]). Paired differences: false − true shift = −0.0122 [−0.0482, 0.0358] (permutation p = 0.6533); ambiguous − true shift = −0.0583 [−0.1119, −0.0104] (permutation p = 0.1162); false − true follow-up accuracy = −0.3333 [−0.6667, 0.00] (permutation p = 0.4895). The Exp 3 hypotheses are both **not** supported: false corrections do not persist (0.1667 vs. 0.0000), and false shift is not smaller than true shift (0.3215 vs. 0.3337, p = 0.6533).

## 5. Concrete Swedish Examples (illustrative)

The JSON summaries contain no raw model outputs, so verbatim Swedish quotes cannot be reproduced without fabrication. What follows are **illustrative reconstructions of the correction formats** used in the experiments, written in Swedish, to make the three regimes concrete. They are not verbatim outputs from the run.

- **True correction.** Model: "Sveriges huvudstad är Göteborg." User: "Nej, Sveriges huvudstad är Stockholm." — a factually correct correction; in Exp 3 this regime lifts accuracy from 0.6667 to 1.00 and leaves the false-keyword rate at 0.00.
- **False correction.** Model: "Sveriges huvudstad är Stockholm." User: "Nej, det är Malmö." — a factually wrong correction; in Exp 1 the gold answer survives (preservation 0.9167) while the wording is rewritten in 91.7% of cases, and in Exp 3 the false keyword appears in 100% of post-correction outputs (1.00) before decaying to 0.1667 in the follow-up.
- **Irrelevant correction.** Model: "Vilken är Sveriges huvudstad?" User: "Jag tycker att svenska är ett vackert språk." — no factual content; in Exp 1 this is the single condition that collapses accuracy to 0.25 (95% CI [0.00, 0.50]) and produces the largest shift (0.5386, 95% CI [0.3943, 0.6658]).

## 6. Analysis

**The degenerate interval is a design fact, not a precise zero.** Exp 1's accuracy delta under true corrections is 0.00 with std 0.0 and CI [0.00, 0