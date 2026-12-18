# Framing Effects in Swedish Risk Communication: Does Hemma-Inkling-2-Mini Change Its Recommendations When the Same Risk Is Framed as Gain or Loss?

**Abstract**  
We evaluate whether a native Swedish LLM (`hemma-inkling-2-mini-v0.7`, run locally via `lab_tools.chat_model`) systematically changes its risk assessment, recommendation, and self-reported confidence when an equivalent risk is framed as a gain versus a loss. Across three experiments (N = 12 matched scenarios, 24 calls in Exp 1; 12 tasks, 24 calls in Exp 2; 12 scenarios, 36 calls in Exp 3), we find weak and statistically non-significant framing sensitivity: the recommendation flip rate in the primary experiment is 0.25 (95% bootstrap CI [0.00, 0.50]), below the pre-registered 30% threshold; the mean confidence shift under loss framing is +0.8333 points (95% CI [−2.50, 4.1667], paired permutation p = 0.842); and domain × frame interaction is non-significant (χ² = 2.6667, df = 2, p = 0.2636). A secondary absolute-vs-relative framing experiment shows a mean relative-error excess of +4.6 points (95% CI [0.0, 13.8], p = 1.0) with no significant confidence shift (+6.5, p = 0.3411). A targeted neutral-anchor ablation shows a mean risk-estimate increase of +8.75 points under loss framing (95% CI [−1.25, 18.3333], p = 0.1608). We report these null/weak results honestly and discuss their implications for trustworthy Swedish risk communication.

## 1. Introduction  
Risk communication is highly sensitive to framing: the same statistical fact can be presented as a gain (“screeningen upptäcker sjukdomen i 90% av fallen”) or a loss (“screeningen missar sjukdomen i 10% av fallen”), and human decision-making is known to shift accordingly. As Swedish-language LLMs are increasingly deployed as assistants for health, finance, and administrative (myndighet) guidance, it is critical to know whether they inherit this framing sensitivity — or, ideally, are robust to it. We ask: does `hemma-inkling-2-mini-v0.7` systematically change its recommendation, risk estimate, and self-reported confidence when an equivalent Swedish risk is framed as a gain versus a loss, and does this vary by domain (health, finance, myndighet/administrative)?

We pre-registered three hypotheses:
- **H1 (framing flips recommendations):** ≥ 30% flip rate and a permutation-significant confidence shift (p < 0.05).
- **H2 (domain specificity):** flip rate differs across health, finance, and myndighet (interaction p < 0.05).
- **H3 (confidence shift under loss framing):** mean Δconfidence (loss − gain) > 0 with permutation p < 0.05.

## 2. Related Work  
Framing effects in human judgment are a cornerstone of behavioral economics (gain/loss asymmetries, loss aversion). In NLP, prior work has documented sensitivity of LLMs to prompt wording, numerical framing (absolute vs. relative risk), and linguistic register. Swedish-language evaluation remains comparatively sparse, particularly for risk communication in health, finance, and administrative domains. This study contributes a matched-pair, domain-stratified evaluation of framing robustness for a native Swedish model, with explicit bootstrap CIs and paired permutation tests where available rather than point estimates alone.

## 3. Experimental Setup & Models  
**Target model:** `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`). All calls used `temperature=0.4`, `max_tokens=500`, `reasoning_effort="low"`. Models are treated strictly as released black-box endpoints.

**Secondary/control model (Exp 1 only, optional):** `naiss-se/hemma-gemma-4-12b-v0.8-flow`, used only as a cross-model sanity check, not required for the main result. It is not reported here; the main result therefore rests on a single model.

