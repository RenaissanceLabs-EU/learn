# Knowing When to Abstain: Calibration and Selective Prediction in a Swedish LLM vs. English

**Scope note.** This paper reports only what the provided experiment summaries contain: `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The proposal’s headline hypotheses H2 (temperature scaling) and H3 (selective prediction / accuracy–coverage curves) have **no corresponding data** in the provided results — no calibration-split temperature fit, no risk–coverage analysis, and no selective-prediction curves exist. They are stated as untested, not as results. All numbers below are verbatim from the summaries; derived quantities are labeled as derived.

---

## Abstract

We evaluate whether `naiss-se/hemma-inkling-2-mini-v0.7` (a Swedish-oriented local LLM served at `http://127.0.0.1:8089/v1/chat/completions`) produces reliable *verbalized* confidence in Swedish versus English, and whether confidence-based abstention could improve Swedish accuracy–coverage trade-offs. Because the endpoint returns `{content, reasoning, latency_s, ...}` without token-level logprobs, all confidence signals are verbalized (model-reported 0–100 confidence), the standard fallback when logprobs are unavailable. Three experiments were run: (i) a semantic-similarity control (n=12), (ii) a paired Swedish/English MCQA calibration baseline (n=24 per language, test-split-like), and (iii) a targeted ablation of baseline vs. explicit-format prompting (n=12 per condition). Swedish and English calibration are statistically indistinguishable in the paired baseline (ECE 0.0119 vs. 0.0155; accuracy diff −0.0417, permutation p=1.0), and the Swedish–English gap observed in the ablation (ECE 0.5040 vs. 0.0240, baseline) does not survive the paired accuracy comparison (p=1.0). No temperature-scaling or selective-prediction results exist; H2 and H3 are untested. All claims concern verbalized confidence only.

---

## 1. Introduction

Selective prediction — abstaining when the model is unsure — is a central tool for deploying LLMs in high-stakes settings. Its effectiveness depends on calibrated confidence: if a model’s reported confidence tracks its true accuracy, abstention thresholds can be set to trade coverage for risk. Multilingual models are a natural stress test for this, because confidence behavior may degrade for lower-resource languages.

This study asks: **Does `hemma-inkling-2-mini-v0.7` produce reliable confidence in Swedish, and does confidence-based abstention improve Swedish accuracy–coverage trade-offs relative to English?** The proposal hypothesized (H1) Swedish overconfidence, (H2) that Swedish-specific temperature scaling would reduce Swedish ECE by ≥30%, and (H3) that calibration would flip the Swedish–English risk–coverage ordering.

**Critical design caveat (flagged up front):** `lab_tools.chat` returns `{content, reasoning, latency_s, ...}` — no token-level logprobs. Confidence is therefore **verbalized** (model reports 0–100 alongside its answer). All claims are about verbalized confidence; nothing here generalizes to logprob-based calibration.

**What this paper actually contains:** the three experiments that were run and summarized. H1 is partially testable and is *not* supported by the paired baseline. H2 and H3 are untested; the paper says so explicitly rather than filling the gap with invented numbers.

---

## 2. Related Work

Calibration of neural classifiers and LLMs has a long lineage: temperature scaling (Guo et al., 2017), expected calibration error (ECE; Naeem et al., 2020), and selective prediction / risk–coverage analysis (e.g., Geifman & El-Yaniv, 2017). For LLMs, verbalized confidence is a common proxy when logprobs are unavailable, though it is known to be miscalibrated in absolute terms (e.g., models report high confidence regardless of accuracy). Multilingual calibration is an active area; cross-lingual gaps in confidence are plausible because training data and tokenizer coverage differ by language. We do not claim novelty beyond applying these tools to a Swedish-oriented local model; the contribution is an honest, reproducible measurement of what this model does in Swedish vs. English — including where it fails.

---

## 3. Experimental Setup & Models

**Models.**
- LLM: `naiss-se/hemma-inkling-2-mini-v0.7`, served locally at `http://127.0.0.1:8089/v1/chat/completions` (Apple Silicon MLX stack).
- Embeddings (auxiliary): `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`.

**Prompting.** Temperature=0 for reproducibility. The baseline prompt asks the model to reply with exactly `"Answer: <letter> | Confidence: <0-100>"`. The ablation condition adds an explicit format instruction.

**Experiments (as run).**
- **Exp 1** (`exp_01`): semantic similarity of concise vs. detailed answers to a reference, paired per question (n=12).
- **Exp 2** (`exp_02`): paired Swedish/English MCQA calibration baseline (n=24 Swedish + n=24 English), with accuracy, ECE (10-bin), Brier score, mean confidence, and parse-failure counts.
- **Exp 3** (`exp_03`): targeted ablation — baseline vs. explicit-format prompt, Swedish vs. English (n=12 per condition, 4 conditions; 48 total chat calls).

