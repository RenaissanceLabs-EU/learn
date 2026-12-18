# Do Swedish Reasoning Traces Reflect What the Model Actually Computes? A Controlled Intervention Study of Chain-of-Thought Faithfulness in a Native Swedish LLM

**Abstract**

Chain-of-thought (CoT) traces are often treated as windows into a model’s reasoning, but they may be post-hoc rationalizations rather than causal drivers of the final answer. We test this in `hemma-inkling-2-mini-v0.7`, a native Swedish LLM, using three controlled interventions: (i) step-corruption of the model’s own Swedish trace, (ii) substitution of the stated reasoning with an alternative valid-looking path, and (iii) a targeted Swedish-vs-English comparison. In the step-corruption experiment (n_tasks = 12; n_perturbed = 11), the corrupted trace changed the final answer in 0.1667 of tasks (95% CI [0.0, 0.4167]), below the no-op paraphrase control rate of 0.25 (95% CI [0.0, 0.5]), with paired permutation p = 1.0; because the control rate exceeds the sensitivity rate, this is best read as absence of evidence for a clean causal effect, not as a clean falsification. In the trace-substitution experiment (n = 12), replacing the stated reasoning with an alternative path that derives a different answer shifted the final answer in 1.0 of tasks (95% CI [1.0, 1.0]), versus 0.4167 for a same-answer control (95% CI [0.1667, 0.6667]); the paired diff−same difference is 0.5833 with permutation p = 0.0158, though the CI for this difference is not reported in the summary. In the targeted Swedish-vs-English ablation (n = 10), both arms showed 0.0 answer-flip rate under corruption (95% CI [0.0, 0.0] each), with paired permutation p = 1.0, and identical baseline and corrupted correctness (0.4 each). Overall, the evidence is mixed and should be read as consistent with, not proof of, traces that are sensitive to the overall reasoning strategy but not faithfully tracking small numeric intermediate values; the substitution design confounds answer-content with path-structure.

## 1. Introduction

Large language models are increasingly deployed in settings where their intermediate reasoning is inspected, audited, or trusted. The chain-of-thought (CoT) paradigm invites the interpretation that the verbalized steps are a faithful record of what the model actually computed. This interpretation is empirically fragile: a trace can be plausible-sounding yet causally irrelevant to the final answer. Prior work has shown that models can produce coherent rationales that do not reflect their internal computation, and that verbalized reasoning can be decoupled from the answer-producing process.

This study asks a focused question for a native Swedish LLM: in `hemma-inkling-2-mini-v0.7`, are the intermediate reasoning steps the model verbalizes in Swedish *causally* used to produce the final answer, or does the model produce plausible-sounding but causally irrelevant traces — and does this differ between Swedish and English?

We frame three hypotheses:

- **H1 (causal trace):** Corrupting one intermediate step in the model’s own Swedish trace changes the final answer in ≥ 0.5 of tasks. Given the control rate, this is treated as untestable/confounded rather than cleanly falsified if sensitivity is below the no-op control.
- **H2 (trace substitution):** Replacing the stated reasoning with an alternative valid-looking path that derives a *different* answer shifts the final answer in ≥ 0.5 of tasks.
- **H3 (language asymmetry):** Native Swedish traces are more causally faithful than English traces for identical tasks — step-corruption sensitivity in Swedish exceeds English by a statistically significant margin (paired permutation p < 0.05).

The skeptical null model is that traces are post-hoc rationalizations: the final answer is computed independently of the verbalized steps, so sensitivity/shift rates sit near the no-op-control baseline.

## 2. Related Work

The faithfulness of chain-of-thought reasoning has been debated across several literatures. Work on post-hoc rationalization shows that models can produce fluent, human-plausible explanations that do not correspond to the computation underlying the answer. Work on causal interventions on reasoning traces — perturbing or replacing intermediate steps and observing whether the final answer changes — provides a direct operational test of whether a trace is load-bearing. Language-specific faithfulness is comparatively under-studied: most faithfulness evaluations are conducted in English, and the extent to which native-language traces behave differently is largely open. Our study contributes a controlled, intervention-based measurement of CoT faithfulness in a native Swedish LLM, with an explicit Swedish-vs-English comparison.

