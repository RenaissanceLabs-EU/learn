# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Title:** Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models
**Iteration:** 17 | **Lab:** RenaissanceLabs | **Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** Semantic search over the 1,151,565-dataset HF corpus, restricted to `open_only=True, permissive_only=True, min_rows=100`, returns ≥12 real post-training candidates (chat/preference/qa shapes) across EU languages (sv, de, fr, es, it, pl, nl, en) with ≥80% passing `audit_hf_dataset_sample` (score ≥ 80, 0 critical flags). *Falsifier:* fewer than 12 candidates or >40% failing audit.
- **H2 (Quality lift):** The assembled, deduplicated SFT/DPO/RL suites (≥100 rows each, exact `source_repo` provenance) score ≥80 on `audit_dataset_quality` with 0 critical flags, and beat a naive unfiltered baseline (top-12 raw rows, no dedup/cleaning) by a paired margin ≥5 points. *Falsifier:* cleaned suite ≤ baseline, or any repo fails the ≥75/≥100/0-critical gate.
- **H3 (Sovereign fit):** European-language-tagged candidates (sv/de/fr/es/it/pl/nl) carry meaningfully higher quality scores than generic English-only candidates (paired permutation test, p < 0.05). *Falsifier:* p ≥ 0.05 or no score gap.

---

## 2. Experiment 1 — Discovery & Audit (Exp 1)

**Model/tool IDs:** No LLM calls required for discovery; uses `lab_tools.semantic_search_hf_datasets(...)` (vector search over `hfmeta.db.vec.npy`), `lab_tools.list_org_datasets('openeurollm')`, `lab_tools.list_org_datasets('birgermoell')`, `lab_tools.list_org_datasets('naiss-se')`, and `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150)`. (LLM calls: 0; audits are local eval.)

**Queries (N=12, one per candidate slot):**
1. `"European multilingual instruction chat SFT dataset"` (lang="", limit=20)
2. `"Swedish instruction chat SFT dataset"` (lang="sv")
3. `"German French instruction chat SFT dataset"` (lang="de"/"fr")
4. `"Spanish Italian Portuguese preference pairs DPO"` (lang="es"/"it")
5. `"Polish Dutch preference pairs DPO"` (lang="pl"/"nl")
6. `"European DPO preference pairs"` (lang="")
7. `"verifiable math reasoning RLVR dataset"` (lang="")
8. `"verifiable code reasoning RLVR dataset"` (lang="")
9. `"European math word problem verifiable answer dataset"` (lang="de"/"fr")
10. `"Swedish verifiable QA dataset"` (lang="sv")
11. `"openeurollm SFT chat"` via `list_org_datasets('openeurollm', limit=40)`
12. `"birgermoell preference or chat dataset"` via `list_org_datasets('birgermoell', limit=40)`

**Conditions:** Top 12 deduplicated candidates (by `id`) audited with `audit_hf_dataset_sample(..., max_rows=150, out_jsonl=...)`; record `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`, `license_class`, `languages`, `shapes`.

**Metrics:** per-candidate score; % passing (score ≥80, 0 critical flags); language coverage; license-class distribution. **Stats:** bootstrap CI (`bootstrap_ci(scores, n_boot=2000)`) on the passing-candidate score distribution; paired permutation test (`paired_permutation_p`, n_perm=5000) of EU-language vs. generic-English candidate scores (H3).

---

## 3. Experiment 2 — Assembly, Cleaning & Publishing (Exp 2)

**Tool IDs:** `lab_tools.audit_dataset_quality(path, dtype='sft'/'preference'/'rl')`, `lab_tools.publish_eu_dataset_repo('sft'|'dpo'|'rl', local_jsonl, card_md, filename="data/train.jsonl", min_quality_score=75.0, min_rows=100)`. No LLM calls; all rows verbatim from audited HF datasets (strict provenance — no hand-coded rows).

**Conditions:**
- **SFT suite:** ≥300 real rows (target ~100+ per language cluster sv/de/fr/es/it/pl/nl/en), deduped by normalized prompt hash, cleaned (strip empty/broken rows, drop rows failing quality gate), each row tagged with exact `source_repo`.
- **DPO suite:** ≥100 preference pairs (chosen/rejected), deduped, quality-gated.
- **RL suite:** ≥100 verifiable-answer tasks (math/code/QA), deduped, quality-gated.
- **Baseline (for H2):** naive unfiltered top-12 raw rows per suite, same audit path.

**Metrics:** `audit_dataset_quality` score/grade/critical_flags per suite and baseline; row counts; provenance completeness (100% rows with `source_repo`); publish gate pass/fail. **Stats:** paired permutation test (`paired_permutation_p`, n_perm=5000) of cleaned-suite vs. baseline scores per suite; bootstrap CI on final suite scores.

**Publishing:** `publish_eu_dataset_repo` for `eu-frontier-sft` (priority), `eu-frontier-dpo`, `eu-frontier-rl`; card_md documents sources, licenses, row counts, audit scores.

---

## 4. Compute budget

- LLM calls: **0** (discovery/audit/publish are vector-search + local eval; no chat_model calls needed). If a spot-check LLM pass is added, cap at ≤16 calls, max_tokens=450–600, temperature 0.4 — well under 60 total.
- Audits: 12 × `audit_hf_dataset_sample` (≤150 rows each) + 3–6 `audit_dataset_quality` runs (≤2000 rows) — all local, no heavy downloads (streaming).
- Total wall-clock: ~10–15 min on Mac mini; no GPU required.

**Deliverables:** 3 published repos (≥100 rows each, score ≥80, 0 critical flags), `discovery_audit.json`, `suite_quality.json`, and this proposal as living paper iteration 17.