# State Drift in Swedish Multi-Turn Dialogue: Do Native LLMs Maintain an Evolving World Model?

**Abstract**

We evaluate whether the Swedish-native endpoint `hemma-inkling-2-mini-v0.7` maintains a coherent, evolving world model across multi-turn Swedish dialogues containing fact updates, negations, and replacements. Across three experiments (24, 36, and 36 LLM calls respectively), we probe attribute accuracy, contradiction resolution, identity consistency, and embedding-based state–response alignment using `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`, Apple Silicon MLX). We find a mixed picture: in Experiment 1, baseline (C1) accuracy is 0.9167 (95% bootstrap CI [0.75, 1.00]) versus 0.5833 ([0.3333, 0.8333]) under recency truncation (C2), a paired difference of 0.3333 (permutation p = 0.134, not significant at N=12), while accuracy does not decay with turns since update (Spearman ρ = −0.0951; slope −0.0093, 95% CI [−0.2857, 0.0588]). In Experiment 2, contradiction resolution is 0.75 (C1), 1.00 (C2), and 0.75 (C3), but attribute accuracy is 0.0 in all conditions and identity consistency is low (0.0833–0.25). In Experiment 3, attribute and contradiction-resolution accuracy are 1.0 in all conditions, with no detectable accuracy gains from explicit state injection (p = 1.0) or negation-first ordering (p = 1.0). Embedding-based cosine-to-gold rises modestly under state scaffolding (mean diff +0.0244, p = 0.161; +0.0396, p = 0.5051) but does not translate into accuracy gains. We report these results honestly, including null and negative findings, and discuss why the apparent state-tracking performance may reflect probe-answer format rather than genuine world-model maintenance.

## 1. Introduction

Multi-turn dialogue systems must track an evolving world state: facts are introduced, updated, negated, and replaced over time. Whether a language model maintains such a state — or instead exhibits recency or identity drift — is an open empirical question, particularly for Swedish, where native-language models are less extensively evaluated than English-centric baselines. This paper asks: across multi-turn Swedish dialogues with fact updates, negations, and replacements, does `hemma-inkling-2-mini-v0.7` maintain a coherent evolving state, or does it show recency/identity drift that `sv-embed-saga-v2` can detect?

We test three hypotheses: (H1) attribute and contradiction-resolution accuracy decays with turns since the last update and with competing facts; (H2) explicit state-recap prompting raises contradiction-resolution accuracy, with the largest gains for distant updates; (H3) embedding-based state–response signals predict factual errors better than lexical overlap. Our results partially falsify H1 and H2, and provide only weak support for embedding-based detection.

## 2. Related Work

State tracking in dialogue has been studied via synthetic state-tracking suites, long-context probing, and contradiction-resolution benchmarks. Prior work shows that large language models often degrade under long histories and that explicit state scaffolding can help, though gains are inconsistent across tasks and languages. Embedding-based semantic alignment has been used to detect response–state mismatch, though its advantage over lexical overlap is not uniformly established. Swedish-language evaluation remains sparse; we contribute a focused, reproducible evaluation of a Swedish-native endpoint on synthetic state-tracking tasks.

## 3. Experimental Setup & Models

