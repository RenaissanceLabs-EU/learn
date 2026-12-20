# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Living Paper Iteration 16 | RenaissanceLabsEU | Target repos: `eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`**

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery):** Semantic vector search over the 1.15M-dataset HF corpus (`semantic_search_hf_datasets`) with EU-language-targeted queries surfaces ≥12 real, permissively licensed post-training candidates (SFT chat / DPO preference / verifiable RLVR) with ≥100 rows each, and the top-scoring candidates (score ≥ 80, 0 critical flags) are concentrated in `sv/de/fr/es/it/pl/nl/en` — not in pretrain web crawls. *Falsifier:* <12 candidates pass `open_only=True, permissive_only=True, min_rows=100`, or top-12 audits show critical flags on >30% of candidates.
- **H2 (Quality lift):** After cleaning + deduplication (exact-hash + embedding-near-dup removal via `naiss-se/sv-embed-saga-v2`), the assembled SFT/DPO/RL rows achieve a strictly higher `audit_dataset_quality` score than the raw union of source rows (paired per-row comparison). *Falsifier:* paired permutation test p ≥ 0.05, or mean lift ≤ 0.
- **H3 (Publishability):** ≥100 real, deduplicated rows per repo pass the publish gate (score ≥ 75, 0 critical flags, ≥100 rows) for all three repos (SFT/DPO/RL). *Falsifier:* any repo fails the gate after one cleaning pass.

---

## 2. Experiment 1 — Discovery & Audit (N = 12 search queries → 12 audits)

**Tools / models (exact IDs):**
- Discovery: `lab_tools.semantic_search_hf_datasets(query, lang=..., limit=20, open_only=True, permissive_only=True, min_rows=100)` — embeddings from `naiss-se/sv-embed-saga-v2`.
- Org cross-check: `list_org_datasets('openeurollm')`, `list_org_datasets('birgermoell')`, `list_org_datasets('naiss-se')`, `list_org_datasets('RenaissanceLabsEU')`.
- Audit: `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, out_jsonl=...)` — deterministic `dataset_quality.py eval`; **no LLM calls**.

**Conditions / concrete queries (N = 12):**

| # | Query (lang) | Target |
|---|---|---|
| 1 | "European multilingual instruction chat SFT dataset" (sv) | SFT |
| 2 | "Swedish instruction following chat SFT" (sv) | SFT |
| 3 | "German French instruction chat SFT" (de/fr) | SFT |
| 4 | "Spanish Italian Portuguese chat SFT" (es/it) | SFT |
| 5 | "Polish Dutch instruction chat SFT" (pl/nl) | SFT |
| 6 | "European DPO preference pairs" (sv/de) | DPO |
| 7 | "German French preference pairs DPO" (de/fr) | DPO |
| 8 | "Multilingual European RLHF preference dataset" (en) | DPO |
| 9 | "Verifiable math reasoning RLVR dataset" (en) | RL |
| 10 | "Code generation verifiable rewards RLVR" (de/en) | RL |
| 11 | "European math word problems verifiable answers" (sv/fr) | RL |
| 12 | "Swedish/European QA with verifiable answers" (sv) | RL |

**Selection:** dedupe by `id` across queries; take top 12 by audit score (not raw search score).

**Metrics:** per-candidate `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`; row counts; license class; language coverage. Bootstrap CI (`bootstrap_ci`, n_boot=2000, 95%) over the 12 audit scores.

**Statistical test:** paired comparison of audit score vs. source-dataset search score is descriptive; the confirmatory test is in Exp 2 (paired permutation on cleaned vs. raw).

**LLM calls:** 0 (audits are deterministic). Optional 4-call spot-check with `hemma-inkling-2-mini-v0.7` (temperature 0.4, max_tokens 450) to sanity-check 4 sampled rows — only if audit flags are ambiguous.

---

## 3. Experiment 2 — Assembly, Cleaning & Publishing (N = 3 repos × ≥100 rows)

**Tools:** `audit_hf_dataset_sample(..., out_jsonl=...)` → local JSONL; cleaning pipeline (exact-dup hash on normalized text + near-dup via `embed()` cosine ≥ 0.97); `audit_dataset_quality(path, dtype='sft'/'preference'/'rl')`; `publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, min_quality_score=75.0, min_rows=100)`.

**Conditions (N = 3):** one assembled dataset per repo — `sft` (chat rows), `dpo` (preference rows), `rl` (verifiable-answer rows). Provenance: every row carries verbatim `source_repo` from its audited source; **no hand-coded rows**.

**Metrics:** rows kept/removed (dup rate), audit `score` pre- vs. post-cleaning, `critical_flags` count, license/language coverage, publish gate pass/fail.

**Statistical test:** paired per-row quality comparison (pre- vs. post-cleaning scores on the retained row set) via `paired_permutation_p(a, b, n_perm=5000)`; bootstrap CI on the mean lift. Success = p < 0.05 **and** mean lift > 0 **and** all three repos pass the publish gate.

**LLM calls:** ≤ 12 (optional `hemma-inkling-2-mini-v0.7` spot-checks of 4 rows/repo, max_tokens 450).

---

## 4. Compute Budget

| Component | LLM calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 discovery + audits | 0 (+4 optional) | 450 | 12 searches + 12 audits, all deterministic/streaming |
| Exp 2 cleaning + audits | 0 (+12 optional) | 450 | 3 audits + 3 publish gates |
| **Total** | **≤ 16** | ≤ 600 | Well under the 60-call / 15-min budget |

Embeddings (`sv-embed-saga-v2`) and audits run locally/streaming; no heavy downloads.

---

## 5. Deliverables & Risks

- **Deliverables:** `eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl` (≥100 rows each, score ≥ 80 target, 0 critical flags) + audit JSONs + this proposal.
- **Risks:** (a) EU-language SFT candidates may be thin → fall back to `openeurollm`/`birgermoell` org lists before relaxing filters; (b) DPO/RL candidates may under-score → keep only ≥80-score rows, report shortfall honestly rather than padding with synthetic rows; (c) near-dup removal may drop rows below 100 → re-audit and report actual counts, never fabricate.

**Bottom line:** H1–H3 are each falsifiable with the tools listed; the pipeline is fully deterministic except ≤16 optional LLM spot-checks, keeping it fast and reproducible.