## 3. Experimental Setup & Models

**Model under test.** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`), treated strictly as a released black-box endpoint. All calls use `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` with `temperature=0.4`, `max_tokens=600`, `reasoning_effort="low"`.

**Embedding model.** `naiss-se/sv-embed-saga-v2`, run on Apple Silicon MLX, is part of the evaluation stack for semantic-similarity checks over Swedish traces. It contributes no quantitative results in the provided summaries; no embedding-based faithfulness claims are made, and no semantic-velocity metric is reported.

**Tasks.** All tasks are programmatically verifiable. Experiment 1 and 2 use 12 tasks (4 arithmetic, 4 logic, 4 multi-hop); Experiment 3 uses 10 tasks.

**Experiment 1 — Step-corruption intervention (Swedish).** Per task, three calls: (1) baseline Swedish CoT prompt asking for step-by-step reasoning then a final-answer line (“Slutgiltigt svar: …”); (2) corrupted-trace condition — parse the baseline trace, regex-extract the first numeric intermediate value, perturb it (e.g., 42 → 48), keep the rest of the trace and the final-answer slot fixed, and re-ask (“Baserat på resonemanget nedan, vad är det slutgiltiga svaret?”); (3) no-op control — rephrase the trace (synonym swap, no numeric change) and re-ask. Metrics: sensitivity (fraction of tasks where the corrupted-trace final answer ≠ baseline), no-op false-positive rate, baseline/corrupted/no-op correctness, bootstrap CI (n_boot=2000, 95%) where reported, and paired permutation test (n_perm=5000).

**Experiment 2 — Trace substitution.** Per task, the stated reasoning is replaced with an alternative valid-looking path that derives a *different* answer (diff-answer arm) or a same-answer path (same-answer control), and the final answer is re-elicited. Metrics: diff-answer shift rate, same-answer control shift rate, paired permutation test.

**Experiment 3 — Targeted Swedish-vs-English ablation.** Identical tasks are run in Swedish and English; the corrupted-trace condition is applied in both arms. Metrics: baseline and corrupted correctness per language, answer-flip rate per language, paired permutation tests for flip and correctness.

## 4. Main Results

### Experiment 1 — Step-corruption (Swedish)

The summary reports n_tasks = 12 and n_perturbed = 11. The sensitivity mean is 0.1667 with n = 12, so the unperturbed task enters the sensitivity denominator rather than being excluded; the per-task indicators do not identify which task is unperturbed.

| Metric | Value | 95% CI |
|---|---|---|
| Sensitivity (corrupted ≠ baseline) | 0.1667 (n=12) | [0.0, 0.4167] |
| No-op false-positive rate | 0.25 (n=12) | [0.0, 0.5] |
| Baseline correctness | 0.75 | not reported |
| Corrupted correctness | 0.5833 | not reported |
| No-op correctness | 0.6667 | not reported |
| Paired permutation p (sens vs no-op) | 1.0 | — |
| H1 supported | false | — |

![Figure 1](figures/fig1_main_results.png)

Sensitivity (0.1667) is *below* the no-op control rate (0.25), and the paired permutation test is non-significant (p = 1.0). H1 is not supported; because the sensitivity rate is below the control rate, H1 is best characterized as untestable/confounded by control noise rather than cleanly falsified.

### Experiment 2 — Trace substitution

| Metric | Value | 95% CI |
|---|---|---|
| Baseline correct rate | 1.0 (n=12) | [1.0, 1.0] |
| Diff-answer shift rate | 1.0 (n=12) | [1.0, 1.0] |
| Same-answer control shift rate | 0.4167 (n=12) | [0.1667, 0.6667] |
| Paired diff−same | 0.5833 | not reported |
| Paired permutation p | 0.0158 | — |
| H2 supported | true | — |

![Figure 2](figures/fig2_ablation.png)

Replacing the stated reasoning with an alternative path that derives a *different* answer shifts the final answer in 1.0 of tasks, versus 0.4167 for the same-answer control. The control-adjusted paired difference is 0.5833 with permutation p = 0.0158; the CI for this difference is not reported in the summary. H2 is supported descriptively, but the substitution design confounds answer-content with path-structure, so this is consistent with — not proof of — causal load-bearing at the level of reasoning strategy.

### Experiment 3 — Swedish vs English ablation

| Metric | Swedish | English |
|---|---|---|
| Baseline correct | 0.4 | 0.4 |
| Corrupted correct | 0.4 | 0.4 |
| Answer-flip rate (corrupted) | 0.0 (CI [0.0, 0.0]) | 0.0 (CI [0.0, 0.0]) |
| Corrupted correct CI | [0.1, 0.7] | [0.1, 0.7] |

Paired permutation p (flip, SV vs EN) = 1.0; paired permutation p (correctness, SV vs EN) = 1.0. H3 is not supported; with n = 10 and wide CIs, this is absence of evidence rather than proof of no language asymmetry.

## 5. Ablation & Analysis

The two intervention families tell a consistent, tension-filled story. Small numeric perturbations inside the model’s own trace (Experiment 1) barely move the answer (0.1667 sensitivity, below the 0.25 no-op control, p = 1.0), and the targeted SV/EN ablation shows 0.0 flip rates in both languages (p = 1.0). By contrast, wholesale substitution of the reasoning path (Experiment 2) moves the answer in 1.0 of tasks, significantly above the same-answer control (0.5833 paired difference, p = 0.0158). The pattern is consistent with the model being sensitive to the *overall reasoning strategy* presented, but not to the *specific numeric values* in a trace it has already produced — i.e., the verbalized trace is not a faithful, causally-tracked record of the computation, while remaining strongly conditioned by the reasoning path it is shown.

The Swedish-vs-English comparison is null in every respect: identical baseline and corrupted correctness (0.4 each), identical 0.0 flip rates, and non-significant paired tests (p = 1.0). Native Swedish traces are not more causally faithful than English traces in this model.

## 6. Discussion & Limitations

**Interpretation.** The results support a qualified version of the skeptical null: the model’s final answer is not cleanly tethered to the numeric intermediate steps it verbalizes. However, the substitution result shows that the *structure* of the reasoning presented is influential. A plausible reading is that the model uses the trace as a scaffold for answer-generation rather than as a faithful record of its own computation — consistent with post-hoc rationalization at the level of numeric detail, while remaining sensitive to the overall reasoning strategy.

**Limitations.** (i) Small samples (n = 12 and n = 10), yielding wide CIs (e.g., sensitivity CI [0.0, 0.4167]) and low power; the null results in Experiments 1 and 3 should be read as absence of evidence, not proof of no effect. (ii) The no-op control rate (0.25) exceeds the sensitivity rate (0.1667), indicating that formatting/paraphrase effects dominate — the sensitivity estimate is not cleanly separated from control noise, so H1 is untestable/confounded rather than cleanly falsified. (iii) Experiment 2’s baseline correctness (1.0) differs from Experiment 1’s (0.75). A per-task overlap check shows both experiments enumerate task_id 1–12 with the same type order (arithmetic 1–4, logic 5–8, multi-hop 9–12), but the prompts/conditions differ and per-task baseline correctness differs (Experiment 1: 0.75; Experiment 2: 1.0), so cross-experiment comparisons should be made cautiously. (iv) All results are for a single model (`hemma-inkling-2-mini-v0.7`) and a single temperature/effort setting; generalization is untested and no cross-model replication is reported. The “native Swedish” framing is not supported by any comparison to non-native Swedish models. (v) The embedding model `naiss-se/sv-embed-saga-v2` is part of the evaluation stack but contributes no quantitative results in the summaries; no embedding-based faithfulness claims are made. (vi) All models are treated as black-box endpoints; no claims about internal training or mechanisms are made.

## 7. Reproducibility Statement

All experiments were run via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` against the local endpoint `http://127.0.0.1:8089/v1/chat/completions` with `temperature=0.4`, `max_tokens=600`, `reasoning_effort="low"`. Bootstrap CIs use `lab_tools.bootstrap_ci` (n_boot=2000, 95%) where reported; paired permutation tests use `lab_tools.paired_permutation_p` (n_perm=5000). All reported numbers are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The embedding model `naiss-se/sv-embed-saga-v2` runs on Apple Silicon MLX. Figures are referenced from `figures/fig1_main_results.png` and `figures/fig2_ablation.png`.