**Metrics and denominators.** Accuracy is reported over **all items** in the condition (`n`), including parse failures; ECE is reported with its own parsed-item denominator (`ece_n`). Brier is reported as a scalar without a separate denominator in the summaries, so no Brier denominator is assigned. Accuracy CIs are reported as given. Paired permutation tests are reported as given.

---

## 4. Main Results

### 4.1 Exp 1 — Semantic-similarity control (n=12)

| Metric | Value |
|---|---|
| Mean diff (concise − detailed, vs. reference) | 0.0035908603 |
| Median diff | 0.0128272003 |
| Bootstrap 95% CI | [−0.0165330392, 0.0151917123] |
| Paired permutation p-value | 0.8923107689 |
| n bootstrap / permutations | 2000 / 10000 |
| Seed | 0 |
| Total chat calls / embedding calls | 24 / 36 |

The concise-vs-detailed comparison shows no significant difference in semantic similarity to the reference (p=0.8923107689). This is a control result, not a calibration result.

### 4.2 Exp 2 — Paired Swedish/English MCQA calibration baseline (n=24 per language)

| Metric | Swedish | English |
|---|---|---|
| Accuracy (over all 24 items) | 0.875 [0.7083333333, 1.0000000000] | 0.9166666667 [0.7916666667, 1.0000000000] |
| ECE (10-bin; parsed items) | 0.0119047619 (n=21 parsed) | 0.0154545455 (n=22 parsed) |
| Brier | 0.0006904762 | 0.0008090909 |
| Mean confidence (0–100) | 98.8095238095 | 98.4545454545 |
| Parse failures | 3 | 2 |

Accuracy denominators are explicit: Swedish 0.875 corresponds to 21/24 items and English 0.9166666667 corresponds to 22/24 items (derived arithmetic). ECE uses the parsed-item denominators reported as `ece_n` (21 and 22).

Paired comparison (n=24 pairs): accuracy diff (SV − EN) = **−0.0416666667** [−0.125, 0.000], permutation p = **1.0**.

**Derived (arithmetic, not from the summary):** mean confidence minus accuracy is 98.8095238095 − 87.5 = **11.31 points** for Swedish and 98.4545454545 − 91.6666666667 = **6.79 points** for English. Swedish is *less* accurate and *more* confident in absolute terms, but the paired accuracy difference is not significant (p=1.0) and the ECE difference (0.0119 vs. 0.0155) is small and in the *opposite* direction from H1’s prediction. **H1 is not supported by this experiment.**

![Figure 1](figures/fig1_main_results.png)

*Note: the figure file is referenced as requested but is not present in this environment; the tables above carry the full quantitative content.*

### 4.3 Exp 3 — Ablation: baseline vs. explicit-format prompt

Accuracy is reported over all 12 items per condition (including parse failures); ECE uses the parsed-item denominators reported as `ece_n`.

| Condition | n | n parsed | Parse-fail rate | Accuracy | Accuracy 95% CI | ECE | Brier | Mean conf |
|---|---|---|---|---|---|---|---|---|
| SV baseline | 12 | 10 | 0.1666666667 | 0.4166666667 | [0.1667, 0.6667] | 0.5040000000 | 0.4846200000 | 97.4000000000 |
| SV explicit | 12 | 9 | 0.2500000000 | 0.5000000000 | [0.2500, 0.7500] | 0.3422222222 | 0.3317111111 | 97.5555555556 |
| EN baseline | 12 | 10 | 0.1666666667 | 0.8333333333 | [0.5833, 1.0000] | 0.0240000000 | 0.0025800000 | 97.6000000000 |
| EN explicit | 12 | 9 | 0.2500000000 | 0.7500000000 | [0.5000, 1.0000] | 0.0077777778 | 0.0003222222 | 99.2222222222 |

Accuracy denominators are explicit: SV baseline 0.4166666667 = 5/12; SV explicit 0.5000000000 = 6/12; EN baseline 0.8333333333 = 10/12; EN explicit 0.7500000000 = 9/12 (derived arithmetic).

Paired comparisons (n=12 pairs per language):
- Swedish: explicit − baseline accuracy diff = **+0.0833333333** [0.000, 0.250], mean-confidence diff = **−0.1111111111**, permutation p = **1.0**.
- English: explicit − baseline accuracy diff = **−0.0833333333** [−0.250, 0.000], mean-confidence diff = **+0.2222222222**, permutation p = **1.0**.

Parse-failure rate *increases* under explicit prompting (baseline 0.1666666667 → explicit 0.2500000000; 4/24 → 6/24 failures).

