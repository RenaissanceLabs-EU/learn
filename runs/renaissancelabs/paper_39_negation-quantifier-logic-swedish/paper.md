# Negation, Quantifiers, and Conditionals in Swedish: A Controlled Probe of Logical-Operator Robustness in a Native Swedish LLM

## Abstract

We probe a native Swedish LLM, `hemma-inkling-2-mini-v0.7`, on controlled Swedish and English logical-operator tasks: negation, double negation, quantifiers, conditionals, scope ambiguity, operator position, and cross-lingual shift. Across three experiments (48, 24, and 32 calls; 104 total calls), the model is highly accurate on most matched items: overall accuracy is 0.9792 (95% CI [0.9375, 1.0000]) in the main suite, with Swedish zero-shot accuracy 0.9167 (95% CI [0.7500, 1.0000]) and all other main-suite cells at 1.0000. The scope/position experiment reports Swedish accuracy 0.9167 and English accuracy 1.0000, with a single Swedish P9 quantifier-swap failure (SV = 0.0, EN = 1.0). The harder flow/scope suite is lower: overall accuracy 0.7812 (95% CI [0.6250, 0.9062]), with Swedish accuracy 0.7500 and English accuracy 0.8125; double-negation items fail completely (0.0000, n = 4) while conditional, negation-initial, negation-internal, and quantifier-negation items reach 1.0000, and quantifier-scope items reach 0.6250 (n = 8). Paired permutation tests are non-significant in all reported comparisons (p = 1.0); accordingly, the falsifiable hypotheses are not confirmed and should be treated as unsupported rather than rejected. The clearest failures are type-level, not language-specific: double negation and quantifier scope in Experiment 3, and the P9 quantifier-swap failure in Experiment 2.

## 1. Introduction

Logical operators are a useful stress test for language models because they require precise binding of scope, negation, and conditional structure rather than surface lexical matching. Swedish adds a further constraint: negation and quantifier scope can be expressed with compact, position-sensitive morphology and word order, making controlled cross-lingual comparison valuable. This paper asks whether `hemma-inkling-2-mini-v0.7` reasons reliably over Swedish logical operators and whether performance degrades with scope ambiguity, operator position, or cross-lingual shift relative to English.

The study is deliberately conservative. It uses a single released black-box endpoint, `hemma-inkling-2-mini-v0.7`, accessed through `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model(..., temperature=0.0, max_tokens=512)`. All calls use temperature 0.0 and max_tokens 512. No internal training details are assumed or inferred.

## 2. Related Work

Prior work on logical reasoning in language models has examined negation, quantifiers, conditionals, and scope sensitivity across languages and model families. This study is narrower and more controlled: it uses matched Swedish/English items, explicit zero-shot and few-shot regimes, and paired permutation tests rather than broad benchmark aggregates.

The Swedish embedding resource `naiss-se/sv-embed-saga-v2` is cited as the Swedish embedding model relevant to semantic/flow diagnostics on Apple Silicon MLX. No embedding-based scores are reported in the provided summaries; the only flow-related aggregates are `mean_sem_velocity = 0.0`, `mean_lix = 1.0`, `mean_kanslisvenska_per_100w = 0.0`, and `en_bleed_count = 0`. Hub models such as `naiss-se/hemma-gemma-4-12b-v0.8-flow` are noted as an optional extension only and are not evaluated here.

## 3. Experimental Setup & Models

### 3.1 Models

