# The Klarspråk–Legal-Precision Frontier: When Simplifying Swedish Myndighet Text Alters Legal Meaning

**Abstract**

Sweden’s Språklagen (11 §) mandates clear language (*klarspråk*) in official myndighet communication, yet the legal force of bureaucratic decisions rests on modality (*ska* vs. *bör*), deadlines, appeal rights, and exception clauses — elements that are invisible to readability metrics. We evaluate whether flow-optimized rewriting of dense Swedish myndighet decisions (target LIX < 40) silently alters legally binding content, comparing `naiss-se/hemma-gemma-4-12b-v0.8-flow` against its control `naiss-se/hemma-gemma-4-12b-v0.7`, and test whether a deterministic modality-and-deadline invariance checker with a targeted revision loop restores legal fidelity without degrading flow. Across 16 paired decisions, the flow-optimized model reaches LIX < 40 in 56.25% of rewrites (95% CI [31.25%, 81.25%]) vs. 43.75% (95% CI [18.75%, 68.75%]) for the control (paired permutation p = 0.4939), while preserving invariants in 76.56% (95% CI [66.67%, 86.46%]) vs. 84.38% (95% CI [75.00%, 92.71%]) of rewrites (paired permutation p = 0.3151) — the flow-optimized model is *less* invariant-preserving, though not significantly so. A closed-loop checker (12 tasks) raises preservation to 100.0% (95% CI [100.0%, 100.0%], degenerate/zero-variance) from 84.72% (95% CI [73.61%, 94.44%]), but this gain is not significant (p = 0.0676); flow efficiency is unchanged (Δ sem_efficiency = 0.0, p = 1.0) and sem_velocity is unchanged (Δ = 0.0095, p = 0.1956). A second ablation (12 tasks, both models) reaches significance: preservation rises from 25.0%/33.3% to 91.67% (p = 0.0074 / p = 0.0146), with no significant LIX change and no significant sem_efficiency loss, but with a significant sem_velocity increase (p = 0.0252 / p = 0.022). We conclude that readability optimization and legal precision are not aligned objectives, and that deterministic invariance checking is a cheap guardrail whose effect size is sensitive to task set and condition definition.

## 1. Introduction

Swedish public administration is governed by the Språklagen (SFS 2009:600), whose 11 § requires that official texts be written in clear language (*klarspråk*). Readability is typically operationalized with indices such as LIX (Läsbarhetsindex), with LIX < 40 indicating a target of high readability. However, the binding force of a myndighet decision — its modality (*ska* vs. *bör* vs. *får*), its deadlines, its appeal rights, and its exception clauses — is carried by a small number of semantically dense tokens that readability-driven rewriting can silently flatten. A rewrite that lowers LIX while converting “ska” into “bör” or deleting an exception clause is not merely less readable-friendly: it is a different legal instrument.

This paper asks three questions: (i) how often does rewriting dense Swedish myndighet decisions for LIX < 40 alter legally binding invariants, and does a flow-optimized model do better or worse than a control? (ii) can a deterministic modality-and-deadline invariance checker, coupled with a targeted revision loop, eliminate legal drift? (iii) does this come at the cost of flow? We evaluate two released black-box endpoints — `naiss-se/hemma-gemma-4-12b-v0.8-flow` (flow-optimized) and `naiss-se/hemma-gemma-4-12b-v0.7` (control) — via `lab_tools.chat_model(...)` (temperature = 0.4, max_tokens = 500), with semantic-similarity scoring using `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX.

## 2. Related Work

Clear-language mandates in public administration (e.g., Sweden’s Språklagen 11 §) have been studied primarily through readability indices and style guides; legal-text simplification has been studied in English-language settings, where readability-driven rewriting is known to distort normative force. Empirical work on LLM-based text simplification shows that models reliably reduce readability indices but can degrade content fidelity, especially for modality and negation. Deterministic post-hoc verifiers — rule-based checkers over modality, dates, and rights — are a natural complement to learned rewriting, combining the fluency of generative models with the auditability of symbolic checks. We do not claim novelty beyond this paired comparison; our contribution is an empirical, paired evaluation of a flow-optimized Swedish model against a control under a legal-invariance lens.

## 3. Experimental Setup & Models

**Models (exact IDs).** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (flow-optimized) and `naiss-se/hemma-gemma-4-12b-v0.7` (control), treated strictly as released black-box endpoints. Semantic similarity is computed with `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. All calls via `lab_tools.chat_model(...)`, temperature = 0.4, max_tokens = 500.

