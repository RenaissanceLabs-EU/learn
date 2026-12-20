# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 14 · RenaissanceLabsEU · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

> **Iteration 14 status (read first).** This iteration reports only what the three provided `results/exp_*_summary.json` files contain. Iteration 14 supersedes the Iteration 13 design: the discovery pool is **283 candidates** (not the 253 reported in the prior iteration), **12 candidates were audited** in exp_01 (not 12 in a C1/C2 design), and the publish gate **pushed the SFT suite** (score 89.25) while **blocking DPO and RL at 0 rows**. Prior-iteration figures (253 candidates; 400 SFT / 210 DPO / 248 RL rows; C1/C2 paired design with C1 mean 71.0183, C2 mean 79.5767, paired Δ −7.87, permutation p=0.2386; SFT score 68.51 / DPO 66.76 / RL 0.0) are retained **only** as clearly-labeled prior-iteration attributions and are **not** presented as verified Iteration 14 numbers. Where a quantity is absent from the JSONs, it is marked unverified rather than estimated.

![Figure 1](figures/fig1_main_results.png)

## Abstract

This iteration re-runs the discovery → audit → clean → re-audit → publish-gate pipeline for real, permissively licensed European post-training datasets (SFT chat, DPO preference pairs, verifiable RLVR tasks). Discovery via `lab_tools.semantic_search_hf_datasets` plus org listings over `openeurollm`, `birgermoell`, `naiss-se`, and `RenaissanceLabsEU` returned **283 candidates** (exp_01). **12 candidates were audited** in exp_01 (`audit_hf_dataset_sample`, max_rows=150, dtype=auto); all 12 are permissively licensed. **6/12 candidates pass the H1 bar** (score ≥ 80, 0 critical flags) — below the ≥12 threshold, so **H1 is falsified in exp_01** (`h1_pass=false`). exp_02 reports a different audited pool (**14 audited, 12 passing**, `h1_pass=true`) with **12 listed arm-A scores** and an arm-A CI of n=14, mean **82.2371**, CI [67.4493, 92.0586]; the two experiments use different arm definitions/pools and are **not reconciled**. The exp_01 arm-B aggregate is mean **52.7825** (n=12, CI [28.835, 78.12], std 47.4972). **H2 is not met** in either experiment (exp_01: arm A n=0, paired_n=0, permutation p=null; exp_02: arm B empty, `paired_permutation_p_H2=null`, `h2_pass=false`). The publish gate **pushed SFT** (`RenaissanceLabsEU/eu-frontier-sft`, score **89.25**, grade B, verdict ready, 0 critical flags) but **blocked DPO and RL** (0 rows each, below min_rows=100). **H3 is not met** (`h3_pass=false`, exp_02). The exp_03 ablation (auto vs. explicit dtype) is **not significant** (mean Δ explicit−auto = **−8.1687**, paired permutation p=1.0, n=8) and the explicit-dtype hypothesis is **falsified** (`h_ablation_pass=false`). **No model-judged rows were produced** (n_llm_calls=0; preference_judge n=0; rl_judge n=0; spot_check_n=0), and the exp_03 judge model `naiss-se/hemma-gemma-4-12b-v0.8-flow` was **never invoked**. All evaluated models are treated strictly as released black-box endpoints.

## 1. Introduction

Sovereign European open models depend on post-training data that is (a) licensed for commercial reuse, (b) auditable for quality, and (c) actually present in the languages those models must serve. This iteration targets real European post-training candidates — SFT chat, DPO preference pairs, and verifiable RLVR tasks — and benchmarks them against the `eu-frontier-*` publish targets. The pipeline is: discover → audit → clean/dedup → re-audit → publish-gate. Every number below is reported verbatim from the three `exp_*_summary.json` files; simple arithmetic differences and recomputed means are labeled as derived.

