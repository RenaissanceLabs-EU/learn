# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 7: Discovery, Cleaning, and Publish-Gate Hardening of the `eu-frontier-*` Suite**

---

## Abstract

Iteration 7 pivots the living paper from cross-repo contamination auditing (Iteration 5) and discovery/publish-gate hardening (Iteration 6) to a **full discovery → clean → re-audit → publish pipeline** for the `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, and `RenaissanceLabsEU/eu-frontier-rl` repositories. Twelve datasets were audited (8 underrepresented-language: pl, nl, it, es, pt, ro, sk, hr; 4 controls: sv, de, fr, en). The headline result is negative: **the pipeline produced zero publishable datasets**. Only 2 of 12 datasets (16.7%) reached the ≥80 publish gate (nl `HYUKI5/nvidia__HelpSteer3`, 89.79, grade B; sk `HYUKI5/OpenAssistant__oasst1`, 92.75, grade A); 9 of 12 (75.0%) scored 0.0 (grade F). Underrepresented-group mean score was 22.8175 (bootstrap 95% CI [0.0, 46.375]) vs. control 16.3375 (CI [0.0, 49.0125]); the +6.48 mean gap is not significant (paired permutation p = 1.0). Cleaning (exact-hash dedup, near-dup removal via `naiss-se/sv-embed-saga-v2` cosine ≥ 0.92, en-bleed/kanslisvenska filtering, schema/license normalization) removed 20.67% of rows on average (descriptive; no CI reported) but lifted the re-audited score by **0.0 points** (n = 5, 95% CI [0.0, 0.0], p = 1.0). Zero of 7 selected datasets were published (all decisions "hold"; the publish gate never triggered). The dtype ablation (auto/sft/preference/rl) shows zero-score repos stay at 0.0 in every dtype, while good repos collapse from 91.27 (auto) to 64.65 (sft), 66.76 (preference), and 0.0 (rl). Judge-vs-audit agreement is 4/6 (0.6667). All experiments use the single released black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`; no cross-model comparison is performed and no internal-training speculation is made. Prior-iteration numbers (Iterations 2–5) are carried in Appendix A and are **not re-verified** in this iteration.

---

## 1. Introduction

Sovereign European open models — Swedish-language instruction-tuned, preference-tuned, and RL-post-trained systems — depend on post-training data that is not only large but *linguistically faithful*, *machine-verifiable*, and *non-contaminated* across the SFT/DPO/RL suite. Iteration 1 established that the quality tooling's scalar `score` field is unusable for SFT (uniformly zero) and that grade-derived signals are the only usable quality signal. Iterations 2–4 established the per-repo curation baselines; Iteration 5 established the cross-repo contamination audit and v0.2 hardening pass; Iteration 6 established the discovery-and-publish pipeline's first (empty) yield. Iteration 7 asks the operational question for the **whole suite**: **can newly discovered European datasets (underrepresented EU languages, license-screened, deduplicated, Mistral-readiness-checked) be cleaned and published into the `eu-frontier-*` repositories?**

The Swedish case is the motivating anchor of this work. A Swedish-language control dataset (`nvidia/Granary-v2`, instruction domain) scored 0.0 (grade F), while the two passing underrepresented-language datasets (nl, sk) came from `HYUKI5`-prefixed repositories. This asymmetry — a Swedish control failing while non-Swedish underrepresented languages pass — is the central empirical fact of this iteration and is analyzed in §5.

**Scope.** Discovery, quality audit, cleaning/dedup, re-audit, Mistral-readiness spot-check, dtype ablation, and publish-gate verification. No new task construction is claimed.

---

## 2. Related Work

Post-training data curation for open models draws on three literatures. First, instruction-tuning and preference optimization: SFT on curated instruction corpora (Alpaca-style and LIMA-style curation) and DPO-style preference tuning (Rafailov et al., 2023) both depend on data whose format conformance and preference structure are machine-checkable, not merely plausible. Second, dataset quality measurement: scalar quality scores, grade-derived signals, and dimension-level breakdowns (schema, dedup, heuristics, diversity, safety, post-training) are increasingly used as publish gates; Iteration 1 of this living paper showed the scalar `score` field alone is unusable for SFT, motivating grade-derived gating. Third, contamination and deduplication: 13-gram overlap audits and embedding-based near-duplicate detection (cosine-similarity thresholding) are standard practice for verifying that training/eval data do not leak across repositories; Iteration 5 found the 13-gram audit non-verifiable in this suite. European-language post-training data remains underrepresented relative to English-centric corpora, which is the motivation for the underrepresented-language (pl, nl, it, es, pt, ro, sk, hr) discovery target in this iteration. All models in this paper are treated strictly as released black-box endpoints; no claims about internal training methods are made, and no cross-model generality is implied.

---

## 3. Methodology & Quality-Gating Pipeline

**Repositories.** Target repos: `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`.

**Model.** Every experiment in this iteration uses the single released black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow` (the "Hemma" model). No cross-model comparison is performed.

**Tooling (deterministic-first).**
- Discovery: `lab_tools.search_hf_datasets(query=..., lang=..., limit=15, open_only=True)` (the "Lab_Tools" discovery surface).
- Audit: `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")`.
- Cleaning/re-audit: local cleaning pipeline (exact-hash dedup; near-dup removal via `lab_tools.embed` with `naiss-se/sv-embed-saga-v2`, cosine ≥ 0.92 within-language; `en_bleed` and high-`kanslisvenska_per_100w` filtering via `text_metrics`; schema/license normalization) → `lab_tools.audit_dataset_quality(path, dtype="auto", eval_path="", max_rows=2000)`.
- Publish: `lab_tools.publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, min_quality_score=80.0)` — gate set to **80.0**, stricter than the 75.0 default.
- Statistics: bootstrap 95% CI on group mean scores (`bootstrap_ci`); paired permutation test (`paired_permutation_p`) on domain-matched underrepresented vs. control pairs.

