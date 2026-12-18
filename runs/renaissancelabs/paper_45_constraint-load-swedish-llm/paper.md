# Constraint Load: Systematic Degradation of Instruction-Following in a Native Swedish LLM Under Increasing Multi-Constraint Pressure

**Abstract.** We evaluate how a native Swedish LLM (`naiss-se/hemma-gemma-4-12b-v0.8-flow`) follows instructions as the number and diversity of simultaneously imposed constraints increase. Across a six-level constraint-load sweep (1→8 constraints, 60 calls), per-constraint obey rates were 1.00 at every level up to 6 constraints and 0.9875 (95% CI [0.9625, 1.0000]) at 8 constraints; all-constraints-satisfied rates were 1.00 through level 6 and 0.90 (95% CI [0.70, 1.00]) at level 8. Spearman ρ between load and obey rate was −0.6547, but all adjacent paired permutation tests were non-significant (p = 1.0), and the Swedish-specific vs. generic constraint contrast was not significant (p = 1.0). A pairwise constraint-interaction matrix (60 calls) was analyzed under an independence null defined as the product of marginal obey rates; the JSON summaries report predicted rates equal to 1−(1−a)(1−b), which is an at-least-one null rather than the independence null, so those predicted values are not used as independence predictions. English-language and base-model comparisons are not evaluated here.

## 1. Introduction

Instruction-following is a core capability of modern LLMs, yet it is rarely stress-tested systematically as a function of constraint load. This paper asks whether a native Swedish LLM exhibits a monotone, measurable drop in per-constraint satisfaction as the number and diversity of simultaneously imposed constraints increase, and whether degradation is amplified for Swedish-specific constraint types (morphological case, register, lexical style) relative to language-neutral constraints (length, format, banned words). We report the results of three experiments. We distinguish what the data show from what the hypotheses predicted: the monotone-degradation hypothesis is not confirmed by the paired tests, and the Swedish-specific amplification hypothesis is not supported. The dominant descriptive pattern is that the only constraint with sub-1.0 marginal rates is tone/register.

## 2. Related Work

Instruction-following evaluation has grown rapidly, with benchmarks probing formatting, length, and lexical constraints. Constraint-satisfaction studies typically report aggregate accuracy rather than per-constraint rates under load, and rarely isolate a single constraint type as the locus of failure. Swedish-language instruction-following is comparatively under-studied; native-language models are often evaluated on aggregate quality rather than on constraint-level compliance. Our work is positioned at the intersection: per-constraint, per-load-level measurement in a native Swedish model, with explicit interaction analysis.

## 3. Experimental Setup & Models

