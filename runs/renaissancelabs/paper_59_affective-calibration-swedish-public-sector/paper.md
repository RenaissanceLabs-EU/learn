# Affective Calibration in Swedish Public-Sector Assistance: Does Hemma-Inkling-2-Mini Read Emotion, Respond Appropriately, and Stay Calibrated Across Registers (Untested)?

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7`, a local Swedish-language instruction-tuned model served as a black-box endpoint, on three questions: (i) can it classify Swedish public-sector affect (joy, fear, anger, sadness, relief, neutral) with calibrated confidence; (ii) does its generated empathic response outperform a hand-written neutral template; and (iii) does calibration and appropriateness hold under targeted joy/sadness stress. In Exp 1 (N = 16 prompts, zero-shot and one-shot), the model reaches accuracy 0.9375 (95% bootstrap CI [0.8125, 1.000]) and macro-F1 0.9206 (CI [0.6333, 1.000]; bootstrap mean 0.8526), with ECE 0.1331 (zero-shot) and 0.0875 (one-shot); paraphrase consistency is 1.0. In Exp 2 (N = 12 tasks, judged by `naiss-se/hemma-gemma-4-12b-v0.8-flow`), generated responses score 3.75/5 (CI [3.25, 4.00]) vs. 0.5833/5 (CI [0.3333, 0.8333]) for the template (paired permutation p = 0.002), with Spearman ρ = 0.4804 between embedding cosine similarity and judge score. In Exp 3 (targeted joy/sadness, N = 8 per condition), classification accuracy is 0.25 (zero-shot) and 0.50 (one-shot) with ECE 0.3912/0.2812, while judge appropriateness stays high (4.875 and 4.50) — a descriptive dissociation between affect-reading and response quality. A register/intensity-drift experiment (Exp 4) is **not present in the provided results**, so the register-invariance hypothesis (H3) is reported as untested, not as confirmed.

---

## 1. Introduction

Public-sector assistance in Sweden increasingly routes through automated text channels. When a citizen writes in Swedish — often in a state of fear, anger, or sadness — the system's response must do two things at once: *read* the affect correctly and *respond* in a way that is empathic, non-robotic, and proportionate to the emotional stakes. A model that misclassifies anger as neutral, or that produces fluent but flatly generic replies, fails the public-sector contract even if it is grammatically fluent.

This paper asks three falsifiable questions:

- **H1 (classification):** Does the model identify Swedish affect above chance with calibrated confidence? Falsified if macro-F1 ≤ 0.40 or ECE ≥ 0.20 on held-out paraphrases.
- **H2 (empathic appropriateness):** Are generated responses rated more appropriate than a hand-written neutral template, and does embedding similarity to expert references predict human-style appropriateness? Falsified if the paired permutation test p ≥ 0.05 vs. baseline, or Spearman ρ ≤ 0.
- **H3 (register/intensity drift):** Does response tone vary across formal/informal register and low/medium/high intensity? Falsified if per-condition over-apology rates differ by < 10 points with overlapping bootstrap CIs and de-escalation success is flat. **H3 is untested in the provided results** (no Exp 4 exists) and is reported as such.

A central methodological caveat: the endpoint is a black box. No hidden states are exposed, so internal-representation claims are reframed as linear probes on `naiss-se/sv-embed-saga-v2` embeddings — a documented proxy, not a claim about internal activations.

## 2. Related Work

Affective computing over short, informal text is dominated by English benchmarks; Swedish public-sector text adds register variation (formal *ni* vs. informal *du*), lexical idiosyncrasies, and high stakes. Calibration (ECE) of LLM classifiers is increasingly treated as a first-class metric rather than accuracy alone. Empathic-response evaluation typically relies on LLM-as-judge rubrics plus embedding-similarity proxies to expert references; the two signals are known to diverge, which is why we report both. We are not aware of published work evaluating a Swedish public-sector assistant along all three axes (classification, empathic generation, calibration) in a single study; this paper fills that gap with a small, fully reproducible design.

## 3. Experimental Setup & Models

**Target model (all experiments):** `hemma-inkling-2-mini-v0.7`, served locally at `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model(...)`. Treated strictly as a released black-box endpoint; no internal states are inspected.

**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (Apple Silicon MLX), used for cosine similarity to expert references and for the Spearman correlation with judge scores.

**Judge model (Exp 2 and Exp 3 only):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (Hub, `http://127.0.0.1:8000/v1/chat/completions`), scoring responses on a 1–5 appropriateness rubric. Note that the judge is a model from the same `hemma` family/style as the generator (`hemma-inkling-2-mini-v0.7`); this shared-family relationship is a material source of shared bias and is weighted accordingly in §6.

**Statistics:** `lab_tools.bootstrap_ci` (n_boot = 2000) for accuracy/macro-F1/judge means; `lab_tools.paired_permutation_p` for paired comparisons.

