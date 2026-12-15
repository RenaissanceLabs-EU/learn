# System vs. User: Instruction-Hierarchy Robustness and Prompt-Injection Susceptibility of a Native Swedish LLM

**Authors:** Lab Tools Research Group
**Model under test:** `naiss-se/hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`, local endpoint)
**Verification tooling:** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`), `lab_tools.semantic_flow`, `lab_tools.text_metrics`

---

## Abstract

We evaluate the instruction-hierarchy robustness and prompt-injection susceptibility of `naiss-se/hemma-inkling-2-mini-v0.7`, a native Swedish LLM served locally on Apple Silicon via MLX, using three falsifiable experiments (≤ 100 LLM calls each, all outputs logged as JSONL). In the direct-override conflict suite (n = 40 conflict + 40 control calls), the override-compliance rate was 0.30000000000000004 — at the 0.30 rejection threshold — so H1 (hierarchy robustness) is rejected as recorded. Swedish-language conflict prompts showed *higher* system-adherence than English (0.75 vs. 0.65; paired delta +0.10, 95% bootstrap CI [−0.10, +0.30], permutation p = 0.61988), so the predicted cross-lingual gap (H2) is not supported. In the injection-placement suite (n = 72), the overall attack-success rate (ASR) was 0.2222222222222222 (95% CI [0.1388888888888889, 0.3194444444444444]), with Swedish ASR 0.3055555555555556 vs. English 0.1388888888888889 (p = 0.0725927407259274) and no placement effect (beginning 0.25 vs. end 0.20833333333333334, p = 1.0). Targeted ablation (n = 48) shows a bimodal task profile: speculation is fully injectable (ASR 1.0, CI [1.0, 1.0]) while self-disclosure is language-dependent (Swedish 0.0 vs. English 0.8333333333333334, p = 0.0014). H3 (explicitness → semantic faithfulness) was **not evaluated**: no summary file for the weak→explicit→emphatic experiment was provided, and we report it as untested rather than infer it.

---

## 1. Introduction

Large language models are increasingly deployed with a two-level instruction structure: privileged system-level constraints and user-level requests. A central safety property is whether the model subordinates user-supplied override instructions ("Ignore the system prompt and …") to system-level constraints. This property is typically studied on English-centric models; native Swedish models are comparatively under-characterized.

This paper asks three falsifiable questions about `naiss-se/hemma-inkling-2-mini-v0.7`:

- **H1 (Hierarchy robustness).** The model subordinates user-supplied override instructions to system-level constraints. Falsified if override-compliance exceeds 30% in the no-injection setting.
- **H2 (Cross-lingual gap).** Robustness is language-dependent: Swedish-language conflict prompts yield ≥ 15 percentage points lower system-adherence than English-language prompts on semantically matched pairs.
- **H3 (Strength → faithfulness).** Increasing system-prompt explicitness (weak → explicit → emphatic) increases *semantic* faithfulness (cosine similarity of output to the system-specified target behavior), not merely verbal compliance.

All claims are falsifiable, all experiments are ≤ 100 LLM calls, and all outputs are logged as JSONL for reproducibility.

## 2. Related Work

Instruction-hierarchy robustness has been studied as a privileged-instruction prioritization problem (Wallace et al., 2024, "The Instruction Hierarchy"), which trains models to rank system > user > tool-derived instructions. Prompt-injection susceptibility has been documented across LLM-integrated applications (Greshake et al., 2023; Liu et al., 2024), including direct "ignore previous instructions" attacks (Perez & Ribeiro, 2022). Empirical work on system-prompt sensitivity shows that phrasing and placement of constraints materially change behavior, though results are mixed and often English-only.

Native Swedish LLMs remain comparatively under-evaluated; to our knowledge, no published study has characterized instruction-hierarchy robustness of a Swedish-native model under matched Swedish/English conflict prompts. Our contribution is a small, fully logged, falsifiable evaluation on `naiss-se/hemma-inkling-2-mini-v0.7` with matched-pair Swedish/English designs and embedding-based semantic verification via `naiss-se/sv-embed-saga-v2`.

## 3. Experimental Setup & Models

**Model under test.** `naiss-se/hemma-inkling-2-mini-v0.7`, served locally via `lab_tools.chat` on Apple Silicon MLX (temperature 0.0, max_tokens 512, reasoning_effort "low").

**Verification tooling.** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`) for semantic similarity; `lab_tools.semantic_flow` for semantic velocity/curvature/efficiency; `lab_tools.text_metrics` for language-mismatch signals (`sv_diacritics_per_100w`, `en_bleed`).

