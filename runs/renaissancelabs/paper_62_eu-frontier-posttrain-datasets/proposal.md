# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Title:** Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models
**Iteration:** 11 (Living Paper)
**Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`
**Primary tools:** `lab_tools.semantic_search_hf_datasets`, `lab_tools.list_org_datasets`, `lab_tools.audit_hf_dataset_sample`, `lab_tools.audit_dataset_quality`, `lab_tools.publish_eu_dataset_repo`, `lab_tools.embed`, `lab_tools.text_metrics`, `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** Semantic vector search over the full 1.15M-dataset index (`semantic_search_hf_datasets`, permissive-only, `min_rows=100`) returns ≥ 12 real, non-pretrain European post-training candidates (SFT chat / DPO preference / verifiable RLVR) across sv/de/fr/es/it/pl/nl/en, of which ≥ 8 pass audit with `score ≥ 80` and 0 critical flags. *Falsified if* fewer than 8 candidates clear the gate.
- **H2 (Quality lift):** A cleaned, deduplicated assembly of ≥ 300 real rows (≥ 100 per repo) scores ≥ 80 on `audit_dataset_quality` (grade ≥ B) with 0 critical flags, and beats the raw top-1 candidate by a bootstrap-significant margin (95% CI of mean score difference excludes 0). *Falsified if* the assembled suite does not beat the best single source or falls below 80.
- **H3 (Provenance integrity):** 100% of published rows carry a verifiable `source_repo` tag matching an audited HF dataset, and 0 rows are hand-coded/synthetic. *Falsified if* any row lacks provenance or fails the `audit_dataset_quality` contamination/provenance check.

---

## 2. Experiment 1 — Discovery & Audit of European Post-Training Datasets

**Objective:** Enumerate and audit real European post-training candidates.

**Conditions / queries** (all via `semantic_search_hf_datasets(query, lang=..., limit=20, open_only=True, permissive_only=True, min_rows=100)`):

| # | Query | lang | Expected shape |
|---|-------|------|----------------|
| 1 | "European multilingual instruction chat SFT dataset" | "" | chat |
| 2 | "Swedish instruction chat SFT dataset" | sv | chat |
| 3 | "German French DPO preference pairs" | de/fr | preference |
| 4 | "European preference ranking DPO dataset" | "" | preference |
| 5 | "verifiable math code reasoning RLVR dataset" | "" | qa/rl |
| 6 | "European math reasoning verifiable answer dataset" | de/fr/es | qa/rl |
| 7 | "European multilingual SFT chat dataset" | es/it/pl/nl | chat |

Plus `list_org_datasets('openeurollm')`, `list_org_datasets('birgermoell')`, `list_org_datasets('naiss-se')`, `list_org_datasets('RenaissanceLabsEU')` (limit=40 each) to capture org-curated candidates not surfaced by vector search.

**Audit:** Top 12 deduplicated candidates (by `id`, score) via `audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto", out_jsonl=...)`. Record `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`, `rows`, `license_class`, `languages`.

**Metrics:** per-candidate audit score; fraction passing `score ≥ 80` & 0 critical flags; per-language coverage; license-class distribution.

**Stats:** bootstrap CI (`bootstrap_ci`, n_boot=2000) over the 12 audit scores; paired comparison of audit score vs. search `score` (Spearman/paired permutation via `paired_permutation_p`) to test whether vector-search rank predicts audit quality.

**N:** 12 audited candidates (7 search queries + 4 org listings, deduplicated). **LLM calls: 0** (audit is rule/embedding-based, not LLM-judged).

---

## 3. Experiment 2 — Assembly, Quality Verification & Publication

**Objective:** Build ≥ 300 real, cleaned, deduplicated rows across the three repos and publish.

**Pipeline:**
1. From Exp 1, select passing candidates per repo:
   - **SFT** (`eu-frontier-sft`): chat-shaped candidates, ≥ 100 rows, target ~150–180 rows.
   - **DPO** (`eu-frontier-dpo`): preference-shaped candidates, ≥ 100 rows, target ~110–150 rows.
   - **RL** (`eu-frontier-rl`): verifiable math/code/reasoning candidates, ≥ 100 rows, target ~100–150 rows.
2. Clean: drop rows with missing/empty prompt or response, drop non-permissive-license rows, deduplicate by normalized text hash (exact + near-dup via `embed` cosine > 0.97), keep verbatim content with `source_repo` provenance tag.
3. Verify: `audit_dataset_quality(path, dtype='sft'|'preference'|'rl', max_rows=2000)` per repo; require `score ≥ 80`, 0 critical flags, ≥ 100 rows.
4. Publish via `publish_eu_dataset_repo('sft'|'dpo'|'rl', local_jsonl, card_md, min_quality_score=75.0, min_rows=100)` (gate is 75/100/0-critical; our internal bar is stricter: 80/100/0).

**Metrics:** rows per repo; mean audit score per repo (bootstrap CI); dedup rate; per-language row counts; provenance coverage (% rows with valid `source_repo`).

**Stats:** paired permutation test (`paired_permutation_p`, n_perm=5000) of assembled-suite audit score vs. best single source candidate per repo; bootstrap CI on mean score. H2 requires the assembled suite to exceed the best single source with CI excluding 0.

**N:** ~300–450 rows total (≥ 100/repo). **LLM calls: 0** for assembly/audit; optional 1–2 `chat_model` spot-checks (see budget).

---

## 4. Compute Budget (≤ 60 LLM calls, ≤ 15 min on Mac mini)

| Stage | Model | Calls | max_tokens | Notes |
|-------|-------|-------|-----------|-------|
| Exp 1 (discovery + audit) | — (tool-native) | 0 | — | 7 searches + 4 org listings + 12 audits |
| Exp 2 (assembly + audit + publish) | — (tool-native) | 0 | — | embeddings via `naiss-se/sv-embed-saga-v2` (not LLM) |
| Optional spot-check (H1/H2 sanity) | `naiss-se/hemma-gemma-4-12b-v0.8-flow` | ≤ 8 | 450–600 | 2 prompts × 4 repos: verify published rows are coherent/European-flavored; temperature 0.4 |
| **Total LLM calls** | | **≤ 8** | | Well under 60; ~6–10 min |

No `chat_model` calls are required for the core pipeline; the 8 optional spot-checks are capped and only run if audits pass.

---

## 5. Risks & Mitigations

- **Sparse European RLVR data:** if verifiable-RLVR candidates are thin, fall back to `qa`-shaped verifiable-answer datasets and document the substitution; do NOT fabricate RL rows.
- **Audit gate failures:** drop failing candidates; re-search with narrower `lang=` filters rather than lowering the quality bar.
- **Dedup collapse:** if near-dup removal pushes a repo below 100 rows, add the next-best passing candidate from Exp 1.
- **Provenance:** rows are copied verbatim from audited `out_jsonl` files with `source_repo` recorded at extraction time; no hand-coded rows anywhere.

**Deliverables:** 3 published repos (`eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`), each ≥ 100 real rows, score ≥ 80, 0 critical flags, full provenance; plus `discovery_audit.json`, `assembly_report.json`, and this proposal.