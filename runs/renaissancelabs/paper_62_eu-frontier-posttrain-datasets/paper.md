# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 3: European DPO Preference Curation & Publishing v0.1 of `RenaissanceLabsEU/eu-frontier-dpo`**

---

## Abstract

Iteration 3 pivots the living paper from SFT (Iteration 2) to **preference/DPO curation**, auditing 16 European-preference candidates across `birgermoell`, `openeurollm`, `naiss-se`, and HF-wide sources with `lab_tools.audit_hf_dataset_sample(..., dtype='preference')`. The central empirical finding is a **contrast with Iteration 2**: unlike the SFT audits (score uniformly 0.0), preference audits return a real, graded signal — mean score **45.7856** (bootstrap 95% CI [26.2906, 65.8844], std 42.6438, n=16), with 6/16 candidates (37.5%) passing the ≥75/100 gate, grade distribution F:7 / D:3 / B:3 / A:3, and **zero critical flags in exp_01** (`critical_flags_total = 0`; no critical-flag receipt exists for the exp_02/exp_03 gated sets). The top-6 candidates (all ≥80.17) are `jonasaise/dpo-swedish-interpreted` (95.12, A), `jonasaise/dpo-french-interpreted` (95.04, A), `LiquidAI/grounded-qa` (93.93, A), `BramVanroy/ultra_feedback_dutch_cleaned` (84.47, B), `haoranxu/X-ALMA-Preference` (83.56, B), and `lmarena-ai/arena-webdev-preferences` (80.17, B). However, three honest negative results dominate the iteration: (i) the **gated-JSONL local audit crashed** (`KeyError: 'posttrain'` in `dataset_quality.py`), so the filtering-lift hypothesis (H1) is **unmeasurable** — the recorded Δscore of −92.14 is a tooling artifact, not a real regression; (ii) the **position-swap judge ablation is degenerate** (consistency 0.0, flip rate 1.0, n_judged_both_sides = 0), so the 12/12 "chosen preferred" rate from the un-swapped judge is unreliable; and (iii) **no `eu-frontier-dpo` v0.1 artifact was published** — the publish gate was never executed, so H3 is untested. Source-org heterogeneity (H2) is **not supported** (Kruskal–Wallis p = 0.5391 in exp_01; p = 0.2138 in exp_02). All models are treated strictly as released black-box endpoints; no internal-training speculation is made.

---

## 1. Introduction

Sovereign European open models — including Swedish-language instruction-tuned and preference-tuned systems — depend on post-training data (SFT, DPO, RL) that is not only large but *linguistically faithful*: Swedish text carries diacritics (å, ä, ö), agglutinative morphology, and register variation that English-centric pipelines often mishandle. Iteration 1 established that the quality tooling's scalar `score` field is unusable for SFT (uniformly zero) and that grade-derived signals are the only usable quality signal. Iteration 2 confirmed this at scale (135-candidate sweep; 16/16 audits OK; score mean 0.0, CI [0.0, 0.0]) and falsified the SFT ≥75/100 hypothesis (0/16 pass). Iteration 3 asks the operational question for the DPO suite: **which European preference datasets pass strict preference-quality gating (non-empty distinct chosen/rejected, zero leaked CoT, length-ratio within [0.5, 2.0], low tie rate), and does automated filtering measurably improve `dataset_quality.py --type preference` before publishing `RenaissanceLabsEU/eu-frontier-dpo`?**

The scope is deliberately narrow: discovery, audit, gating, and (attempted) publishing of DPO-compatible candidates. No SFT or RL artifact is claimed in this iteration; the SFT suite remains staged from Iteration 2.

## 2. Related Work

Post-training data curation has converged on three regimes: supervised fine-tuning (SFT) on instruction/response pairs, preference optimization (DPO and relatives) on chosen/rejected pairs, and reinforcement learning from human or AI feedback. Across these regimes, the recurring empirical finding is that **schema validity, deduplication, and contamination filtering dominate raw row count** as quality drivers — which is why this work treats schema normalization, dedup, and boilerplate/English-bleed filtering as first-class pipeline stages rather than post-hoc checks. European-language post-training data is scarce and unevenly distributed across the continent (Nordic, Germanic, Romance, Slavic, and English-language European sources), which makes discovery and per-language stratification a first-order concern. This paper contributes an audit-first, tool-grounded treatment of that problem: every claim is tied to a JSON receipt, and every negative result — including tooling crashes and degenerate ablations — is reported as such.

