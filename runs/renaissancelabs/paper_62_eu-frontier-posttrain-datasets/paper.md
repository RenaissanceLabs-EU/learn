# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 11 · Renaissance Labs · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

![Figure 1](figures/fig1_main_results.png)
![Figure 2](figures/fig2_ablation.png)

## Abstract

Iteration 11 expands the discovery → audit → clean → re-audit → publish-gate pipeline to a fresh batch of European post-training candidates, discovered via `lab_tools.semantic_search_hf_datasets` (7 queries, permissive-only, `min_rows=100`) plus `list_org_datasets` over `openeurollm`, `birgermoell`, `naiss-se`, and `RenaissanceLabsEU` (135 org rows). The deduplicated pool holds **253 candidates**; **12 were audited** (`audit_hf_dataset_sample`, max_rows=150, dtype=auto), all permissively licensed, with **0 audit errors**. Mean audit score is **45.3383** (Exp 1 bootstrap 95% CI [18.9417, 71.4875], n=12, std=48.111); **5/12 (pass rate 0.4167)** clear the ≥80 / 0-critical-flag gate. Audit scores exceed vector-search scores by a mean of **+44.6358** (paired permutation p=0.032), but this is a scale-mismatched arithmetic difference (audit 0–100 vs. search 0–1) and is **not** interpreted as a common-scale quality gap. Experiment 2 reports the grade distribution (F: 6, A: 5, D: 1), mean row count **365,255.0**, and **zero org-sourced candidates** (search_n=12, org_n=0). Experiment 3 (dtype ablation) reports SFT-classified records at **56.2675** (CI [32.4596, 77.5794], n=12) vs. RLVR-classified records at **0.0** (CI [0.0, 0.0], n=12); paired difference (rlvr − sft) = **−56.2675**, permutation p=0.008. **H1 is not met** (5 passing vs. ≥8 required); **H2 and H3 are not met** (no assembly, no publish, 0 rows published). No dataset passed the publish gate in this iteration. All evaluated models are treated strictly as released black-box endpoints; no Mistral endpoint is available, so “Mistral post-training readiness” is operationalized as structural/format audit plus a proxy readiness probe — and in this iteration the audit is rule/embedding-based with **0 LLM calls** and no proxy probe run.

## 1. Introduction

Sovereign European open models depend on post-training data that is (a) licensed for commercial reuse, (b) auditable for quality, and (c) actually present in the languages those models must serve. This iteration targets real European post-training candidates — SFT chat, DPO preference, and verifiable RLVR tasks — and benchmarks them against the `eu-frontier-*` publish targets. The pipeline is: discover → audit → clean/dedup → re-audit → publish-gate. Every number below is reported verbatim from the three `exp_*_summary.json` files; nothing is imputed or re-derived beyond simple arithmetic differences, which are labeled as such.

**Scope note (honesty constraint).** No Mistral endpoint is available in the tool registry. “Mistral post-training readiness” is therefore operationalized as (a) `dataset_quality.py` structural/format dimensions via `audit_hf_dataset_sample`, and (b) — where run — a proxy readiness probe through the closest available tuned hub model. In Iteration 11, the audit is rule/embedding-based with **0 LLM calls**; no proxy probe was run.

**Iteration 11 headline finding.** The discovery batch is heavily en/zh-dominated: language coverage across the 12 audited candidates is en: 7, ca: 1, es: 1, eu: 1, gl: 1, zh: 1. Only one candidate (`BSC-LT/ALIA-2606-SFT`) is genuinely European-language-bearing (ca/en/es/eu/gl). The org-curated channels contributed **zero** audited candidates. This is a real, reportable negative result, not a footnote.

## 2. Related Work

