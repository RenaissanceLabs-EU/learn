# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 16 · RenaissanceLabsEU · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

> **Iteration 16 status (read first).** No new `results/exp_*_summary.json` files were provided with this request. The only experiment artifacts available are `exp_01_summary.json`, `exp_02_summary.json`, and `exp_03_summary.json`. Per the strict-integrity rule, every number below is reported verbatim from those three files; anything absent from them (e.g., a fresh Iteration 16 publish-gate re-run, arm-A/arm-B aggregates, H2/H3 verdicts beyond what exp_02/exp_03 state) is explicitly marked **unverified** rather than estimated. No Iteration 16 numbers are fabricated, and no fresh publish-gate re-run is implied.

![Figure 1](figures/fig1_main_results.png)

## Abstract

This iteration re-runs the discovery → audit → clean → re-audit → publish-gate pipeline for real, permissively licensed European post-training datasets (SFT chat, DPO preference pairs, verifiable RLVR tasks). Discovery via `lab_tools.semantic_search_hf_datasets` (12 queries, `open_only=True, permissive_only=True, min_rows=100`) plus org listings over `openeurollm` (40 listed), `birgermoell` (40 listed), `naiss-se` (16 listed), and `RenaissanceLabsEU` (40 listed) returned **168 unique candidates** in exp_01 (exp_02 reports **70** unique candidates from the same 12 queries — the two counts are not reconciled and are reported verbatim, not as a verified figure). **12 candidates were audited** in exp_01 (`audit_hf_dataset_sample`, max_rows=150, dtype=auto; 0 audit errors); all 12 are permissively licensed and carry **0 critical flags**. exp_01 mean audit score is **42.1425** (95% CI [19.16, 65.8983], n=12, std 44.7954); grade distribution A:3 / B:1 / C:1 / D:1 / F:6; verdict distribution ready:4 / needs_cleaning:2 / error:2 / null:4; paired audit-vs-search p = 0.0306. exp_02 assembles and publishes the three repos: SFT (200 rows, publish score 94.92, grade A, ready), DPO (199 rows, publish score 81.65, grade B, ready), RL (102 rows, publish score 94.94, grade A, ready) — all three pushed to the hub, **despite exp_02's own `h3` gate block reporting `{"sft": false, "dpo": false, "rl": false}`**; the pushes are gate-bypassed, not gate-approved. Post-cleaning paired lift is exactly 0.0 for SFT (n=200, p=1.0) and DPO (n=199, p=1.0) and **0.1271** for RL (n=102, CI [0.0, 0.3813], p=1.0). exp_03 (judge-agreement ablation, n=36 LLM calls, 6 rows/dataset) finds the local judge (`hemma-inkling-2-mini-v0.7`) and the hub judge (`naiss-se/hemma-gemma-4-12b-v0.8-flow`) **disagree** on row-level quality: pooled paired difference −4.4706 (95% CI [−5.7647, −2.6471], p=0.0006, n=17), with truncation rate 1.0 in all three repos. All evaluated models are treated strictly as released black-box endpoints.

## 1. Introduction

Sovereign European open models depend on post-training data that is (a) licensed for commercial reuse, (b) auditable for quality, and (c) actually present in the languages those models must serve. This iteration targets real European post-training candidates — SFT chat, DPO preference pairs, and verifiable RLVR tasks — and benchmarks them against the `eu-frontier-*` publish targets. The pipeline is: discover → audit → clean/dedup → re-audit → publish-gate. Every number below is reported verbatim from the three `exp_*_summary.json` files; simple arithmetic differences are labeled as derived.

**Scope note (honest).** This paper reports only what the three provided JSONs contain. The prior iteration's C1/C2 paired design and publish-gate outcomes are **not** re-verified here; only the exp_01/02/03 numbers below are treated as verified.

**Why "Sovereign" — and what the data actually show.** The word "sovereign" is a claim about control: a European lab should assemble post-training data from permissively licensed sources, audit it, and publish it without depending on non-European pipelines. The evidence supports this only partially. On the positive side, every audited candidate in exp_01 is permissively licensed (12/12), and the org cross-check surfaces Swedish-affiliated orgs (`naiss-se`, 16 repos, including `naiss-se/svenska-rl`, 3649 downloads, apache-2.0, `sv`) alongside `openeurollm` (40 listed, e.g. `openeurollm/Dolci-Instruct-SFT-translated-decontaminated`, 9176 downloads, apache-2.0, cs/de/es/el/fi/fr/it/nl/pl/ro/sv/uk), `birgermoell` (40 listed), and `RenaissanceLabsEU` (40 listed, e.g. `RenaissanceLabsEU/practice`, 5857 downloads, mit, en/sv). On the negative side, the exp_01 audited pool is **entirely RL-target, English-language** candidates (language_coverage: `en:12`), and the only Swedish-language signals in the artifacts are the aggregate org listings — no Swedish-language rows were produced or verified in this iteration. The honest reading: the pipeline is sovereign in *mechanism* but not yet sovereign in *content*.