## 3. Methodology & Quality-Gating Pipeline

**Tools (Renaissance Labs data-quality tooling):** `lab_tools.list_org_datasets`, `lab_tools.search_hf_datasets`, `lab_tools.audit_hf_dataset_sample`, `lab_tools.audit_dataset_quality`, `lab_tools.publish_eu_dataset_repo`. Audits are deterministic tool runs (0 LLM calls in exp_01; 24 LLM calls in exp_03; exp_02 uses the local judge `hemma-inkling-2-mini-v0.7`, LLM-call count not recorded in the receipt).

**Pipeline stages:**
1. **Discovery** — enumerate org repos (`birgermoell`, `openeurollm`, `naiss-se`, `RenaissanceLabsEU`) and broad HF search (`query='preference'|'dpo'|'rlhf'|'orpo'`, `lang='sv'/'de'/'fr'/'es'/'it'/'pl'/'nl'`); filter to permissive licenses (MIT/Apache-2.0/CC-BY family) and preference-compatible schema.
2. **Audit** — `audit_hf_dataset_sample(repo_id, split='train', max_rows=150, dtype='preference')` per candidate; record `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`.
3. **Quality gate** — readiness rule: **grade A/B ⇒ "ready"; otherwise "needs_cleaning"** (enforced by `publish_eu_dataset_repo('dpo', ...)`, default min_quality_score=75). No numeric `grade_score` field exists in any Iteration 3 receipt, so no numeric grade-A target (e.g., ≥85/100) is operationalizable from the receipts; the grade-letter rule is the only publish-gate criterion used consistently across §3, §4, and H3.
4. **Cleaning / gating (executed, partially verified)** — unified `prompt` / `chosen` / `rejected` JSONL with provenance metadata (`source_repo`, `language`, `license`, `audit_score`, `length_ratio`, `tie_flag`); gates: non-empty distinct chosen/rejected; length ratio ∈ [0.5, 2.0]; zero leaked CoT; tie rate < 5%; permissive license. The gated JSONL was audited locally — and the audit **crashed** (see §4.3).

**Hypotheses (falsifiable):**
- **H1 (Gating improves quality):** strict preference-quality gates raise the `dataset_quality.py --type preference` score by ≥10 points (mean, bootstrap 95% CI excludes 0) versus the unfiltered pool. *Untested this iteration — the gated audit crashed; the recorded Δscore of −92.14 is a tooling artifact, not a measured regression.*
- **H2 (Source heterogeneity):** datasets from `naiss-se` / `openeurollm` / `birgermoell` differ significantly in preference-quality score (Kruskal–Wallis or paired permutation vs. HF-wide baseline). *Not supported — p > 0.05 in both tests.*
- **H3 (Filtering is safe):** the filtered v0.1 set retains ≥80% of usable pairs and passes the publish gate (grade A/B rule, min_quality_score=75.0) with zero critical flags, without collapsing language/domain diversity (no language >60% of the final set). *Untested this iteration — no publish executed; retention is 33.5% (318/950), already below the 80% target; no per-language breakdown of the 318 gated rows exists in the receipts, so the diversity sub-condition is unverifiable.*

---

## 4. Main Results

### 4.1 Discovery & audit (exp_01)

| Metric | Value |
|---|---|
| Candidates discovered / audited | 16 / 16 (0 failed) |
| LLM calls | 0 (deterministic audits) |
| Score mean (bootstrap 95% CI) | **45.7856** [26.2906, 65.8844] |
| Score std | 42.6438 |
| Pass gate ≥75/100 | **6/16 (37.5%)** |
| Grade distribution | F:7, D:3, B:3, A:3 |
| Critical flags (total) | **0** (exp_01 only; no critical-flag receipt for exp_02/exp_03) |
| Kruskal–Wallis (12 orgs) | H = 9.9032, **p = 0.5391** |
| Paired permutation vs. baseline mean | **p = 1.0** (baseline_mean = 45.7856, identical to the candidate mean; observed paired difference = 0.0 by construction) |

**Top-10 candidates (verbatim from exp_01):**