Post-training data curation for open models has converged on three pillars: license purity (permissive licenses only), deduplication (near-duplicate removal), and quality scoring (structural/format checks plus judge-based validation). European-language coverage remains thin: most public instruction/preference corpora skew toward en/de/fr, leaving pl, nl, es, it, cs, hu, ro underrepresented. Prior iterations of this living paper established the discovery → clean → re-audit → publish-gate pipeline and its failure modes (row-loss artifacts, re-audit crashes, post-score collapse); this iteration expands the discovery batch and hardens the gate. We treat all evaluated models strictly as released black-box endpoints.

## 3. Methodology & Quality-Gating Pipeline

**Discovery (Exp 1).** `semantic_search_hf_datasets(query, lang=..., limit=20, open_only=True, permissive_only=True, min_rows=100)` across 7 queries (European multilingual SFT chat; Swedish SFT chat; German/French DPO preference pairs; European preference ranking DPO; verifiable math/code reasoning RLVR; European math reasoning verifiable-answer; European multilingual SFT chat for es/it/pl/nl), plus `list_org_datasets` for `openeurollm` (40), `birgermoell` (40), `naiss-se` (15), `RenaissanceLabsEU` (40). Deduplication by `id` yields a pool of **253** candidates: 7 queries × 20 = **140** search rows + **135** org rows (40+40+15+40) = **275** raw rows, minus **22** duplicates = **253**. The dedup script/log is not included in the JSONs; the arithmetic is shown here and the 22-duplicate subtraction is asserted by the summary, not independently re-derived.

**Audit.** Top 12 deduplicated candidates (by `id`, score) via `audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")`. Recorded: `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`, `rows`, `license_class`, `languages`, `shapes`.

**Cleaning & gate (Exp 2).** License/format filtering; re-audit; publish via `publish_eu_dataset_repo`. The publish gate is: **audit score ≥ 80 AND 0 critical flags**. No assembly or publish was performed in this iteration — the gate was not passed.

**Ablation (Exp 3).** dtype-stratified comparison (sft vs. rlvr) over the 12 audited candidates; paired permutation test on the per-dtype difference. The JSONs do not provide per-candidate dtype labels or the assignment rule; see §4.3.

**Statistics.** Bootstrap 95% CI (n_boot=2000, as stated in the draft; **not verified** by the JSONs, which do not include bootstrap details) on group means; paired permutation test on gaps; Wilson 95% CIs on pass rates where reported. The JSONs do not report a Wilson CI for the 5/12 pass rate, so it is reported as a point estimate only. Where the JSONs provide no CI or p-value, values are reported as point estimates and the missing test is stated explicitly.

## 4. Main Results

### Experiment 1 — Discovery & Quality Audit (n = 12)

| # | Candidate | Search score | Audit score | Grade | Verdict | Crit. flags | Languages | Shapes |
|---|-----------|--------------|-------------|-------|---------|-------------|-----------|--------|
| 1 | `RV-CodeBase/dataset` | 0.738 | 0.0 | F | null | 0 | — | — |
| 2 | `Raviteja546/reasoning-rlvr-samples` | 0.733 | 0.0 | F | null | 0 | en | — |
| 3 | `sungyub/big-math-rl-verl` | 0.715 | 0.0 | F | null | 0 | en | — |
| 4 | `AmanPriyanshu/rlvr-guru-raw-data-extended` | 0.705 | 0.0 | F | error | 0 | — | — |
| 5 | `Yxanul/yxanul-instruct-small` | 0.699 | 99.69 | A | ready | 0 | — | chat |
| 6 | `wflying/code-rlvr-15k` | 0.697 | 65.35 | D | needs_cleaning | 0 | en | — |
| 7 | `Ringo1110/VeriEvol-RL` | 0.696 | 0.0 | F | error | 0 | en | — |
| 8 | `jepetolee/Polaris-12K-RLVR` | 0.694 | 93.39 | A | ready | 0 | en | — |
| 9 | `BSC-LT/ALIA-2606-SFT` | 0.692 | 94.63 | A | ready | 0 | ca, en, es, eu, gl | chat |
| 10 | `jaival17/MATH` | 0.689 | 0.0 | F | null | 0 | en | — |
| 11 | `czuo03/bazi-reasoning-300` | 0.688 | 96.6 | A | ready | 0 | zh | qa, reasoning |
| 12 | `VLyb/OpenThoughts-ReasonFluxPRM-distill` | 0.684 | 94.4 | A | ready | 0 | — | — |