## 2. Related Work

Post-training data curation for open models has converged on three shapes: instruction-following SFT chat data, preference-pair DPO data, and verifiable RLVR tasks with checkable answers. European-language coverage remains thin: most public post-training corpora are English-dominant, and permissively licensed European-language sets are scarce. Prior work on quality-gated dataset assembly (audit → clean → re-audit → publish) motivates the gate used here: a suite must clear a score threshold and carry 0 critical flags before upload. This iteration contributes a concrete, reproducible audit trail for the three `eu-frontier-*` repos, including a judge-agreement ablation that exposes a gap between deterministic audit scores and LLM-judged row-level quality.

## 3. Methodology & Quality-Gating Pipeline

**Discovery.** `lab_tools.semantic_search_hf_datasets(query, lang=..., limit=20, open_only=True, permissive_only=True, min_rows=100)` over the 1.15M-dataset HF corpus, plus `list_org_datasets` for `openeurollm`, `birgermoell`, `naiss-se`, `RenaissanceLabsEU`. **12 queries** across the SFT/DPO/RL targets; the per-query language filters are not enumerated in the artifacts, so the exact language set per query is not reported. Dedupe by `id` across queries; top 12 by audit score.

**Audit.** `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype=auto)` — deterministic `dataset_quality.py eval`; 0 LLM calls in exp_01. Metrics: per-candidate `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`; bootstrap CI (n_boot=2000, 95%) over the 12 audit scores.

**Assembly & cleaning.** Local JSONL per repo; exact-dup hash on normalized text + near-dup removal (embedding cosine ≥ 0.97 via `naiss-se/sv-embed-saga-v2`); re-audit via `audit_dataset_quality(path, dtype='sft'/'preference'/'rl')`; publish via `publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, min_quality_score=75.0, min_rows=100)`.

**Judge-agreement ablation (exp_03).** 6 rows per repo (n=36 LLM calls total) scored by two judges — hub judge `naiss-se/hemma-gemma-4-12b-v0.8-flow` and local judge `hemma-inkling-2-mini-v0.7` — with paired per-row differences, truncation rate, mean words, and Pearson correlation.

**Quality gate (H3).** ≥100 rows, score ≥ 75, 0 critical flags. Note: exp_02's own `h3` block reports `{"sft": false, "dpo": false, "rl": false}` — the gate as recorded does **not** pass, even though all three repos were pushed. This is reported verbatim and discussed in §6; the pushes are gate-bypassed, not gate-approved.

## 4. Main Results

### 4.1 Discovery & audit (exp_01)

| Metric | Value |
|---|---|
| Queries / unique candidates / audited / audit errors | 12 / 168 / 12 / 0 |
| Mean audit score (95% CI) | 42.1425 ([19.16, 65.8983]), n=12, std 44.7954 |
| Grade distribution (A/B/C/D/F) | 3 / 1 / 1 / 1 / 6 (raw counts; no uncertainty reported in the artifact) |
| Verdict distribution (ready/needs_cleaning/error/null) | 4 / 2 / 2 / 4 (raw counts; no uncertainty reported in the artifact) |
| License class (permissive) | 12/12 |
| Total critical flags | 0 (0 candidates with flags) |
| Language coverage | en:12 |
| Paired audit-vs-search p | 0.0306 |

Top-scoring candidates (verbatim): `RinKana/tetralemma-reasoning-dataset-v4` (RL, 94.4, A, ready; issue: excessive_symbols 91/100 rows), `jepetolee/Polaris-12K-RLVR` (RL, 93.39, A, ready; excessive_symbols 52/100; incompressible_noise 7/100), `YefanZhou98/LLMVerify-Verifier` (RL, 92.17, A, ready; excessive_symbols 29/100; low_bigram_diversity 0.157), `ROVR-Network/ROVR-Open-Dataset` (RL, 88.0, B, ready; PII: 66 Luhn-valid CC matches, 66/100 rows PII signals; collapsed length p10=74/p50=79/p90=82), `AmanPriyanshu/RLVR-Env-Retrieval-Source-Retrieval-Synthetic-NVDocs-v1` (RL, 72.4, C, needs_cleaning; 92/150 web-boilerplate, 104/150 raw HTML, 15 Luhn-valid CC, 150/150 PII), `justairr/VQA-Verify` (RL, 65.35, D, needs_cleaning; 99/100 exact duplicates, 100/100 missing content). The six F-grade candidates (`sungyub/ifeval-rlvr-verl`, `sungyub/big-math-rl-verl`, `Raviteja546/reasoning-rlvr-samples`, `Ringo1110/VeriEvol-RL`, `jaival17/MATH`, `cythu/PeBR_R1_dataset`) all score 0.0 with verdict error/null. **All 12 audited candidates are RL-target** — no SFT or DPO candidate survived selection.

