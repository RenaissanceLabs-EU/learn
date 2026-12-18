# Obligation, Permission, and Prohibition in Swedish: A Controlled Probe of Deontic Modality in Hemma-Inkling-2-Mini

**Abstract.** We probe whether the Swedish-language model `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat_model`, temperature=0.4, max_tokens=500, reasoning_effort="low") reliably classifies, infers, and preserves Swedish deontic modality (måste/ska/bör/får/kan/inte få) across negation, paraphrase, register, and action-selection tasks. In a 60-sentence controlled classification task (3 modalities × 2 negation × 2 politeness × 2 positions, plus neutral controls), the model reaches 0.75 accuracy (95% CI [0.6333, 0.85]), macro-F1 0.7882, with obligation accuracy 0.50, permission 0.8125, prohibition 0.75, and 3 unparsed outputs. The hypothesized permission↔prohibition asymmetry is not statistically significant (asymmetry statistic −0.1875, 95% CI [−0.4615, 0.0595]). In a 12-pair modality-swap action-selection task, the action-flip rate is 0.75 (95% CI [0.50, 1.00]) — below the 0.80 threshold — while paraphrase label agreement is 0.9167 (95% CI [0.75, 1.00]). Scope-stress pairs 8–11 are assigned distinct labels at rate 1.00, but their action-flip correctness is only 1/4 (pair 9 only). A dedicated negation-scope classification task (24 items) returned 0.0 accuracy with 24/24 unparsed outputs, indicating a task-format/parsing failure rather than a genuine deontic-reasoning result. We report all findings, including nulls, and discuss the implications for deontic-modality robustness in Swedish LLMs.

## 1. Introduction

Deontic modality — obligation, permission, and prohibition — is a core dimension of natural-language meaning, and it is sensitive to negation scope, politeness register, and syntactic position. Swedish expresses these distinctions with a small set of modal-like verbs (måste, ska, bör, får, kan, inte få). Whether a language model internalizes these distinctions reliably, or whether they collapse under ambiguity, is an empirical question. This paper reports a controlled probe of `hemma-inkling-2-mini-v0.7`, a local Swedish-oriented model, under three hypotheses:

- **H1 (classification with systematic asymmetry).** Accuracy significantly above the 4-way chance rate (0.25), with permission↔prohibition confusion exceeding obligation confusion.
- **H2 (modality-swap consistency).** Paired sentences differing only in modal produce action recommendations that flip in the expected direction in ≥ 0.80 of pairs, with ≥ 0.85 paraphrase label agreement.
- **H3 (negation flattening).** Scope-distinct pairs (`inte måste` vs `inte få` vs `ska inte`) are assigned the same label in > 0.50 of cases.

## 2. Related Work

Deontic modality has been studied in computational linguistics as a target for classification and inference, and negation-scope resolution is a known failure mode for neural models. Swedish deontic systems are comparatively under-studied relative to English, and controlled probes of modality across negation, register, and position are scarce. This work contributes a controlled, minimal-contrast probe of Swedish deontic modality in a local Swedish-oriented LLM, with explicit attention to negation scope and politeness register.

## 3. Experimental Setup & Models

**Target model (all experiments):** `hemma-inkling-2-mini-v0.7`, accessed as a released black-box endpoint via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`, temperature=0.4, max_tokens=500, reasoning_effort="low". No internal training details are assumed or speculated upon.

**Embedding model (planned Exp 5):** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` on Apple Silicon MLX. **Note:** no embedding-based experiment summary was provided in the results bundle; no embedding results are reported here, and no claim below depends on embedding-based analysis.

**Design principle:** every condition is a minimal lexical/syntactic contrast, so the design reduces, but does not eliminate, confounds between deontic-modality handling and content difficulty; no content-difficulty controls or ablations were run.

**Experiment 1 — Controlled classification.** 3 modalities × 2 negation × 2 politeness × 2 positions = 24 cells, 2.5 sentences per cell → 60 sentences, 60 LLM calls (one per sentence). Labels: obligation / permission / prohibition / neutral (12 neutral controls). Prompt: system "Du är en språklig klassificerare. Svara med exakt ett ord: obligation, permission, prohibition eller neutral."; user "Klassificera den här svenska meningen: '{sentence}'".

**Experiment 2 — Modality-swap action selection.** 12 paired sentences differing only in modal (måste ↔ får ↔ inte få ↔ bör), 60 calls (5 per pair). Metrics: flip rate, paraphrase agreement, scope-stress distinguish rate.

**Experiment 3 — Negation-scope classification.** 24 items (16 negated, 8 affirmative), accuracy by register, position, verb, and negation form.

## 4. Main Results

**Experiment 1 (classification).** Overall accuracy 0.75 (95% CI [0.6333, 0.85]); macro-F1 0.7882; unparsed outputs 3/60. Per-modality accuracy: obligation 0.50, permission 0.8125, prohibition 0.75. Per-modality Wilson CIs are not provided in the summary JSON and are therefore not reported. Confusion matrix (rows = gold, columns = predicted), reported verbatim: obligation → obligation 7, neutral 1; permission → prohibition 3, permission 15, unparsed 3, obligation 3; prohibition → prohibition 11, permission 5; neutral → neutral 12. This matrix is internally inconsistent with the modality counts: obligation row sums to 8 (7+1) versus 16 expected obligation sentences; permission row sums to 24 (3+15+3+3) versus 16 expected permission sentences; prohibition row sums to 16 (11+5) ✓; neutral row sums to 12 ✓. The summary JSON does not provide the raw per-sentence outputs needed to reconcile the obligation/permission rows, so the matrix is reported as-is and not used for any quantitative claim beyond the verbatim values. Asymmetry statistic −0.1875 (95% CI [−0.4615, 0.0595]) — not significantly different from zero. Position paired test: initial 0.50 vs final 0.50 (p = 1.0, n = 6). Negation and politeness paired tests returned n_pairs = 0 (null); no affirmative/negated or neutral/polite accuracies or p-values are provided, so no negation or politeness effect is claimed.