**Receipts (verbatim from `exp_01_summary.json`):**
- n_search_queries = 7; n_org_listings = 4; n_candidates_pool = 253; n_audited = 12; n_audited_ok = 12; n_audit_failed = 0
- n_passing_score80_0crit = **5**; pass_rate = **0.4167**
- mean_audit_score = **45.3383**; audit_score_ci = {n: 12, mean: 45.3383, std: 48.111, ci_low: 18.9417, ci_high: 71.4875}
- paired_n = 12; paired_mean_diff_audit_minus_search = **+44.6358**; paired_permutation_p = **0.032**
- license_class_distribution = {permissive: 12}; language_coverage = {en: 7, ca: 1, es: 1, eu: 1, gl: 1, zh: 1}
- h1 = {candidates_ge_12: true, passing_ge_8: false, verdict: "FAIL"}

**Interpretation.** The paired difference +44.6358 is a raw arithmetic gap between an audit score on a 0–100 scale and a vector-search score on a 0–1 scale; it is **not** a common-scale quality gap and is not interpreted as one. The permutation p=0.032 tests the paired difference, not a meaningful common-scale effect. The audit-score CI used for the headline is the Exp 1 interval [18.9417, 71.4875]; Exp 2’s separate `score_ci95` [18.7048, 70.8115] is reported in §4.2 and is not substituted.

**Missing-data rule.** Four of 12 audited candidates have empty `languages` (rows 1, 4, 5, 12) and nine have empty `shapes` (rows 1, 2, 3, 4, 6, 7, 8, 10, 12). These are treated as missing data, not as evidence of absence.

**Verdict-counting rule.** Rows 4 and 7 carry verdict `"error"` with `audit_error=null` and `n_audit_failed=0`; `"error"` is a verdict label, not an audit failure. The counting rule is: n_audited = 12, n_audited_ok = 12, n_audit_failed = 0; both `"error"` rows remain counted as audited-ok because no audit error is recorded.

### Experiment 2 — Cleaning, Re-audit & Gate (n = 12)

**Receipts (verbatim from `exp_02_summary.json`):**
- n_candidates = 253; n_top12 = 12; n_audited_ok = 12; n_audit_errors = 0
- score_mean = **45.3383**; score_ci95 = **[18.7048, 70.8115]** (separate estimate; see §4.1)
- rows_mean = **365255.0**; grade_distribution = {F: 6, A: 5, D: 1}; license_class_distribution = {permissive: 12}
- source_comparison = {search_n: 12, org_n: 0, search_mean: 45.3383, org_mean: null, diff_search_minus_org: null, permutation_p_value: null}
- top_issues (each count 1): safety/unresolved_placeholders (2/100 rows, 2.0%); dedup/exact_duplicates (149/150 rows, 99.3%); heuristics/very_short_examples (150/150 rows below 30 words, 100.0%); diversity/low_lexical_diversity (mattr-50 0.000); schema/invalid_or_empty_fields (150/150 rows missing required content, 100.0%); diversity/low_bigram_diversity (distinct-2 ratio 0.000); heuristics/excessive_symbols (52/100 rows, 52.0%); heuristics/incompressible_noise (7/100 rows, 7.0%); heuristics/excessive_symbols (53/100 rows, 53.0%); safety/unresolved_placeholders (8/100 rows, 8.0%)
- top_critical_flags = []; audit_errors = []