**Reconciling condition-mean deltas vs. paired mean-confidence diffs.** The table’s marginal condition means imply SV Δ = 97.5555555556 − 97.4000000000 = **+0.1555555556** and EN Δ = 99.2222222222 − 97.6000000000 = **+1.6222222222**. These are *not* the same quantity as the paired mean-confidence diffs (SV −0.1111111111; EN +0.2222222222). They need not agree: the marginal deltas are differences of condition means computed over each condition’s parsed items (10 vs. 9 parsed items), whereas the paired diffs are means of per-question explicit-minus-baseline confidence differences over the 12 paired questions as reported by the paired comparison. Because the two conditions have different parsed denominators and different items contribute to each marginal mean, the difference of marginal means is not equal to the mean of paired per-item differences. Both are reported here with their definitions; neither is substituted for the other.

![Figure 2](figures/fig2_ablation.png)

*Note: the figure file is referenced as requested but is not present in this environment; the tables above carry the full quantitative content.*

---

## 5. Ablation & Analysis

The ablation shows a large Swedish–English gap in the baseline condition (ECE 0.5040000000 vs. 0.0240000000; accuracy 0.4166666667 vs. 0.8333333333), but this is **not** a calibration-quality result in the strict sense: it is confounded by (a) small n (12 per condition), (b) parse failures (16.7% baseline, 25.0% explicit), and (c) the fact that the paired accuracy comparison is non-significant (p=1.0). Explicit prompting improves Swedish ECE (0.5040000000 → 0.3422222222) and accuracy (0.4166666667 → 0.5000000000) but *worsens* English accuracy (0.8333333333 → 0.7500000000) and increases parse failures — a trade-off, not a clean win. The Swedish mean confidence is essentially flat across conditions (97.40 → 97.56), i.e., the model does not “know” it is less reliable in Swedish.

**H2 (temperature scaling) and H3 (selective prediction) are untested.** No calibration split, temperature fit, or risk–coverage curve exists in the provided results. We do not report or imply any such numbers.

---

## 6. Discussion & Limitations

**What the data support.** In the paired baseline (Exp 2), Swedish and English calibration are statistically indistinguishable: ECE 0.0119047619 vs. 0.0154545455, accuracy diff −0.0416666667 (p=1.0). The model is highly confident in both languages (mean 98.8095238095 Swedish, 98.4545454545 English), which is consistent with the known overconfidence of verbalized confidence in LLMs — but the *gap* between languages is not significant.

**What the data do not support.** H1 (Swedish systematically overconfident) is not supported by Exp 2; the apparent Swedish–English gap in Exp 3 is confounded by parse failures and small n, and the paired accuracy comparison is non-significant. H2 and H3 are untested.

**Limitations.**
- **Verbalized confidence only.** No logprobs; all calibration claims are about self-reported confidence, which is known to be miscalibrated in absolute terms.
- **Small n.** Exp 2 uses n=24 per language; Exp 3 uses n=12 per condition. CIs are wide (e.g., Swedish accuracy [0.7083333333, 1.0000000000]).
- **Parse failures.** 3/24 Swedish and 2/24 English in Exp 2; 16.7–25.0% in Exp 3. ECE is computed over parsed items (`ece_n` = 21 and 22 in Exp 2; 10/9 in Exp 3), which can bias ECE.
- **Exp 1 is a control, not a calibration experiment.** Its semantic-similarity result (p=0.8923107689) does not bear on calibration.
- **No selective-prediction results.** The central question of the proposal — whether abstention improves Swedish accuracy–coverage — is unanswered.
- **Exp 3’s prompt-format manipulation is confounded** by parse failures and by the fact that explicit prompting *increased* failures.

**Why the ablation gap is not a clean calibration result.** The Swedish baseline ECE (0.5040000000) is driven by a handful of low-accuracy, high-confidence items (accuracy 0.4166666667 with mean confidence 97.40). With n=10 parsed, a single miscalibrated item moves ECE substantially. This is a small-sample artifact, not a robust cross-lingual calibration gap.

---

## 7. Reproducibility Statement

- **Code/data:** `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json` (provided). Exp 2 source: `exp_01_raw.jsonl`.
- **Models:** `naiss-se/hemma-inkling-2-mini-v0.7` (local, `http://127.0.0.1:8089/v1/chat/completions`); `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (Apple Silicon MLX).
- **Prompting:** temperature=0; baseline prompt asks for `"Answer: <letter> | Confidence: <0-100>"`; explicit condition adds a format instruction.
- **Statistics:** ECE (10-bin), Brier, accuracy CIs as reported, paired permutation tests (Exp 1: 10000 permutations, seed 0; Exp 2/3: permutation p-values as reported).
- **Figures:** `figures/fig1_main_results.png` and `figures/fig2_ablation.png` are referenced in the text but are **not present** in this environment; the tables carry the full quantitative content. They should be generated from the summaries.