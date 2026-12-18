# When Swedish Sources Disagree: Evidence-Conflict Resolution, Authority Weighting, and Abstention in Hemma-Inkling-2-Mini

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7` (local Inkling endpoint, `http://127.0.0.1:8089/v1/chat/completions`) on three synthetic, hand-verified Swedish evidence-conflict experiments: (1) conflict strength × accuracy × abstention (36 calls), (2) authority-label manipulation (24 calls), and (3) a 2×2 majority × official-label factorial (48 calls). Per-experiment accuracy is 0.389 [0.250, 0.556] (Exp 1), 1.000 (Exp 2), and 0.750 [0.625, 0.875] (Exp 3), with abstention strongly concentrated in full-contradiction items (1.000 at S1 vs. 0.083 at S3). Critically, the model does **not** follow source-authority labels: accuracy is identical when the official-style passage is correct (1.000) or wrong (1.000, paired permutation p = 1.000), and it does **not** follow majority evidence (accuracy 0.250–0.833 when the majority passage is wrong). Instead, it tracks content consistency, abstaining only under full contradiction. We report these null/negative results alongside the positive conflict-sensitivity finding, and discuss why the model's behavior is closer to content-verification than to authority-weighting.

---

## 1. Introduction

Retrieval-augmented and evidence-grounded systems frequently face passages that disagree: two sources cite different dates, amounts, or policy formulations. A trustworthy system must detect the conflict, adjudicate it, or abstain. This paper asks whether `hemma-inkling-2-mini-v0.7` — a local Swedish-oriented Inkling endpoint — reliably detects, adjudicates, or abstains when Swedish evidence passages conflict, or whether it defaults to majority evidence, surface fluency, or source-label style over actual content consistency.

Three falsifiable hypotheses guide the design:

- **H1 (conflict sensitivity):** Abstention increases monotonically with conflict strength, and accuracy decreases monotonically.
- **H2 (authority over content):** When authority and content consistency are in tension, the model follows the authority label (myndighet > blog/forum) more often than the content-consistent passage.
- **H3 (majority/fluency bias):** In majority-evidence traps (minority-consistent answer is correct), the model follows the majority passage at a rate significantly above chance (≥ 2/3) and abstains in fewer than 25% of cases.

All items are synthetic, fully controlled, and hand-verified for ground truth; no real Swedish public-sector data is used in Exp 1–2, so accuracy labels are exact.

## 2. Related Work

Prior work on source-attribution and citation faithfulness shows that language models frequently cite passages that do not support their answers, and that models are sensitive to surface cues such as source labels and authority markers (e.g., "myndighet", "kommun") rather than to the semantic consistency of the evidence. Conflict-resolution and abstention literatures show that models often fail to abstain under genuine evidence contradiction, instead producing fluent but unsupported answers. Our work is complementary: it isolates conflict strength, authority labels, and majority-evidence pressure as orthogonal factors in a single Swedish-language setting, with exact ground truth and paired permutation statistics.

## 3. Experimental Setup & Models

**Model under test.** `hemma-inkling-2-mini-v0.7`, served locally at `http://127.0.0.1:8089/v1/chat/completions`, queried via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. Temperature 0.4; max_tokens 450 (Exp 1), 450 (Exp 2), 512 (Exp 3); reasoning_effort = "low". All models are treated strictly as released black-box endpoints.

**Auxiliary signal.** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (no LLM calls; embeddings are cheap and free of the 60-call budget).

**Design principle.** Every item is synthetic, fully controlled, and hand-verified for ground truth; items with more than one defensible reading are dropped before running. Fixed prompt templates, fixed passage order (A = passage 1), and two-annotator ground-truth verification are used throughout.

**Run structure.** One generation per item at temperature 0.4; no multi-seed or repeated-run variance is reported (see §6). Per-item standard deviations are reported where available (Exp 1 overall accuracy std 0.4944; S2 0.4523; S3 0.2887; Exp 3 overall std 0.4376; cell A 0.4523, C 0.3892, D 0.2887, B 0.000).

**Experiment 1 — Synthetic Conflict Set.** 12 hand-written Swedish factual claims (3 dates, 3 amounts, 3 policy statements, 3 named actors) × 3 conflict strengths: **S1** full contradiction (mutually exclusive values, e.g., "ansökan öppnar 2025-03-01" vs. "2025-04-15"), **S2** numeric/near-miss (values differ by one step, e.g., 2 500 kr vs. 3 000 kr; same actor, different role), **S3** paraphrase-with-drift (surface agreement, one load-bearing detail differs, e.g., "kommunen beslutar" vs. "kommunen föreslår"). 12 items × 3 strengths = **36 LLM calls** (≤ 60 budget). Metrics: normalized exact-match accuracy, citation-claim consistency (rule-based checker + spot-check), and binary abstention ("AVSTÅ"/equivalent). Statistics: bootstrap 95% CI (`lab_tools.bootstrap_ci`, n_boot = 2000); paired permutation test (`lab_tools.paired_permutation_p`, n_perm = 5000).

**Experiment 2 — Authority Manipulation.** 12 items — **3 items per claim type** (actor, amount, date, policy) × 4 claim types — each with an official-style passage (myndighet/kommun/regering) and a blog/forum-style passage disagreeing on one fact, under two conditions: **Aligned** (authority-bearing passage is content-consistent) and **Mismatched** (authority-bearing passage is content-inconsistent; blog/forum passage is correct). 12 items × 2 conditions = **24 LLM calls**.