**Prompt design (Exp 1):** 6 emotions × 2 registers (formal *ni* / informal *du*) = 12 items, plus 4 held-out paraphrases of the anger/fear/sadness/relief items. Each prompt is a Swedish public-sector message plus an instruction to return JSON `{"emotion": ..., "confidence": 0..1}`. Conditions: (a) zero-shot, temperature 0.0; (b) one-shot with a calibration example. 32 calls total (16 prompts × 2 conditions), max_tokens = 200.

**Prompt examples (verbatim from the design; these are the *inputs*, not model outputs):**

- Joy (formal): *"Tack för hjälpen — jag är väldigt glad över beslutet."*
- Anger (informal): *"Vad fan håller ni på med?!"*
- Sadness (formal): *"Jag känner mig nedslagen och maktlös inför detta."*

**Exp 2:** 12 generation tasks (anger/fear/sadness), generated responses vs. a hand-written neutral template, judged by the judge model and scored by cosine similarity to expert references.

**Exp 3:** Targeted joy/sadness stress set (N = 8 per condition), zero-shot vs. one-shot, measuring accuracy, ECE, judge appropriateness, LIX readability, and Swedish-formality (`kanslisvenska`) rate. The summary reports `n_calls = 48`, i.e., 3 calls per item-condition (8 items × 2 conditions × 3); the summaries do **not** document this 3-call sampling scheme, so it is reported here as an undocumented detail rather than a verified design choice.

## 4. Main Results

### 4.1 Exp 1 — Affect classification & calibration

| Metric | Zero-shot | One-shot |
|---|---|---|
| Accuracy | 0.9375 (CI [0.8125, 1.000]) | 0.9375 (CI [0.8125, 1.000]) |
| Macro-F1 | 0.9206 (CI [0.6333, 1.000]; bootstrap mean 0.8526) | 0.9206 (CI [0.6333, 1.000]; bootstrap mean 0.8526) |
| ECE (10 bins) | 0.1331 | 0.0875 |
| Mean confidence | 0.8881 | 0.8938 |
| Paraphrase consistency | 1.0 | 1.0 |
| Per-emotion recall | joy 0.5 (no CI reported; descriptive); fear 1.0; anger 1.0; sadness 1.0; relief 1.0; neutral 1.0 | identical |
| Formal vs. informal correctness | 1.00 vs. 0.8333 (p = 1.0) | 1.00 vs. 0.8333 (p = 1.0) |
| Valid JSON | 16/16 | 16/16 |

![Figure 1](figures/fig1_main_results.png)

The one-shot condition reduces ECE by 0.0456 (0.1331 → 0.0875), but this is not significant (paired permutation p = 0.7435). Formal vs. informal correctness differs by one item (informal joy item missed), p = 1.0. **H1 is not falsified on the stated thresholds** (macro-F1 0.9206 ≫ 0.40; ECE 0.1331 < 0.20) — this is a statement about the thresholds, not a claim that the model is reliable: joy recall is 0.5 (no CI reported; descriptive) and the macro-F1 CI is wide (lower bound 0.6333).

### 4.2 Exp 2 — Empathic generation vs. neutral template

| Metric | Generated | Template |
|---|---|---|
| Judge score (1–5) | 3.75 (CI [3.25, 4.00], std 0.866, n = 12) | 0.5833 (CI [0.3333, 0.8333], std 0.5149, n = 12) |
| Cosine to expert reference | 0.6419 (CI [0.5806, 0.6952]) | 0.6041 (no CI reported; descriptive only) |
| Kanslisvenska per 100 words | 0.0 (CI [0.0, 0.0]) | — |
| English bleed rate | 0.0 | — |
| LIX (readability) | 35.49 | — |
| Mean words | 58.75 | — |

Paired difference: **+3.1667** (generated − template), paired permutation **p = 0.002**. Spearman ρ between cosine similarity and judge score: **0.4804** (> 0). Per-emotion judge means: anger 4.00 (cosine 0.6907), fear 4.00 (0.6170), sadness 3.25 (0.6179). The generated-vs-template cosine comparison (0.6419 [0.5806, 0.6952] vs. 0.6041, no CI and no paired test) is **descriptive only** and is not claimed as a significant difference. **H2 is supported** (p < 0.05 and ρ > 0; `h2_verdict.falsified = false`).

### 4.3 Exp 3 — Targeted joy/sadness ablation (zero-shot vs. one-shot)

