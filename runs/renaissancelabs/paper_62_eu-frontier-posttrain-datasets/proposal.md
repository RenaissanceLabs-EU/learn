# Research Proposal: Curating a Frontier European Post-Training Dataset Suite — European DPO Preference Curation & Publishing v0.1

**Living Paper Iteration 3 | Target repo: `RenaissanceLabsEU/eu-frontier-dpo`**

---

## 1. Hypotheses (falsifiable)

- **H1 (Gating improves quality):** Applying strict preference-quality gates (non-empty distinct chosen/rejected, zero leaked CoT, length-ratio within [0.5, 2.0], low tie/identical rate) to raw European DPO candidates raises the `dataset_quality.py --type preference` score by ≥ 10 points (mean, bootstrap 95% CI excludes 0) versus the unfiltered pool.
- **H2 (Source heterogeneity):** Datasets from `naiss-se` / `openeurollm` / `birgermoell` differ significantly in preference-quality score (Kruskal–Wallis or paired permutation vs. HF-wide baseline), i.e., curation source matters more than raw size.
- **H3 (Filtering is safe):** The filtered v0.1 set retains ≥ 80% of usable pairs and passes the publish gate (`min_quality_score=75.0`) with zero critical flags, without collapsing language/domain diversity (no language > 60% of the final set).

---

## 2. Experiment 1 — Discovery & Audit of European Preference Datasets

**Sources (exact IDs via discovery, not hardcoded):**
- `lab_tools.list_org_datasets('birgermoell')`, `list_org_datasets('openeurollm')`, `list_org_datasets('naiss-se')`, `list_org_datasets('RenaissanceLabsEU')` — filter to preference/DPO/RL-tagged or `preference`-shaped entries.
- `lab_tools.search_hf_datasets(query='preference'|'dpo'|'rlhf'|'orpo', lang='sv'/'de'/'fr'/'es'/'it'/'pl'/'nl', limit=15)`.

**Conditions:** N = 12–16 candidate datasets (target 14), each audited with `lab_tools.audit_hf_dataset_sample(repo_id, split='train', max_rows=150, dtype='preference')`. No LLM calls required (audits are deterministic); if any sample needs a model-based check, use `"hemma-inkling-2-mini-v0.7"` (local, :8089) only for spot-checking idiom/CoT leakage on ≤ 16 rows.

**Metrics per dataset:**
- `score`, `grade`, `verdict`, `critical_flags`, `dimensions` (from audit).
- Chosen/rejected length ratio, tie/identical rate, empty-pair rate, CoT-leak flag (keyword/structure scan), European-idiom cleanliness (`text_metrics`: `kanslisvenska_per_100w`, `en_bleed`, `sv_diacritics_per_100w` for Swedish rows; analogous heuristics for de/fr/es).

**Statistics:** bootstrap 95% CI on mean score (`bootstrap_ci`, n_boot=2000); paired permutation test (`paired_permutation_p`, n_perm=5000) comparing per-dataset scores against the HF-wide baseline mean; Kruskal–Wallis across source orgs.

---

## 3. Experiment 2 — Filter, Normalize, Publish v0.1

**Conditions:** Take the top-k (k = 6–8) passing datasets from Exp 1. Normalize into unified schema: `prompt` / `chosen` / `rejected` + metadata (`source_repo`, `language`, `license`, `audit_score`, `length_ratio`, `tie_flag`). Apply gates: non-empty distinct chosen/rejected; length ratio ∈ [0.5, 2.0]; zero leaked CoT; tie rate < 5%; permissive license (MIT/Apache-2.0/CC-BY).

**Metrics:**
- `lab_tools.audit_dataset_quality(filtered_jsonl, dtype='preference')` vs. unfiltered pool (same rows) — Δscore, Δgrade, critical-flag count.
- Retention rate (pairs kept / pairs audited), language/domain distribution, `text_metrics` idiom stats on kept pairs.

**Statistics:** paired permutation test on per-pair quality deltas (n_perm=5000); bootstrap CI on Δscore; publish via `lab_tools.publish_eu_dataset_repo('dpo', filtered_jsonl, card_md, filename='data/train.jsonl', min_quality_score=75.0)`. Success = gate passes, `verdict` clean, repo live at `RenaissanceLabsEU/eu-frontier-dpo`.

---

## 4. Compute Budget

- Exp 1: 0–16 LLM calls (only optional CoT spot-check, `max_tokens=450`); audits are deterministic/local.
- Exp 2: 0–16 LLM calls (same spot-check budget); normalization + audits local.
- **Total ≤ 32 LLM calls**, each ≤ 450–600 max_tokens, well under the 60-call / 15-minute cap on Mac mini. No training, no embeddings beyond optional `sv-embed-saga-v2` diversity check (≤ 200 texts, one batched call).

**Deliverable:** v0.1 of `RenaissanceLabsEU/eu-frontier-dpo` + updated living paper with Exp 1/2 results, gate thresholds, and Δscore evidence.