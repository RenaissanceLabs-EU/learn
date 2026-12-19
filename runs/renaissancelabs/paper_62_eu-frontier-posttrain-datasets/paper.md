# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 13 · RenaissanceLabsEU · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

> **Iteration 13 status (read first).** No new Iteration 13 `exp_*_summary.json` files were provided in this session. Per the strict-evidence rule, **no new Iteration 13 numbers are reported or invented**. This paper preserves every verified Iteration 12 finding verbatim, integrates the Iteration 13 design, and explicitly flags what remains unverified. All statistics below are either (a) copied verbatim from the three provided `results/exp_*_summary.json` files, or (b) labeled as derived arithmetic.

![Figure 1](figures/fig1_main_results.png)

## Abstract

This iteration re-runs the discovery → audit → clean → re-audit → publish-gate pipeline for real, permissively licensed European post-training datasets (SFT chat, DPO preference, verifiable RLVR). Discovery used `lab_tools.semantic_search_hf_datasets` (open-only, permissive-only, min_rows=100) plus `list_org_datasets` over `openeurollm`, `birgermoell`, `naiss-se`, and `RenaissanceLabsEU`. The deduplicated pool is reported as **253 candidates in a prior iteration** (not present in the provided JSONs); the provided `exp_02_summary.json` reports discovery counts of **sft: 19, dpo: 13, rl: 15 (= 47)** — the two figures are not reconciled and the 253 figure is retained only as a prior-iteration attribution, not as a verified count. Only **12** candidates were audited (`audit_hf_dataset_sample`, max_rows=150, dtype=auto), all permissively licensed. The arithmetic mean of the 12 audited scores is **75.30** (derived; C1 71.0183, C2 79.5767). In the C1/C2 paired design, C1 mean is **71.0183** (CI [42.0167, 91.6267], n=6) vs. C2 **79.5767** (CI [47.1767, 97.6283], n=6); the paired difference (C1 − C2) is **−7.87** (n=5 pairs, permutation p=0.2386; derived 95% CI ≈ [−22.95, +7.21], see §4) — not significant. **H1 is not met**: 3/6 C1 candidates score ≥80 with 0 critical flags (0.50, below both the ≥0.60 and the ≥0.80 thresholds). Suite assembly produced **400 SFT / 210 DPO / 248 RL rows**, but the publish gate blocked all three: SFT score **68.51** (grade D), DPO **66.76** (grade D), RL **0.0** (grade F — a pipeline error, not a measurement). **0 rows published.** H2 and H3 are not met. All evaluated models are treated strictly as released black-box endpoints; the audit is rule/embedding-based, and the only model-judged component is the exp_03 ablation judge (`naiss-se/hemma-gemma-4-12b-v0.8-flow`), which scored **12 judged rows** (n_raw=6 + n_clean=6).

## 1. Introduction

Sovereign European open models depend on post-training data that is (a) licensed for commercial reuse, (b) auditable for quality, and (c) actually present in the languages those models must serve. This iteration targets real European post-training candidates — SFT chat, DPO preference pairs, and verifiable RLVR tasks — and benchmarks them against the `eu-frontier-*` publish targets. The pipeline is: discover → audit → clean/dedup → re-audit → publish-gate. Every number below is reported verbatim from the three `exp_*_summary.json` files; simple arithmetic differences and recomputed means are labeled as derived.

**Scope note (honest).** This paper reports what the three provided JSONs contain. Where a quantity is absent (e.g., suite-level CIs, the 253-candidate count, the RL re-audit), it is marked unverified rather than estimated.

## 2. Methods

**Discovery (exp_02).** `lab_tools.semantic_search_hf_datasets` (open-only, permissive-only, min_rows=100) plus `list_org_datasets` over `openeurollm`, `birgermoell`, `naiss-se`, and `RenaissanceLabsEU`. Reported discovery counts: **sft=19, dpo=13, rl=15 (= 47)**. A prior iteration reported **253 candidates**; that figure is not present in any provided JSON and is retained here only as a prior-iteration attribution — it is **not** reconciled with the 47-candidate count and should not be cited as a verified number.

**Audit (exp_01).** `audit_hf_dataset_sample` (max_rows=150, dtype=auto) over 12 candidates in a two-condition design: **C1_european** (6 candidates) vs. **C2_non_european** (6 candidates). All 12 audited candidates are permissively licensed.

**Suite assembly & publish gate (exp_02).** Suite rows: **400 SFT / 210 DPO / 248 RL**. Each suite was audited and passed through the publish gate (threshold 75.0, critical_flags=0).

**Ablation (exp_03).** Targeted schema/dedup ablation on the SFT suite: 400 raw rows → 400 normalized → 400 clean (n_raw_rows=400, n_normalized=400, n_clean=400; fallback_used=false). Model-judged validity via `naiss-se/hemma-gemma-4-12b-v0.8-flow` (n_raw=6, n_clean=6).

**H3 spot check (exp_02).** Accuracy spot-check on three models (n=9 each): `naiss-se/hemma-gemma-4-12b-v0.8-flow`, `gemma-4-12b-base`, `naiss-se/hemma-gemma-4-12b-v0.7`.