**Schema and license normalization rules (explicitly).** The cleaning stage applies four rules, in order: (1) **Open-only discovery** — `open_only=True` restricts candidate datasets to open-licensed sources at search time; (2) **Schema normalization** — records are aligned to the target dtype's record format (SFT instruction/response, preference chosen/rejected, RL reward-bearing) before re-audit, so that format conformance is machine-checkable rather than assumed; (3) **License normalization** — candidates are screened to open/permissive licenses at discovery and re-checked at publish time; the exact license allowlist is not enumerated in the iteration-7 JSON summaries and is therefore not restated here; (4) **Publish-time gate** — a dataset is publishable only if its re-audited score ≥ 80.0 (stricter than the 75.0 default) and no critical flags remain; otherwise the decision is "hold". The publish call requires a `card_md` (dataset card) and a local JSONL; all seven selected datasets were held, so no card was ever published.

**Conditions — Experiment 1 (N = 12 datasets).** Underrepresented group (n = 8): pl, nl, it, es, pt, ro, sk, hr — one dataset per language, selected via keyword search (`"instruction"`, `"dialogue"`, `"legal"`). Control group (n = 4): sv, de, fr, en — same domains. Concrete queries: (1) `lang=pl, "instruction"`; (2) `lang=nl, "dialogue"`; (3) `lang=it, "legal"`; (4) `lang=es, "instruction"`; (5) `lang=pt, "dialogue"`; (6) `lang=ro, "instruction"`; (7) `lang=sk, "dialogue"`; (8) `lang=hr, "legal"`; (9) `lang=sv, "instruction"`; (10) `lang=de, "dialogue"`; (11) `lang=fr, "legal"`; (12) `lang=en, "instruction"`.

**Swedish-language anchors.** Three Swedish-specific artifacts recur throughout the pipeline and are worth naming explicitly. (i) The **sv control dataset** (`nvidia/Granary-v2`, instruction domain) is the Swedish-language control arm and scored 0.0 (grade F) — see Table 1. (ii) **`naiss-se/sv-embed-saga-v2`** is the Swedish embedding endpoint used for near-duplicate removal (cosine ≥ 0.92 within-language); it is the only embedding model in the suite and is therefore the Swedish-specific dedup mechanism. (iii) **`kanslisvenska_per_100w`** is the bureaucratic-Swedish density metric (kanslisvenska = "bureaucratese"); records with high density are filtered out. Illustratively (not a measured value), a kanslisvenska-style sentence such as *"Det åligger den sökande att inkomma med fullständiga handlingar senast den 31 december"* ("the applicant shall submit complete documentation by December 31") is the register the filter targets, as opposed to plain Swedish prose. The `en_bleed` filter complements it by removing records with English-bleed.

---

## 4. Results

### 4.1 Experiment 1 — Discovery & quality audit (N = 12)

Table 1 reports the per-dataset audit results. The two passing datasets are both `HYUKI5`-prefixed; the nine zero-score datasets are dominated by two repos (`nvidia/Granary-v2` in 4 datasets, `G4KMU/LEMUR` in 3 datasets).

| # | Lang | Domain | Group | Repo | Score | Grade | Verdict | Judge-ready |
|---|------|--------|-------|------|-------|-------|---------|-------------|
| 1 | pl | instruction | underrep. | nvidia/Granary-v2 | 0.0 | F | null | no |
| 2 | nl | dialogue | underrep. | HYUKI5/nvidia__HelpSteer3 | 89.79 | B | ready | yes |
| 3 | it | legal | underrep. | G4KMU/LEMUR | 0.0 | F | null | no |
| 4 | es | instruction | underrep. | nvidia/Granary-v2 | 0.0 | F | null | no |
| 5 | pt | dialogue | underrep. | RodrigoFlorencio/duvidas-saude-ptbr | 0.0 | F | null | no |
| 6 | ro | instruction | underrep. | nvidia/Granary-v2 | 0.0 | F | null | no |
| 7 | sk | dialogue | underrep. | HYUKI5/OpenAssistant__oasst1 | 92.75 | A | ready | yes |
| 8 | hr | legal | underrep. | G4KMU/LEMUR | 0.0 | F | null | no |
| 9 | sv | instruction | control | nvidia/Granary-v2 | 0.0 | F | null | no |
| 10 | de | dialogue | control | AIMindLink/QuantumLullaby-EN-PDF | 65.35 | D | needs_cleaning | no |
| 11 | fr | legal | control | G4KMU/LEMUR | 0.0 | F | null | no |
| 12 | en | instruction | control | 3dcodeverse/3dcodeverse-2m | 0.0 | F | null | no |

Group means: underrepresented 22.8175 (95% CI [0.0, 46.375]) vs. control 16.3375 (CI [0.0, 49.0125]); mean difference (under − ctrl) = +6.48, paired permutation p = 1.0 (h1_supported = false). Domain-matched means: dialogue 60.8467 (under) vs. 65.35 (ctrl); instruction 0.0 vs. 0.0; legal 0.0 vs