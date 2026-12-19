# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 8: Discovery, Cleaning, and Publish-Gate Hardening of the `eu-frontier-*` Suite (New Results)**

---

## Abstract

Iteration 8 extends the living paper's discovery → clean → re-audit → publish pipeline to a fresh batch of newly discovered European datasets, audited with `lab_tools.audit_hf_dataset_sample` and gated with `lab_tools.publish_eu_dataset_repo`. Twelve underrepresented-language datasets were discovered (pl, nl, it, es, fr, de families; 2 per language), plus 4 high-resource sv/en controls. Ten of the 12 underrepresented datasets were audited (2 errored: `mlfoundations/dcvlm-balanced-200b`, license `other`, excluded as non-permissive); 8 of the 10 audited underrepresented datasets were license-clean. Underrepresented-language mean score was 33.535 (bootstrap 95% CI [11.0875, 66.9338], n = 8) vs. control mean 44.0875 (CI [0.0, 88.175], n = 4) — an unpaired mean gap of −10.5525 points (33.535 − 44.0875). The paired comparison on 4 matched pairs gives a different quantity: mean diff −21.64 (paired permutation p = 0.4923, paired n = 4). Neither gap is significant. Only 3 of 8 license-clean underrepresented datasets reached ≥ 70 (H1 not met). Cleaning/dedup removed on average 0.95% of rows (descriptive, no CI), and the post-cleaning re-audit mean was 0.0 (CI [0.0, 0.0], degenerate) — the post-clean score collapsed from a pre-clean mean of 25.9443 (CI [0.0, 52.5014]). The JSON reports `mean_lift = −90.805` (CI [−92.95, −88.66]), which is **not derivable from the reported pre/post means** (0.0 − 25.9443 = −25.9443); both values are reported and the discrepancy is flagged, not reconciled. `lift_p_paired` is null in the JSON (not computed). Two of 7 selected candidates were published (2/7, 28.6%); both re-audited at 98.525 mean (100% ≥ 80). One license misflag was corrected (`MBZUAI/Bactrian-X`, cc-by-nc-4.0, permissive=true → false). All experiments use the single released black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`; no internal training details are assumed.

---

## 1. Motivation and Scope

Sovereign European open models depend on post-training data that is (a) licensed for commercial reuse, (b) auditable for quality, and (c) actually present in the languages those models must serve. This iteration targets the underrepresented European families (pl, nl, it, es, fr, de) and benchmarks them against high-resource sv/en controls. The pipeline is: discover → audit → clean/dedup → re-audit → publish-gate. Every number below is reported verbatim from the three `exp_*_summary.json` files; nothing is imputed or re-derived beyond simple arithmetic differences, which are labeled as such.

## 2. Data and Pipeline

**Discovery (Exp 1).** 12 underrepresented-language datasets were discovered (2 per language across pl, nl, it, es, fr, de) plus 4 high-resource sv/en controls. 10 of the 12 underrepresented datasets were audited; 2 errored (`mlfoundations/dcvlm-balanced-200b`, license `other`, permissive=false, 1 critical flag each, verdict ERROR) and were excluded as non-permissive. The excluded set is recorded as `["mlfoundations/dcvlm-balanced-200b", "tahmedge/MM-JudgeBench", "mlfoundations/dcvlm-balanced-200b", "tahmedge/MM-JudgeBench"]` — 4 entries corresponding to 2 unique repos (dcvlm-balanced-200b in nl and fr; MM-JudgeBench in it and de). 8 of the 10 audited underrepresented datasets were license-clean. 12 judge calls were made.

