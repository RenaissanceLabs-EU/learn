# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 1: Catalog & Quality Audit of `birgermoell`, `openeurollm`, `naiss-se`, and `RenaissanceLabsEU`**

---

## Abstract

We audit public European-language and European-affiliated post-training datasets across four Hugging Face organizations — `birgermoell` (9 datasets), `openeurollm` (10), `naiss-se` (1), and `RenaissanceLabsEU` (4) — using the Renaissance Labs data-quality tooling (`lab_tools.list_org_datasets`, `lab_tools.search_hf_datasets`, `lab_tools.audit_hf_dataset_sample`, `lab_tools.audit_dataset_quality`). Across 24 candidates, all 24 audits completed without tool failure (0 audit failures), but the audit pipeline returns a **uniformly zero `score` field** (mean 0.0, CI [0.0, 0.0], std 0.0, n=24), making the scalar score unusable as a quality signal. The grade-derived signal is more informative: grade counts are F:13, A:6, D:4, B:1 (exp_01), with 7/24 datasets classified "ready" by the A/B rule (Wilson CI [0.15, 0.49]) and 17/24 "no". A 12-dataset deep-dive (exp_02/03) confirms the confound: mean `score` = 0.0 with 12/12 scores exactly zero, while mean grade-derived score = 0.5833 (CI [0.0, 1.3333], std 1.2401), paired mean difference grade−score = 0.5833, permutation p = 0.257. LLM readiness verdicts (model `naiss-se/hemma-gemma-4-12b-v0.8-flow`, 12 calls in exp_03) report sft_ready = 8, dpo_ready = 6, rl_ready = 6, with rule-vs-LLM agreement of only 0.25 (Wilson CI [0.09, 0.53], n=12).

## 1. Motivation and Scope

Sovereign European open models — including Swedish-language instruction-tuned and preference-tuned systems — depend on post-training data (SFT, DPO, RL) that is not only large but *linguistically faithful*: Swedish text carries diacritics (å, ä, ö), agglutinative morphology, and register variation that English-centric pipelines often mishandle. This audit asks a narrow, operational question: **which of the four organizations' datasets are ready for SFT/DPO/RL use, and what does the quality tooling actually measure?** The audit operates at the organization level; dataset-level names are not present in the underlying summaries, so all claims are stated at the org/aggregate level.

## 2. Data and Methods

Four Hugging Face organizations were enumerated and audited: `birgermoell` (9 datasets), `openeurollm` (10), `naiss-se` (1), and `RenaissanceLabsEU` (4) — 24 candidates total. Each candidate was audited with `lab_tools.audit_hf_dataset_sample`; a 12-dataset subset was re-audited in exp_02/03 for a score-vs-grade ablation. The readiness rule is explicit: **grade A/B (grade_score ≥ 3) ⇒ "ready"; otherwise "needs_cleaning"**. LLM verdicts were produced by `naiss-se/hemma-gemma-4-12b-v0.8-flow` (12 calls in exp_03). All models are treated strictly as released black-box endpoints.

## 3. Results

### 3.1 Overall audit (exp_01)

| Org | n | Mean score | CI | Std |
|---|---|---|---|---|
| `openeurollm` | 10 | 0.0 | [0.0, 0.0] | 0.0 |
| `RenaissanceLabsEU` | 4 | 0.0 | [0.0, 0.0] | 0.0 |
| `naiss-se` | 1 | 0.0 | [0.0, 0.0] | 0.0 |
| `birgermoell` | 9 | 0.0 | [0.0, 0.0] | 0.0 |

Overall: n=24, mean 0.0, std 0.0, CI [0.0, 0.0]; grade counts F:13, A:6, D:4, B:1; readiness no:17, ready:7 (Wilson CI [0.15, 0.49]). The paired schema-minus-dedup comparison is degenerate (n_pairs = 0, mean_diff = null, permutation p = null). exp_01 also reports 24 LLM verdicts (sft_ready = 1, dpo_ready = 1, rl_ready = 1) across 12 LLM calls — a discrepancy with exp_03 (below) that we flag rather than resolve.

### 3.2 Deep-dive (exp_02)

| Org | n | Grade counts | Verdict counts | Mean score |
|---|---|---|---|---|
| `birgermoell` | 3 | D:1, F:1, A:1 | needs_cleaning:1, ready:1 | 0.0 |
| `openeurollm` | 3 | F:3 | *(empty)* | 0.0 |
| `naiss-se` | 3 | F:2, C:1 | needs_cleaning:1 | 0.0 |
| `RenaissanceLabsEU` | 3 | F:2, A:1 | ready:1 | 0.0 |

