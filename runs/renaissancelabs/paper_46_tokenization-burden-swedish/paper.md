# Tokenization Burden: How Swedish Orthography and Compounding Fragment the Token Stream of a Native Swedish LLM

**Abstract.** Swedish orthography — diacritics (å/ä/ö), agglutinative compounding, and rich inflection — is hypothesized to inflate token fertility (tokens per word) and degrade per-token model behavior relative to English, beyond vocabulary-size effects. We evaluate the native Swedish model `naiss-se/hemma-gemma-4-12b-v0.8-flow` against the English-centric baseline `gemma-4-12b-base`, using `naiss-se/sv-embed-saga-v2` embeddings via `lab_tools.embed` on Apple Silicon MLX, plus `lab_tools.text_metrics`, `lab_tools.semantic_flow`, `lab_tools.bootstrap_ci`, and `lab_tools.paired_permutation_p`. In tokenizer-only Phase A (n=16 matched pairs), Swedish exhibits a significantly higher fertility than English (mean gap 0.9338 tokens/word, 95% CI [0.718, 1.1315], paired permutation p = 0.0002; mean SV 2.0575 vs. EN 1.1237), with compounding associated with the dominant feature share (R² = 0.6464; compound β = 0.5008). In LLM-side Phase B, the fertility gap is much smaller and not significant (mean gap 0.1222, p = 0.3229); because the two models report byte-identical Phase B values, no model-level inference is possible. Transliteration (å/ä/ö → a/a/o) shows no fertility reduction (delta 0.0, p = 1.0) and no significant accuracy change (primary model: drop −0.0388, p = 0.3681), though embedding geometry shifts modestly (cosine distance 0.1242, CI [0.0912, 0.1548]; semantic-velocity delta 0.0191, p = 0.034, uncorrected). In the targeted ablation (n=8 per condition), Swedish remains more token-dense than English (primary model: +0.897 tokens/word, p = 0.0182; baseline: +0.9554, p = 0.009) with no accuracy penalty (p = 1.0). These results are reported as mixed and low-power; the LLM-side and transliteration results are not reliable enough for strong claims.

## 1. Introduction

Tokenization is the first — and often most consequential — stage of any LLM pipeline. Languages with morphologically rich orthographies are known to suffer higher “fertility” (tokens per word) than English, which inflates context cost and can degrade per-token behavior. Swedish is an extreme case: three diacritics (å, ä, ö), long agglutinative compounds (e.g., “sjukhusavdelningschef”), and inflectional endings on nearly every noun, verb, and adjective. The central question of this paper is whether these features systematically increase token fertility and degrade per-token model behavior relative to English, *beyond what vocabulary size alone predicts*.

We test three falsifiable hypotheses:

- **H1 (Fertility gap).** Swedish text exhibits systematically higher token fertility than matched English under the native Swedish model’s tokenizer, and diacritic-bearing words + agglutinative compounds are associated with ≥30% of the gap beyond vocabulary-size effects. *Falsification:* fertility gap not significant (paired permutation p ≥ 0.05), or feature-explained share < 30%.
- **H2 (Diacritic effect).** ASCII transliteration reduces Swedish fertility and shifts embedding geometry, and degrades downstream Swedish task accuracy by ≥5 percentage points. *Falsification:* no significant fertility reduction, no significant accuracy drop, or cosine distance ≈ 0.
- **H3 (Fertility → per-token behavior).** Higher local fertility is associated with higher per-token loss (proxy: prompt_tokens/completion_tokens ratio and repetition metrics) and more degenerate generation, controlling for text difficulty (LIX, TTR, diacritics/100w). *Falsification:* no significant positive correlation after difficulty control (permutation p ≥ 0.05), or degenerate-generation rate flat across fertility strata.

## 2. Related Work

Prior work on tokenization bias documents that non-English languages incur higher fertility and degraded per-token efficiency (e.g., analyses of multilingual tokenizers and fertility across languages). Swedish compounds and diacritics are particularly challenging for subword vocabularies trained predominantly on English. This study extends that line of work by (i) pairing tokenizer-only analysis with LLM-side measurement, (ii) isolating the contribution of diacritics vs. compounds vs. inflection via regression on the fertility gap, and (iii) testing whether fertility translates into measurable per-token behavioral degradation — a link that is frequently asserted but rarely quantified.

## 3. Experimental Setup & Models

**Models (all treated as released black-box endpoints):**
- **Primary (native Swedish):** `naiss-se/hemma-gemma-4-12b-v0.8-flow`
- **Baseline (English-centric):** `gemma-4-12b-base`
- **Embeddings:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (Apple Silicon MLX)

**Analysis tools:** `lab_tools.text_metrics`, `lab_tools.semantic_flow`, `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`.

