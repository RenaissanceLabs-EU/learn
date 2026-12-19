# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 6: Discovery, License-Purity Screen, and Publish-Gate Hardening for the `eu-frontier-*` Suite**

## Abstract

Iteration 6 pivots the living paper from cross-repo contamination auditing (Iteration 5) to **discovery and hardening of new European datasets** for the `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, and `RenaissanceLabsEU/eu-frontier-rl` repositories. The central empirical finding is that **the discovery-and-publish pipeline did not deliver any publishable datasets**: only 4 of the planned 12 datasets were audited (2 underrepresented-language per the JSON `n_underrepresented = 2`, though only one `pl` dataset has a per-language/pooled score CI; 2 `sv` controls), license purity was **0/2 (0.0; Wilson 95% CI ≈ [0.0, 0.66])**, zero datasets reached the ≥80 publish gate (0/3 scored), and Experiment 2 published **0 repos** (3 of 4 excluded: `allenai/c4` and `naiss-se/swedish-decision-bench-v1` on license, `ksolovev/fine-news` on no-score). Mistral-readiness was the one bright spot: 3/4 datasets (75.0%) passed the readiness spot-check. The paired model-vs-audit ablation (Experiment 3) shows the black-box model scoring **18.1 points lower** than the audit tool (mean 67.5 vs. 85.6; paired diff −18.1, 95% CI [−36.2, 0.0], p = 1.0, n = 2), with license agreement only 0.5 and dedup-concern rate 0.5. All experiments use the single released black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`; no cross-model comparison is performed and no internal-training speculation is made.

## 1. Introduction

Sovereign European open models — including Swedish-language instruction-tuned, preference-tuned, and RL-post-trained systems — depend on post-training data that is not only large but *linguistically faithful*, *machine-verifiable*, and *non-contaminated* across the SFT/DPO/RL suite. Iteration 1 established that the quality tooling's scalar `score` field is unusable for SFT (uniformly zero) and that grade-derived signals are the only usable quality signal. Iterations 2–4 established the per-repo curation baselines; Iteration 5 established the cross-repo contamination audit and v0.2 hardening pass. Iteration 6 asks the operational question for the **whole suite**: **can newly discovered European datasets (underrepresented EU languages, license-purity screened, deduplicated, Mistral-readiness-checked) be cleaned and published into the `eu-frontier-*` repositories?**

**Prior-iteration context (carried, not re-verified in this iteration).** The following numbers are carried from Iterations 2–5 and are **not re-verified against the JSON receipts provided for this iteration**; they are reported as context only and are excluded from all headline claims: the 135-candidate SFT sweep (16/16 audits OK, score mean 0.0, bootstrap 95% CI [0.0, 0.0], 0/16 passing the ≥75/100 gate, Iteration 2); the DPO sweep (16/16 audits OK, score mean 0.0, CI [0.0, 0.0], 0/16 passing, Iteration 3); the RL sweep (16/16 audits OK, score mean 0.0, CI [0.0, 0.0], 0/16 passing, Iteration 4); and the Iteration 5 cross-repo audit (SFT/DPO/RL pairwise 13-gram overlaps reported “ready” with `overlap_pct = null`; v0.1→v0.2 composite deltas non-positive — SFT −27.1, DPO −17.7, RL 0.0 — paired permutation p = 0.4747; ablation 18.8812 vs. 18.9119, mean diff 0.0307, 95% CI [−0.4271, 0.4792], p = 0.9151, n = 8 pairs; dedup removed 0 rows, 150 → 150; language tagging absent, n_lang_tagged = 0; RL sampled rows 87.5% English / 12.5% Swedish, n = 16; license mixed — RL apache-2.0, SFT/DPO cc0-1.0; publishing partially blocked — DPO v0.2 pushed at 82.3 grade B “ready”, SFT v0.2 blocked at 72.9 < 75.0 grade C “needs_cleaning”, RL v0.2 blocked by an eval error `IndexError` in `eval_posttrain`).

**Scope.** Discovery, license-purity screening, quality audit, Mistral-readiness spot-check, targeted ablation, and publish-gate verification. No new task construction is claimed.

## 2. Related Work

Post-training data curation for open models draws on three literatures. First, instruction-tuning and preference optimization: SFT on curated instruction corpora (Alpaca-style and LIMA-style curation) and DPO-style preference tuning (Rafailov et al., 2023) both depend on data whose format conformance and preference structure are machine-checkable, not merely plausible. Second, dataset quality measurement: scalar quality scores, grade-derived signals, and dimension-level breakdowns (schema, dedup, heuristics, diversity, safety, post-training) are increasingly used as publish gates; Iteration 1 of this living paper showed the scalar `score` field alone is unusable for SFT, motivating grade-derived gating. Third, contamination and deduplication: 13-gram overlap audits and embedding-based near-duplicate detection (cosine-similarity thresholding) are standard practice for verifying that training/eval data do not leak across repositories; Iteration 5 found the 13-gram audit non-verifiable in this suite. European-language post-training data remains underrepresented relative to English-centric corpora, which is the motivation for the underrepresented-language (pl, nl, es, it, fr, de) discovery target in this iteration. All models in this paper are treated strictly as released black-box endpoints; no claims about internal training methods are made, and no cross-model generality is implied.

