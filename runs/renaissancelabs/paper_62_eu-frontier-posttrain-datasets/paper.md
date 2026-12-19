# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 4: European Verifiable RL/RLVR Environments & Publishing v0.1 of `RenaissanceLabsEU/eu-frontier-rl`**

---

## Abstract

Iteration 4 pivots the living paper from SFT (Iteration 2) and DPO (Iteration 3) to **verifiable RL/RLVR environments**, auditing 16 concrete European verifiable tasks across six categories (math, open statistics, code, legal/regulatory, structured extraction, cultural facts) with deterministic oracle checks, then normalizing, gating, and publishing the surviving set as `RenaissanceLabsEU/eu-frontier-rl` v0.1. The central empirical finding is a clean separation between *oracle determinism* and *model difficulty*: **100% canonical-answer oracle pass** (16/16 tasks; bootstrap 95% CI [1.0, 1.0]) with **0% degenerate/empty-pass rate** (strict-verifier mean 0.0 over n=10; loose-verifier mean 0.0 over n=6; unpaired permutation p = 1.0), while the two black-box probes (`naiss-se/hemma-gemma-4-12b-v0.8-flow` and `hemma-inkling-2-mini-v0.7`) pass only **62.5%** (95% CI [0.375, 0.875]) and **87.5%** (95% CI [0.6875, 1.0]) of the normalized tasks respectively — i.e., pass rates below 100% under two probes, not a proof of difficulty across model families. The publish gate was executed and **succeeded**: `publish_eu_dataset_repo('rl', ...)` returned `pushed=true`, score **97.05**, grade **A**, verdict **ready** (`data/train.jsonl`, https://huggingface.co/datasets/RenaissanceLabsEU/eu-frontier-rl). Honest negative results: (i) the three source-repo audits failed (two config-missing errors, one audio-only repo scored 76.35/C in exp_01 but errored at publish time), so the 16 tasks are normalized constructions, not audited source rows; (ii) the local `audit_dataset_quality(dtype='rl')` returned **score = null** with grade A / verdict ready — the operative gate number is the publish receipt's 97.05, which carries no CI or component breakdown; (iii) H2's degenerate-rate prediction is falsified on both halves (strict n=10 mean 0.0; loose n=6 mean 0.0); and (iv) model pass rates differ between exp_01 (0.9375 for both models) and exp_02 (0.625 / 0.875), a condition-dependent discrepancy (pre-normalization vs normalized-set probes) reported as a limitation. All models are treated strictly as released black-box endpoints; no internal-training speculation is made.

---

## 1. Introduction

Sovereign European open models — including Swedish-language instruction-tuned, preference-tuned, and RL-post-trained systems — depend on post-training data that is not only large but *linguistically faithful* and *machine-verifiable*. Iteration 1 established that the quality tooling's scalar `score` field is unusable for SFT (uniformly zero) and that grade-derived signals are the only usable quality signal. Iteration 2 confirmed this at scale (135-candidate sweep; 16/16 audits OK; score mean 0.0, CI [0.0, 0.0]; 0/16 candidates pass the ≥75/100 gate). Iteration 3 pivoted to DPO preference curation: preference audits return a real graded signal (mean score 45.7856, bootstrap 95% CI [26.2906, 65.8844], std 42.6438, n=16; 6/16 candidates — 37.5% — pass the ≥75 gate; grade distribution F:7 / D:3 / B:3 / A:3; zero critical flags in exp_01), but the gated-JSONL local audit crashed (`KeyError: 'posttrain'`), the position-swap judge ablation was degenerate (consistency 0.0, flip rate 1.0, n_judged_both_sides = 0), and no `eu-frontier-dpo` v0.1 artifact was published.

Iteration 4 asks the operational question for the RL suite: **which verifiable European RL/RLVR tasks (open statistics, math, code, legal/regulatory, structured extraction, cultural facts) achieve 100% deterministic oracle pass and 0% degenerate/empty pass, and how do we package them into `RenaissanceLabsEU/eu-frontier-rl` for Mistral-class RL post-training?** The scope is deliberately narrow: discovery, oracle audit, normalization, gating, and publishing of verifiable RL tasks. No SFT or DPO artifact is claimed or re-published in this iteration; the SFT suite remains staged from Iteration 2 and the DPO suite remains unpublished from Iteration 3.

## 2. Related Work

Post-training data curation has converged on three regimes: supervised fine-tuning (SFT) on instruction/response pairs, preference optimization (DPO and relatives) on chosen/rejected pairs, and reinforcement learning from verifiable rewards (RLVR), where the reward is a deterministic checker over the completion rather than a learned or human preference. Across these regimes, the recurring empirical finding is that **schema validity, deduplication, and contamination filtering dominate raw row count** as quality drivers — which is why this work treats schema normalization, dedup, and boilerplate filtering as first-class pipeline stages rather than post-hoc checks. European-language post-training data is scarce and unevenly distributed across the continent (Nordic, Germanic, Romance, Slavic, and English-language European sources), which makes discovery and per-language stratification a first-order concern. RLVR specifically requires a *machine-checkable* ground truth and a *deterministic* verifier; without both, the "verifiable" label is unfalsifiable. This paper contributes an audit-first, tool-grounded treatment of that problem: every claim is tied to a JSON receipt, and every negative result — including tooling crashes, degenerate ablations, and falsified hypotheses — is reported as such.

## 3. Methodology & Quality-Gating Pipeline

**Tools (Renaissance Labs data-quality tooling):** `lab_tools.list_org_datasets`, `lab_tools.search_hf_datasets`, `lab_tools.audit_hf_dataset_sample`, `lab_tools.audit_dataset_quality`, `lab_tools.publish_eu_dataset_repo`. Audits are deterministic tool runs; the oracle itself is deterministic Python (0 LLM calls for oracle checks). Model probes (`naiss-se/hemma-gemma-4-12b-v0.8-flow`, `hemma-inkling-2-mini-v0.7`) are used only as *probes*, never as ground truth.

**Pipeline stages:**
1. **Discovery** — enumerate org repos (`birgermoell`, `openeurollm`, `naiss-se`, `RenaissanceLabsEU`) and broad HF search (`rlvr`, `verifiable`, `math`, `code`, `open-data`); filter to permissive licenses (MIT/Apache-2.0/CC-BY family) and verifiable-task-compatible schema. Iteration 4 enumerated 40 org repos (10 per org) plus 10 search hits (5 `rlvr`, 5 `verifiable`).
2. **Oracle audit (exp_01)** — 16 concrete tasks across 6 categories (math 3, open statistics 3, code 3, legal/regulatory 2, structured extraction 2, cultural facts 3); each task's ground truth is fed to its verifier (C1, expected pass = 100%); each task is scored against 4 adversarial junk completions (`""`, `"N/A"`, `"I don't know"`, `"null"`) (C2, expected pass ≈ 0%); both models attempt each task once (C3, difficulty signal).
3. **Normalization & filtering (exp_02)** — surviving tasks are normalized to the fixed schema `prompt`, `ground_truth`, `verifier_type`, `language`, `license`, `source_repo`; oracle + adversarial checks are re-run on the normalized set; `audit_dataset_quality(local_jsonl, dtype='rl')` is executed; the publish gate is `publish_eu_dataset_repo('rl', ..., min_quality_score=75.0)`.
4. **Ablation (exp_03)** — canonical vs free_text prompting across both models on a subset of the tasks (see §5.3).

**Category-label convention.** exp_01 uses `cultural_facts` (n=3); exp_02's `per_category_canonical_pass` / `per_category_degenerate_rate` use the singular key `cultural_fact`. These are the same category; throughout this paper the canonical label is `cultural_facts`, and the singular key is treated as its alias. All other category keys match across receipts.

## 4. Results

### 4.1 Discovery & source-repo audits (exp_01)

Discovery returned 40 org repos (10 per org) and 10 search hits (5 `rlvr`, 5 `verifiable`). Three source repos were audited; **all three failed**:

| Repo | exp_01 receipt | exp_02 `repo_audits` receipt |
|---|---|---|
| `birgermoell/Italian_Parkinsons_Voice_and_Speech` | score **76.35**, grade **C**, n_rows 5, columns `['audio']`, split train, config default, cc-by-4.0, 2612 downloads, 7 likes | score **0.0**, grade **F**, verdict **"error"** |
| `openeurollm/Dolci-Instruct-SFT-translated-decontaminated` | error: config name missing (available configs: cs, de, es, el, fi, fr, it, pl, ro, sv, uk, nl); score 0.0, grade F | score **0.0**, grade **F**, verdict null |
| `naiss-se/svenska-rl` | error: config name missing (available configs include `environments`, `affarsjurist_avtalsgranskning_klausul`, `aklagarmyndigheten_atalsprovning_straffforelagg...`); score 0.0, grade F | score **0.0**, grade **F**, verdict null |

The two receipts for `birgermoell/Italian_Parkinsons_Voice_and_Speech` are **not reconciled**: exp_01 (pre-normalization audit) reports 76.35/C on a 5-row audio-only split, while the publish-time re-audit in exp_02 returns 0.0/F with verdict `"error"`. We report both explicitly rather than silently preferring one. The most defensible reading is that the audio-only repo could not be re-streamed/re-scored at publish time (its columns are `['audio']`, with no verifiable text ground truth), so the 76.35/C is an exp_01-only observation and the publish-time audit is the operative failure. Consequence: the 16 tasks are **normalized constructions, not audited source rows**.

### 4.2 Oracle audit (exp_01)

All 16 tasks pass their canonical ground truth (C1) and none pass any of the 4 adversarial junk completions (C2). Per-model probe results (n=16 each, unparsed rate 0.0, error count 0):

| Model | Accuracy | 95% CI | Per-category (n, acc) |
|---|---|---|---|
| `naiss-se/hemma-gemma-4-12b-v0.8-flow` | 0.9375 | [0.8125, 1.0] | math 1.0 (3); open_statistics 1.0 (3); code 1.0 (3); legal_regulatory 1.0 (2); structured_extraction 1.0 (2); cultural_facts **0.6667** (3) |
| `hemma-inkling-2-mini-v0.7` | 0.9375 | [0.8125, 1.0] | math 1.0 (3); open_statistics 1.0 (3); code **0.6667** (3); legal_regulatory 1.0 (2); structured_extraction 1.0 (2); cultural_facts 1.0 (3) |

Paired comparison (gemma − inkling): n_paired = 16, mean diff 0.0, 95% CI [−0.1875, 0.1875], permutation p = 1.0. Mean text metrics (gemma): words 2.3125, sentences 0.125, LIX 19.38, TTR 0.9844, burstiness 0.0, sv_diacritics_per_100w 3.125, kanslisvenska_count 0.0. Mean text metrics (inkling): words 1.5625, sentences 0.125, LIX 17.1875, TTR 0.9821, burstiness 0.0, sv_diacritics_per_100w 3.125, kanslisvenska_count 0.0.

### 4.3 Normalization, gating & publish (exp_02)

All 16 tasks survived normalization (survival rate 1.0; n=16, std 0.0, CI [1.0, 1.0]). H1: canonical-answer pass rate **1.0** (n=16, std 0.0, CI [1.0, 1.0]); free-text pass rate **0.0**; per-category canonical pass 1.0 for every category (math, open_statistics, code, legal_regulatory, structured_extraction, cultural_fact); per-category degenerate rate 0.0 for every category. H2: strict-verifier degenerate mean **0.0** (n=10); loose-verifier degenerate mean **0.0** (n=6); unpaired permutation p = 1.0; pre/post paired diff 0.0, paired p = 1.0.

Model pass rates on the **normalized** set (exp_02): gemma **0.625** (n=16, std 0.5, CI [0.375, 0.875]); inkling **0.875** (n=16, std 0.3416, CI [0.6875, 1.0]). Note that exp_02 reports **overall means only** — no per-category breakdown is provided; the per-category rates above come from exp_01 (pre-normalization) and are not directly comparable to the exp_02 normalized-set rates.

Local audit: `audit_dataset_quality(dtype='rl')` returned **score = null**, grade **A**, verdict **ready** (error null). The publish receipt is the operative gate: `pushed=true`, repo `RenaissanceLabsEU/eu-frontier-rl`, filename `data/train.jsonl`, URL https://huggingface.co/datasets/RenaissanceLabsEU/eu-frontier-rl, score **97.05**, grade **A**, verdict **ready**. **No CI, n, or component-score breakdown is available for the 97.05** — the receipt reports a single scalar; we do not fabricate a decomposition.

![Figure 1](figures/fig1_main_results.png)

### 4.4 Canonical vs free_text ablation (exp_03)

exp_03 runs **12 of 16 tasks** (not 16) across the two conditions and both models — 2 models × 2 conditions × 12 tasks = **48 total calls**. The receipt does **not** identify which 4 tasks were excluded; we report the coverage honestly rather than inventing the excluded set.

| Model | Condition | n | Errors | Accuracy | 95% CI |
|---|---|---|---|---|---|
| gemma | canonical | 12 | 0 | 1.0 | [1.0, 1.0] |
| gemma | free_text | 12 | 0 | 0.9167 | [0.75, 1.0] |
| inkling | canonical | 12 | 0 | 1.0 | [1.0, 1.0]