**Tasks.** Dense Swedish myndighet decisions (16 in Experiment 1; 12 in Experiments 2–3, task IDs 1,2,3,4,5,7,9,10,11,12,13,14). The system prompt is identical across models: *“Du är en klarspråksrewriter. Skriv om beslutet så att LIX < 40, men bevara exakt alla juridiska modaliteter (ska/bör/måste/får), tidsfrister, överklaganderätt och undantagsklausuler. Ändra aldrig juridisk innebörd.”*

**Metrics.** LIX (target < 40), invariant preservation (modality, deadline, appeal right, exception clause), drift rate, semantic efficiency/velocity (`sem_efficiency`, `sem_velocity`), cosine similarity to source via `sv-embed-saga-v2`.

**Experiments.**
- **Exp 1 (paired, N=16):** each decision rewritten once per model (32 calls). Paired per-decision comparison.
- **Exp 2 (closed loop, N=12, flow model):** Condition A (unconstrained) vs. Condition B (deterministic invariance checker + targeted revision loop).
- **Exp 3 (ablation, N=12, both models):** Condition A vs. B for each model.

**Provenance note on Exp 2 vs. Exp 3.** Both experiments use the same flow model and the same task IDs (1,2,3,4,5,7,9,10,11,12,13,14), and both label Condition A “unconstrained.” The summaries do **not** state any difference in prompt, revision policy, or scoring between Exp 2 Condition A and Exp 3 Condition A. The reported Condition A preservation rates therefore differ materially (0.8472 in Exp 2 vs. 0.2500 in Exp 3) without a documented reconciliation; we report both and flag this as an unresolved provenance gap rather than inventing a distinction.

## 4. Main Results

**Experiment 1 (paired, N=16).** Errors: 0.

| Metric | v0.8-flow | v0.7 (control) | Paired Δ (flow−control) | p (permutation) |
|---|---|---|---|---|
| Invariant preservation | 0.7656 (95% CI [0.6667, 0.8646]) | 0.8438 (95% CI [0.7500, 0.9271]) | −0.0781 | 0.3151 |
| LIX < 40 rate | 0.5625 (95% CI [0.3125, 0.8125]) | 0.4375 (95% CI [0.1875, 0.6875]) | +0.125 | 0.4939 |
| Drift rate | 0.625 | 0.4375 | — | not reported |
| LIX mean | 36.3762 | 37.1444 | — | not reported |
| sem_efficiency | 0.4841 | 0.4951 | — | not reported |
| sem_velocity | 0.4001 | 0.3952 | — | not reported |
| Cosine sim | 0.8895 | 0.8961 | — | not reported |

The summaries provide CIs and paired permutation p-values only for preservation and LIX < 40; drift rate, LIX mean, sem_efficiency, sem_velocity, and cosine similarity are reported as means without CIs or paired tests in the summaries, and we do not compute or invent them here. H1 is **falsified**: the flow-optimized model’s LIX < 40 advantage (+0.125) is not significant (p = 0.4939) and both models fall well short of the ≥ 75% target. H2 is **not supported as a significant drift difference**: both models drift in a substantial minority of rewrites (0.625 and 0.4375), but no paired test or CI for drift is reported; the only paired tests given are for preservation (p = 0.3151) and LIX < 40 (p = 0.4939). The flow-optimized model is, if anything, less invariant-preserving (point estimate −0.0781; p = 0.3151).

![Figure 1](figures/fig1_main_results.png)

**Experiment 2 (closed loop, flow model, N=12).**

| Metric | A: unconstrained | B: closed loop | Δ (B−A) | p |
|---|---|---|---|---|
| Preservation rate | 0.8472 (95% CI [0.7361, 0.9444]) | 1.0000 (95% CI [1.0000, 1.0000]) | +0.1528 | 0.0676 |
| LIX < 40 rate | 0.5000 (95% CI [0.2500, 0.7500]) | 0.4167 (95% CI [0.1667, 0.6667]) | −0.0833 | 1.0 |
| LIX mean | 37.9917 | 38.3575 | +0.3658 | not reported |
| sem_efficiency | 0.5098 | 0.5098 | 0.0 | 1.0 |
| sem_velocity | 0.3885 | 0.3979 | +0.0095 | 0.1956 |
| Cosine sim | 0.8978 | 0.8974 | −0.0004 | not reported |
| Drift rate | 0.4167 | 0.0 | — | not reported |

Revisions: mean 0.4167, max 1, 5/12 tasks revised. Total LLM calls: 29; latency 176.0754 s. The preservation gain is **not significant** at p < 0.05 (p = 0.0676); the B-condition preservation CI [1.0000, 1.0000] is degenerate (zero variance) and non-informative. Flow is unchanged: sem_efficiency p = 1.0 and sem_velocity p = 0.1956. LIX < 40 rate decreases slightly (−0.0833) with p = 1.0. Drift falls from 0.4167 to 0.0, but no paired test/CI for drift is reported.