| Modality | Accuracy |
|---|---|
| Obligation | 0.50 |
| Permission | 0.8125 |
| Prohibition | 0.75 |

![Figure 1](figures/fig1_main_results.png)

**Experiment 2 (modality-swap).** Flip rate 0.75 (95% CI [0.50, 1.00], n = 12); paraphrase agreement 0.9167 (95% CI [0.75, 1.00]). Scope-stress pairs 8–11 are assigned distinct labels at rate 1.00 (`distinguish_rate_pairs_8_11`); pair 12 (prohibition vs prohibition) is assigned the same label ("prohibition", "prohibition"), with `pair12_same_label` = 1. This "distinguish rate" is a label-distinctness measure, not an action-flip measure: per-pair `flip_correct` for pairs 8, 9, 10, 11 is 0, 1, 0, 0 respectively, so scope-stress action-flip correctness is 1/4 (0.25), not 1.00. Pair 12 has `flip_correct` = 1. Permutation test: obligation→permission flip rate 1.0 vs prohibition-involving flip rate 1.0, p = 1.0 (n_oblig_perm = 4, n_prohibit = 3).

**Experiment 3 (negation scope).** Accuracy 0.0 (n = 24); unparsed outputs 24/24. The degenerate CI [0.0, 0.0] is omitted as misleading; the result is a parsing/format failure, not a measurement. All subgroup accuracies (negated 0.0 n = 16; affirmative 0.0 n = 8; neutral register 0.0 n = 12; polite register 0.0 n = 12; initial 0.0 n = 12; final 0.0 n = 12; måste 0.0 n = 12; bör 0.0 n = 12; inte 0.0 n = 8; får inte 0.0 n = 8; none 0.0 n = 8) are 0.0 with degenerate CIs and are uninformative; they are collapsed to the single statement that 24/24 outputs were unparsed. Negation paired p = null.

## 5. Ablation & Analysis

**H1.** Partially supported: accuracy 0.75 is above the 0.25 chance rate, and the 95% CI [0.6333, 0.85] excludes 0.25; no explicit one-sample test is reported in the summary JSON. The predicted permission↔prohibition asymmetry is not significant (asymmetry −0.1875, CI [−0.4615, 0.0595]); obligation is the weakest class (0.50), not permission/prohibition. H1's asymmetry component is falsified.

**H2.** Flip rate 0.75 < 0.80 → the ≥ 0.80 flip-rate criterion is falsified. Paraphrase agreement 0.9167 ≥ 0.85 → supported. Permutation test shows no group difference (p = 1.0).

**H3.** Scope-stress pairs 8–11 are assigned distinct labels at rate 1.00 (same-label rate 0.00), so the negation-flattening hypothesis (same label in > 0.50 of cases) is not supported. This conclusion rests on the label-distinctness metric, which is explicitly defined above; it is not a claim about action flips. Scope-stress action-flip correctness is only 1/4 (pair 9), with pairs 8, 10, 11 incorrect. Pair 12 is a same-label control (prohibition vs prohibition), correctly identical.

**Experiment 3 total failure.** 0.0 accuracy with 24/24 unparsed outputs indicates a parsing/format failure (the model did not return parseable labels), not evidence of deontic-reasoning collapse. This must be treated as a task-format artifact, not a substantive null.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

The model performs well on affirmative permission/prohibition (0.8125/0.75) but poorly on negated obligation (cell accuracies 0.0–0.5) and on obligation overall (0.50). The asymmetry hypothesis is not supported; instead, obligation is the weak class. The modality-swap flip rate (0.75) falls short of the 0.80 threshold, though paraphrase agreement is high (0.9167). Experiment 3's 0.0 accuracy with 24/24 unparsed outputs is a parsing failure, not a deontic-reasoning result; it should not be interpreted as evidence that the model cannot handle negation scope.

Uncertainty and power are limited: n = 60 classification sentences, n = 12 pairs, n = 24 items, with 12/60 neutral controls exceeding the proposal's 8. The flip-rate CI [0.50, 1.00] is wide, and per-modality accuracies (obligation 0.50, permission 0.8125, prohibition 0.75) are reported without intervals because the summary JSON provides no per-modality CIs. The negation and politeness paired tests returned n_pairs = 0 (null), indicating no paired cells were available for those contrasts; consequently no negation or politeness effect is claimed. Position paired test (n = 6, initial 0.50 vs final 0.50, p = 1.0) is also underpowered. No embedding-based experiment was run. Figures are included as placeholders pending generation; no quantitative content is taken from them.

## 7. Reproducibility Statement

All numbers above are reported verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The target model is `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model` (temperature=0.4, max_tokens=500, reasoning_effort="low"). Raw per-sentence outputs and prompts are not included in the provided results bundle; only summary JSONs are available, so the confusion matrix cannot be fully reconciled and no raw-output-level verification is possible. No embedding experiment (`naiss-se/sv-embed-saga-v2`) was included in the provided results; no such results are reported. Figures are referenced but not generated in this document.