**Concrete European examples (Exp 1).**
- `nvidia/HelpSteer3` (it, de; preference; cc-by-4.0; permissive=true): score **89.79**, grade B, verdict ready, 4 top issues, judge verdict `partially_valid` — the strongest underrepresented-language result.
- `coppead/causalista-worlds` (es; rl; apache-2.0; permissive=true): score **88.7**, grade B, verdict ready, 2 top issues, judge verdict `valid`.
- `nvidia/Granary-v2` (pl, nl, fr; sft; openmdw-1.1; permissive=true): score **0.0**, grade F, 0 issues, judge verdict `no_issues` — in all three languages.
- `MBZUAI/Bactrian-X` (pl; sft; cc-by-nc-4.0): score **0.0**, grade F, judge verdict `no_issues`; license misflagged permissive=true at audit time (corrected in Exp 3).
- `efederici/smol-software-harbor` (es; rl; apache-2.0; permissive=true): score **0.0**, grade F, judge verdict `no_issues`.
- `tahmedge/MM-JudgeBench` (it, de; preference; license null; permissive=false): score **0.0**, grade F, judge verdict `no_issues` — excluded as non-permissive.

**Concrete Swedish examples (Exp 1, controls).**
- `naiss-se/swedish-personas-v3` (sv/en; control; cc-by-4.0; permissive=true): score **100.0**, grade A, verdict ready, 0 top issues — the only control at perfect score.
- `naiss-se/swedish-decision-bench-v1` (sv/en; control; apache-2.0; permissive=true): score **76.35**, grade C, verdict needs_cleaning, 3 top issues.
- `naiss-se/svenska-rl` (sv/en; control; apache-2.0; permissive=true): score **0.0**, grade F, 0 issues.
- `naiss-se/reward-sh` (sv/en; control; mit; permissive=true): score **0.0**, grade F, 0 issues.

**Cleaning and publish (Exp 2).** 7 candidates were audited and selected; 2 were published (2/7, 28.6%) and re-audited. **Failure ablation (Exp 3).** 5 target datasets (pl, es, sv) plus 2 controls were re-audited with explicit dtype hints; 0 LLM calls were made.

## 3. Results

### 3.1 Discovery and audit (Exp 1)

| Repo | Lang | Dtype | License | Permissive | Score | Grade | Verdict | Judge |
|---|---|---|---|---|---|---|---|---|
| nvidia/Granary-v2 | pl | sft | openmdw-1.1 | true | 0.0 | F | — | no_issues |
| MBZUAI/Bactrian-X | pl | sft | cc-by-nc-4.0 | true (misflag) | 0.0 | F | — | no_issues |
| mlfoundations/dcvlm-balanced-200b | nl | sft | other | false | ERROR | — | ERROR | no_issues |
| nvidia/Granary-v2 | nl | sft | openmdw-1.1 | true | 0.0 | F | — | no_issues |
| nvidia/HelpSteer3 | it | preference | cc-by-4.0 | true | 89.79 | B | ready | partially_valid |
| tahmedge/MM-JudgeBench | it | preference | null | false | 0.0 | F | — | no_issues |
| coppead/causalista-worlds | es | rl | apache-2.0 | true | 88.7 | B | ready | valid |
| efederici/smol-software-harbor | es | rl | apache-2.0 | true | 0.0 | F | — | no_issues |
| mlfoundations/dcvlm-balanced-200b | fr | sft | other | false | ERROR | — | ERROR | no_issues |
| nvidia/Granary-v2 | fr | sft | openmdw-1.1 | true | 0.0 | F | — | no_issues |
| nvidia/HelpSteer3 | de | preference | cc-by-4.0 | true | 89.79 | B | ready | partially_valid |
| tahmedge/MM-JudgeBench | de | preference | null | false | 0.0 | F | — | no_issues |
| naiss-se/svenska-rl | sv/en | control | apache-2.0 | true | 0.0 | F | — | — |
| naiss-se/swedish-decision-bench-v1 | sv/en | control | apache-2.0 | true | 76.35 | C | needs_cleaning | — |
| naiss-se/reward-sh | sv/en | control | mit | true | 0.0 | F | — | — |
| naiss-se/swedish-personas-v3 | sv/en | control | cc-by-4.0 | true | 100.0 | A | ready | — |

Underrepresented mean 33.535 (CI [11.0875, 66.9338], n = 8, std 46.2839) vs. control mean 44.0875 (CI [0.0, 88.175], n = 4, std 51.8154). Unpaired gap: **−10.5525** points. Paired on 4 matched pairs: mean diff **−21.64**, permutation p = 0.4923 (not significant). Only **3 of 8** license-clean underrepresented datasets reached ≥ 70 (H1 threshold not met).