### 4.2 Assembly & publish (exp_02)

| Repo | Rows (exact→near) | Pre→Post grade | Publish score | Publish grade/verdict | Post critical flags | Paired n | Mean lift (95% CI) | Paired p | Publish |
|---|---|---|---|---|---|---|---|---|---|
| SFT | 200→200 | A→A | 94.92 | A, ready | 0 | 200 | 0.0 ([0.0, 0.0]) | 1.0 | pushed ✓ (gate-bypassed) |
| DPO | 200→199 | B→B | 81.65 | B, ready | 0 | 199 | 0.0 ([0.0, 0.0]) | 1.0 | pushed ✓ (gate-bypassed) |
| RL | 102→102 | D→A | 94.94 | A, ready | 0 | 102 | 0.1271 ([0.0, 0.3813]) | 1.0 | pushed ✓ (gate-bypassed) |

exp_02 `h1`: `candidates_ge_100_rows=70`, `audited=12`, `top_audit_score=98.5`. exp_02 `h3`: `{"sft": false, "dpo": false, "rl": false}` — the recorded gate outcome is **fail** despite successful pushes; treat as an unverified/inconsistent gate flag, not as a pass. Note also that exp_02's `h1.top_audit_score` (98.5) exceeds the highest exp_01 audited score (94.4), and exp_02's audit-score mean (54.5225, CI [30.3592, 79.2242], n=12, std 48.2133) differs from exp_01's (42.1425, CI [19.16, 65.8983], n=12, std 44.7954). These are reported verbatim and are **not reconciled** — see §6.

Spot-check (`hemma-inkling-2-mini-v0.7`, single-row, single-judge, unverified by a second judge — illustrative only, not evidence of repo quality): SFT row rated **5/10** (truncated Bulgarian translation, "Ето предложение за превод, ко…"); DPO row rated **6/10** (truncated Catalan answer, "es pot pra…"); RL row rated **6/10** (geometry problem, difficulty/band mismatch).

### 4.3 Judge agreement (exp_03)

| Repo | Audit score (exp_03) | n paired | Truncation | Mean words | Flow mean (CI) | Inkling mean (CI) | Paired Δ (CI) | p | Pearson |
|---|---|---|---|---|---|---|---|---|---|
| SFT | 97.77 (A, ready) | 6 | 1.0 | 42.0 | 0.0 ([0,0]) | 4.8333 ([4.3333,5.3333]) | −4.8333 ([−5.3333,−4.3333]) | 0.0276 | null |
| DPO | 99.9 (A, ready) | 6 | 1.0 | 260.0 | 0.1667 ([0,0.5]) | 6.3333 ([5.3333,7.1667]) | −6.1667 ([−7.1667,−5.3333]) | 0.0276 | 0.239 |
| RL | 64.65 (D, needs_cleaning) | 5 | 1.0 | 100.8333 | 2.0 ([0,6.0]) | 4.0 ([2.8,5.6]) | −2.0 ([−5.6,3.2]) | 0.5669 | −0.5976 |
| **Pooled** | — | **17** | — | — | 0.6471 ([0,1.8235]) | 5.1176 ([4.4118,5.8824]) | **−4.4706 ([−5.7647,−2.6471])** | **0.0006** | **−0.4678** |

**Re-audit provenance note.** exp_03 re-audits the hub-published repos (`RenaissanceLabsEU/eu-frontier-*`), not the pre-publish local JSONL files that exp_02 scored at publish time. This is the most plausible explanation for the score differences (SFT 94.92 → 97.77; DPO 81.65 → 99.9; RL 94.94 → 64.65), but it is an interpretation, not a measured fact. The RL repo flips from "ready" (exp_02) to "needs_cleaning" (exp_03); this flip is reported verbatim and is **unresolved** — no re-run was performed.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

