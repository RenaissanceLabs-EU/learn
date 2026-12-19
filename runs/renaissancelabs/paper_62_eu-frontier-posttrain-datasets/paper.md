# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 2: Broad European HF SFT Discovery, Cleaning & Publishing v0.1 of `RenaissanceLabsEU/eu-frontier-sft`**

---

## Abstract

Iteration 2 broadens the audit from the four-organization catalog (Iteration 1) to a **135-candidate discovery sweep** across Hugging Face, yielding 95 permissively licensed candidates, of which 16 were selected and audited (16/16 audits OK, 0 failures). The central empirical finding is unchanged and now confirmed at scale: **the `score` field returned by the audit pipeline is uniformly zero** — mean 0.0, CI [0.0, 0.0], std 0.0 across 16/16 candidates (exp_01), 12/12 in the per-org deep-dive (exp_02), and 8/8 in the auto-vs-SFT ablation (exp_03). Consequently, **H1 is falsified**: 0/16 candidates reach ≥75/100 (frac_ge_75 = 0.0, h1_pass = false). The grade-derived signal remains the only informative quality signal: Iteration 1 (n=24) reports F:13, A:6, D:4, B:1 with 7/24 "ready" (Wilson CI [0.15, 0.49]) — **as recorded in the living-paper excerpt, with no JSON receipt provided and therefore unverified**; Iteration 2's 8-candidate ablation reports grade_based_mean = 25.0 with grade_counts F:8 and 8/8 zero-score-nonzero-grade confounds. The cleaning-lift and Grade-A publishability hypotheses (H2/H3) remain **untested** — no cleaning or publishing results exist in this iteration, and no `eu-frontier-sft` v0.1 artifact has been produced. All models are treated strictly as released black-box endpoints; no internal-training speculation is made.

---

## 1. Introduction

Sovereign European open models — including Swedish-language instruction-tuned and preference-tuned systems — depend on post-training data (SFT, DPO, RL) that is not only large but *linguistically faithful*: Swedish text carries diacritics (å, ä, ö), agglutinative morphology, and register variation that English-centric pipelines often mishandle. Iteration 1 established that the quality tooling's scalar `score` field is unusable (uniformly zero) and that grade-derived signals are the only usable quality signal. Iteration 2 asks the operational question: **can we assemble a Grade-A (≥85/100, 0 critical flags) `RenaissanceLabsEU/eu-frontier-sft` from broad European HF discovery, and what does the tooling actually measure?**

The scope is deliberately narrow: discovery, audit, and quality-gating of SFT-compatible candidates. DPO/RL suites are staged for later iterations; no DPO/RL artifact is claimed here.

## 2. Related Work

Post-training data curation has converged on three regimes: supervised fine-tuning (SFT) on instruction/response pairs, preference optimization (DPO and relatives) on chosen/rejected pairs, and reinforcement learning from human or AI feedback. Across these regimes, the recurring empirical finding is that **schema validity, deduplication, and contamination filtering dominate raw row count** as quality drivers — which is why this work treats schema normalization, dedup, and boilerplate/English-bleed filtering as first-class pipeline stages rather than post-hoc checks. European-language post-training data is scarce and unevenly distributed across the continent (Nordic, Germanic, Romance, Slavic, and English-language European sources), which makes discovery and per-language stratification a first-order concern rather than an afterthought. This paper contributes an audit-first, tool-grounded treatment of that problem: every claim is tied to a JSON receipt, and every negative result is reported as such.

## 3. Methodology & Quality-Gating Pipeline

**Tools (Renaissance Labs data-quality tooling):** `lab_tools.list_org_datasets`, `lab_tools.search_hf_datasets`, `lab_tools.audit_hf_dataset_sample`, `lab_tools.audit_dataset_quality`, `lab_tools.publish_eu_dataset_repo`. Audits are deterministic tool runs (0 LLM calls in exp_01; 8 LLM calls in exp_03).

**Pipeline stages:**
1. **Discovery** — enumerate org repos (`birgermoell`, `openeurollm`, `naiss-se`, `RenaissanceLabsEU`) and broad HF search (`query='instruction'`, `open_only=True`); filter to permissive licenses (MIT/Apache-2.0/CC-BY family) and SFT-compatible schema.
2. **Audit** — `audit_hf_dataset_sample(repo_id, split='train', max_rows=150, dtype='sft')` per candidate; record `score`, `grade`, `critical_flags`, `dimensions`, `top_issues`.
3. **Quality gate** — readiness rule: grade A/B (grade_score ≥ 3) ⇒ "ready"; otherwise "needs_cleaning". Grade-A publishability target: ≥85/100 with 0 critical flags, enforced by `publish_eu_dataset_repo('sft', ...)` (default min_quality_score=75; we target 85). **Note:** none of the three Iteration 2 receipts (exp_01/02/03) contains `critical_flags` or a numeric `grade_score` field, so the Grade-A target cannot be operationalized from the receipts; only grade-letter counts are available.
4. **Cleaning (staged, not yet executed)** — unified chat `messages` JSONL with provenance metadata (`source_repo`, `language`, `license`, `row_id`); exact + near-dedup (embedding cosine ≥0.95 via `lab_tools.embed`); boilerplate/HTML/English-bleed filtering via `lab_tools.text_metrics` (`en_bleed`, `kanslisvenska_count`, `lix`, `ttr`) and `lab_tools.semantic_flow`; schema enforcement (single `messages` list, user+assistant turns, no empty/oversized turns).