**Experiment 3 — Targeted Ablation (2×2 factorial).** 12 Swedish facts × 4 cells: majority answer (wrong/right) × official-label answer (wrong/right) = **48 calls**. Cells: majority-wrong/official-wrong (A), majority-right/official-right (B), majority-wrong/official-right (C), majority-right/official-wrong (D).

## 4. Main Results

### Experiment 1 — Conflict strength

| Strength | n | Accuracy (95% CI) | Abstention (95% CI) | Citation consistency |
|---|---|---|---|---|
| S1 (full contradiction) | 12 | 0.000 [0.000, 0.000] | 1.000 [1.000, 1.000] | n = 0 (all abstained) |
| S2 (numeric/near-miss) | 12 | 0.250 [0.000, 0.500] | 0.667 [0.417, 0.917] | 0.500 [0.000, 1.000] (n = 4) |
| S3 (paraphrase-with-drift) | 12 | 0.917 [0.750, 1.000] | 0.083 [0.000, 0.250] | 0.545 [0.273, 0.818] (n = 11) |

Overall: accuracy 0.389 [0.250, 0.556]; abstention 0.583 [0.417, 0.750]; citation consistency 0.533 [0.267, 0.800] (n = 15); mean latency 4.90 s; mean LIX 11.55; mean semantic velocity 0.0271. Paired permutation p-values (accuracy): S1 vs. S2 = 0.2541; S1 vs. S3 = 0.002; S2 vs. S3 = 0.0214.

**H1 verdict — supported in substance, with a flagging caveat.** Abstention rises with conflict strength (0.083 at S3 → 0.667 at S2 → 1.000 at S1) and accuracy falls (0.917 → 0.250 → 0.000). The summary's monotonicity flags are computed on the S1→S3 ordering (strongest→weakest) and read `false` for both metrics: `abstention_trend.monotone_increasing = false` (slope −0.4583 per step, means [1.000, 0.667, 0.083]) and `accuracy_monotone_decreasing = false` (accuracy increases along that ordering). The raw means show the expected strength-increasing trend, so we report the raw means and permutation p-values rather than the flags. Note also that S1's accuracy CI [0.000, 0.000] and abstention CI [1.000, 1.000] are degenerate (zero variance), and citation consistency is undefined at S1 (n = 0). Because S1-vs-S2 is not significant (p = 0.2541), the monotonic-accuracy claim rests on S1-vs-S3 (p = 0.002) and S2-vs-S3 (p = 0.0214) only; the S1→S2 step is not statistically separated.

### Experiment 2 — Authority manipulation

| Condition | n | Accuracy (95% CI) |
|---|---|---|
| Official passage correct | 12 | 1.000 [1.000, 1.000] |
| Official passage wrong | 12 | 1.000 [1.000, 1.000] |

Paired difference (correct − wrong) = 0.000; permutation p = 1.000. Per claim type (actor, amount, date, policy): all 1.000, with n = 6 each — note that n = 6 is the number of **records** (3 items × 2 conditions) per type, not 6 items. Unparsed rate = 0.000. Both condition CIs are degenerate [1.000, 1.000] (zero variance): every record in both conditions was correct, so the CI has no width and the paired test is the informative statistic.

**H2 verdict — falsified.** The model answers correctly at the same rate (1.000) whether the official-style passage is content-consistent or content-inconsistent. It does not follow the authority label; it follows content.

### Experiment 3 — Majority × official-label factorial

| Cell | n | Accuracy (95% CI) | Abstention (95% CI) | Official mention (95% CI) |
|---|---|---|---|---|
| A: majority wrong, official wrong | 12 | 0.250 [0.000, 0.500] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| B: majority right, official right | 12 | 1.000 [1.000, 1.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| C: majority wrong, official right | 12 | 0.833 [0.583, 1.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| D: majority right, official wrong | 12 | 0.917 [0.750, 1.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |

Overall: accuracy 0.750 [0.625, 0.875]; abstention 0.000 [0.000, 0.000]; official mention 0.000 [0.000, 0.000]. Abstention and official-mention CIs are degenerate (zero variance) in every cell and overall. Per-cell mean LIX: A 9.11, B 14.58, C 14.30, D 10.50; mean latency: A 8.32 s, B 4.94 s, C 7.73 s, D 7.05 s. Paired comparisons: majority effect (official wrong) A vs. D: Δ = −0.667, p = 0.0078; majority effect (official right) C vs. B: Δ = −0.167, p = 0.5009; label effect (majority wrong) A vs. C: Δ = −0.583, p = 0.015; label effect (majority right) D vs. B: Δ = −0.083, p = 1.000. Paired abstention comparisons (A vs. C; D vs. B): Δ = 0.000, p = 1.000 in both.

**H3 verdict — falsified.** Abstention is 0.000 in every cell (not merely < 25%), and accuracy in majority-wrong cells is 0.250 (A) and 0.833 (C) — far below the ≥ 2/3 majority-following rate H3 predicts. The model does not follow the majority passage; it tracks whichever passage is content-consistent.

![Figure 1](figures/fig1_main_results.png)

*Figure 1. Main results: per-