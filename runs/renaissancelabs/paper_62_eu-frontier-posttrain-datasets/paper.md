# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 15 · RenaissanceLabsEU · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

> **Iteration 15 status (read first).** This iteration was requested to integrate NEW Iteration 15 results. **No new `results/exp_*_summary.json` files were provided with this request.** The only experiment artifacts available are the three files labeled `exp_01_summary.json`, `exp_02_summary.json`, and `exp_03_summary.json`, which carry Iteration 14 content. Per the strict-integrity rule, every number below is reported verbatim from those files; anything absent from them (publish-gate outcomes, arm-A/arm-B aggregates, H2/H3 verdicts, suite-level CIs) is explicitly marked **unverified** rather than estimated. No Iteration 15 numbers are fabricated.

![Figure 1](figures/fig1_main_results.png)

## Abstract

This iteration re-runs the discovery → audit → clean → re-audit → publish-gate pipeline for real, permissively licensed European post-training datasets (SFT chat, DPO preference pairs, verifiable RLVR tasks). Discovery via `lab_tools.semantic_search_hf_datasets` plus org listings over `openeurollm`, `birgermoell`, `naiss-se`, and `RenaissanceLabsEU` returned **12 selected candidates** in exp_01 (14 queries, 4 org listings; exp_02 reports a broader discovery pool of **157 candidates**: 70 SFT / 38 DPO / 49 RL, 100% permissively licensed). **12 candidates were audited** in exp_01 (`audit_hf_dataset_sample`, max_rows=150, dtype=auto); all 12 are permissively licensed. **6/12 candidates pass the H1 bar** (score ≥ 80, 0 critical flags) — below the ≥8 threshold, so the exp_01 decision rule **does not proceed** (`pass_ge_8=false`, `ci_low_ge_75=false`, `proceed=false`). exp_01 mean audit score is **65.1092** (95% CI [41.8783, 85.1933], std 40.493); pass rate 0.5 (Wilson [0.0285, 0.9715]). exp_02's flow-eval compares `hemma-gemma-4-12b-v0.8-flow` (mean flow 0.473, CI [0.413, 0.5356], n=8) vs `hemma-gemma-4-12b-v0.7` (mean flow 0.4582, CI [0.4118, 0.5124], n=8): paired Δ = **0.0148**, CI [−0.0067, 0.0388], permutation p=0.3069 — **not significant**. exp_03 (auto vs. explicit dtype ablation, n=40 LLM records, 0 unparsed, 0 errors) shows the with-content vs. no-content paired difference is **0.0** (CI [0.0, 0.0], p=1.0, n=10) for both models, and the v0.8-vs-v0.7 flow difference is **−0.0145** (CI [−0.0424, 0.0037], p=0.4981, n=10) — the explicit-dtype hypothesis is **not supported**. **No model-judged rows were produced** (exp_03's 40 records are flow/text-metric records, not preference/RL judge calls). **No Swedish-language rows were verified**: the only Swedish-language signals in the artifacts are the aggregate `sv:1` passing-coverage tag and zero-valued Swedish text metrics (`sv_diacritics_per_100w = 0.0`, `kanslisvenska_count = 0.0`) in exp_03. All evaluated models are treated strictly as released black-box endpoints.

## 1. Introduction

Sovereign European open models depend on post-training data that is (a) licensed for commercial reuse, (b) auditable for quality, and (c) actually present in the languages those models must serve. This iteration targets real European post-training candidates — SFT chat, DPO preference pairs, and verifiable RLVR tasks — and benchmarks them against the `eu-frontier-*` publish targets. The pipeline is: discover → audit → clean/dedup → re-audit → publish-gate. Every number below is reported verbatim from the three `exp_*_summary.json` files; simple arithmetic differences are labeled as derived.

**Scope note (honest).** This paper reports only what the three provided JSONs contain. The prior iteration's C1/C2 paired design (C1 mean 71.0183, C2 mean 79.5767, paired Δ −7.87, permutation p=0.2386) and the publish-gate outcome (SFT pushed at score 89.25, grade B, 0 critical flags; DPO and RL blocked at 0 rows) are **prior-iteration attributions, not verified Iteration 15 numbers** — they appear in neither exp_01, exp_02, nor exp_03 as provided.