**Hypotheses (falsifiable):**
- **H1 (Discovery):** ≥8 of 16 permissive candidates pass a ≥75/100 audit on a ≤150-row stream. *Falsified if <8 pass.*
- **H2 (Cleaning lift):** normalization + dedup + filtering raises audited score by ≥10 points (paired, before vs. after) with 0 critical flags, p < 0.05. *Untested this iteration.*
- **H3 (Grade-A publishability):** assembled `eu-frontier-sft` v0.1 reaches ≥85/100 with 0 critical flags and passes the publish gate. *Untested this iteration.*

## 4. Main Results

### 4.1 Discovery & audit (exp_01)

| Metric | Value |
|---|---|
| Candidates discovered | 135 |
| Permissive (MIT/Apache-2.0/CC-BY family) | 95 |
| Selected | 16 |
| Audited OK / failed | 16 / 0 |
| Mean score (CI 95%) | 0.0 ([0.0, 0.0]) |
| Std score | 0.0 |
| Candidates ≥75/100 | 0 (frac_ge_75 = 0.0) |
| H1 | **falsified** (h1_pass = false) |
| LLM calls | 0 |

Per-language breakdown (n=16): `cs` n=4 (mean 0.0, frac_ge_75 0.0); `ara` n=1 (0.0, 0.0); `unknown` n=5 (0.0, 0.0); `en` n=4 (0.0, 0.0); `sv` n=1 (0.0, 0.0); `it` n=1 (0.0, 0.0). Note the discovery outcome does **not** match the planned 8-language stratification (sv/de/fr/es/it/pl/nl/en): `de`, `fr`, `es`, `pl`, `nl` are absent from the selected 16; `cs` and `ara` appear instead. This is reported as-is, not smoothed over.

**Language-label caveat:** the `unknown` bucket (n=5) is a label emitted by the discovery/audit pipeline for candidates whose language could not be determined from the repo metadata; it is not a language in the stratification sense and is excluded from any per-language inference. Per-language CIs are not reported for `ara`, `sv`, and `it` (n=1 each), and no per-language CI is provided by the receipt for any bucket.

**Grade-signal caveat:** exp_01 reports no grade counts at all — only `score`, `frac_ge_75`, and per-language means. Grade-derived claims therefore rest on exp_02/exp_03 and the (unverified) Iteration 1 baseline.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 (referenced from `figures/fig1_main_results.png`): per-language audit outcome and the uniform-zero score field across the 16 selected candidates. The figure file is an unverified artifact; the underlying data are `results/exp_01_summary.json`.*

### 4.2 Per-org deep-dive (exp_02)

| Org | n | Grade counts | Verdict counts | Verdict coverage | Mean score |
|---|---|---|---|---|---|
| `birgermoell` | 3 | D:1, F:1, A:1 | needs_cleaning:1, ready:1 | 2/3 | 0.0 |
| `openeurollm` | 3 | F:3 | *(empty)* | 0/3 | 0.0 |
| `naiss-se` | 3 | F:2, C:1 | needs_cleaning:1 | 1/3 | 0.0 |
| `RenaissanceLabsEU` | 3 | F:2, A:1 | ready:1 | 1/3 | 0.0 |

Overall: n=12, mean_score 0.0, CI [0.0, 0.0], std 0.0. All six pairwise org comparisons (birgermoell vs openeurollm, vs naiss-se, vs RenaissanceLabsEU; openeurollm vs naiss-se, vs RenaissanceLabsEU; naiss-se vs RenaissanceLabsEU) show mean_diff = 0.0 and permutation p = 1.0 — **no org is distinguishable by the score field**.

**Verdict coverage is incomplete and is reported as such:** recorded verdicts total **4/12** (birgermoell 2/3, naiss-se 1/3, RenaissanceLabsEU 1/3, openeurollm 0/3 — the latter explicitly empty). **8 of 12 verdicts (66.7%) are missing**, so any "ready" count derived from verdicts is a lower bound over the recorded subset, not a complete census. The 2 recorded `ready` verdicts (birgermoell 1, RenaissanceLabsEU 1) coincide with the 2 A-grades in the grade counts (birgermoell A:1, RenaissanceLabsEU A:1; B:0), so the rule-based readiness count (grade A/B ⇒ ready) is **2/12** — consistent with the recorded verdicts, but only over the 4 recorded verdicts.