## 3. Methodology & Quality-Gating Pipeline

**Repositories.** Target repos: `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`.

**Model.** Every experiment in this iteration uses the single released black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`. No cross-model comparison is performed.

**Tooling.**
- Discovery: `lab_tools.search_hf_datasets(query=..., lang=..., limit=15, open_only=True)` and `lab_tools.list_org_datasets("openeurollm"/"naiss-se"/"birgermoell")`.
- Audit: `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")` — no LLM calls.
- Mistral readiness spot-check (LLM): `naiss-se/hemma-gemma-4-12b-v0.8-flow` via `lab_tools.chat_model` (temperature=0.4, max_tokens=450), one call per dataset, classifying format conformance (SFT / DPO / RL / pretrain) and flagging Mistral-incompatible fields.
- Dedup signal (intended, not successfully computed): `lab_tools.embed(...)` (`naiss-se/sv-embed-saga-v2`) on sampled text rows; cosine-similarity pairs > 0.92 flagged as near-duplicates. In this iteration the near-dup rates are `null`, so this signal is reported as a pipeline gap, not as a verified input.
- Cleaning: local JSONL rewrite (drop near-dups, normalize language tags, strip license-flagged rows).
- Re-audit: `lab_tools.audit_dataset_quality(path, dtype=<sft|preference|rl>, max_rows=2000)` pre- vs. post-cleaning (paired on the same dataset IDs).
- Publish: `lab_tools.publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, min_quality_score=80.0)` — `'sft'` → `eu-frontier-sft`, `'dpo'` → `eu-frontier-dpo`, `'rl'` → `eu-frontier-rl`.

**Quality-gating pipeline.** Each candidate passes: (1) license-purity screen (open license, no non-commercial/gated flags); (2) quality audit (score, grade, critical_flags, dimensions); (3) Mistral-readiness spot-check; (4) publish gate `min_quality_score = 80.0`. Only datasets passing all four are eligible for `publish_eu_dataset_repo`.

**Statistics.** Bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000) on mean quality score per language group; paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) comparing `sv` control vs. underrepresented-language group mean scores; paired permutation test on Δ scores (pre vs. post) in Experiment 2.

**Sample sizes.** Experiment 1: N = 4 datasets audited (target was 12: 2 each from pl, nl, es, it, fr, de plus 2 `sv` controls); per-dataset ≤150 rows audited; 1 LLM readiness call per dataset (llm_calls = 4). Experiment 2: N = 4 discovered → 4 audited → 3 license/no-score excluded → 1 survivor → 0 cleaned → 0 published. Experiment 3: n_candidates = 22, n_audited = 6, n_scored = 2 (n_sv = 2, n_underrepresented = 0); llm_calls = 2.

## 4. Main Results

### 4.1 Experiment 1 — Discovery & Quality Audit (N = 4)

Only **4 of the planned 12 datasets** were audited. The JSON reports `n_underrepresented = 2`, but the per-language receipts show only `pl` with n = 1 (`nl`, `es`, `it`, `fr`, `de` are all `null`), and the pooled underrepresented CI also has n = 1. We therefore report all underrepresented score statistics with n = 1 and flag the `n_underrepresented = 2` field as not reconciled by the per-language/pooled receipts. The `sv` group has n = 2 with mean 38.175 (std 53.9876, 95% CI [0.0, 76.35]). The paired permutation test comparing `sv` vs. underrepresented-language mean scores is p = 1.0. License purity is **0/2 (0.0; Wilson 95% CI ≈ [0.0, 0.66])**. Mistral readiness is the strongest signal: **3/4 datasets (75.0%) passed**. Score ≥ 80: **0/3 scored datasets (0.0)** — the unscored dataset is `ksolovev/fine-news` (pl), excluded for no-score in Experiment 2.

| Group | n | Mean score | Std | 95% CI |
|---|---|---|---|---|
| pl (underrepresented) | 1 | 0.0 | 0.0 | [0.0, 0.0] |
| sv (control) | 2 | 38.175 | 53.9876 | [0.0, 76.35] |
| Underrepresented (pooled) | 1 | 0.0 | 0.0 | [0.0, 0.0] |
| sv (pooled) | 2 | 38.175 | 53.9876 | [0.0, 76.35] |