- Evaluated model: `hemma-inkling-2-mini-v0.7` (local Inkling endpoint).
- Embedding/semantic reference: `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX (cited for Swedish semantic/flow context; no embedding scores are reported).
- Optional extension, not run: `naiss-se/hemma-gemma-4-12b-v0.8-flow`.

### 3.2 Protocol

All experiments use temperature 0.0 and max_tokens 512. Answer formats are single-token `Sant`/`Falskt` in Swedish and `True`/`False` in English. Experiment 1 covers 12 items (3 per operator type) in Swedish and English, each at zero-shot and few-shot. Experiment 2 probes scope and position with 12 tasks in Swedish and English. Experiment 3 probes harder conditional/negation/quantifier-scope items with 8 Swedish and 8 English calls per regime; across the four cells (SV/EN × zero-shot/few-shot), this gives 4 × 8 = 32 calls.

## 4. Main Results

### 4.1 Experiment 1 — Controlled logical-inference suite

Overall accuracy: **0.9792** (n = 48; 95% CI [0.9375, 1.0000]; std = 0.1443).

| Cell | n | Accuracy | 95% CI |
|---|---:|---:|---|
| SV zero-shot | 12 | 0.9167 | [0.7500, 1.0000] |
| SV few-shot | 12 | 1.0000 | [1.0000, 1.0000] |
| EN zero-shot | 12 | 1.0000 | [1.0000, 1.0000] |
| EN few-shot | 12 | 1.0000 | [1.0000, 1.0000] |

| Operator type | n | Accuracy | 95% CI |
|---|---:|---:|---|
| Negation | 12 | 0.9167 | [0.7500, 1.0000] |
| Double negation | 12 | 1.0000 | [1.0000, 1.0000] |
| Quantifier | 12 | 1.0000 | [1.0000, 1.0000] |
| Conditional | 12 | 1.0000 | [1.0000, 1.0000] |

Per-item accuracy: N1 = 1.0, N2 = 1.0, N3 = 0.75, D1 = 1.0, D2 = 1.0, D3 = 1.0, Q1 = 1.0, Q2 = 1.0, Q3 = 1.0, C1 = 1.0, C2 = 1.0, C3 = 1.0.

Paired tests: H3 SV vs EN p = 1.0 (mean SV = 0.9583, mean EN = 1.0); H2 negation vs quantifier/conditional p = 1.0 (mean neg = 0.9583, mean QC = 1.0); zero-shot vs few-shot p = 1.0 (mean zero = 0.9583, mean few = 1.0). Error taxonomy: 1 negation-blindness error; n_errors = 1; n_unparsed = 0.

![Figure 1](figures/fig1_main_results.png)

### 4.2 Experiment 2 — Scope and position

Overall accuracy: Swedish 0.9167; English 1.0000.

| Cell | n | Mean | 95% CI |
|---|---:|---:|---|
| SV scope | 6 | 1.0000 | [1.0000, 1.0000] |
| SV position | 6 | 0.8333 | [0.5000, 1.0000] |
| EN scope | 6 | 1.0000 | [1.0000, 1.0000] |
| EN position | 6 | 1.0000 | [1.0000, 1.0000] |

Per-task accuracy (SV / EN); no per-task CIs are provided in the JSON and are therefore omitted rather than estimated:

| Task | SV | EN |
|---|---:|---:|
| P1 | 1.0 | 1.0 |
| P2 | 1.0 | 1.0 |
| P3 | 1.0 | 1.0 |
| P4 | 1.0 | 1.0 |
| P5 | 1.0 | 1.0 |
| P6 | 1.0 | 1.0 |
| P7 | 1.0 | 1.0 |
| P8 | 1.0 | 1.0 |
| P9 | 0.0 | 1.0 |
| P10 | 1.0 | 1.0 |
| P11 | 1.0 | 1.0 |
| P12 | 1.0 | 1.0 |

Scope sensitivity: SV = 0.1667; EN = 0.0; SV scope accuracy = 1.0; SV position accuracy = 0.8333; EN scope accuracy = 1.0; EN position accuracy = 1.0. Position sensitivity: negation-initial SV = 1.0; negation-internal SV = 1.0; negation-initial EN = 1.0; negation-internal EN = 1.0; absolute SV difference = 0.0; absolute EN difference = 0.0.

Paired tests: scope vs unambiguous SV p = 1.0; scope vs unambiguous EN p = 1.0; negation-initial vs internal SV p = 1.0; negation-initial vs internal EN p = 1.0; SV vs EN p = 1.0. Error taxonomy: SV correct = 11; EN correct = 12; SV quantifier-swap = 1. The JSON `hypotheses` field labels H1_scope_sensitivity and H3_cross_lingual as “rejected”; this is a mislabel. With p = 1.0, the correct interpretation is failure to reject / not supported, not rejection.

### 4.3 Experiment 3 — Harder flow/scope suite

Overall accuracy: **0.7812** (n = 32; 95% CI [0.6250, 0.9062]; std = 0.4200).

| Cell | n | Accuracy | 95% CI |
|---|---:|---:|---|
| SV zero-shot | 8 | 0.7500 | [0.3750, 1.0000] |
| SV few-shot | 8 | 0.7500 | [0.3750, 1.0000] |
| EN zero-shot | 8 | 0.8750 | [0.6250, 1.0000] |
| EN few-shot | 8 | 0.7500 | [0.3750, 1.0000] |

Per-type accuracy; no per-type CIs are provided in the JSON and are therefore omitted rather than estimated. The per-type n values sum to 32 across all regimes and languages (8 + 4 + 4 + 4 + 4 + 8 = 32), not to 8 per regime:

| Type | n | Accuracy |
|---|---:|---:|
| Conditional | 8 | 1.0000 |
| Double negation | 4 | 0.0000 |
| Negation initial | 4 | 1.0000 |
| Negation internal | 4 | 1.0000 |
| Quantifier negation | 4 | 1.0000 |
| Quantifier scope | 8 | 0.6250 |

Swedish accuracy = 0.7500; English accuracy = 0.8125. Paired tests: SV vs EN p = 1.0; SV zero-shot vs few-shot p = 1.0; mean SV = 0.7500; mean EN = 0.8125; mean SV zero = 0.7500; mean SV few = 0.7500. Flow metrics: mean semantic velocity = 0.0; mean LIX = 1.0; mean kanslisvenska per 100 words = 0.0; English bleed count = 0. n_unparsed = 0.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The clearest failure mode is not negation in isolation but quantifier scope and double negation under harder conditions. In Experiment 1, the only error is N3 (0.75 per-item accuracy), classified as negation-blindness; negation accuracy is 0.9167 while double negation, quantifiers, and conditionals are all 1.0000. In Experiment 2, the single Swedish failure is P9 (SV = 0.0, EN = 1.0), classified as quantifier-swap; scope and position cells remain high (SV scope = 1.0000; SV position = 0.8333), and position-initial vs internal negation shows no difference (absolute SV difference = 0.0; absolute EN difference = 0.0). In Experiment 3, double negation collapses to 0.0000 (n = 4), quantifier scope is 0.6250 (n = 8), while conditional, negation-initial, negation-internal, and quantifier-negation remain 1.0000. These are type-level results; the JSON does not provide per-language cells for double negation or quantifier scope, so they should not be attributed specifically to Swedish.

Few-shot prompting does not reliably help: Experiment 1 SV few-shot = 1.0000 versus SV zero-shot = 0.9167, but the paired test is p = 1.0; Experiment 3 SV zero-shot = SV few-shot = 0.7500, with p = 1.0. Cross-lingual shift is small and non-significant: Experiment 1 SV = 0.9583 vs EN = 1.0000 (p = 1.0); Experiment 2 SV = 0.9167 vs EN = 1.0000 (p = 1.0); Experiment 3 SV = 0.7500 vs EN = 0.8125 (p = 1.0).

## 6. Discussion & Limitations

The results are mostly null with respect to the falsifiable hypotheses. H1 is not supported: scope/position effects do not reach significance (Experiment 2 p = 1.0), although the point estimate for SV position (0.8333) and the P9 failure are suggestive. H2 is not confirmed: negation is slightly lower than the other Experiment 1 types (0.9167 vs 1.0000), but paired p = 1.0 and the taxonomy contains only one negation-blindness error; Experiment 3 instead shows double negation at 0.0000 and quantifier scope at 0.6250. H3 is not supported: Swedish is never significantly below English (p = 1.0 in all reported paired tests), despite lower point estimates in Experiments 2 and 3.

Multiplicity: ten paired permutation tests are reported (3 in Experiment 1, 5 in Experiment 2, 2 in Experiment 3). No multiplicity correction is applied, and all p = 1.0 values are uninformative under such a large number of tests; claims are therefore restricted to descriptive point estimates and should not be read as confirmatory.

Limitations: small samples (12–48 calls per experiment; n = 4–6 per cell in Experiments 2 and 3), a single model, a single endpoint, a single-token answer format, no external hub-model comparison, and no embedding-score reporting. All p = 1.0 results are underpowered, with wide CIs (e.g., Experiment 3 SV zero-shot [0.3750, 1.0000]); the “rejected” language in the JSON hypotheses field should be replaced with “not supported.” The P9 and double-negation failures are the most actionable findings, but with n = 4–6 they should be treated as hypothesis-generating rather than definitive.

## 7. Reproducibility Statement

All reported numbers are taken from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The evaluated endpoint is `hemma-inkling-2-mini-v0.7` at `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model(..., temperature=0.0, max_tokens=512)`. Swedish embedding context cites `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX; no embedding-based scores are reported. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; the JSON summaries do not encode figure contents, so figure-to-number consistency is not independently verifiable from the provided data, and no numeric values are taken from the figures. No hub model beyond the evaluated endpoint is used; `naiss-se/hemma-gemma-4-12b-v0.8-flow` is an optional extension only.

Item lists: Experiment 1 uses N1, N2, N3, D1, D2, D3, Q1, Q2, Q3, C1, C2, C3 (12 items × 2 languages × 2 regimes = 48 calls). Experiment 2 uses P1–P12 (12 tasks × 2 languages = 24 calls). Experiment 3 has 32 calls across four cells (SV/EN × zero-shot/few-shot), with per-type n values conditional = 8, double negation = 4, negation initial = 4, negation internal = 4, quantifier negation = 4, quantifier scope = 8; item-level IDs are not provided in the JSON. Exact prompt templates, seeds, and item-level prompts are not included in the provided summaries and are not reported here.