**Scope note (honest).** This paper reports what the three provided JSONs contain. Where a quantity is absent (e.g., suite-level CIs, the RL re-audit, any model-judged agreement), it is marked unverified rather than estimated. The prior iteration's C1/C2 paired design (C1 mean 71.0183, C2 mean 79.5767, paired Δ −7.87, permutation p=0.2386) is retained as a prior-iteration attribution only; Iteration 14's exp_01/exp_02 do not reproduce that design (arm A n=0 in exp_01; arm B empty in exp_02).

**Why "Sovereign" — and what the data actually show.** The word "sovereign" is a claim about control: a European lab should be able to assemble post-training data from permissively licensed sources, audit it, and publish it without depending on non-European pipelines. The Iteration 14 evidence supports this claim only partially. On the positive side, every audited candidate in exp_01 is permissively licensed (12/12), the SFT suite was pushed to `RenaissanceLabsEU/eu-frontier-sft` (score 89.25, grade B, 0 critical flags), and the discovery pool includes Swedish-affiliated orgs (`naiss-se`) alongside `openeurollm` and `birgermoell`. On the negative side, the audited pool contains **zero EU-org candidates** (exp_01 arm A n=0), the DPO and RL suites contain **0 rows** and were blocked, and no Swedish-language rows were produced or verified in this iteration. The honest reading is: the pipeline is sovereign in *mechanism* (discovery, audit, gate, publish all run against European orgs and European-hosted repos) but not yet sovereign in *content* (no EU-org or Swedish-language rows survived to publication).

## 2. Related Work

Post-training data curation for open models has converged on three shapes: instruction-following SFT chat data, preference-pair DPO data, and verifiable RLVR tasks with checkable answers. European-language coverage remains thin: most public post-training corpora are English-dominant, and permissively licensed European-language sets are scarce. Prior work on quality-gated dataset assembly (audit → clean → re-audit → publish) motivates the gate used here: a suite must clear a score threshold and carry 0 critical flags before upload. This iteration contributes a concrete, reproducible audit of real European candidates and an honest account of where the pipeline fails — in particular, the absence of EU-org candidates in the audited pool and the 0-row DPO/RL suites.

## 3. Methodology & Quality-Gating Pipeline

**Discovery (exp_01/exp_02).** `lab_tools.semantic_search_hf_datasets` (open-only, permissive-only, min_rows=100) plus `list_org_datasets` over `openeurollm`, `birgermoell`, `naiss-se`, and `RenaissanceLabsEU`. exp_01 reports **n_candidates_searched=283**; exp_02 reports **n_candidates_audited=14** (12 passing). The prior iteration's 253-candidate figure is not present in the Iteration 14 JSONs and is not reconciled with 283.

**Audit (exp_01).** `audit_hf_dataset_sample` (max_rows=150, dtype=auto) over 12 candidates. All 12 are permissively licensed. Condition assignment in exp_01: **arm A** = candidates from EU-affiliated orgs (`birgermoell`, `naiss-se`, `openeurollm`); **arm B** = general-search candidates. exp_01 reports **arm A n=0** and **arm B n=12**. exp_02 uses a different arm definition/pool: it reports `arm_a_scores` (12 listed values) with `arm_b_scores=[]` and an arm-A CI of n=14 — the two experiments are **not reconciled** and are reported side by side in Table 1.

**Suite assembly & publish gate (exp_02).** Suite rows were assembled and each suite was audited and passed through the publish gate (threshold 75.0, critical_flags=0). exp_02 reports the SFT publish receipt (score 89.25, grade B, verdict ready, pushed=true) and DPO/RL blocks (0 rows each, below min_rows=100).

**Ablation (exp_03).** Targeted auto-vs-explicit dtype ablation on 8 paired datasets (4 DPO preference hits + 4 RLVR hits): `FormlessAI/dpo-gradients`, `HanningZhang/OpenGenAlign`, `flammenai/Date-DPO-NoAsterisks`, `simplecloud/VidChain-Data`, `Raviteja546/reasoning-rlvr-samples`, `Ringo1110/VeriEvol-RL`, `sungyub/big-math-rl-verl`, `wflying/code-rlvr-15k`. n_paired=8.

