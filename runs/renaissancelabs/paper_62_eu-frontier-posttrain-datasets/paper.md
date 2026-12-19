# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 10 · Renaissance Labs · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

---

## Abstract

Iteration 10 expands the discovery → audit → clean → re-audit → publish pipeline to a fresh batch of European datasets, audited with `lab_tools.audit_hf_dataset_sample` and gated with `lab_tools.publish_eu_dataset_repo`. In Experiment 1, 13 datasets were audited: the underrepresented group (pl, nl, it, es, fr, pt; n = 9) scored a mean of **17.1389** (bootstrap 95% CI [0.0, 42.5322]) vs. the high-resource control group (sv/en; n = 4) at **44.0875** (CI [0.0, 88.175]) — a mean gap of **−26.9486** points (underrepresented *below* control, opposite to H1's direction), with permutation p = 0.3295, so H1 is **not confirmed**. Readiness pass rates were 0.3333 (3/9; Wilson 95% CI [0.12, 0.65]) vs. 0.75 (3/4; Wilson 95% CI [0.30, 0.95]); near-duplicate fractions were 0.589 vs. 0.0008; critical flags were 0 in both groups. In Experiment 2, 37 candidates were screened, 29 license-clean, 14 audited, 2 selected; mean pre-score was **88.175** but mean post-score was **0.0** (mean lift **−88.175**, CI [−100.0, −76.35], n = 2, paired permutation p = null); 0% passed the ≥ 80 gate and 0 datasets were published. In Experiment 3, near-duplicate-heavy datasets (`Sbaiiiiii/looked-up`, `tasksource/esci`) lost ~58% of rows after dedup (150→63 and 100→43) with no significant metric change (all paired p ≥ 0.0566; the esci words test at p = 0.0566 is borderline, not cleanly non-significant), while `naiss-se/swedish-personas-v3` was untouched (150→150). The Exp 2 post-score of 0.0 is consistent with a row-loss/tool artifact: `swedish-decision-bench-v1` collapsed to 0 rows (4→0) and re-audit crashed with `KeyError: 'posttrain'`; `swedish-personas-v3` re-audited to a 0.0 post-score with 150→0 rows. No dataset passed the publish gate; H1, H2, and H3 are all not met. All experiments use the released black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`; no Mistral endpoint is available, so "Mistral post-training readiness" is operationalized as structural/format audit plus a proxy readiness probe. Note that Exp 2's mean pre-score (88.175) and Exp 1's control mean (44.0875) come from different dataset sets and are not directly comparable.

## 1. Introduction

Sovereign European open models depend on post-training data that is (a) licensed for commercial reuse, (b) auditable for quality, and (c) actually present in the languages those models must serve. This iteration targets underrepresented European families (pl, nl, it, es, fr, pt) and benchmarks them against high-resource sv/en controls, using the `eu-frontier-*` suite as the publish target. The pipeline is: discover → audit → clean/dedup → re-audit → publish-gate. Every number below is reported verbatim from the three `exp_*_summary.json` files; nothing is imputed or re-derived beyond simple arithmetic differences, which are labeled as such.

**Scope note (honesty constraint).** No Mistral endpoint is available in the tool registry. "Mistral post-training readiness" is therefore operationalized as (a) `dataset_quality.py` structural/format dimensions via `audit_hf_dataset_sample`, and (b) a proxy readiness probe using the closest available tuned hub model, `naiss-se/hemma-gemma-4-12b-v0.8-flow`. No internal Mistral behavior is assumed.

## 2. Related Work

Post-training data curation for open models has converged on three pillars: license purity (permissive licenses only), deduplication (near-duplicate removal), and quality scoring (structural/format checks plus judge-based validation). European-language coverage remains thin: most public instruction/preference corpora skew toward en/de/fr, leaving pl, nl, es, it, cs, hu, ro underrepresented. Prior iterations of this living paper established the discovery → clean → re-audit → publish-gate pipeline and its failure modes; this iteration expands the discovery batch and hardens the gate. We treat all evaluated models strictly as released black-box endpoints.

## 3. Methodology & Quality-Gating Pipeline

**Discovery (Exp 1).** `search_hf_datasets` per target language (pl, nl, it, es, fr, pt) and high-resource controls (sv, en); `list_org_datasets` for candidate SFT/DPO/RL rows. 13 datasets selected (9 underrepresented, 4 control). License filter: permissive licenses only.

**Audit.** Each dataset audited once: `audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")`. Readiness probes run through the black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`.

**Cleaning & gate (Exp 2).** Dedup estimate (fraction of rows with cosine ≥ 0.95 to any earlier row) + license/format filtering; re-audit; publish via `publish_eu_dataset_repo` (score ≥ 80 gate).

**Ablation (Exp 3).** Near-duplicate-heavy datasets re-audited after embedding-based dedup (sv-embed-saga-v2); text metrics (words, LIX, kanslisvenska/100w, semantic velocity/efficiency) compared raw vs. deduped; Exp 2 post-clean scores re-examined for row-loss artifacts.

**Statistics.** Bootstrap 95% CI (n_boot=2000) on group means; paired permutation test on gaps; Wilson 95% CIs on readiness pass rates; Spearman ρ where reported. Where the JSONs provide no CI or p-value, values are reported as point estimates and the missing test is stated explicitly.

## 4. Main Results

### Experiment 1 — Discovery & Quality Audit (n = 13)

| Group | n | Mean score | 95% CI | Readiness pass | Near-dup mean | Critical flags |
|---|---|---|---|---|---|---|
| Underrepresented (pl, nl, it, es, fr, pt) | 9 | 17.1389 | [0.0, 42.5322] | 0.3333 (3/9; Wilson [0.12, 0.65]) | 0.589 | 0 |
| Control (sv/en) | 4 | 44.0875 | [0.0, 88.175] | 0.75 (3/4; Wilson [0.30, 0.95]) | 0.0008 | 0 |

Mean gap (under − control) = **−26.9486** points; permutation p = **0.3295** → H1 **not confirmed** (gap is in the opposite direction of the hypothesis and not significant). Near-dup means are point estimates: only 2 of 9 underrepresented datasets carry non-null near-dup fractions (0.178 and 1.0, mean 0.589) and only 1 of 4 control datasets does (0.0008), so these means are unstable and no CI is reported. Per-dataset rows:

| repo_id | lang | score | grade | readiness_class | pass | near_dup |
|---|---|---|---|---|---|---|
| wikimedia/wikipedia | pl | 0.0 | F | PRETRAIN | no | null |
| HPLT/HPLT2.0_cleaned | pl | 0.0 | F | PRETRAIN | no | null |
| laion/small-overlapping-speech-bench | nl | 0.0 | F | UNUSABLE | no | null |
| G4KMU/LEMUR | nl | 0.0 | F | SFT | yes | null |
| EleutherAI/lambada_openai | it | 0.0 | F | PRETRAIN | no | null |
| tasksource/esci | es | 79.96 | C | unknown | no | 0.178 |
| CohereLabs/Global-MMLU | fr | 0.0 | F | UNUSABLE | no | null |
| Sbaiiiiii/looked-up | pt | 74.29 | C | SFT | yes | 1.0 |
| facebook/belebele | pt | 0.0 | F | SFT | yes | null |
| naiss-se/svenska-rl | sv/en | 0.0 | F | RL | yes | null |
| naiss-se/swedish-decision-bench-v1 | sv/en | 76.35 | C | UNUSABLE | no | null |
| naiss-se/reward-sh | sv/en | 0.0 | F | RL | yes | null |
| naiss-se/swedish-personas-v3 | sv/en | 100.0 | A | SFT | yes | 0.0008 |

![Figure 1](figures/fig1_main_results.png)

### Experiment 2 — Clean, Re-audit, Publish (n = 2 selected)

37 candidates → 29 license-clean → 14 audited → 2 selected. Mean pre-score **88.175**; mean post-score **0.0**; mean lift **−88.175** (CI [−100.0, −76.35]); paired permutation p = **null**; gate pass rate **0.0**; n_published = **0**. The lift CI rests on only 2 datasets and the paired permutation p is null, so the lift estimate is uninformative beyond the point estimate; it should not be read as a statistically established effect.

| repo_id | lang | license | pre | post | lift | rows pre→post |
|---|---|---|---|---|---|---|
| naiss-se/swedish-decision-bench-v1 | sv | apache-2.0 | 76.35 | 0.0 | −76.35 | 4→0 |
| naiss-se/swedish-personas-v3 | sv | cc-by-4.0 | 100.0 | 0.0 | −100.0 | 150→0 |

### Experiment 3 — Ablation & Artifact Check

![Figure 2](figures/fig2_ablation.png)

Near-duplicate-heavy datasets lost ~58% of rows after dedup (150→63, a 58.0% loss; 100→43, a 57.0% loss) with no significant metric change — with one borderline exception (esci words, p = 0.0566). The clean control was untouched (150→150). Exp 2's post-score 0.0 is consistent with a row-loss/tool artifact rather than a quality signal.

## 5. Ablation & Analysis

**Phase B (dedup vs. raw, n = 5 targets per dataset):**

| Dataset | lang | rows raw→dedup | near-dup raw | words raw→dedup (p) | LIX raw→dedup (p) | kanslisvenska/100w (p) | sem_velocity (p) | sem_efficiency (p) |
|---|---|---|---|---|---|---|---|---|
| Sbaiiiiii/looked-up | pt | 150→63 | 0.58 | 103.4→101.2 (0.7567) | 54.948→56.766 (0.4325) | 0.22→0.0 (1.0) | 0.4609→0.4423 (0.1224) | 0.1624→0.1707 (0.5071) |
| tasksource/esci | es | 100→43 | 0.57 | 106.6→97.6 (0.0566) | 55.466→57.836 (0.181) | 0.414→0.0 (0.4967) | 0.4883→0.4719 (0.5511) | 0.1692→0.1635 (0.6321) |
| naiss-se/swedish-personas-v3 | sv | 150→150 | 0.0 | 101.2→102.0 (0.9384) | 57.978→61.206 (0.4855) | 0.218→0.408 (1.0) | 0.4783→0.4669 (0.8784) | 0.1725→0.1702 (0.944) |

**Phase C (Exp 2 artifact check):** `swedish-decision-bench-v1` — pre 76.35, post 0.0, rows 4→0, post error `KeyError: 'posttrain'` in `dataset_quality.py` (empty post-clean row set); `swedish-personas-v3` — pre 100.0, post 0.0, rows 150→0 per the Exp 2 per-dataset record. n_llm_calls = 30. (Phase C's independent re-run of `swedish-personas-v3` returned a null post-score with 150→150 rows retained and no error; the two JSONs disagree, and we report the Exp 2 per-dataset row as the pipeline record. The disagreement itself is evidence that the re-audit path is non-deterministic and fragile.)

**Interpretation.** Dedup removes ~58% of rows in the two near-duplicate-heavy datasets (near-dup 0.58/0.57) without measurable quality change — the data are consistent with the raw rows being redundant, but no quality-vs-dedup causal model was fit, so this is descriptive, not causal. The Exp 2 post-score collapse is consistent with a row-loss/tool artifact (the 4-row dataset was emptied entirely, and the re-audit crashed on the empty row set), not evidence that cleaning destroys quality.

## 6. Discussion, Limitations & Roadmap

**Findings.** H1 not confirmed (gap −26.95, p = 0.3295, opposite direction); H2 not confirmed (mean lift −88.175, gate pass 0.0); H3 not confirmed (readiness 0.3333 vs. 0.75, paired p = null — the paired test was not run/reported, so no significance claim is made). The dominant failure mode is pipeline robustness, not data quality: near-duplicate-heavy datasets are correctly flagged (near-dup 0.589 under vs. 0.0008 control), but the clean/re-audit stage is fragile (empty row sets, `KeyError: 'posttrain'`, null/0.0 post-scores).

**Limitations.** (1) No Mistral endpoint — readiness is a proxy. (2) Small n (9 underrepresented, 4 control; 2 selected for publish). (3) Exp 1/2/3 use different dataset sets; means across experiments are not directly comparable (e.g., Exp 2's mean pre-score 88.175 vs. Exp 1's control mean 44.0875). (4) The H1 permutation test on group means with n = 9/4 is underpowered; the null p = 0.3295 should not be read as evidence of no difference. (5) Readiness pass rates and near-dup means carry no bootstrap CI in the JSONs (Wilson CIs are reported for the rates; near-dup means are point estimates over 2 and 1 non-null observations). (6) The Exp 2 lift CI [−100.0, −76.35] rests on n = 2 with a null paired permutation p and is uninformative. (7) The esci words paired test (p = 0.0566) is borderline, not cleanly non-significant. (8) 0% publish rate means the `eu-frontier-*` repos remain unpublished.

**Roadmap.** Fix the re-audit path for empty/tiny row sets; add a minimum-rows guard before publish; re-run Exp 2 with ≥ 10 license-clean candidates; add a matched-pair permutation test for H1; re-probe readiness with a second judge endpoint.

## 7. Reproducibility & Dataset Provenance Statement

All numbers are verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, `results/exp_03_summary.json`. Tools: `search_hf_datasets`, `list_org_datasets`, `audit_hf_dataset_sample`, `embed` (naiss-se/sv-embed-saga-v2), `text_metrics`, `bootstrap_ci`, `paired_permutation_p`, `publish_eu_dataset_repo`. Model treated strictly as a released black-box endpoint: `naiss-se/hemma-gemma-4-12b-v0.8-flow` (primary). No proprietary data; no internal model speculation. No datasets were published this iteration (n_published = 0); the `eu-frontier-*` repos do not exist yet.

## Revision & Iteration Log

- **Iteration 10 (this):** Fresh discovery batch (13 datasets: 9 underrepresented, 4 control). Exp 1: underrepresented mean 17.1389 [0.0