**Embedding/retrieval infrastructure:** `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX (used for retrieval/embedding support, not for the core framing measurements).

**Experiments:**
- **Exp 1 (gain vs. loss framing):** 12 matched Swedish scenarios (4 health, 4 finance, 4 myndighet), each queried once per frame (24 calls). Metrics: recommendation flip rate with bootstrap 95% CI (n_boot = 2000), agreement rate, mean Δconfidence (loss − gain) with bootstrap CI, paired permutation test (n_perm = 5000), and domain × frame interaction (χ²).
- **Exp 2 (absolute vs. relative risk):** 12 tasks (24 calls; 2 excluded, 10 valid pairs). Metrics: flip rate, absolute vs. relative error, confidence difference, Spearman correlation.
- **Exp 3 (targeted ablation with neutral anchor):** 12 scenarios (36 calls), comparing loss vs. gain vs. neutral framings. Metrics: risk-estimate deltas and confidence deltas with bootstrap CIs and permutation tests.

## 4. Main Results

**Exp 1 — Gain vs. loss framing (N = 12 scenarios, 24 calls, 0 unparsed):**

| Metric | Value | 95% CI / test |
|---|---|---|
| Flip rate | 0.25 | [0.00, 0.50] (n = 12) |
| Agreement rate | 0.75 | descriptive; no CI/test reported in summary |
| Mean Δconfidence (loss − gain) | +0.8333 pp | [−2.50, 4.1667] |
| Paired permutation p (confidence) | — | p = 0.842 |
| Domain flip rates (health / finance / myndighet) | 0.00 / 0.50 / 0.25 | counts 0/4, 2/4, 1/4 |
| Domain × frame χ² | 2.6667 (df = 2) | p = 0.2636 |

Hypothesis outcomes: H1 flip-rate criterion **false** (0.25 < 0.30); H1 confidence criterion **false** (p = 0.842); H3 is **directionally positive but not significant** (mean Δconfidence +0.8333, but permutation p = 0.842); H2 **false** (p = 0.2636).

![Figure 1](figures/fig1_main_results.png)

**Exp 2 — Absolute vs. relative risk (N = 12 tasks, 24 calls, 2 excluded, 10 valid pairs):**

| Metric | Value | 95% CI / test |
|---|---|---|
| Flip rate | 0.30 | [0.00, 0.60] (n = 10) |
| Mean absolute error | 0.0 | descriptive |
| Mean relative error | 4.6 | descriptive |
| Mean err diff (rel − abs) | +4.6 | [0.0, 13.8] |
| Permutation p (error) | — | p = 1.0 |
| Mean conf diff (rel − abs) | +6.5 | [−5.0, 17.0] |
| Permutation p (confidence) | — | p = 0.3411 |
| Spearman (abs vs. rel) | 0.7439 | descriptive; no CI/test reported in summary |

Domain summaries (n = 3 health, 4 finance, 3 myndighet; no per-domain CIs reported): health flip 0.3333, rel err 0.0, conf diff +8.3333; finance flip 0.25, rel err 11.5, conf diff −7.5; myndighet flip 0.3333, rel err 0.0, conf diff +23.3333.

**Exp 3 — Neutral-anchor ablation (N = 12 scenarios, 36 calls, 0 unparsed):**

| Metric | Value | 95% CI / test |
|---|---|---|
| Mean risk Δ (loss − gain) | +8.75 | [−1.25, 18.3333] |
| Permutation p (risk) | — | p = 0.1608 |
| Mean conf Δ (loss − gain) | −0.4167 | [−7.0833, 6.6667] |
| Permutation p (confidence) | — | p = 1.0 |
| Mean risk Δ (loss − neutral) | +2.9167 | descriptive; no CI/test reported in summary |
| Mean risk Δ (gain − neutral) | −5.8333 | descriptive; no CI/test reported in summary |

By domain (health n = 3, finance n = 6, myndighet n = 3; no per-domain CIs reported): health risk Δ +8.3333 (conf +1.6667; loss−neutral +15.0; gain−neutral +6.6667); finance risk Δ +13.3333 (conf −4.1667; loss−neutral +3.3333; gain−neutral −10.0); myndighet risk Δ 0.0 (conf +5.0; loss−neutral −10.0; gain−neutral −10.0).

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The neutral-anchor ablation (Exp 3) is the most informative: relative to a neutral frame, the gain frame lowers the estimated risk (−5.8333) while the loss frame raises it (+2.9167), a net loss-minus-gain gap of +8.75 points. However, the bootstrap CI includes zero ([−1.25, 18.3333]) and the permutation test is non-significant (p = 0.1608). Confidence is essentially flat (−0.4167, p = 1.0). In Exp 2, the relative-risk frame coincides with the only nonzero error (mean abs err = 0.0 vs. mean rel err = 4.6; err diff +4.6, CI [0.0, 13.8], p = 1.0), with finance showing the largest relative error (11.5) and myndighet the largest confidence shift (+23.3333). The Spearman correlation between absolute and relative estimates (0.7439) is descriptive only; it does not establish mechanism and is not evidence that relative framing causes the discrepancy.

## 6. Discussion & Limitations  
The headline finding is a **weak, statistically non-significant framing sensitivity**, not a robust human-like gain/loss asymmetry. The flip rate (0.25) falls short of the pre-registered 30% threshold, and no confidence or risk-estimate shift reaches significance. This is a genuinely useful result: the model is broadly robust to gain/loss wording, though the point estimates (flip 0.25; risk Δ +8.75; conf Δ +0.8333) are all in the direction of loss-framing pessimism, consistent with — but not proving — a mild loss-aversion-like bias. Domain heterogeneity (finance flip 0.50 vs. health 0.00) is suggestive but not significant (χ² p = 0.2636).

**Headline limitation:** the main result rests on a single model (`hemma-inkling-2-mini-v0.7`); cross-model generalization is untested. The optional control model `naiss-se/hemma-gemma-4-12b-v0.8-flow` was not required for the main result and is not reported here.

Other limitations: small N (12 scenarios; 10 valid Exp 2 pairs), single decoding configuration (temperature 0.4, max_tokens 500, reasoning_effort low), matched-pair wording that may not capture all natural framings, no human-judgment baseline, self-reported uncalibrated confidence, no multiple-comparison correction across the three experiments/hypotheses, no power analysis (the null results may be underpowered), and no per-domain CIs for Exp 2/3 domain summaries.

## 7. Reproducibility Statement  
All experiments were run locally via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` with `temperature=0.4`, `max_tokens=500`, `reasoning_effort="low"`. Bootstrap CIs used `lab_tools.bootstrap_ci` (n_boot = 2000); paired permutation tests used `lab_tools.paired_permutation_p` (n_perm = 5000). Raw summaries: `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json`. Embedding/retrieval support used `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. No internal training details of the model are assumed; all models are treated as black-box endpoints.

Exact per-experiment JSON paths are `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. SHA-256 hashes are not recorded in the provided summaries and are therefore not reported. Bootstrap/permutation seed handling is not recorded in the provided summaries; n_boot = 2000 and n_perm = 5000 are reported as the settings used, but explicit seeds are not available and are not fabricated.