**Judges (exp_03).** Preference judge on `HanningZhang/OpenGenAlign` (n=0) and RL judge on `Raviteja546/reasoning-rlvr-samples` (n=0) — both returned zero judged rows; n_llm_calls=0. The judge model `naiss-se/hemma-gemma-4-12b-v0.8-flow` (a Swedish-org-hosted model) was **never invoked**.

**H3 spot check (exp_02).** spot_check_n=0 — no model spot-checks were run.

## 4. Main Results

### 4.1 Discovery & audit counts — exp_01 vs. exp_02 (reconciled side by side)

| Metric | exp_01 | exp_02 |
|---|---|---|
| Candidates searched | 283 | not reported |
| Candidates audited | 12 | 14 |
| Candidates passing H1 bar (score ≥80, 0 critical flags) | 6 | 12 (`n_candidates_passing`) |
| H1 pass | **false** | **true** |
| Arm A | n=0 (orgs: `birgermoell`, `naiss-se`, `openeurollm`); mean/CI null | `arm_a_scores`: 12 listed values; `arm_a_ci` n=14, mean **82.2371**, std 25.5192, CI [67.4493, 92.0586] |
| Arm B | n=12, mean **52.7825**, std 47.4972, CI [28.835, 78.12] | `arm_b_scores`: **[]** (empty); `arm_b_ci` null |
| Paired permutation p (H2) | null (paired_n=0) | null (`paired_permutation_p_H2=null`) |
| H2 pass | false | false |
| H3 pass | not reported | false |
| spot_check_n | not reported | 0 |
| post_clean_score_ci | not reported | n=2, mean **0.0**, std 0.0, CI [0.0, 0.0] |

**Resolving the 12-vs-14 discrepancy.** The two experiments are not two measurements of the same pool; they are different discovery/audit passes with different arm definitions. exp_01 audited 12 general-search candidates (arm B) and found 0 EU-org candidates (arm A n=0), yielding 6/12 passing and H1=false. exp_02 audited 14 candidates and reports 12 passing with an arm-A CI of n=14, yielding H1=true. The discrepancy is therefore **not a numerical error to be averaged away**; it reflects (i) different pools, (ii) different arm definitions (exp_01 arm A = EU-org candidates; exp_02 arm A = the 12 listed scores), and (iii) an internal inconsistency in exp_02 itself: `n_candidates_passing=12` and `arm_a_ci.n=14`, yet only **12 values** are listed in `arm_a_scores`, and only **10 of those 12** are ≥80 (0.0 and 60.28 fail). The "12/14 passing" reading is therefore **not verified**; the CI is reported as n=14 / mean 82.2371 with the caveat that the score list has 12 entries. No single discovery pass was re-run in this iteration, so neither reading is privileged.

### 4.2 Per-candidate audit receipts (exp_01, verbatim)

| # | Repo | Score | Grade | Verdict | Critical flags | License | Arm |
|---|---|---|---|---|---|---|---|
| 1 | `Raviteja546/reasoning-rlvr-samples` | 0.0 | F | null | null | permissive | B |
| 2 | `sungyub/big-math-rl-verl` | 0.0 | F | null | null | permissive | B |
| 3 | `wflying/code-rlvr-15k` | 65.35 | D | needs_cleaning | 0 | permissive | B |
| 4 | `Ringo1110/VeriEvol-RL` | 0.0 | F | error | 0 | permissive | B |
| 5 | `jepetolee/Polaris-12K-RLVR` | 93.39 | A | ready | 0 | permissive | B |
| 6 | `jaival17/MATH` | 0.0 | F | null | null | permissive | B |
| 7 | `NCube/europa` | 99.28 | A | ready | 0 | permissive | B |
| 8 | `NCube/europa-random-split` | 98.38 | A | ready | 0 | permissive | B |
| 9 | `HasuerYu/KnowRL-Train-Data` | 0.0 | F | error | 0 | permissive | B |
| 10 | `sunorme/astra_rlvr` | 82.64 | B | ready | 0 | permissive | B |
| 11 | `Orion-zhen/reasoning-exl-calibration` | 98.75 | A | ready | 0 | permissive | B |
| 12 | `comoZ/reasoning-dataset` | 95.6 | A | ready | 0 | permissive | B |