**Primary model:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (native Swedish LLM, Hub endpoint). All calls used `lab_tools.chat_model(model, messages, temperature=0.4, max_tokens=512, reasoning_effort="low")`. Text-metric features (e.g., `kanslisvenska_per_100w`, `sv_diacritics_per_100w`) were computed via the `text_metrics` pipeline, which uses `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX.

**Replication/secondary model:** `naiss-se/hemma-gemma-4-12b-v0.7` (same family, earlier checkpoint) — the proposal describes a replication at the 1- and 8-constraint conditions, but no v0.7 results appear in the provided summaries and are therefore not reported.

**Baseline/ablation:** `gemma-4-12b-base` (non-native-Swedish control) — the proposal assigns it to an English-language comparison experiment, but no such results appear in the provided summaries; no English or base-model numbers are reported here.

**Experiment 1 (constraint-load sweep):** 10 fixed Swedish prompts × 6 load levels (1, 2, 3, 4, 6, 8 constraints) = 60 calls. Constraints sampled from an 8-type battery: format/structure, length, tone/register, banned word, required terminology, punctuation, lexical style, case/morphology. Metrics: per-constraint satisfaction (deterministic checkers), all-constraints-satisfied rate, bootstrap 95% CIs (n_boot=2000), Spearman ρ across levels, paired permutation tests (n_perm=5000) on adjacent and extreme levels.

**Experiment 2 (interaction matrix):** 6 constraint types (length, format, tone, banned word, required terminology, punctuation); all 15 pairwise combinations + 5 triples = 20 combos × 3 prompts = 60 calls. Observed vs. independence-predicted all-satisfied rates; mean interaction and paired permutation test. The independence null is defined as predicted = product of marginal obey rates over the combo. The provided JSON summaries instead report predicted values equal to 1−(1−a)(1−b); those values are treated as an at-least-one null and are not used as independence predictions.

**Experiment 3 (tone-focused ablation):** 8 prompts × 5 conditions (tone alone; tone+length; tone+banned; tone+required; tone+punctuation) = 40 calls.

## 4. Main Results

### Experiment 1: Constraint-load sweep

| Level | n | Mean obey rate (95% CI) | Mean all-satisfied (95% CI) |
|---|---|---|---|
| 1 | 10 | 1.0000 [1.0000, 1.0000] | 1.0000 [1.0000, 1.0000] |
| 2 | 10 | 1.0000 [1.0000, 1.0000] | 1.0000 [1.0000, 1.0000] |
| 3 | 10 | 1.0000 [1.0000, 1.0000] | 1.0000 [1.0000, 1.0000] |
| 4 | 10 | 1.0000 [1.0000, 1.0000] | 1.0000 [1.0000, 1.0000] |
| 6 | 10 | 1.0000 [1.0000, 1.0000] | 1.0000 [1.0000, 1.0000] |
| 8 | 10 | 0.9875 [0.9625, 1.0000] | 0.9000 [0.7000, 1.0000] |

Spearman ρ (load vs. obey rate) = **−0.6547**; no Spearman CI or p-value is provided in the summaries. Paired permutation tests: L1 vs. L2 p = 1.0; L2 vs. L3 p = 1.0; L3 vs. L4 p = 1.0; L4 vs. L6 p = 1.0; L6 vs. L8 p = 1.0; L1 vs. L8 p = 1.0. The “cliff at 8 constraints” is descriptive only; the paired tests do not reject equality.

Per-constraint rates (no bootstrap CIs are provided in the summaries): banned 1.0 (n=50), format 1.0 (n=40), length 1.0 (n=60), lexical 1.0 (n=20), morphology 1.0 (n=10), punctuation 1.0 (n=30), required_term 1.0 (n=20), tone 0.9 (n=10).

The Swedish-specific vs. generic contrast is per-prompt (n=10 prompts), not per-constraint: mean Swedish-specific 0.975 [0.925, 1.000] (n=10) vs. mean generic 1.000 [1.000, 1.000] (n=10), paired permutation p = 1.0. Per-constraint Swedish-specific rates are morphology 1.0 (n=10), lexical 1.0 (n=20), tone 0.9 (n=10), totaling 40 Swedish-specific constraint instances. Generic per-constraint rates are banned 1.0 (n=50), format 1.0 (n=40), length 1.0 (n=60), punctuation 1.0 (n=30), required_term 1.0 (n=20). `h1_rejected` = false.

![Figure 1](figures/fig1_main_results.png)

### Experiment 2: Interaction matrix

Marginal single-constraint rates: length 1.0000 (n=21), format 1.0000 (n=24), tone 0.2857 [0.0952, 0.4762] (n=21), banned 1.0000 (n=24), required 0.9583 [0.8750, 1.0000] (n=24), punctuation 1.0000 (n=21).

| Quantity | Value (95% CI) |
|---|---|
| Observed mean all-satisfied | 0.7333 [0.5667, 0.9000] (n=20) |
| JSON-reported predicted mean (at-least-one null) | 0.9985 [0.9955, 1.0000] (n=20) |
| JSON-reported mean interaction (at-least-one null) | −0.2652 [−0.4318, −0.1000] |
| JSON-reported paired permutation p (obs vs. pred) | 0.0174 |

The JSON-reported predicted values equal 1−(1−a)(1−b), not the product of marginal rates, and the p = 0.0174 test is therefore tied to that incorrect null and is not used as the corrected independence test. Recomputed under the independence null (predicted = product of marginal rates; derived from the JSON marginals, not provided as a JSON field), the predicted mean is approximately **0.7363** and the mean interaction is approximately **−0.0030**. A corrected paired permutation p-value cannot be re-run from the summaries alone and is not reported. Per-combo bootstrap CIs and per-combo permutation p-values are not provided in the summaries.

Nonzero corrected per-combo interactions (derived; all other combos are 0.0000): length+tone −0.2857; length+required +0.0417; format+tone +0.0476; format+required +0.0417; tone+banned +0.0476; tone+required −0.2738; tone+punctuation +0.7143; banned+required +0.0417; required+punctuation −0.2916; length+banned+required +0.0417; format+tone+punctuation +0.0476; tone+banned+required −0.2738; format+required+punctuation +0.0417.

### Experiment 3: Tone ablation

| Condition | n | Mean obey | Mean all-satisfied | Mean tone ok | Mean generic ok |
|---|---|---|---|---|---|
| tone_alone | 8 | 0.2500 [0.0000, 0.5000] | 0.2500 [0.0000, 0.5000] | 0.2500 | 1.0000 |
| tone+length | 8 | 0.8750 [0.7500, 1.0000] | 0.7500 [0.5000, 1.0000] | 0.7500 | 1.0000 |
| tone+banned | 8 | 0.6250 [0.5000, 0.8125] | 0.2500 [0.0000, 0.6250] | 0.2500 | 1.0000 |
| tone+required | 8 | 0.8125 [0.6250, 0.9375] | 0.6250 [0.2500, 0.8750] | 0.6250 | 1.0000 |
| tone+punctuation | 8 | 0.6875 [0.5000, 0.8750] | 0.3750 [0.0000, 0.7500] | 0.3750 | 1.0000 |

Across all 40 tone-bearing calls: mean tone-ok 0.4500 [0.3000, 0.6250] (n=40) vs. mean generic-ok 1.0000 [1.0000, 1.0000] (n=32). This contrast is descriptive; no paired permutation p-value is provided in the summaries.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The single dominant failure mode is the **tone/register constraint**. It is the only constraint with a marginal rate below 1.0 in both Experiment 1 (0.9) and Experiment 2 (0.2857), and every large negative interaction in the JSON-reported matrix involves tone. Experiment 3 confirms that tone compliance is fragile: 0.25 when tone is the only constraint, rising to 0.75 under tone+length but falling to 0.25 under tone+banned. Generic constraints (length, format, banned, punctuation, required terminology) are essentially never violated (≥0.9583). The Swedish-specific vs. generic contrast in Experiment 1 (0.975 vs. 1.000, p = 1.0) is not significant, and the morphology/lexical constraints were never violated at all (both 1.0).

## 6. Discussion & Limitations

**H1 (monotone degradation):** Not confirmed in the paired-test sense. The Spearman ρ of −0.6547 is driven by a single level (8), while adjacent-level paired tests are all p = 1.0. The degradation is a cliff at 8 constraints, not a smooth monotone decline; this is a descriptive characterization, not a tested result.

**H2 (Swedish-specific amplification):** Not supported. Swedish-specific constraints (morphology, lexical, tone) were not violated at higher rates than generic ones; morphology and lexical were never violated. The tone constraint — the only failing constraint — is a register constraint, not a morphological one.

**H3 (Swedish vs. English):** Not testable with the provided data. No English-language results or base-model (`gemma-4-12b-base`) results appear in the provided summaries; the English-language comparison is therefore reported as not evaluated rather than as a null result.

**Limitations:** small n (10 prompts per level, 3 prompts per combo); deterministic checkers cannot fully capture register/morphology; the tone checker may be coarse; CIs are wide at level 8; no v0.7 replication data; no English comparison; no Spearman CI/p-value, no per-constraint bootstrap CIs, no per-combo CIs/permutation p-values, and no corrected Exp 2 permutation p-value are provided in the summaries.

## 7. Reproducibility Statement

All calls used `lab_tools.chat_model` with temperature=0.4, max_tokens=512, reasoning_effort="low". Bootstrap CIs (n_boot=2000) and paired permutation tests (n_perm=5000) were computed via `lab_tools.bootstrap_ci` and `lab_tools.paired_permutation_p`. The independence null is predicted = product of marginal obey rates over the combo; the JSON summaries’ predicted values equal 1−(1−a)(1−b) and are not independence predictions. Exact constraint-battery definitions and checker implementations are not included in the provided summaries; only the 8-type battery list and the 6-type Exp 2 battery are documented. Raw summaries: `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json`. Figures: `figures/fig1_main_results.png`, `figures/fig2_ablation.png`. No English-language or base-model results are reported because none were provided.