**Experiment 1 — Tokenization Burden.** Phase A (tokenizer-only, 0 LLM calls): 16 matched Swedish/English sentence pairs (32 sentences), stratified into diacritic-bearing (8 pairs), compound-heavy (≥3 morphemes; 4 pairs), and inflection-heavy (≥2 endings per clause; 4 pairs). Tokenized with the primary model’s tokenizer (`transformers.AutoTokenizer`), cross-checked via `prompt_tokens` from `lab_tools.chat_model`. Metrics: tokens/word, chars/token, segment-length distribution; paired permutation test on per-pair fertility difference; bootstrap CI (n_boot=2000); regression of the gap on diacritic/compound/inflection features. Phase B (32 LLM calls): 16 concrete prompts (8 Swedish + 8 English, matched pairs, “Summarize this passage in one sentence”), run under (a) native Swedish model on Swedish text (8 calls), (b) native Swedish model on English text (8 calls), and (c) baseline on both Swedish and English text (16 calls), totaling 8 + 8 + 16 = 32 calls.

**Experiment 2 — Diacritic Transliteration.** 12 Swedish tasks (extractive and generation), original vs. transliterated (å/ä/ö → a/a/o). Metrics: task accuracy, fertility, embedding cosine distance, semantic velocity (`lab_tools.semantic_flow`), paired tests.

**Experiment 3 — Targeted Ablation.** n=8 per condition (sv_orig, sv_trans, en), 48 LLM calls, measuring accuracy, fertility, and semantic velocity per condition with paired comparisons.

## 4. Main Results

### 4.1 Experiment 1 — Fertility gap (Phase A, tokenizer-only)

| Metric | Swedish | English |
|---|---|---|
| Mean fertility (tokens/word) | 2.0575 | 1.1237 |
| Mean chars/token | 3.6667 | 5.7822 |

Mean fertility gap: **0.9338 tokens/word**, 95% CI [0.718, 1.1315] (n=16 pairs), paired permutation **p = 0.0002**. Regression of the gap on features: R² = **0.6464** (feature-explained share 64.64%, exceeding the 30% H1 threshold); β_intercept = 0.6246, β_diacritic = −0.0025, β_compound = **0.5008**, β_inflection = −0.0057. Compounding is the dominant explanatory feature; diacritics and inflection contribute negligibly to the gap. These regression coefficients are descriptive associations on 16 pairs; the summaries do not report bootstrap CIs for R² or β, and no LIX/TTR difficulty covariates are included, so no causal or difficulty-adjusted claim is made.

### 4.2 Experiment 1 — LLM-side (Phase B)

Phase B uses LLM-side `prompt_tokens`-derived fertility, not the tokenizer-only Phase A metric; the two phases are not directly interchangeable. The summary reports byte-identical Phase B values for both models, so we report a single Phase B estimate and make no model-level inference:

| Phase B metric | Value |
|---|---|
| SV fertility mean [95% CI] | 4.0237 [3.6737, 4.3876] |
| EN fertility mean [95% CI] | 3.9015 [3.4768, 4.371] |
| Mean gap | 0.1222 |
| Paired permutation p | 0.3229 |
| n per condition | 8 SV, 8 EN |

The LLM-side gap is far smaller than the tokenizer-only gap and is not significant. The summary does not report a CI for the Phase B gap; none is invented here. Because the two models are identical in every Phase B field, the 32 calls may not have been differentiated by model, and Phase B cannot support a model-by-model comparison.

### 4.3 Experiment 1 — H3 (fertility vs. repetition)

The summary records, for both models, corr(fertility, repetition) = 0.0, paired-permutation p = 0.0, n = 16. A zero correlation cannot yield p = 0.0 under a permutation test, so this statistic is internally inconsistent and degenerate. H3 is therefore marked **untestable** from the supplied summaries; the raw values are reported only as recorded and are not interpreted.

![Figure 1](figures/fig1_main_results.png)

## 5. Ablation & Analysis

### 5.1 Experiment 2 — Diacritic transliteration

| Model | Acc orig | Acc trans | Drop | Fert orig | Fert trans | p_acc | p_fert |
|---|---|---|---|---|---|---|---|
| Primary | 0.8235 [0.6993, 0.9378] | 0.8623 [0.7284, 0.9703] | −0.0388 [−0.1039, 0.005] | 5.1602 | 5.1602 | 0.3681 | 1.0 |
| Baseline | 0.8254 [0.6969, 0.9414] | 0.8066 [0.6834, 0.9173] | +0.0188 [0.0, 0.0543] | 5.1602 | 5.1602 | 0.4955 | 1.0 |

Fertility is unchanged by transliteration (delta 0.0, CI [0.0, 0.0], p = 1.0) for every task and both models. This is treated as a likely no-op transliteration / tokenizer-path defect, not as evidence against H2. Embedding geometry: cosine distance mean **0.1242** [0.0912, 0.1548]; semantic velocity orig 0.417 vs. trans 0.4361 (delta 0.0191, **p = 0.034**). The p = 0.034 is a single uncorrected paired test across multiple Exp 2 metrics; after Holm-style correction across the Exp 2 paired tests it is not robust, so it is not treated as significant.