**Key receipts (verbatim):** `n_underrepresented = 2` (unreconciled with per-language/pooled n = 1); `per_language_ci.pl = {n: 1, mean: 0.0, std: 0.0, ci_low: 0.0, ci_high: 0.0}`; `per_language_ci.sv = {n: 2, mean: 38.175, std: 53.9876, ci_low: 0.0, ci_high: 76.35}`; `sv_vs_underrepresented_permutation_p = 1.0`; `license_purity = {pass: 0, total: 2, fraction: 0.0}`; `readiness = {mistral_ready_pass: 3, total: 4, fraction: 0.75}`; `score_ge_80 = {count: 0, total: 3, fraction: 0.0}`; `llm_calls = 4`; model = `naiss-se/hemma-gemma-4-12b-v0.8-flow`.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 (referenced; not independently re-rendered in this iteration): per-language mean quality scores with bootstrap 95% CIs (pl n=1, sv n=2), license-purity pass rate (0/2), Mistral-readiness pass rate (3/4), and ≥80-score rate (0/3). Caption values are taken from the Experiment 1 receipts.*

### 4.2 Experiment 2 — Clean, Deduplicate, Verify Lift, Publish (N = 4 → 0 published)

The funnel is: 4 discovered → 4 audited → **3 excluded** (`allenai/c4` — pl, license; `ksolovev/fine-news` — pl, no-score; `naiss-se/swedish-decision-bench-v1` — sv, license) → **1 survivor** → **0 cleaned** → **0 published**. The publish gate is `min_quality_score = 80.0`. Because no dataset survived cleaning, all post-cleaning statistics are `null`: `post_score_mean = null`, `post_score_ci = null`, `delta_mean = null`, `delta_ci = null`, `paired_permutation_p_pre_vs_post = null`, `gate_precision = null`, `near_dup_rate_pre_mean = null`, `near_dup_rate_post_mean = null`, `sv_post_mean = null`, `under_post_mean = null`, `lang_post_means = {sv: null}`, `sv_vs_underrepresented_p = null`. `pre_score_mean = 0.0`. `readiness_calls = 0` in Experiment 2 is consistent with the funnel: Experiment 1 made 4 readiness calls (one per discovered dataset), but Experiment 2 ran no post-cleaning readiness re-check because no dataset survived to cleaning/publishing; `readiness_calls = 0` therefore means “no readiness calls were made in the clean/publish stage,” not “zero datasets were ready.”

| Stage | Count |
|---|---|
| Discovered | 4 |
| Audited | 4 |
| License/no-score excluded | 3 |
| Survivors | 1 |
| Cleaned | 0 |
| Published | 0 |

**Key receipts (verbatim):** `n_discovered = 4`, `n_audited = 4`, `n_license_excluded = 3`, `n_survivors = 1`, `n_cleaned = 0`, `n_published = 0`, `publish_gate = 80.0`, `pre_score_mean = 0.0`, `gate_precision = null`, `readiness_calls = 0`, `excluded_repos = [{allenai/c4, pl, license}, {ksolovev/fine-news, pl, no-score}, {naiss-se/swedish-decision-bench-v1, sv, license}]`.

### 4.3 Experiment 3 — Targeted Ablation: Model-Rated vs. Audit-Tool Quality (N = 2 scored)

The targeted ablation compares the black-box model’s quality judgment against the audit tool on the same datasets. n_candidates = 22, n_audited = 6, n_scored = 2 (n_sv = 2, n_underrepresented = 0 — the underrepresented arm is empty). The model scores **67.5** (std 45.9619, 95% CI [35.0, 100.0]); the audit tool scores **85.6** (std 20.3647, 95% CI [71.2, 100.0]). The paired model-minus-audit difference is **−18.1** (std 25.5973, 95% CI [−36.2, 0.0]), with paired permutation p = 1.0. License agreement between model and audit tool is **0.5** (n = 2); dedup-concern rate is **0.5**. `sv_model_mean = 67.5` (CI [35.0, 100.0]); `under_model_mean = null` (no underrepresented datasets scored); `sv_vs_under_permutation_p = null`.

| Metric | Model | Audit tool |
|---|---|---|
| Mean score | 67.5 | 85.6 |
| Std | 45.9619 | 20.3647 |
| 95% CI | [35.0, 100.0] | [71.2, 100.0] |
| n | 2 | 2 |

**Key receipts (verbatim):** `paired_diff_model_minus_audit_mean = -18.1`, `paired_diff_ci = {n: 2, mean: -18.1, std: 25.5973, ci_low: -36.2, ci_high: 0.0}`, `paired_permutation_p_model_vs_audit = 1.0`, `license_agreement_fraction = 0.5`, `license_agreement_n = 2`, `dedup_concern_rate = 0.5`, `llm_calls = 2`.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2 (referenced; not independently re-rendered in this iteration): model-rated vs. audit-tool mean scores with bootstrap 95% CIs (n = 2 each), paired difference −18.1 (CI [−36.2, 0.0]), and license-agreement / dedup-concern rates (0.5 / 0.5). Caption values are taken from the Experiment 3 receipts.*