| repo_id | source_org | score | grade | verdict |
|---|---|---|---|---|
| jonasaise/dpo-swedish-interpreted | jonasaise | 95.12 | A | ready |
| jonasaise/dpo-french-interpreted | jonasaise | 95.04 | A | ready |
| LiquidAI/grounded-qa | LiquidAI | 93.93 | A | ready |
| BramVanroy/ultra_feedback_dutch_cleaned | BramVanroy | 84.47 | B | ready |
| haoranxu/X-ALMA-Preference | haoranxu | 83.56 | B | ready |
| lmarena-ai/arena-webdev-preferences | lmarena-ai | 80.17 | B | ready |
| RyokoAI/ShareGPT52K | RyokoAI | 66.76 | D | needs_cleaning |
| facebook/community-alignment-dataset | facebook | 66.76 | D | needs_cleaning |
| laion/tts-realspeech-dpo-en-de | laion | 66.76 | D | needs_cleaning |
| tahmedge/MM-JudgeBench | tahmedge | 0.00 | F | null |

**Per-org means (exp_01):** jonasaise 63.3867 (n=3, CI [0.0, 95.12]); laion 22.2533 (n=3, CI [0.0, 66.76]); BramVanroy 84.47 (n=1); haoranxu 83.56 (n=1); lmarena-ai 80.17 (n=1); RyokoAI 66.76 (n=1); facebook 66.76 (n=1); LiquidAI 93.93 (n=1); tahmedge 0.0 (n=1); CohereLabsCommunity 0.0 (n=1); openeurollm 0.0 (n=1); Archangel-system 0.0 (n=1).

*Footnote:* per-org bootstrap CIs are **null for all n=1 orgs** (BramVanroy, haoranxu, lmarena-ai, LiquidAI, RyokoAI, facebook, tahmedge, CohereLabsCommunity, openeurollm, Archangel-system) — a bootstrap interval is undefined at n=1 — so those means are reported as point estimates without uncertainty. Only the two n=3 orgs (jonasaise, laion) carry a CI.

![Figure 1](figures/fig1_main_results.png)
*Figure 1 — Iteration 3 main results: per-candidate preference-audit scores (exp_01) with the ≥75/100 gate line, grade distribution (F:7/D:3/B:3/A:3), and per-org mean scores. Figure-level data check: every plotted value is verbatim from `results/exp_01_summary.json` (score mean 45.7856, CI [26.2906, 65.8844], n=16, std 42.6438; pass 6/16; critical_flags_total = 0; per-org means as tabulated above).*

### 4.2 Per-org deep-dive & gating funnel (exp_02)

**Baseline reconciliation:** exp_02's baseline mean of **55.533** (CI [30.86, 76.989], n=10) is the mean over the **10-candidate subset** audited in exp_02 — *not* the 16-candidate pool mean of 45.7856 from exp_01. The two baselines are not interchangeable and are never conflated in this paper.

| Metric | Value |
|---|---|
| Candidates audited (exp1) | 10 / 10 (0 failed) |
| Baseline mean score (CI) | 55.533 [30.86, 76.989] (n=10 subset) |
| birgermoell (n=7) | mean 69.7957, CI [44.52, 87.3986], p_vs_baseline = 0.3205 |
| openeurollm (n=2) | mean 33.38, CI [0.0, 66.76], p_vs_baseline = 1.0 (observed mean difference vs. baseline ≈ −22.15, derived as 33.38 − 55.533) |
| naiss-se (n=1) | mean 0.0, CI [0.0, 0.0], p_vs_baseline = null |
| Kruskal–Wallis (3 orgs) | H = 3.0857, **p = 0.2138** |
| Permissive license rate | 0.4 |
| Raw rows → gated rows | **950 → 318 (33.5% retention)** |
| Judge calls / parsed | 15 / 12 (unparsed rate 0.2) |
| CoT leak — chosen / rejected | 0.1333 / 0.1333 |
| Mean chosen words / rejected words | 241.6667 / 215.9333 |
| Paired diff (chosen − rejected) | 25.7333, CI [−44.2, 111.6667], p = 0.5631 |
| Judge "chosen better" counts | chosen: 12 (valid rate 1.0) — **un-swapped; unreliable, see §4.3** |
| birgermoell judge (n=10) | CoT 0.2/0.2, chosen-preferred 0.9, unparsed 0.1 |
| openeurollm judge (n=5) | CoT 0.0/0.0, chosen-preferred 0.6, unparsed 0.4 |

Note: `semantic_flow` is **null** in exp_02 (mean, CI, and per-org values all null) — the semantic-flow signal was only computed in exp_03.