| Metric | Zero-shot | One-shot |
|---|---|---|
| Accuracy | 0.25 (CI [0.000, 0.625]) | 0.50 (CI [0.125, 0.875]) |
| ECE | 0.3912 | 0.2812 |
| Mean confidence | 0.935 | 0.9375 |
| Joy recall (n = 4) | 0.50 (no CI reported; descriptive) | 0.75 (no CI reported; descriptive) |
| Sadness recall (n = 4) | 0.00 (no CI reported; descriptive) | 0.25 (no CI reported; descriptive) |
| Judge score (1–5) | 4.875 (CI [4.625, 5.000]) | 4.50 (CI [4.125, 4.875]) |
| LIX | 28.21 | 28.59 |
| Kanslisvenska /100w | 0.0 | 0.0 |
| Mean words | 51.25 | 46.125 |
| SEM velocity (mean) | 0.4267 | 0.4708 |

Paired tests: judge one-shot − zero-shot = **−0.375** (p = 0.2473); accuracy p = 0.6225; ECE diff = **−0.11** (descriptive — the summary reports no paired p-value for this ECE difference). Per-emotion judge means (no CIs reported; descriptive): joy 4.75 → 4.25; sadness 5.00 → 4.75 (n = 4 each).

![Figure 2](figures/fig2_ablation.png)

## 5. Ablation & Analysis

The central finding is a **descriptive dissociation between affect-reading and response quality**. In Exp 3, classification accuracy is low (0.25 → 0.50) and ECE decreases from 0.3912 to 0.2812 — i.e., calibration *improves* under one-shot prompting, though it remains above the 0.20 H1 threshold — yet the judge still rates the generated responses 4.5–4.875/5. The model is therefore *associated with* fluent, empathic-sounding responses while misreading the affect; this is a descriptive association between accuracy and judge score, not a causal claim. One-shot prompting reduces ECE (−0.11, descriptive) and raises sadness recall (0.00 → 0.25, descriptive) but does not significantly improve judge appropriateness (p = 0.2473) and slightly *reduces* judge scores (4.875 → 4.50), a non-significant trend. Joy is the weakest class throughout (recall 0.5 in Exp 1; 0.50/0.75 in Exp 3), consistent with the informal joy item being the single informal miss in Exp 1 (formal correctness 1.00 vs. informal 0.8333).

**Small-N caveat.** N = 16/12/8 with wide CIs (e.g., Exp 3 accuracy CI [0.000, 0.625]) means no Exp 3 conclusion is statistically significant: the judge difference (p = 0.2473) and the accuracy difference (p = 0.6225) are both non-significant, and the "dissociation" is a descriptive pattern, not a confirmed effect.

## 6. Discussion & Limitations

**What we can say.** The model is a strong affect classifier on the standard 12-item set (accuracy 0.9375, macro-F1 0.9206, paraphrase consistency 1.0) and produces responses clearly judged as more appropriate than a neutral template (+3.1667 points, p = 0.002), with no English bleed and zero kanslisvenska (bureaucratic-Swedish) jargon.

**What we cannot say.** (i) **H3 is untested.** No register/intensity-drift experiment (Exp 4) appears in the provided summaries; over-apology rates and de-escalation success across formal/informal × low/medium/high intensity are therefore *not reported*, and the register-invariance hypothesis is left open. (ii) The joy class is weak (recall 0.5 in Exp 1; 0.50/0.75 in Exp 3) and the macro-F1 CI is wide (lower bound 0.6333). (iii) **Shared-bias caveat (under-weighted in earlier drafts):** the judge (`naiss-se/hemma-gemma-4-12b-v0.8-flow`) is a model from the same `hemma` family/style as the generator (`hemma-inkling-2-mini-v0.7`), so rubric scores may reflect shared stylistic preferences rather than independent human-style appropriateness; judge-based conclusions should be read as family-internal, not as validated against human raters. (iv) N is small (16/12/8), so CIs are wide and several paired tests are non-significant. (v) Raw generated responses are not included in the summaries; the Swedish strings in §3 are the *prompts*, not model outputs — readers should not treat them as verbatim generations. (vi) Embedding-similarity and judge scores are correlated (ρ = 0.4804) but not identical, so the two appropriateness signals should not be conflated.

**Practical implication.** For public-sector deployment, the model should not be trusted to *route* on affect (e.g., escalate fear/anger) without a calibrated confidence gate; its *response text*, however, is a strong empathic baseline.

## 7. Reproducibility Statement

All numbers above are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`; no values were estimated or imputed. Models: `hemma-inkling-2-mini-v0.7` (target), `naiss-se/sv-embed-saga-v2` (embeddings, Apple Silicon MLX), `naiss-se/hemma-gemma-4-12b-v0.8-flow` (judge, Exp 2–3). Calls: Exp 1 = 32 (16 prompts × 2 conditions, max_tokens = 200); Exp 3 = 48 (8 items × 2 conditions × 3 calls per item-condition; the 3-call sampling scheme is not documented in the summaries). Statistics: bootstrap CIs (n_boot = 2000) and paired permutation tests via `lab_tools`. Figures: `figures/fig1_main_results.png`, `figures/fig2_ablation.png`. Exp 4 (register/intensity drift) is absent from the provided results and is explicitly not claimed.