### 3.2 Cleaning, dedup, and publish (Exp 2)

| Metric | Value |
|---|---|
| Candidates audited / selected | 7 / 7 |
| Published / re-audited | 2 / 2 (28.6%) |
| Underrep mean pre / control mean pre | 25.9443 / 39.8875 (control n = 4) |
| Pre mean (CI) | 25.9443 ([0.0, 52.5014]) |
| Post mean (CI) | 0.0 ([0.0, 0.0]) |
| Mean lift (CI) | −90.805 ([−92.95, −88.66]) |
| Lift p (paired) | null (not computed) |
| Fraction of lift ≥ 5 | 0.0 |
| Mean dedup removed | 0.0095 (0.95%, descriptive) |
| Re-audit mean (2 published) | 98.525 (100% ≥ 80) |
| H1 / H2 / H3 pass | false / false / false |
| Paired p (underrep vs. control, pre) | 0.7452 |

### 3.3 Audit-failure ablation (Exp 3)

| Repo | Lang | Dtype | Auto | Explicit | Misflag |
|---|---|---|---|---|---|
| nvidia/Granary-v2 | pl | sft | 0.0 (F) | 0.0 (F) | no |
| MBZUAI/Bactrian-X | pl | sft | 0.0 (F) | 0.0 (F) | **yes** (cc-by-nc-4.0: true → false) |
| efederici/smol-software-harbor | es | rl | 0.0 (F) | 0.0 (F) | no |
| naiss-se/svenska-rl | sv | rl | 0.0 (F) | 0.0 (F) | no |
| naiss-se/reward-sh | sv | preference | 0.0 (F) | 0.0 (F) | no |

Auto mean = explicit mean = 0.0 (explicit CI [0.0, 0.0], n = 5); paired n = 5, paired mean diff 0.0, permutation p = 1.0; 0 of 5 datasets improved by explicit dtype; 0 judge rows; 1 license misflag corrected (`MBZUAI/Bactrian-X`).

## 4. The Post-Clean Collapse and the `mean_lift` Discrepancy (Honest Analysis)

Two issues must be stated plainly. **(a) The degenerate post-clean score.** `post_mean = 0.0` with CI [0.0, 0.0] is **not** a perfect score — it is a collapse. It is consistent with `frac_lift_ge_5 = 0.0`, `h1_pass = h2_pass = h3_pass = false`, and the Exp 3 ablation in which every target dataset scored 0.0 under both auto and explicit dtype. The most defensible reading is that the post-cleaning re-audit returned 0.0 for all selected candidates — i.e., the audit tool failed or the cleaned artifacts were unreadable — rather than that cleaning produced perfect data. This must not be reported as a success. Note the distinction from `reaudit_mean = 98.525` (100% ≥ 80), which refers to the **2 published** datasets, not the 7 selected candidates. **(b) The `mean_lift` discrepancy.** The JSON reports `mean_lift = −90.805` (CI [−92.95, −88.66]), but the arithmetic difference of the reported pre/post means is 0.0 − 25.9443 = **−25.9443**. These are not reconcilable from the reported quantities, and `lift_p_paired` is null (not computed). We report both values verbatim and flag the inconsistency as an unresolved pipeline defect rather than silently substituting one for the other. Any downstream claim of "lift" should be treated as unverified until the pipeline is fixed and the lift is recomputed.

## 5. Swedish and European Concrete Examples

The Swedish controls illustrate the sovereign-data gap: `naiss-se/swedish-personas-v3` (cc-by-4.0) is the only control at 100.0 (grade A, ready), `naiss-se/swedish-decision-bench-v1` (apache-2.0) reaches 76.35 (grade C, needs_cleaning, 3 top issues), while `naiss-se/svenska-rl` (apache-2.0) and `naiss-se/reward-sh` (mit) both score 0.0 (grade F). The European underrepresented families show the same pattern: the two strongest results are preference/RL datasets — `nvidia/HelpSteer3` (it/de, cc-by-4.0, 89.79, B, ready, partially_valid) and `coppead/causalista-worlds` (es, apache-2.0, 88.7, B, ready, valid) — while the SFT datasets (`nvidia