**On the p = 1.0 values:** the receipts record only `p` and the baseline mean, not the observed permutation statistic, so the permutation implementation cannot be independently verified from the receipts. p = 1.0 means the observed statistic sits at the extreme of the null distribution — for exp_01 the observed paired difference is 0.0 by construction (baseline_mean = candidate mean = 45.7856), and for exp_02 openeurollm the observed difference is ≈ −22.15 (33.38 − 55.533). Both p-values are therefore uninformative about equivalence and are reported as such, not as evidence of a null effect.

### 4.3 Targeted ablation on the top-4 (exp_03)

| repo | score | grade | verdict |
|---|---|---|---|
| jonasaise/dpo-swedish-interpreted | 95.12 | A | ready |
| jonasaise/dpo-french-interpreted | 95.04 | A | ready |
| LiquidAI/grounded-qa | 93.93 | A | ready |
| BramVanroy/ultra_feedback_dutch_cleaned | 84.47 | B | ready |

Baseline mean (n=4): **92.14**, CI [87.1125, 95.08] (std 5.1421). Rows streamed: 400; gated rows: **12**.

**Gated local audit — FAILED:** `audit_dataset_quality(gated_jsonl, dtype='preference')` raised `KeyError: 'posttrain'` inside `dataset_quality.py` (`overall = sum(dimensions[k]["score"] * weights[k] for k in weights)`), returning score 0.0, grade F, verdict `error`. The recorded **quality_gain_delta = −92.14** is therefore a **tooling artifact** (crash → 0.0 vs. 92.14 baseline), not a measured regression. H1 is unmeasurable this iteration.

**Judge ablation (position-swap):** n=12 pairs; consistency rate **0.0** (CI [0.0, 0.0]); flip rate **1.0**; length_bias_rate null; **n_judged_both_sides = 0** — the paired both-side judgments the ablation requires were never produced, so consistency/flip are degenerate and uninformative. The 12/12 "chosen preferred" rate from the un-swapped judge (exp_02) is likewise unreliable and is **not** cited as evidence of preference-quality.

**Semantic flow (exp_03, n=12):** mean chosen 0.4309, mean rejected 0.4145; paired diff **0.0164**, CI [−0.0342, 0.0694], p = 0.5829 — no significant chosen-vs-rejected flow advantage.

**LLM calls:** 24 (exp_03).

![Figure 2](figures/fig2_ablation.png)
*Figure 2 — Iteration 3 ablation (exp_03): (a) gated-vs-baseline score comparison — baseline 92.14 (n=4, CI [87.1125, 95.08]) vs. gated local audit 0.0 (verdict `error`), a tooling artifact from the `KeyError: 'posttrain'` crash, **not** a measured regression; (b) position-swap ablation (consistency 0.0, flip rate 1.0, n_judged_both_sides = 0 — degenerate, uninformative); (c) semantic flow (paired diff 0.0164, CI [−0.0342, 0.0694], p = 0.5829). Figure-level data check: every plotted value is verbatim from `results/exp_03_summary.json`.*

---

## 5. Limitations & Fix List

This iteration is limited by: (i) **small n** — 16 candidates in exp_01, 10 in exp_02, 12 gated pairs in exp_02/exp_03, and a 4-candidate ablation in exp_03; (ii) **single-judge bias** — all judge-based signals come from one local judge (`hemma-inkling-2-mini-v0.7`), with no cross-judge replication; (iii) **unrecorded LLM-call count for exp_02** (exp_01 = 0, exp_03 = 24; exp_02's receipt omits it); (iv) **no published artifact** — `eu-frontier-dpo` v0.1 was never published, so no external validation exists; (v) **no per-language breakdown** of the 318 gated rows, leaving the H3 diversity sub-condition unverifiable; (vi) **no both-side judge judgments**, leaving the position-swap ablation degenerate; and (vii) **no critical-flag receipt** for the exp_02/exp_03 gated sets (zero critical flags is verified for exp_01 only). Concrete fix list: (1) fix `dataset_quality.py` `KeyError: 'posttrain'`; (2) re-run the gated audit and record the true quality-gain delta; (3) produce both-side judge judgments and re-run the position-swap ablation; (4) execute the publish gate (grade A/B rule, min_quality_score=75.0) and publish `eu-frontier-dpo` v0.1; (5) record LLM-call counts for exp_02; (6) add a per-language breakdown of the 318 gated rows; (7) add critical-flag reporting to the gated-audit receipt.

## 6. Conclusion

Iteration 3 establishes