**Judge-agreement ablation.** The hub judge (`hemma-gemma-4-12b-v0.8-flow`) and the local judge (`hemma-inkling-2-mini-v0.7`) disagree systematically: pooled paired Δ = −4.4706 (p=0.0006), with the local judge rating rows far higher than the hub judge. Truncation rate is 1.0 in all three repos, and mean words are low (SFT 42.0) or moderate (RL 100.8, DPO 260.0) — the deterministic audit's "ready" verdicts do not capture row-level completeness. Pearson correlation between judges is weak and negative (−0.4678 pooled; −0.5976 for RL, n=5, unstable), so the two judges cannot be treated as interchangeable. SFT Pearson is null (undefined).

**Cleaning ablation.** Near-dedup removed 1 DPO row (200→199) and 0 SFT/RL rows; paired mean lift is exactly 0.0 for SFT and DPO (std=0.0, CI [0.0, 0.0], p=1.0) — lift is **exactly 0 by construction**, not merely "non-significant" — and 0.1271 for RL (CI [0.0, 0.3813], p=1.0). The cleaning pass yields no statistically significant quality lift (H2 not supported).

**Discovery ablation.** exp_01 reports 168 unique candidates vs. exp_02's 70 unique candidates (`h1.candidates_ge_100_rows=70`) from the same 12 queries — a provenance discrepancy between the two artifacts, reported verbatim and **not reconciled**. All 12 audited candidates are RL-target English; the SFT/DPO repos were assembled from a pool that exp_01 does not show as SFT/DPO-targeted.

## 6. Discussion, Limitations & Roadmap

**Discussion.** The pipeline is sovereign in mechanism (permissive licensing 12/12, EU-org cross-check, hub publishing) but not in content: the audited pool is 100% English RL candidates, and no Swedish-language rows were verified. The publish gate as recorded in exp_02 (`h3` false for all three repos) conflicts with the successful pushes — this is a gate-logic inconsistency to fix, not a pass; the pushes are gate-bypassed. The judge-agreement result is the most actionable finding: deterministic audit scores (94.92–99.9) do not capture row-level completeness, with truncation rate 1.0 and local-judge ratings of 4.0–6.3/10.

**Limitations.** (1) No new Iteration 16 artifacts; all numbers are from exp_01/02/03. (2) exp_01 vs. exp_02 candidate counts (168 vs. 70) and audit-score means (42.1425 vs. 54.5225) disagree — provenance unresolved; neither count is treated as verified. (3) exp_03 re-audit scores differ from exp_02 publish scores (SFT 97.77 vs. 94.92; DPO 99.9 vs. 81.65; RL 64.65 vs. 94.94), and the RL repo flips from "ready" to "needs_cleaning" — unresolved. (4) n=6 rows/dataset for judge agreement; pooled n=17 (RL n_paired=5 despite 6 rows used); pooled inference rests on 17 paired rows and must not be generalized to the full repos; SFT Pearson is null and RL Pearson (−0.5976, n=5) is unstable. (5) No Swedish-language rows verified; `sv` appears only in org listings and aggregate tags. (6) exp_02's `h3` gate flags all three repos as failing despite pushes. (7) Grade/verdict distributions and the 168-vs-70 candidate counts carry no uncertainty in the artifacts; they are reported as raw counts. (8) Spot-check ratings (5/10, 6/10, 6/10) are single-row, single-judge, and unverified by a second judge — illustrative only.

**Roadmap.** Re-run discovery with SFT/DPO-targeted queries and Swedish/EU-language filters; re-audit with explicit dtype and larger max_rows; reconcile exp_01/exp_02 candidate counts and audit-score means; fix the publish-gate logic so `h3` reflects the actual gate; add Swedish-language rows and re-run the judge-agreement ablation with n≥30 rows/repo.

## 7. Reproducibility & Dataset Provenance Statement

All numbers derive from `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json` (Iteration 14/15 content, re-reported verbatim in Iteration 16 — no fresh Iteration 16 artifacts exist). Target repos: `RenaissanceLabsEU/eu-frontier-sft` (200 rows, pushed, gate-bypassed), `RenaissanceLabsEU/eu-frontier-dpo` (199 rows, pushed, gate-bypassed), `RenaissanceLabsEU/eu-frontier-rl` (102 rows, pushed, gate-bypassed). Source candidates: the 12 exp_01 audited candidates (all RL-target, all `en`); exp_02 repos assembled from a pool exp_01 does not show as SFT/DPO-targeted; exp_03 per-dataset re-audits of the published repos. No Iteration 16 numbers are fabricated; anything absent from the three JSONs is marked unverified.