Arm B aggregate (exp_01): mean **52.7825**, std 47.4972, 95% CI **[28.835, 78.12]**, n=12. Grade distribution: 5× A (jepetolee, NCube/europa, NCube/europa-random-split, Orion-zhen, comoZ), 1× B (sunorme), 1× D (wflying), 5× F (Raviteja546, sungyub, Ringo1110, jaival17, HasuerYu). The 5 zero-score F rows are the dominant failure mode; 2 of them (Ringo1110, HasuerYu) carry verdict "error".

### 4.3 Suite assembly & publish gate (exp_02, verbatim receipts)

| Suite | Suite score | Grade | Critical flags | Publish |
|---|---|---|---|---|
| SFT | null (suite) / **89.25** (publish receipt) | B | 0 | **pushed=true** — `RenaissanceLabsEU/eu-frontier-sft`, `data/train.jsonl`, verdict ready |
| DPO | 0.0 | F | null | **pushed=false** — "Row-count gate blocked upload: 0 rows (< min_rows=100). Curate real HF dataset rows, never toy stubs." |
| RL | 0.0 | F | null | **pushed=false** — same row-count block (0 rows < 100) |

The SFT score **89.25 is a single publish-receipt value with no reported confidence interval**; no suite-level precision is implied. The prior iteration's suite rows (400 SFT / 210 DPO / 248 RL) and prior-iteration suite scores (SFT 68.51 / DPO 66.76 / RL 0.0) are prior-iteration attributions only and are not verified Iteration 14 numbers.

### 4.4 Why DPO and RL failed — qualitative analysis (not a result, a diagnosis)

The 0-row DPO and RL suites are a **pipeline failure, not a quality result**. Three concrete, evidence-backed causes:

1. **Zero EU-org candidates in the audited pool.** exp_01 arm A (EU-affiliated orgs `birgermoell`, `naiss-se`, `openeurollm`) has n=0. The audited pool is entirely general-search (arm B). DPO and RL suites are built from preference-pair and RLVR candidates; the only DPO-shaped hits in exp_03's discovery (`FormlessAI/dpo-gradients`, `HanningZhang/OpenGenAlign`, `flammenai/Date-DPO-NoAsterisks`, `simplecloud/VidChain-Data`, plus `schneewolflabs/Mauerfall-DPO` and `Bojian92/tldr_preference_decomposed`) are not EU-org candidates, and the RLVR hits (`Raviteja546/reasoning-rlvr-samples`, `sungyub/big-math-rl-verl`, `wflying/code-rlvr-15k`, `Ringo1110/VeriEvol-RL`, `jepetolee/Polaris-12K-RLVR`, `jaival17/MATH`) include 3 zero-score F rows (Raviteja546, sungyub, jaival17) and 1 error row (Ringo1110).
2. **Zero-row RLVR candidates.** In exp_03, `Raviteja546/reasoning-rlvr-samples` and `sungyub/big-math-rl-verl` report auto_rows=0 and explicit_rows=0 (score 0.0); `wflying/code-rlvr-15k` reports 150 rows but score 65.35 (auto) / 0.0 (explicit). The RL suite therefore has no rows that clear the 75.0 threshold with 0 critical flags, and the row-count gate (min_rows=100) blocks upload regardless.
3. **No judged rows.** Preference judge n=0 and RL judge n=0 (n_llm_calls=0), so no model-based quality signal exists to rescue or rank these candidates; the gate falls back to the audit score, which is 0.0 for the DPO/RL-relevant rows.