**Model vs. audit tool.** The point estimate favors the audit tool: the model scores 18.1 points lower than the audit tool (67.5 vs. 85.6; paired diff −18.1, 95% CI [−36.2, 0.0], p = 1.0, n = 2). This is a low-power comparison, not evidence of a systematic gap or of agreement; the CI includes 0 and the permutation p is 1.0. The honest reading is that the two signals are **not yet reconciled**: the model under-rates quality relative to the tool at the point estimate, and license agreement is only 0.5. This mirrors Iteration 5’s finding that grade-derived signals, not scalar scores, are the usable quality signal.

**Language-balance gap.** The `sv` vs. underrepresented comparison is **uninformative**: the underrepresented arm has n = 1 in Experiment 1 (pl, mean 0.0) and n = 0 in Experiment 3. The permutation p = 1.0 in Experiment 1 is a null-result artifact of a single-observation underrepresented arm, not evidence of parity. The planned 2-per-language × 6-language design was not achieved; only `pl` and `sv` were represented.

**License purity.** 0/2 license-purity passes in Experiment 1 (Wilson 95% CI ≈ [0.0, 0.66]) and 3/4 exclusions in Experiment 2 (2 license + 1 no-score) indicate that the open-license screen is a severe constraint on the pipeline. `allenai/c4` (pl) and `naiss-se/swedish-decision-bench-v1` (sv) were both excluded on license — the screen is doing real work, but it is also excluding the only candidates available, leaving 1 survivor. This is an interpretive ranking, not a measured causal effect: no ablation isolates license purity from discovery yield or the ≥80 gate.

**Dedup.** No near-dup rates were reported (`near_dup_rate_pre_mean = null`, `near_dup_rate_post_mean = null`); the embedding-based dedup signal was not successfully computed for the audited datasets. This is reported as a pipeline gap, not as a verified input. Iteration 5’s dedup pass removed 0 rows (150 → 150), so the suite has no verified dedup benefit.

## 6. Discussion, Limitations & Roadmap

**Discussion.** Iteration 6 is a **null/failure-heavy iteration**, and that is the honest headline: the discovery-and-publish pipeline did not produce a single publishable dataset. The binding constraints are best stated as a **hypothesis**, not a measured causal effect: (a) discovery yield (4/12 planned datasets audited; only `pl` and `sv` represented, with `nl`, `es`, `it`, `fr`, `de` absent), (b) license purity (0/2 pass; 3/4 excluded), and (c) the ≥80 publish gate (0/3 scored datasets pass). A sensitivity/ablation analysis that isolates each constraint is not provided in this iteration.

**Limitations.** (i) Low power throughout: Experiment 1 underrepresented arm n = 1 (degenerate CI [0.0, 0.0]) and `sv` arm n = 2; Experiment 3 n = 2 with p = 1.0; no minimum-detectable-effect or power analysis is reported, so all p-values are descriptive, not confirmatory. (ii) Internal inconsistency in Experiment 1 receipts: `n_underrepresented = 2` is not reconciled with per-language/pooled n = 1. (iii) License-screen denominator is 2 in Experiment 1 (not all 4 audited datasets), while Experiment 2 excludes 3 of 4 (2 license + 1 no-score). (iv) Experiment 2 post-cleaning statistics are missing (`null`), not zero; `readiness_calls = 0` reflects no post-cleaning readiness re-check, not zero readiness. (v) Dedup signal never computed; figures are referenced but not independently re-rendered in this iteration. (vi) Carried Iterations 2–5 numbers are context only and are excluded from headline claims. (vii) Single model, no cross-model comparison.

**Roadmap.** (1) Re-run discovery with per-language quotas and verify `n_underrepresented` against per-language receipts. (2) Fix the license screen and report the exact screened denominator. (3) Compute near-dup rates and re-audit post-cleaning. (4) Add a power/minimum-detectable-effect statement before any “significant” language is used. (5) Re-run Experiment 2 only after a survivor exists, and report `readiness_calls` explicitly.

## 7. Conclusion

Iteration 6 delivers a verified null result: the `eu-frontier-*` discovery-and-publish pipeline produced **0 publishable datasets** (4/12 audited, 0/2 license-purity passes, 0/3 scored datasets ≥80, 0 published), with Mistral readiness (3/4) the only passing signal and the model-vs-audit point estimate favoring the audit tool (−18.1, CI [−36.2, 0.0], p = 1.0, n = 2). The honest takeaway is not that the pipeline works, but that it is currently blocked by discovery yield, license purity, and the ≥80 gate — with the dedup signal and the underrepresented-language arm unverified.