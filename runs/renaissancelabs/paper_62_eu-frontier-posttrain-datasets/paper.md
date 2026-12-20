# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 17 · RenaissanceLabsEU · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

> **Iteration 17 status (read first).** The current `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json` supersede the iteration-16 excerpt. Every number below is reported **verbatim** from those three files; nothing is estimated. Iteration 17 is a **largely negative/blocked** iteration: H1 is not supported (2/8 audited candidates pass), the SFT suite holds only **5 rows** (below the ≥100-row gate), the DPO and RL suites hold **0 rows**, no publish gate was run, and the RL-format ablation has **0 prompts**. Iteration-16 numbers (e.g., 168 candidates, mean 42.1425, SFT 200 rows @ 94.92) are **not re-verified** in this iteration and are retained only in the Revision & Iteration Log.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 (embedded): main results overview. No underlying data file or caption for this figure was provided with the artifacts; the figure is not independently verifiable from the three JSON summaries. All quantitative content in this paper is reported verbatim from the JSONs.*

## Abstract

This iteration re-runs the discovery → audit → clean → re-audit → publish-gate pipeline for permissively licensed European post-training datasets (SFT chat, DPO preference pairs, verifiable RLVR tasks). Discovery via `lab_tools.semantic_search_hf_datasets` (12 queries, `open_only=True, permissive_only=True, min_rows=100`) returned **245 unique candidates** (exp_01); **8 candidates were audited** (`audit_hf_dataset_sample`, 0 audit failures), of which only **2 passed** (score ≥ 80, 0 critical flags) — a **25.0% pass rate** (Wilson 95% CI [7.2%, 59.0%]; Clopper–Pearson 95% CI [3.1%, 64.3%], derived from 2/8). Audit scores: mean **32.4587** (95% CI [8.1687, 64.285], n=8, std 45.8803); all 8 audited candidates are permissively licensed; language coverage is `en:5, ca:1, es:1, eu:1, gl:1`. The EU-vs-English H3 test (n_eu=1, n_en_only=4) gives eu_mean **94.63** vs en_only_mean **16.3375** (mean diff **78.2925**) but permutation p = **0.2026** (n_perm=5000, seed=0) — **not significant**. Assembly (exp_02, model `hemma-gemma-4-12b-v0.8-flow`, seed 17, llm_calls: audits=8, generations=5) considered **200** candidates (of the 245 discovered; the exact filtering rule is not recorded in the JSONs) and produced an SFT suite of **5 rows** (semantic-flow mean 0.4542, 95% CI [0.4001, 0.5077]) from sources `BSC-LT/ALIA-2606-SFT` and `Yxanul/yxanul-instruct-small`, and **0 rows each for DPO and RL** (`pairwise_diffs: []`). The RL-format ablation (exp_03, model `naiss-se/hemma-gemma-4-12b-v0.8-flow`, seed 17, llm_calls: 0) has **0 prompts** and **0 candidates found**, so its plain-vs-boxed comparison is untestable. No publish gate was run. The core experimental claims of this iteration are therefore **not verified**; this paper reports the negative result honestly rather than papering over it.

## 1. Introduction

Sovereign European open models need post-training data that is (a) permissively licensed, (b) European-language-aware, and (c) verifiable. This paper tracks a three-suite pipeline — SFT chat, DPO preference pairs, and RL verifiable-reward tasks — targeting the repos `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, and `RenaissanceLabsEU/eu-frontier-rl`. The Swedish context is central to the motivation: a Swedish-language post-training suite should exhibit Swedish-specific text properties (diacritics, readability, bureaucratic-register markers) rather than English-bleeding text. Iteration 17 tests whether the pipeline can produce such a suite. The honest headline: it cannot yet. The suite is 5 rows, DPO and RL are empty, and the RL-format ablation has no prompts. This paper documents exactly what was found, what was not found, and why.

## 2. Method

**Discovery (exp_01).** `lab_tools.semantic_search_hf_datasets` was run with 12 queries under `open_only=True, permissive_only=True, min_rows=100`, yielding 245 unique candidates. 8 candidates were audited with `audit_hf_dataset_sample` (0 audit failures). A candidate passes if its audit score is ≥ 80 with 0 critical flags.

**Assembly (exp_02).** Model `hemma-gemma-4-12b-v0.8-flow`, seed 17, llm_calls: audits=8, generations=5. 200 candidates were considered (of the 245 discovered; the exact filtering rule is not recorded in the JSONs). The SFT suite was assembled from the audited pool; DPO and RL suites were assembled from the same pool.

**RL-format ablation (exp_03).** Model `naiss-se/hemma-gemma-4-12b-v0.8-flow`, seed 17, llm_calls: 0. The ablation tests whether an explicit `\boxed{}` answer-format instruction improves verifiable exact-match accuracy, comparing a "plain" condition against a "boxed" condition.

**H3 test.** An unpaired two-sample permutation test (n_perm=5000, seed=0) compares audit scores of EU-language candidates (n_eu=1) against English-only candidates (n_en_only=4).

## 3. Results

### 3.1 Discovery and audit (exp_01)

12 queries → **245 unique candidates** → **8 audited** (0 failures) → **2 passed** (25.0% pass rate; Wilson 95% CI [7.2%, 59.0%]; Clopper–Pearson 95% CI [3.1%, 64.3%]). Audit scores: mean **32.4587**, std **45.8803**, 95% CI [8.1687, 64.285] (n=8). All 8 audited candidates are permissively licensed (license_class_distribution: `permissive: 8`). Language coverage across the 8 audited candidates: `en:5, ca:1, es:1, eu:1, gl:1` — note the absence of any Swedish (`sv`) candidate. The 8 audited candidate IDs are: `AmanPriyanshu/rlvr-guru-raw-data-extended`, `BSC-LT/ALIA-2606-SFT`, `RV-CodeBase/dataset`, `Raviteja546/reasoning-rlvr-samples`, `Yxanul/yxanul-instruct-small`, `jaival17/MATH`, `sungyub/big-math-rl-verl`, `wflying/code-rlvr-15k`. The JSONs do **not** record which 2 of the 8 passed.

### 3.2 H3: EU vs English audit scores

The EU-vs-English comparison gives eu_mean **94.63** (n_eu=1) vs en_only_mean **16.3375** (n_en_only=4), mean diff **78.2925**, but permutation p = **0.2026** (n_perm=5000, seed=0). With n_eu=1,