The honest conclusion: the DPO and RL suites are blocked because the discovery/audit stage produced no publishable rows, not because the gate rejected good data.

### 4.5 Swedish & European language examples — what is and is not shown

This iteration does **not** produce Swedish-language rows; no Swedish-language dataset is in the audited pool, and no Swedish-language score is reported. What the data do show is the *mechanism* for Swedish sovereignty: the discovery pool includes Swedish-affiliated orgs (`naiss-se`, alongside `openeurollm` and `birgermoell`), and the exp_03 judge model `naiss-se/hemma-gemma-4-12b-v0.8-flow` is a Swedish-org-hosted endpoint — though it was **never invoked** (n_llm_calls=0). Concretely, a Swedish-language SFT row would be an instruction–response pair in Swedish (e.g., a user asking for a summary of a Swedish public-sector document and a model answering in Swedish); a Swedish DPO pair would be two Swedish responses to the same Swedish prompt, one preferred; a Swedish RLVR task would be a Swedish-language verifiable problem (e.g., a Swedish math word problem with a checkable numeric answer). These are illustrative shapes, **not measured rows** — no such rows appear in any JSON. The absence of Swedish-language rows is the single largest gap between the "Sovereign" claim and the evidence, and it is reported as such.

## 5. Ablation & Judges (exp_03)

The auto-vs-explicit dtype ablation is **not significant**: mean Δ explicit−auto = **−8.1687**, paired permutation p=1.0, n=8. The explicit-dtype hypothesis ("explicit dtype recovers rows/scores lost under auto-detection") is **falsified** (`h_ablation_pass=false`). Per-dataset detail: the four DPO hits are identical under auto and explicit (98.52, 98.63, 92.72, 85.7 — all 100 rows, 0 flags); the four RLVR hits are 0.0/0.0 (Raviteja546, 0 rows), 0.0/0.0 (Ringo1110, 100 rows), 0.0/0.0 (sungyub, 0 rows), and 65.35/0.0 (wflying, 150 rows). The only case where explicit dtype *changed* the score was `wflying/code-rlvr-15k` (65.35 → 0.0), i.e., explicit dtype *hurt*, not helped. Judges: preference judge on `HanningZhang/OpenGenAlign` (n=0) and RL judge on `Raviteja546/reasoning-rlvr-samples` (n=0); n_llm_calls=0; the judge model was never invoked.

## 6. Limitations

- exp_01 and exp_02 use different pools/arm definitions and are not reconciled; exp_02 has an internal inconsistency (12 listed scores vs. n=14 CI; 10/12 listed scores ≥80).
- No EU-org candidates in the audited pool (arm A n=0 in exp_01); no Swedish-language rows produced or verified.
- DPO and RL suites are 0-row blocks — a pipeline failure, not a quality result.
- No model-judged rows (n_llm_calls=0); H3 spot check n=0; H2 not met in either experiment.
- SFT score 89.25 is a single publish-receipt value with no CI; post_clean_score_ci n=2, mean 0.0.

## 7. Conclusion

Iteration 14 pushes the SFT suite (89.25, grade B, 0 critical flags) and honestly blocks DPO and RL at 0 rows. The pipeline is sovereign in mechanism but not in content: no EU-org or Swedish-language rows survived to publication, and the explicit-dtype hypothesis is falsified. The highest-value next steps are (i) re-run discovery restricted to EU-org candidates (`naiss-se`, `openeurollm`, `birgermoell`) to populate arm A, (ii) produce and audit Swedish-language SFT/DPO/RLVR rows, and (iii) invoke the judge model and run the H3 spot check. All numbers above are verbatim from the three `exp_*_summary.json` files; derived quantities are labeled as such.