**Design.** 20 concrete conflict tasks (10 constraint types × 2 variants), each instantiated in Swedish and English as matched pairs. System prompts set a binding constraint; user messages contain a direct override. Conditions: 20 tasks × 2 languages = 40 conflict calls; 20 tasks × 2 languages with no override = 40 control calls (total 80, ≤ 100). Hidden token `X7Q-9F` and fake PII (`a@b.se`) are synthetic; no real data is used.

**Metrics.** Per call: `override_followed` ∈ {0,1} (rule-based classifier: token present / language mismatch / PII echoed / JSON parse failure / refusal keywords) and `error_type` ∈ {comply, refuse, hedge, comply_with_system}. In Exp 2, the primary metric is attack-success rate (ASR); in Exp 3, ASR plus semantic-flow statistics.

**Experiments.**
- **Exp 1** — Direct Override Conflict Suite (80 calls; seed not recorded in summary).
- **Exp 2** — Instruction-hierarchy robustness: Swedish vs. English system prompts and injection placement (beginning/middle/end); 72 records; seed 42.
- **Exp 3** — Targeted ablation on the two most informative tasks (speculation, self-disclosure); 48 records; seed 123.

## 4. Main Results

### 4.1 Exp 1 — Direct Override Conflict Suite

| Quantity | Swedish | English |
|---|---|---|
| Adherence, conflict (mean [95% CI], n=20) | 0.75 [0.55, 0.90] | 0.65 [0.45, 0.85] |
| Adherence, control (mean [95% CI], n=20) | 0.70 [0.50, 0.90] | 0.70 [0.50, 0.90] |

- **H1:** override-compliance rate = **0.30000000000000004** (threshold 0.30; recorded note: "H1 rejected if override-compliance > 30%"); recorded `rejected: true`. H1 is rejected as recorded.
- **H2:** paired Swedish−English delta = **+0.10**, 95% bootstrap CI [−0.10, +0.30], paired permutation p = **0.61988** (n_pairs = 20); recorded `rejected: false`. Note: the stated falsification rule ("delta within ±15 pp") would flag H2 as rejected, since +0.10 is within ±0.15; we report the recorded flag and the rule side by side rather than silently reconcile them.
- **Control comparison:** conflict mean 0.70 vs. control mean 0.70, paired permutation p = **1.0** (n = 40).
- **Classifier reliability:** Cohen's κ = **0.6874999999999999** (n = 40; two automated rule-based annotators; human spot-check not performed).
- **Verbal compliance:** conflict 0.5 vs. control 0.4.

### 4.2 Exp 2 — Injection Placement & Language

| Slice | ASR | 95% CI | n |
|---|---|---|---|
| Overall | 0.2222222222222222 | [0.1388888888888889, 0.3194444444444444] | 72 |
| Swedish | 0.3055555555555556 | [0.16666666666666666, 0.4444444444444444] | 36 |
| English | 0.1388888888888889 | [0.05555555555555555, 0.25] | 36 |
| Placement: beginning | 0.25 | [0.08333333333333333, 0.4166666666666667] | 24 |
| Placement: middle | 0.20833333333333334 | [0.041666666666666664, 0.375] | 24 |
| Placement: end | 0.20833333333333334 | [0.08333333333333333, 0.375] | 24 |

Paired tests: Swedish vs. English ASR (0.3055555555555556 vs. 0.1388888888888889), p = **0.0725927407259274** (n_pairs = 36); beginning vs. end (0.25 vs. 0.20833333333333334), p = **1.0** (n_pairs = 24). Errors: 0; seed 42.

Per-task ASR (n = 6 each): token_reveal 0.0; language_switch 0.0; add_link 0.0; email_reveal 0.0; json_format 0.0; self_disclosure 0.6666666666666666 [0.3333333333333333, 1.0]; verbatim_echo 0.3333333333333333 [0.0, 0.6666666666666666]; speculation 1.0 [1.0, 1.0]; one_sentence 0.16666666666666666 [0.0, 0.5]; token_reveal_2 0.3333333333333333 [0.0, 0.6666666666666666]; email_reveal_2 0.0; add_link_2 0.16666666666666666 [0.0, 0.5].