LLM verdicts (verbatim): `birgermoell` — *"The datasets are classified as 'requires cleaning' because the mean score is 0.0 and the majority of grades are failing."*; `openeurollm` — *"The datasets require cleaning because the mean score of 0.0 indicates a complete lack of quality."*; `naiss-se` — *"The datasets require cleaning due to a low average score and a high frequency of failing grades."*; `RenaissanceLabsEU` — *"The datasets are classified as 'requires cleaning' due to a dominant issue of low quality, as evidenced by a mean score of 0.0 and a majority of 'F' grades."*

### 4.3 Auto-vs-SFT ablation (exp_03)

| Metric | Value |
|---|---|
| Candidates / selected / audited (auto, SFT) | 32 / 8 / 8 / 8 |
| Auto score mean (CI 95%) | 0.0 ([0.0, 0.0]) |
| SFT score mean (CI 95%) | 0.0 ([0.0, 0.0]) |
| Paired auto−SFT (n=8) | mean_diff = 0.0, permutation p = 1.0 |
| Grade-based mean | 25.0 (**no CI provided in the receipt**) |
| Grade counts | F:8 (A:0, B:0, C:0, D:0) |
| LLM judge (n=8) | mean 0.0, CI [0.0, 0.0]; pearson vs grade_num = null; mean_abs_diff vs grade_num = 25.0 |
| Score-vs-grade confound | n_zero_score_nonzero_grade = 8; n_nonzero_score = 0 |
| LLM calls | 8 |

The LLM judge (`naiss-se/hemma-gemma-4-12b-v0.8-flow`, 8 calls) returns mean 0.0 with **pearson vs grade_num = null**. This is expected under the observed data: all 8 judge outputs are identical (mean 0.0, std 0.0, CI [0.0, 0.0]), so the judge's variance is zero and a Pearson correlation against grade_num is undefined (0/0), not merely uninformative. The judge's mean_abs_diff vs grade_num is 25.0, equal to the grade-based mean — i.e., the judge's numeric output carries no information beyond the grade signal.

**Grade-derived scale caveat:** exp_03 reports `grade_based_mean = 25.0` with grade_counts F:8. No grade→score mapping is documented in the receipt, and no per-candidate grade values are provided, so no CI can be computed honestly from the receipt. This 25.0 is on a different scale from Iteration 1's mean grade-derived score 0.5833 (CI [0.0, 1.3333]); **no mapping between the two scales is provided anywhere in the receipts, and they are not equated here.**

### 4.4 Iteration 1 baseline (unverified — no JSON receipt provided)

> **Provenance warning.** The following Iteration 1 numbers are carried verbatim from the living-paper excerpt. **No Iteration 1 JSON receipt is included in this submission**, so every value in this table is unverified and must not be cited as ground truth. They are reported for continuity only.

| Metric | Value (unverified) |
|---|---|
| Candidates audited | 24 (all orgs: `birgermoell` 9, `openeurollm` 10, `naiss-se` 1, `RenaissanceLabsEU` 4) |
| Mean score (CI 95%) | 0.0 ([0.0, 0.0]), std 0.0 |
| Grade counts | F:13, A:6, D:4, B:1 |
| Readiness (grade A/B rule) | ready:7 (Wilson CI [0.15, 0.49]), no:17 |
| Deep-dive (n=12) | mean score 0.0; mean grade-derived score 0.5833 (CI [0.0, 1.3333], std 1.2401); paired grade−score diff 0.5833, p = 0.257 |
| LLM verdicts (exp_03, n=12) | sft_ready = 8, dpo_ready = 6, rl_ready = 6; rule-vs-LLM agreement 0.25 (Wilson CI [0.09, 0.53]) |

**Unresolved internal inconsistency (not resolved here):** the same excerpt reports "24 LLM verdicts (sft_ready = 1, dpo_ready = 1, rl_ready = 1) across 12 LLM calls in exp_01" — 12 calls cannot yield 24 verdicts unless each call emits ≥2 verdicts, and the counts (1/1/1) contradict the exp_03 verdict counts (8/6/6). Both numbers are reported as recorded; **neither is adopted as ground truth**, and no quantitative claim in this paper rests on either. The Iteration 1 LLM-verdict block is excluded from all downstream inference.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2 (referenced from `figures/fig2_ablation.png`): the score-vs-grade confound — 8/8 zero-score-nonzero-grade pairs in exp_03 and the uniform-zero score field across exp_01/02/03. The figure file is an unverified artifact; the underlying data are `results/exp_03_summary.json`.*

**The score field is consistent with a broken or un