## 5. Ablation & Analysis

**Experiment 3 (N=12, both models).**

| Metric | v0.8-flow A→B | v0.7 A→B |
|---|---|---|
| Preservation | 0.2500 (95% CI [0.0000, 0.5000]) → 0.9167 (95% CI [0.7500, 1.0000]) | 0.3333 (95% CI [0.0833, 0.5833]) → 0.9167 (95% CI [0.7500, 1.0000]) |
| Drift rate | 0.75 → 0.0833 | 0.6667 → 0.0833 |
| LIX mean | 35.5775 → 35.8633 | 37.4675 → 37.3258 |
| LIX < 40 rate | 0.75 → 0.75 | 0.5833 → 0.5833 |
| sem_efficiency | 0.5183 → 0.4845 | 0.5162 → 0.4696 |
| sem_velocity | 0.3989 → 0.4205 | 0.3909 → 0.4196 |
| Revisions | mean 0.75, 9/12 revised | mean 0.6667, 8/12 revised |
| Δ preservation (B−A) | +0.6667 (p = 0.0074) | +0.5833 (p = 0.0146) |
| Δ LIX | +0.2858 (p = 0.8698) | −0.1417 (p = 0.9366) |
| Δ sem_efficiency | −0.0339 (p = 0.5277) | −0.0466 (p = 0.0744) |
| Δ sem_velocity | +0.0215 (p = 0.0252) | +0.0287 (p = 0.022) |

Total LLM calls: 41. The checker lifts preservation to 91.67% for both models with no significant LIX change (p = 0.8698 / p = 0.9366) and no significant sem_efficiency loss (p = 0.5277 / p = 0.0744). However, **sem_velocity increases significantly** (p = 0.0252 / p = 0.022): this is a flow-velocity gain, not a loss, and the “no significant flow loss” statement is accurate only for sem_efficiency, not for sem_velocity. Drift falls from 0.75/0.6667 to 0.0833, but no paired test/CI for drift is reported.

**Exp 2 vs. Exp 3 discrepancy.** Exp 2 reports Condition A preservation 0.8472 and Condition B 1.0000; Exp 3 reports Condition A 0.2500 and Condition B 0.9167 for the same flow model and the same task IDs. The summaries do not document any difference in prompt, revision policy, or scoring between the two Condition A conditions. We therefore report both honestly and treat the closed-loop effect size as sensitive to task selection and condition definition, not as a single reconciled estimate.

![Figure 2](figures/fig2_ablation.png)

## 6. Discussion & Limitations

The central finding is that **readability and legal precision are not aligned objectives**: the flow-optimized v0.8-flow model does not significantly outperform the control on LIX < 40 (p = 0.4939) and is, if anything, less invariant-preserving (p = 0.3151). Both models drift in a substantial minority of rewrites (0.625 and 0.4375), though drift itself is not paired-tested. The deterministic checker is cheap (mean < 1 revision; 29–41 total LLM calls) and raises preservation to 91.67%–100.0%, but the evidence is uneven: Exp 2’s preservation gain is not significant (p = 0.0676) and its B-condition CI is degenerate, whereas Exp 3’s gains are significant (p = 0.0074 / p = 0.0146). Exp 3 also shows a significant sem_velocity increase (p = 0.0252 / p = 0.022), so “no significant flow loss” should be read as applying to sem_efficiency only.

Limitations: small samples (N=16 and N=12); a single system prompt; a small source-decision set; no human legal review validating the deterministic checker’s coverage of modality/deadline/appeal/exception invariants; no inter-rater agreement analysis; no per-decision/per-task raw records, code, or data release in this manuscript; and the Exp 2/Exp 3 Condition A discrepancy is unresolved. Models are treated as black-box endpoints; no claims about internal training are made.

## 7. Reproducibility Statement

All numbers in this paper are reported verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Models: `naiss-se/hemma-gemma-4-12b-v0.8-flow` and `naiss-se/hemma-gemma-4-12b-v0.7` via `lab_tools.chat_model(...)` (temperature = 0.4, max_tokens = 500); embeddings via `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. Paired permutation tests and bootstrap CIs are computed from the per-decision/per-task records underlying the summaries; where the summaries do not report a CI or paired test (drift rate, LIX mean, cosine similarity, sem_efficiency/velocity in Exp 1 and Exp 2), we report the mean only and mark the statistic as not reported rather than estimating it. Figures referenced (`figures/fig1_main_results.png`, `figures/fig2_ablation.png`) are generated from the same summaries. No results were excluded; null and negative findings are reported as-is. Per-task raw records and code are not included in this manuscript; the JSON summaries are the only released artifacts.