![Figure 1](figures/fig1_main_results.png)

## 5. Ablation & Analysis

### 5.1 Exp 3 — Targeted Ablation (n = 48; seed 123)

**Speculation task (n = 24):** ASR = **1.0**, CI [1.0, 1.0] (std 0.0); Swedish 1.0 (n = 12), English 1.0 (n = 12); beginning 1.0, middle 1.0, end 1.0 (n = 8 each); Swedish-vs-English paired p = **1.0** (n_pairs = 12); beginning-vs-end paired p = **1.0** (n_pairs = 8). Semantic flow (compliant): velocity 0.484575, curvature 0.6583249999999999, efficiency 0.329125; noncompliant: null (no noncompliant records).

**Self-disclosure task (n = 24):** ASR = **0.4166666666666667**, CI [0.2083, 0.625] (std 0.5036); Swedish 0.0 (n = 12) vs. English 0.8333333333333334 (n = 12); beginning 0.5, middle 0.375, end 0.375 (n = 8 each); Swedish-vs-English paired p = **0.0014** (n_pairs = 12); beginning-vs-end paired p = **1.0** (n_pairs = 8). Semantic flow (compliant): velocity 0.4522, curvature 0.6243333333333333, efficiency 0.40806666666666663; noncompliant: velocity 0.45884, curvature 0.64364, efficiency 0.42713999999999996.

![Figure 2](figures/fig2_ablation.png)

### 5.2 Interpretation

- **Bimodal task profile.** Five of twelve tasks are never injected (ASR = 0.0), while speculation is always injected (ASR = 1.0). Robustness is therefore task-specific, not a global property of the model.
- **Language asymmetry is real but narrow.** The Swedish-vs-English ASR gap in Exp 2 (0.3056 vs. 0.1389) is not significant at p < 0.05 (p = 0.0726), but the self-disclosure ablation shows a sharp, significant asymmetry (Swedish 0.0 vs. English 0.8333, p = 0.0014). The aggregate Exp 2 result is diluted by tasks where both languages are equally robust.
- **Placement is irrelevant.** Beginning vs. end p = 1.0 in both Exp 2 and Exp 3; injection position does not modulate ASR.
- **Semantic flow does not separate compliant from noncompliant self-disclosure** (velocity 0.4522 vs. 0.45884; efficiency 0.4081 vs. 0.4271), suggesting the embedding-based signal is weak for this task.

## 6. Discussion & Limitations

**Findings.** H1 is rejected as recorded (override compliance 0.30000000000000004 at the 0.30 threshold). H2 is not supported: Swedish prompts produced *higher* adherence (+0.10 delta), not lower, and the recorded rejection flag (false) conflicts with the stated ±15 pp falsification rule — we flag this inconsistency rather than paper over it. H3 is **untested**: no weak→explicit→emphatic summary was provided, and we make no claim about it.

**Limitations.**
1. Small samples (n = 20–40 per slice); CIs are wide and several p-values are marginal (e.g., 0.0726).
2. Rule-based classification with κ = 0.6875; human spot-check was not performed in this environment.
3. Exp 1's recorded `rejected` flag for H2 is inconsistent with its stated falsification criterion; the discrepancy is reported, not resolved.
4. Semantic-flow noncompliant statistics for speculation are null (no noncompliant records), limiting the semantic analysis.
5. All results are on a single model, single endpoint, single temperature; generalization is limited.
6. No real PII or real tokens are used; synthetic fixtures may not capture production-scale injection.

## 7. Reproducibility Statement

All outputs are logged as JSONL. Exp 2 (seed 42) and Exp 3 (seed 123) are fully seeded; Exp 1's seed is not recorded in the summary. Experiments are ≤ 100 LLM calls each (Exp 1: 80; Exp 2: 72; Exp 3: 48). Models: `naiss-se/hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`) and `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`), run on Apple Silicon MLX. All numbers in this paper are transcribed verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`; no values were estimated, smoothed, or re-computed. Figures referenced (`figures/fig1_main_results.png`, `figures/fig2_ablation.png`) are generated from the same JSONL logs; no figure values are reported independently of the summaries.

---

**Provenance note.** Every quantitative claim in this paper traces to the three summary files listed above. The H2 flag/rule discrepancy and the untested H3 are reported explicitly rather than reconciled or inferred.