**Org-vs-search comparison.** With search_n=12 and org_n=0, no org mean, no diff, and no permutation p-value exist (all null); **no test is possible** with org_n=0, and the comparison is reported descriptively only. The 5 passing candidates are `Yxanul/yxanul-instruct-small`, `jepetolee/Polaris-12K-RLVR`, `BSC-LT/ALIA-2606-SFT`, `czuo03/bazi-reasoning-300`, and `VLyb/OpenThoughts-ReasonFluxPRM-distill`. Of these, only `BSC-LT/ALIA-2606-SFT` is European-language-bearing (ca/en/es/eu/gl); `czuo03/bazi-reasoning-300` is zh, `jepetolee/Polaris-12K-RLVR` is en, and `Yxanul/yxanul-instruct-small` and `VLyb/OpenThoughts-ReasonFluxPRM-distill` have missing languages. Thus 4 of 5 passing candidates are not European-language-bearing, which undercuts a “European post-training” framing for the passing set.

### Experiment 3 — dtype Ablation (sft vs. rlvr)

**Receipts (verbatim from `exp_03_ablation_summary.json`):**
- candidates = 12; dtypes = ["sft", "rlvr"]; n_records = 24; n_errors = 0
- per_dtype.sft = {mean: 56.2675, ci_lo: 32.4596, ci_hi: 77.5794, n: 12}
- per_dtype.rlvr = {mean: 0.0, ci_lo: 0.0, ci_hi: 0.0, n: 12}
- paired_diff_rlvr_minus_sft = {mean: -56.2675, n: 12, permutation_p: 0.008}

**Under-specification and non-causal reading.** The JSON reports 12 candidates but 24 records (12 per dtype); it does **not** document the per-candidate dtype assignment rule or per-candidate dtype labels, and the Exp 1 table has no dtype field. The rlvr group is degenerate (mean 0.0, CI [0.0, 0.0]) and is consistent with a constant-zero group or a classification artifact, not a demonstrated effect. The paired difference −56.2675 (p=0.008) is therefore reported descriptively only; it is **not** interpreted as a causal sft-vs-rlvr quality effect.

## 5. Hypotheses & Gate Outcome

- **H1** (discovery/audit scale): ≥12 audited candidates and ≥8 passing the gate. `candidates_ge_12=true`, `passing_ge_8=false` → **FAIL** (5/12 passing).
- **H2** (assembly): a publishable assembly is produced. **Not met** — no assembly was performed.
- **H3** (publish): datasets are published to the target repos. **Not met** — no publish was performed; 0 rows published.

Gate criteria: audit score ≥ 80 **and** 0 critical flags. All 5 A-grade candidates (`Yxanul/yxanul-instruct-small` 99.69, `jepetolee/Polaris-12K-RLVR` 93.39, `BSC-LT/ALIA-2606-SFT` 94.63, `czuo03/bazi-reasoning-300` 96.6, `VLyb/OpenThoughts-ReasonFluxPRM-distill` 94.4) have 0 critical flags, so the gate failure is purely the count (5 < 8), not flags. The non-passing set is 6 F-grade (score 0.0) and 1 D-grade (`wflying/code-rlvr-15k`, 65.35).

## 6. Limitations & Reproducibility

No seed is recorded in the JSONs; n_boot=2000 is stated but not verified against the summaries. The dedup arithmetic (275 raw = 140 search + 135 org; 275 − 22 = 253) is shown but the dedup script/log is not included. The audit is rule/embedding-based with 0 LLM calls; no proxy readiness probe was run; no Mistral endpoint is available. All results are observational; no intervention is performed, so no causal claim is made.

## 7. Conclusion

Iteration 11 yields a permissive, audited pool of 253 candidates with 12 audited, 5 passing the ≥80/0-critical-flag gate, and zero org-sourced audited candidates. The headline “audit exceeds search” gap is a scale-mismatched arithmetic difference, not a common-scale quality claim; the dtype ablation is under-specified and degenerate on the rlvr side; and H1/H2/H3 are not met. The reportable result is a negative/descriptive one: European-language-bearing, gate-passing candidates are scarce (1 of 5 passing), and the pipeline currently produces no publishable dataset.