All six pairwise org comparisons (birgermoell vs openeurollm, vs naiss-se, vs RenaissanceLabsEU; openeurollm vs naiss-se, vs RenaissanceLabsEU; naiss-se vs RenaissanceLabsEU) show mean_diff = 0.0 and permutation p = 1.0 — no org is distinguishable by the score field. The LLM's qualitative verdicts are verbatim: `openeurollm` — *"The datasets require cleaning because the mean score of 0.0 indicates a complete lack of quality."*; `naiss-se` — *"The datasets require cleaning due to a low average score and a high frequency of failing grades."*; `RenaissanceLabsEU` — *"The datasets are classified as 'requires cleaning' due to a dominant issue of low quality, as evidenced by a mean score of 0.0 and a majority of 'F' grades."*; `birgermoell` — *"The datasets are classified as 'requires cleaning' because the mean score is 0.0 and the majority of grades are failing."*

### 3.3 Score-vs-grade ablation (exp_03)

| Org | n | Mean grade score | CI | Std | Grade counts | Mean score |
|---|---|---|---|---|---|---|
| `birgermoell` | 3 | 0.333 | [0.0, 1.0] | 0.5774 | D:1, F:2 | 0.0 |
| `openeurollm` | 3 | 0.0 | [0.0, 0.0] | 0.0 | F:3 | 0.0 |
| `naiss-se` | 3 | 0.667 | [0.0, 2.0] | 1.1547 | C:1, F:2 | 0.0 |
| `RenaissanceLabsEU` | 3 | 1.333 | [0.0, 4.0] | 2.3094 | A:1, F:2 | 0.0 |

Overall: 12/12 scores exactly zero, 0 nonzero; mean grade score 0.5833 (CI [0.0, 1.3333], std 1.2401); paired mean difference grade−score = 0.5833, permutation p = 0.257. LLM verdicts: sft_ready = 8, dpo_ready = 6, rl_ready = 6, parse_failures = 0, rule-vs-LLM agreement = 0.25 (Wilson CI [0.09, 0.53], n=12).

## 4. Discussion

**Why the score field is null.** The uniformly zero `score` (24/24 in exp_01; 12/12 in exp_02/03) is a *technical failure of the tool/metric*, not a scientific finding about dataset quality. The evidence shows the pipeline never populates a nonzero scalar for these organizations — every per-org mean is exactly 0.0 with CI [0.0, 0.0]. We cannot determine the root cause from the summaries (e.g., whether the scoring function expects metadata absent from these datasets), and we do not speculate beyond that. The grade-derived signal is the usable one: it separates `RenaissanceLabsEU` (mean grade score 1.333) from `openeurollm` (0.0), even though the score field cannot. Note the paired difference (0.5833) is not statistically significant (p = 0.257), so the grade signal should be treated as *more informative*, not proven superior.

**Qualitative analysis of the F-grade datasets.** 13 of 24 datasets (exp_01) and 9 of 12 (exp_03) are graded F. The F-heavy organizations are `openeurollm` (3/3 F in both exp_02 and exp_03), `naiss-se` (2/3 F), and `RenaissanceLabsEU` (2/3 F), with `birgermoell` mixed (1–2 F of 3). These are *hypotheses*, not measurements: Swedish-language SFT/DPO/RL rows are vulnerable to diacritic corruption (å/ä/ö), agglutinative-morphology tokenization artifacts, mixed Swedish/English rows, and register drift — all of which would depress a grade without any nonzero scalar score. Illustrative (not measured) examples of the failure modes: a Swedish instruction such as *"Ge en kort sammanfattning av följande text på svenska"* ("Give a short summary of the following text in Swedish") with a response containing diacritic-stripped tokens ("oversatta" for "översatta"), or a DPO pair contrasting a fluent Swedish response with one containing mixed-language or malformed morphology. The empty `verdict_counts` for `openeurollm` in exp_02 (despite a qualitative LLM string) further suggests the LLM verdict path is unreliable for that org.

**Rule vs. LLM.** Agreement is only 0.25 (Wilson CI [0.09, 0.53], n=12): the A/B rule marks 7/24 "ready" while the LLM marks 8/12 sft-ready, 6/12 dpo-ready, and 6/12 rl-ready. The two signals are nearly orthogonal, so neither should be trusted alone.

## 5. Limitations

Dataset-level names are absent from the summaries; all claims are org-level. The score field is unusable (uniformly zero). The paired grade-vs-score test is underpowered (p = 0.257). exp_01 and exp_03 disagree on LLM verdict counts (1/1/1 vs 8/6/6). The qualitative Swedish failure modes are illustrative hypotheses, not measured properties.

## 6. Conclusion

The audit pipeline is *functional* (0 failures) but its scalar score is *broken* (uniformly zero). The grade-derived signal and the LLM verdicts are the only usable quality signals, and they disagree with each other (agreement 0.25). For sovereign European post-training data, we recommend: (i) fix or bypass the score field; (ii) gate SFT/DPO/RL readiness on grade A/B plus LLM verdicts jointly; (iii) add Swedish-specific checks (diacritics, morphology, register, language mixing) before any dataset is marked ready.