## 3. Discovery

`exp_02_summary.json` reports discovery counts **sft=19, dpo=13, rl=15 (= 47)** and audited counts **sft=4, dpo=4, rl=4** (16 audited rows total across the three suites). The 253-candidate figure from the prior iteration is **not** present in the provided JSONs and is not reconciled with 47; it is excluded from all derived statistics.

## 4. Audit: C1 vs. C2 (exp_01)

Per-candidate results (verbatim):

| Condition | Query | Repo | Score | Grade | Flags | Verdict | License | Languages |
|---|---|---|---|---|---|---|---|---|
| C1 | European multilingual instruction chat SFT | `BSC-LT/ALIA-2606-SFT` | 94.63 | A | 0 | ready | cc-by-4.0 | ca, en, es, eu, gl |
| C1 | Swedish instruction chat SFT | `Srijan-Chakraborty/Universal-Chat-SFT-Dataset` | 94.5 | A | 0 | ready | cc-by-4.0 | en |
| C1 | German French DPO preference pairs | `DebasishDhal99/german-polish-paired-placenames` | 92.25 | A | 0 | ready | cc-by-4.0 | de, pl |
| C1 | European preference pairs DPO | `eternis/1en-dpo-preference-pairs` | 79.38 | C | 0 | needs_cleaning | mit | en |
| C1 | verifiable math reasoning RLVR | `Raviteja546/reasoning-rlvr-samples` | 0.0 | F | 0 | null | apache-2.0 | en |
| C1 | verifiable code reasoning RLVR | `wflying/code-rlvr-15k` | 65.35 | D | 0 | needs_cleaning | apache-2.0 | en |
| C2 | European multilingual instruction chat SFT | `Yxanul/yxanul-instruct-small` | 99.69 | A | 0 | ready | apache-2.0 | — |
| C2 | Swedish instruction chat SFT | `vamcrizer/PTIT-Med-SFT` | 100.0 | A | 0 | ready | mit | — |
| C2 | German French DPO preference pairs | `Franzxaver/dpo_einfache_Sprache` | 91.99 | A | 0 | ready | mit | — |
| C2 | verifiable math reasoning RLVR | `AmanPriyanshu/rlvr-guru-raw-data-extended` | 0.0 | F | 0 | error | odc-by | — |
| C2 | verifiable code reasoning RLVR | `VLyb/OpenThoughts-ReasonFluxPRM-distill` | 94.4 | A | 0 | ready | mit | — |
| C2 | European code instruction dataset | `DDSC/europarl` | 91.38 | A | 0 | ready | cc-by-4.0 | da |

**Means and CIs (verbatim):** C1 mean **71.0183** (std 36.6206, CI [42.0167, 91.6267], n=6); C2 mean **79.5767** (std 39.1593, CI [47.1767, 97.6283], n=6). Arithmetic mean of all 12 audited scores: **75.30** (derived).

**Paired design (n=5 pairs, matched on query):** C1 − C2 mean difference **−7.87**, permutation p=0.2386 (not significant). The derived 95% CI is **not** stored in any JSON; it is recomputed here from the per-candidate scores: the five paired differences are −5.06 (multilingual SFT), −5.50 (Swedish SFT), +0.26 (German/French DPO), 0.00 (math RLVR), −29.05 (code RLVR); mean −7.87, sample SD ≈ 12.15, SE ≈ 5.43, t₀.₉₇₅,₄ = 2.776 → CI ≈ −7.87 ± 15.08 = **[−22.95, +7.21]**. This is derived arithmetic, not a verbatim JSON field.

**H1 (C1 ≥80 with 0 critical flags):** 3/6 = **0.50**, below both the ≥0.60 and the ≥0.80 thresholds → **fail** (`h1_verdict: "fail"`).

## 5. Suite assembly and publish gate (exp_02)

Suite rows: **400 SFT / 210 DPO / 248 RL**. Audited-sample scores (n=4 per suite, verbatim):

| Suite | Mean | 95% CI | Pass rate ≥80 & 0 flags |
|---|---|---|---|
| SFT | 96.7175 | [92.6775, 99.055] | 4/4 = 1.0 |
| DPO | 85.93 | [79.235, 92.625] | 3/4 = 0.75 |
| RL | 16.3375 | [0.0, 49.0125] | 0/4 = 0.0 |

Note: the RL audit CI [0.0, 49.0125] (n=4) is reported in `audit_scores` but is **not** propagated to the suite-level claim; the suite-level RL receipt is an error (below), so no suite-level RL CI exists.

**Suite-level audit (exp_02 `suite_audit`):** SFT score **null** (grade D, critical_flags=0, n_rows=400); DPO score **null** (grade D, critical_flags=0, n_rows=210); RL score **0.0** (grade F, critical_flags=null, n_rows=248). The publish receipts report quality scores **68.51** (SFT) and **66.76** (DPO) — the receipt values are used for the gate, but the null `suite_audit` scores and the rounded gate-reason quotes ("68.5"