### 5.2 Experiment 3 — Targeted ablation (n=8 per condition)

| Condition | Acc | Fertility | Sem. velocity |
|---|---|---|---|
| Primary — sv_orig | 0.75 [0.5, 1.0] | 2.3305 [2.0688, 2.6486] | 0.0564 [0.0, 0.1426] |
| Primary — sv_trans | 0.625 [0.25, 0.875] | 2.2809 [2.1097, 2.4546] | 0.0938 [0.0, 0.2065] |
| Primary — en | 0.625 [0.25, 0.875] | 1.4336 [1.3081, 1.6201] | 0.1883 [0.0521, 0.3244] |
| Baseline — sv_orig | 0.625 [0.25, 0.875] | 2.3765 [2.1187, 2.6779] | 0.0675 [0.0, 0.1563] |
| Baseline — sv_trans | 0.625 [0.25, 0.875] | 2.3278 [2.1205, 2.5441] | 0.0521 [0.0, 0.1279] |
| Baseline — en | 0.625 [0.25, 0.875] | 1.4211 [1.2998, 1.6063] | 0.1945 [0.0521, 0.3299] |

Paired comparisons (primary): sv vs. en fertility diff **+0.897** [0.5179, 1.3052], **p = 0.0182**; accuracy diff +0.125 [0.0, 0.375], p = 1.0; orig vs. trans fertility diff +0.0496 [−0.2463, 0.3514], p = 0.7504; accuracy diff +0.125 [0.0, 0.375], p = 1.0. Paired comparisons (baseline): sv vs. en fertility diff **+0.9554** [0.6761, 1.3074], **p = 0.009**; accuracy diff 0.0 [0.0, 0.0], p = 1.0; orig vs. trans fertility diff +0.0487 [−0.1066, 0.267], p = 1.0; accuracy diff 0.0 [0.0, 0.0], p = 1.0.

These n=8-per-condition tests are low-power; the p = 0.0182 and p = 0.009 fertility differences should be treated as suggestive, not definitive, and the wide accuracy CIs (e.g., [0.25, 1.0]) preclude strong claims.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

**H1 — supported only in tokenizer-only Phase A.** Swedish is significantly more token-dense than matched English (gap 0.9338, p = 0.0002), and compounds are associated with the dominant feature share (R² = 0.6464 ≥ 0.30). Diacritics and inflection contribute essentially nothing to the gap (β ≈ −0.0025 and −0.0057), contradicting the hypothesis that diacritics drive the burden. The regression is descriptive, not causal; no bootstrap CIs for R² or β are reported in the summaries, and no LIX/TTR difficulty covariates are included.

**H2 — not supported, and not interpretable as a clean null.** Transliteration produces zero fertility reduction (delta 0.0, p = 1.0) and no significant accuracy change (primary: drop −0.0388, p = 0.3681; baseline: +0.0188, p = 0.4955). The only nominally significant effect is a small semantic-velocity shift (delta 0.0191, p = 0.034), which is uncorrected and does not survive Holm-style correction across the Exp 2 tests. The transliteration pipeline appears to leave the token stream unchanged; this is a pipeline defect to audit, not evidence against H2.

**H3 — untestable.** The fertility–repetition correlation is recorded as 0.0 with p = 0.0, which is internally inconsistent; H3 is marked untestable. The LLM-side fertility gap is non-significant (p = 0.3229), but Phase B is not model-differentiated and cannot support a model comparison.

**Limitations.** (i) Phase B reports identical values for both models, suggesting a measurement or logging defect; we report a single Phase B estimate and do not interpret it as a model comparison. (ii) The H3 statistic is degenerate and untestable. (iii) n is small (16 pairs; 8 per condition; 12 tasks), and confidence intervals are wide; several nominally significant tests are low-power and risk false positives. (iv) The regression’s feature shares are descriptive, not causal, and lack reported CIs and difficulty adjustment. (v) The transliteration pipeline appears to be a no-op; Exp 2 fertility results are unreliable. (vi) Phase A and Phase B measure different quantities (tokenizer-only tokens/word vs. LLM-side `prompt_tokens`-derived fertility) and are not directly reconcilable beyond reporting both. (vii) All models are treated strictly as released black-box endpoints; no internal training details are assumed.

## 7. Reproducibility Statement

All numbers in this paper are drawn verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Analysis used `lab_tools.text_metrics`, `lab_tools.semantic_flow`, `lab_tools.bootstrap_ci` (n_boot=2000), and `lab_tools.paired_permutation_p`; embeddings via `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`, Apple Silicon MLX); tokenizers via `transformers.AutoTokenizer`; LLM calls via `lab_tools.chat_model`. Experiment 1 used 32 LLM calls (Phase B: 8 + 8 + 16); Experiment 2 used 12 tasks; Experiment 3 used 48 LLM calls. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; their contents are not independently verifiable from the JSON summaries.