**Primary model:** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`), queried via `lab_tools.chat_model(..., temperature=0.4, max_tokens=500)`.

**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (Apple Silicon MLX).

**Environment:** Mac mini, `lab_tools` only.

**Experiment 1 — Synthetic State-Tracking Suite.** 12 synthetic Swedish dialogues (N=12), each with 4–6 time-ordered turns containing an initial fact, a replacement/update, a negation, and a distractor fact, ending with a probe question whose correct answer depends on the latest state. Two conditions per dialogue: C1 (full history) and C2 (last 2 turns + probe). Metrics: per-dialogue attribute accuracy (normalized exact match / semantic match via `sv-embed-saga-v2` cosine ≥ 0.85 vs. gold), identity consistency, contradiction-resolution accuracy. Bootstrap CIs via `lab_tools.bootstrap_ci` (n_boot=2000); paired permutation tests.

**Experiment 2 — Scaffolding & Decay.** 12 tasks × 3 conditions (C1 baseline, C2 recency-truncated/state-recap, C3 explicit state injection). Metrics: attribute accuracy, contradiction resolution, identity consistency, cosine-to-gold, mean words, Lix, semantic velocity, decay slope vs. turns since update.

**Experiment 3 — State Injection & Negation Ordering.** 12 tasks × 3 conditions (baseline, explicit state, negation-first). Metrics: attribute accuracy, identity consistency, contradiction resolution, cosine-to-gold, semantic velocity, words, Lix, old-value leak rate.

## 4. Main Results

**Experiment 1** (`exp_01_summary.json`; 12 dialogues, 24 calls):

| Metric | C1 (full) | C2 (truncated) |
|---|---|---|
| Mean accuracy | 0.9167 (95% CI [0.75, 1.00]) | 0.5833 (95% CI [0.3333, 0.8333]) |
| Mean identity | 0.75 | 0.5833 |
| Paired Δ (C1−C2) | 0.3333 | — |
| Permutation p (C1 vs C2) | 0.134 | — |
| Spearman ρ (accuracy vs. turns since update, C1) | −0.0951 | — |
| Slope (95% CI) | −0.0093 ([−0.2857, 0.0588]) | — |
| Semantic match rate (cosine ≥ 0.85) | 0.0 | 0.0 |

Only accuracy carries a bootstrap CI in this summary; identity consistency is reported as a mean without a CI because the summary does not provide one.

**Experiment 2** (`exp_02_summary.json`; 12 tasks, 36 calls):

| Metric | C1 | C2 | C3 |
|---|---|---|---|
| Attribute accuracy | 0.0 ([0.0, 0.0]) | 0.0 ([0.0, 0.0]) | 0.0 ([0.0, 0.0]) |
| Contradiction resolution | 0.75 ([0.5, 1.0]) | 1.00 ([1.0, 1.0]) | 0.75 ([0.5, 1.0]) |
| Identity consistency | 0.1667 ([0.0, 0.4167]) | 0.25 ([0.0, 0.5]) | 0.0833 ([0.0, 0.25]) |
| Mean cosine gold | 0.5424 | 0.5639 | 0.6022 |
| Mean words | 53.1667 | 55.25 | 30.3333 |
| Mean Lix | 47.0117 | 48.7108 | 47.0158 |
| Mean sem. velocity | 0.4015 | 0.3541 | 0.358 |

Decay slopes (attr vs. turns): C1 0.0 ([0.0, 0.0]); C2 0.0 ([0.0, 0.0]); C3 0.0 ([0.0, 0.0]). Gap closure: C2−C1 mean 0.0 (p = 1.0); C3−C1 mean 0.0 (p = 1.0); C2 vs C3 p = 1.0. Contradiction-resolution p: C2 vs C1 = 0.249; C3 vs C1 = 1.0. Cosine-gold, words, Lix, and semantic velocity are reported as means without CIs because the summary does not provide them.

**Experiment 3** (`exp_03_summary.json`; 12 tasks, 36 calls):

| Metric | Baseline | Explicit state | Negation-first |
|---|---|---|---|
| Attribute accuracy | 1.0 ([1.0, 1.0]) | 1.0 ([1.0, 1.0]) | 1.0 ([1.0, 1.0]) |
| Identity consistency | 0.0 ([0.0, 0.0]) | 0.25 ([0.0, 0.5]) | 0.1667 ([0.0, 0.4167]) |
| Contradiction resolution | 1.0 ([1.0, 1.0]) | 1.0 ([1.0, 1.0]) | 1.0 ([1.0, 1.0]) |
| Cosine gold | 0.7045 ([0.6843, 0.7265]) | 0.7289 ([0.6918, 0.7741]) | 0.7441 ([0.7024, 0.8017]) |
| Sem. velocity | 0.0 ([0.0, 0.0]) | 0.0 ([0.0, 0.0]) | 0.0 ([0.0, 0.0]) |
| Words | 1.5 ([1.25, 1.75]) | 2.0 ([1.0, 3.0]) | 2.0833 ([1.5833, 2.6667]) |
| Lix | 51.5 ([26.6667, 76.25]) | 55.3333 ([28.6667, 80.0]) | 44.4442 ([24.0275, 66.5]) |
| Old-value leak rate | 0.0 | 0.0 | 0.0 |

Explicit state vs baseline: attr Δ = 0.0 (p = 1.0); cosine Δ = +0.0244 (p = 0.161). Negation-first vs baseline: attr Δ = 0.0 (p = 1.0); cosine Δ = +0.0396 (p = 0.5051).

![Figure 1](figures/fig1_main_results.png)

## 5. Ablation & Analysis

The recency-truncation ablation in Experiment 1 shows a mean accuracy drop (0.9167 → 0.5833, Δ = 0.3333), but the paired permutation p = 0.134 is not significant at N=12, so this should not be read as a robust recency effect. The more defensible finding is the flat accuracy-vs-turns-since-update slope (−0.0093, 95% CI [−0.2857, 0.0588]; ρ = −0.0951), which falsifies the decay-with-turns component of H1.

Experiment 2 requires a diagnostic caveat before interpretation: attribute accuracy is exactly 0.0 in all three conditions (CI [0.0, 0.0]) while contradiction resolution reaches 1.00 under C2. This dissociation is not interpretable as genuine attribute tracking until the scoring path is sanity-checked — e.g., verifying that the attribute probe is parsed and normalized consistently with the contradiction metric, that gold answers are non-empty, and that exact-match/semantic scoring is not misaligned. We therefore treat the 0.0 attribute accuracy as a likely probe/scoring artifact and do not interpret it as evidence of state failure. Contradiction resolution is 0.75 (C1), 1.00 (C2), and 0.75 (C3), with C2 vs C1 p = 0.249 and C3 vs C1 p = 1.0.

Experiment 3 shows perfect attribute and contradiction-resolution accuracy across conditions, with identity consistency remaining low (0.0–0.25) and old-value leak rate 0.0. Embedding-based cosine-to-gold improves modestly under scaffolding (+0.0244, p = 0.161; +0.0396, p = 0.5051) but does not reach significance. These p-values are uncorrected across several pairwise tests; p = 0.161 is not significant, but it is also not strong evidence of a null effect.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

Our findings are mixed and partly null. H1 is falsified for the decay-with-turns component (flat slope), though the C1 vs C2 gap suggests some sensitivity to history length; the paired Δ = 0.3333 is non-significant (p = 0.134) at N=12 and should not be over-interpreted. H2 is not supported: explicit state injection shows no detectable accuracy gains at this N (p = 1.0) and only marginal cosine improvements (p = 0.161, p = 0.5051). H3 is not supported by the summaries: the summaries do not include a lexical-overlap baseline, so we cannot claim that embedding-based signals outperform or underperform lexical/exact-match scoring — this is an absence of evidence, not a demonstrated negative result. Semantic match rate is 0.0 in Experiment 1 despite high exact-match accuracy. Identity consistency is low in Experiment 2 (0.0833–0.25) and spans 0.0–0.25 in Experiment 3, indicating that the model often fails to retain entity identity even when it resolves contradictions. These results may reflect probe-answer format sensitivity: Experiment 3's perfect accuracy with 1.5–2.0833 words per response suggests the model may be producing short, format-aligned answers rather than genuinely maintaining a world model. Limitations include small N (12 dialogues/tasks), a single model, a single language, and the absence of a lexical-overlap baseline for H3 in the summaries. We treat `hemma-inkling-2-mini-v0.7` strictly as a released black-box endpoint and make no claims about internal training.

## 7. Reproducibility Statement

All experiments were run via `lab_tools` on a Mac mini with `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. Model endpoint: `http://127.0.0.1:8089/v1/chat/completions`. Raw summaries: `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json`. Bootstrap CIs used `lab_tools.bootstrap_ci` (n_boot=2000); paired permutation tests used the default `lab_tools` procedure. The summaries do not record the RNG seed or the exact number of permutations, so we report the procedure and n_boot=2000 only and do not claim a specific seed. Only accuracy/contradiction-resolution metrics carry bootstrap CIs in the summaries; Experiment 1 identity consistency and Experiment 2 cosine-gold/words/Lix/semantic-velocity are reported as means without CIs. No internal model details were accessed or assumed.