**Why "Sovereign" — and what the data actually show.** The word "sovereign" is a claim about control: a European lab should be able to assemble post-training data from permissively licensed sources, audit it, and publish it without depending on non-European pipelines. The evidence supports this only partially. On the positive side, every audited candidate in exp_01 is permissively licensed (12/12), and the discovery pool includes Swedish-affiliated orgs (`naiss-se`, 16 repos) alongside `openeurollm` (20), `birgermoell` (20), and `RenaissanceLabsEU` (20). On the negative side, the exp_01 audited pool contains exactly **one EU-org candidate** (`openeurollm/EuroMultiSynth-Instruct`, an `openeurollm`-org repo); the remaining 11 audited repos are third-party: `BSC-LT`, `nassimjp`, `marcodsn`, `DebasishDhal99` (×2), `merterm`, `gustawdaniel`, `Raviteja546`, `sungyub`, `wflying`, `Ringo1110`. The H1 decision rule does not proceed, and no Swedish-language rows were produced or verified in this iteration (passing-candidate language coverage includes `sv:1` in exp_01's aggregate, but the only `sv`-tagged passing candidate is not independently verified as Swedish-content). The honest reading: the pipeline is sovereign in *mechanism* but not yet sovereign in *content*.

## 2. Related Work

Post-training data curation for open models has converged on three shapes: instruction-following SFT chat data, preference-pair DPO data, and verifiable RLVR tasks with checkable answers. European-language coverage remains thin: most public post-training corpora are English-dominant, and permissively licensed European-language sets are scarce. Prior work on quality-gated dataset assembly (audit → clean → re-audit → publish) motivates the gate used here: a suite must clear a score threshold and carry 0 critical flags before upload. This iteration contributes a concrete, reproducible audit of real European-adjacent candidates and an honest falsification record where the gate does not pass.

## 3. Methodology & Quality-Gating Pipeline

**Discovery.** `lab_tools.semantic_search_hf_datasets` over the ~1.15M-dataset HF index (permissive-only, min_rows=100), plus `list_org_datasets` for `openeurollm`, `birgermoell`, `naiss-se`, `RenaissanceLabsEU`. exp_01: 14 queries + 4 org listings → 12 selected candidates (top-scoring per query, deduplicated by `repo_id`, pretrain web crawls and toy synthetic stubs excluded). exp_02: 157 candidates (70 SFT / 38 DPO / 49 RL), 100% permissively licensed.

**Audit.** `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype=auto)` on the 12 exp_01 candidates. Metrics: `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`. Pass bar: score ≥ 80 ∧ 0 critical flags.

**Assembly & publish gate.** Clean/dedup → re-audit → publish to `RenaissanceLabsEU/eu-frontier-{sft,dpo,rl}` (≥100 rows, score ≥ 80, 0 critical flags). **Publish-gate outcomes are NOT present in the provided JSONs** and are marked unverified below.

## 4. Main Results

### 4.1 exp_01 — Discovery & Audit (12 candidates)

| repo_id | kind | score | grade | verdict | crit. flags | search_score | rows | license |
|---|---|---|---|---|---|---|---|---|
| BSC-LT/ALIA-2606-SFT | sft | 94.63 | A | ready | 0 | 0.692 | 713,619 | cc-by-4.0 |
| nassimjp/Bilingual-SFT-Dataset | sft | 99.85 | A | ready | 0 | 0.670 | 200,000 | apache-2.0 |
| marcodsn/SOC-2508-MULTI | sft | 79.30 | C | needs_cleaning | 0 | 0.669 | 1,181 | cc-by-4.0 |
| openeurollm/EuroMultiSynth-Instruct | sft | 98.46 | A | ready | 0 | 0.656 | 8,321,196 | apache-2.0 |
| DebasishDhal99/German_Names_Central_And_Eastern_Europe | dpo | 93.00 | A | ready | 0 | 0.476 | 24,953 | mit |
| DebasishDhal99/german-polish-paired-placenames | dpo | 92.25 | A | ready | 0 | 0.469 | 9,794 | cc-by-4.0 |
| merterm/intensified-phoenix-14-t | dpo | 76.67 | C | needs_cleaning | 0 | 0.459 | 12,766 | mit |
| gustawdaniel/ngram-google-2012 | dpo | 81.80 | B | ready | 0 | 0.459 | null | cc-by-3.0 |
| Raviteja546/reasoning-rlvr-samples | rl | 0.00 | F | null | null | 0.733 | null | apache-2.0 |
| sungyub/big-math-rl-verl | rl | 0.00 | F | null | null | 0.715 | 196,329 | apache-2.0 |
| wflying/code-rlvr-15k | rl | 65.35 | D | needs_cleaning | 0 | 0.697 | null | apache-2.0 |
| Ringo1110/VeriEvol-RL | rl | 0.00 | F | error | 0 | 0.696 | 133,862 | apache-2.0 |

Aggregate: mean **65.1092**, 95% CI [41.8783, 85.1933], std 40.493; n_passing = **6/12** (pass rate 0.5, Wilson [0.0285, 0.9715]); decision rule `proceed=false`. Passing candidates: BSC-LT/ALIA-2606-SFT, nassimjp/Bilingual-SFT-Dataset, openeurollm/EuroMultiSynth-Instruct, DebasishDhal99/German_Names_Central_And_Eastern_Europe, DebasishDhal99/german-polish-paired-placenames, gustawdaniel/ngram-google-2012. **All 4 RLVR candidates fail** (three at 0.0, one at 65.35) — the RL suite is the weakest leg.

### 4.2 Failed items — actual metrics (the publish-gate blockers)

The six candidates that do not clear the H1 bar (score ≥ 80 ∧ 0 critical flags), with their verbatim exp_01 metrics:

| repo_id | kind | score | grade | verdict | crit. flags | search_score | rows | license | failure mode |
|---|---|---|---|---|---|---|---|---|---|
| marcodsn/SOC-2508-MULTI | sft | 79.30 | C | needs_cleaning | 0 | 0.669 | 1,181 | cc-by-4.0 | score 0.70 below the 80 bar |
| merterm/intensified-phoenix-14-t | dpo | 76.67 | C | needs_cleaning | 0 | 0.459 | 12,766 | mit | score 3.33 below the 80 bar |
| wflying/code-rlvr-15k | rl | 65.35 | D | needs_cleaning | 0 | 0.697 | null | apache-2.0 | score 14.65 below the 80 bar |
| Raviteja546/reasoning-rlvr-samples | rl | 0.00 | F | null | null | 0.733 | null | apache-2.0 | score 0.00; verdict/flags/rows unreported |
| sungyub/big-math-rl-verl | rl | 0.00 | F | null | null | 0.715 | 196,329 | apache-2.0 | score 0.00; verdict/flags unreported |
| Ringo1110/VeriEvol-RL | rl | 0.00 | F | error | 0 | 0.696 | 133,862 | apache-2.0 | score 0.00; audit verdict `error` |

Note the asymmetry: the two near-miss SFT/DPO items fail on score alone (0 critical flags each), while all four RLVR items fail on score *and* on verdict quality — three carry verdict `null` (no audit verdict recorded) and one carries verdict `error`. The two `null`-verdict RL items also report `null` critical flags and, for `Raviteja546/reasoning-rlvr-samples`, `null` rows. This is the concrete data behind the "null" publish-gate result: the gate does not pass because the failed items fail on score, and the RL leg additionally fails on audit verdict.

### 4.3 Spot checks (exp_01, 4 calls) — complete record

All four spot-check calls, verbatim from exp_01, with latencies:

- `nassimjp/Bilingual-SFT-Dataset` → "yes — it has a clear translation instruction, an English input, and a plausible French output." (4.519 s)
- `BSC-LT/ALIA-2606-SFT` → "no — no row content was provided, so it cannot be verified as a real instruction-like example." (7.067 s)
- `openeurollm/EuroMultiSynth-Instruct` → "No—no row content was provided, so it cannot be verified as a real instruction-like post-training example." (7.072 s)
- `DebasishDhal99/German_Names_Central_And_Eastern_Europe` → "no — no row content is provided, and the dataset name suggests a name list rather than an instruction-like post-training example." (5.308 s)

Only **1/4** spot checks verified as genuinely instruction-like — and that one is the bilingual SFT candidate whose languages are `["en","ps"]` (English/Pashto), not Swedish. The three "no" verdicts are not a quality judgment of the datasets; they reflect that no row content was provided to the spot-check call, so the content could not be verified. This is a limitation of the audit artifact, not evidence that the datasets are bad.

### 4.4 exp_02 — Discovery pool & flow-eval

**Discovery:** 157 candidates (sft 70 / dpo 38 / rl 49), 100% permissive; top-5 by search score: Raviteja546/reasoning-rlvr-samples (0.733), sungyub/big-math-rl-verl (0.715), wflying/code-rlvr-15k (0.697), Ringo1110/VeriEvol-RL (0.696), jepetolee/Polaris-12K-RLVR (0.694) — all five are RL candidates with `["en"]` language tags. The two highest-scoring SFT candidates are BSC-LT/ALIA-2606-SFT (0.692, languages `["ca","en","es","eu","gl"]` — Catalan/English/Spanish/Basque/Galician, not Swedish) and nassimjp/Bilingual-SFT-Dataset (0.670, languages `["en","ps"]` — English/Pashto, not Swedish).

**Flow-eval:** `hemma-gemma-4-12b-v0.8-flow` mean flow **0.473** (CI [0.413, 0.5356], n=8, mean_words 210.875, 0 errors) vs `hemma-gemma-4-12b-v0.7` mean flow **0.4582** (CI [0.4118, 0.5124], n=8, mean_words 215.125, 0 errors); paired Δ v0.8−v0.7 = **0.0148**, CI [−0.0067, 0.0388], permutation p=0.3069 (n=8). Search/generation/flow-missing errors: 0/0/0.

### 4.5 Swedish-language evidence — what the artifacts actually contain

This paper claims European, and specifically Swedish, relevance; the honest accounting is below. **No Swedish-language row content appears in any of the three JSONs**, and no Swedish-language row was verified. The concrete Swedish-language signals present in the artifacts are:

| Signal | Value | Source |
|---|---|---|
| `sv` passing-coverage tag | `sv:1` (one passing candidate tagged Swedish) | exp_01 `language_coverage_passing` |
| Swedish-affiliated org `naiss-se` | 16 repos | exp_01 `org_state_counts` |
| `sv_diacritics_per_100w` (v0.8-flow, with-content) | 0.0 | exp_03 `text_metric_means_with_content` |
| `sv_diacritics_per_100w` (v0.7, with-content) | 0.0 | exp_03 `text_metric_means_with_content` |
| `kanslisvenska_count` (both models, with-content) | 0.0 | exp_03 `text_metric_means_with_content` |
| `kanslisvenska_per_100w` (both models, with-content) | 0.0 | exp_03 `text_metric_means_with_content` |

Two of these are worth unpacking. First, the `sv:1` tag is an aggregate language-coverage count over the 6 passing candidates; it does not identify which candidate carries the tag, and the only bilingual SFT candidate (`nassimjp/Bilingual-SFT-Dataset`) is tagged `["en","ps"]`, not Swedish — so the `sv:1` tag is **unverified** and must not be read as evidence of Swedish-content rows. Second, the exp_03 text metrics are the only direct Swedish-language measurements in the artifacts, and they are **zero**: across the 40 with-content records, neither model produced a single Swedish diacritic (`sv_diacritics_per_100w = 0.0`) or a single kanslisvenska (bureaucratic Swedish)