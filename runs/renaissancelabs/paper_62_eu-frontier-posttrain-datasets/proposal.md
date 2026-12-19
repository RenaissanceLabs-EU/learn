# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Title:** Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models
**Living Paper:** Iteration 12 · **Lab:** RenaissanceLabsEU · **Date:** (run date) · **Status:** Proposal — pre-registration of hypotheses, conditions, and gates before any data is pulled.

---

## 0. Scope & Non-Goals

- **In scope:** Real, permissively licensed European SFT chat, DPO preference, and verifiable RLVR datasets discovered via `lab_tools.semantic_search_hf_datasets` (1,151,565 datasets), `list_org_datasets('openeurollm' | 'birgermoell' | 'naiss-se' | 'RenaissanceLabsEU')`, audited via `audit_hf_dataset_sample`, cleaned/deduplicated, and published to `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`.
- **Out of scope:** Pretrain web crawls (`c4`, `wikipedia`, `HPLT`, `openfoodfacts`), toy synthetic stubs, hand-coded rows, fake `source_repo` tags. Every uploaded row must be verbatim from a real audited HF dataset.
- **Quality gates (hard):** ≥100 real rows per repo · `audit_dataset_quality` score ≥80 (publish gate ≥75) · 0 critical flags · 100% provenance (`source_repo`, `license`, `license_class`, `languages`).

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** ≥60% of the top-12 audited European post-training candidates score ≥80 with 0 critical flags. *Falsifier:* audit mean <80 or >5/12 candidates with critical flags → reject H1.
- **H2 (Cleaning lift):** Dedup + license/language filtering raises the audit quality score by ≥5 points (paired, same candidate set). *Falsifier:* paired permutation test p ≥ 0.05 or mean lift <5 → reject H2.
- **H3 (Gate pass):** All three published repos pass the publish gate (≥100 rows, score ≥75, 0 critical flags) with 100% provenance completeness. *Falsifier:* any repo fails gate or provenance check → reject H3.

---

## 2. Experiment 1 — Discovery & Audit of European Post-Training Candidates

**Tools / IDs:** `semantic_search_hf_datasets` (primary, open_only=True, permissive_only=True, min_rows=100); `list_org_datasets('openeurollm')`, `list_org_datasets('birgermoell')`, `list_org_datasets('naiss-se')`; `audit_hf_dataset_sample(repo_id, split='train', max_rows=150, out_jsonl=...)`. Optional LLM judge: `hemma-inkling-2-mini-v0.7` (local, :8089) — **not** a hub model — for a 4-point rubric (instruction clarity, language fit, no refusal/toxicity, verifiability), max_tokens=450.

**Queries (N=10, fixed):**
1. `"European multilingual instruction chat SFT dataset"` (sv, de, fr, es, it, pl, nl, en)
2. `"Swedish instruction chat SFT dataset"`
3. `"German French DPO preference pairs"`
4. `"European preference pairs DPO"`
5. `"verifiable math reasoning RLVR dataset"`
6. `"verifiable code reasoning RLVR dataset"`
7. `"European math word problems verifiable answers"`
8. `"European multilingual QA SFT"`
9. `"European code instruction dataset"`
10. `"European reasoning preference dataset"`

**Conditions:**
- **C1 (European):** candidates with EU-language tags (sv/de/fr/es/it/pl/nl/en) and permissive license (`cc-by-*`, `mit`, `apache-2.0`, `odc-*`).
- **C2 (Non-European control):** top-scoring non-EU-language candidates returned by the same queries, matched 1:1 by query.
- **N = 12 candidates** (6 C1 + 6 C2), each audited on ≤150 streamed rows.

**Metrics:** audit `score`, `grade`, `critical_flags`, `dimensions` (completeness, consistency, language fit, verifiability), `top_issues`; optional LLM-judge mean (4-pt scale).

**Statistics:**
- Bootstrap CI (n_boot=2000, 95%) on mean audit score per condition.
- Paired permutation test (n_perm=5000) on C1 vs C2 paired by query → p < 0.05 = significant European lift.
- H1 check: fraction of C1 candidates with score ≥80 and 0 critical flags.

**Budget:** 12 audits (no LLM) + ≤16 judge calls × ~450 tokens ≈ **≤16 LLM calls** (well under 60).

---

## 3. Experiment 2 — Assembly, Cleaning & Quality Lift, then Publish

**Tools / IDs:** embeddings via `naiss-se/sv-embed-saga-v2` (`lab_tools.embed`) for dedup; `audit_dataset_quality(path, dtype='sft'|'preference'|'rl')` pre- vs post-clean; `publish_eu_dataset_repo('sft'|'dpo'|'rl', ...)`. Optional judge: `hemma-inkling-2-mini-v0.7`, max_tokens=450.

**Assembly plan (≥300 real rows total):**
- `eu-frontier-sft`: ≥120 SFT rows (chat shape), ≥8 EU languages, dedup by cosine >0.92 on `sv-embed-saga-v2` embeddings (keep highest-audit-score row).
- `eu-frontier-dpo`: ≥90 preference rows (chosen/rejected pairs), license-verified.
- `eu-frontier-rl`: ≥90 verifiable RLVR rows (math/code with checkable answers).

**Conditions:**
- **C1 (raw):** rows as audited, pre-dedup.
- **C2 (cleaned):** post-dedup + license/language/quality filter (score ≥80, 0 critical flags).
- **N = 3 repos × 1 audit each**, plus per-repo provenance completeness check.

**Metrics:** row count, audit `score`/`grade`/`critical_flags`, dedup rate, provenance completeness (% rows with `source_repo`+`license`+`languages`), per-language coverage.

**Statistics:**
- Paired permutation test (n_perm=5000) on pre- vs post-clean audit scores (paired by repo) → H2.
- Bootstrap CI on post-clean mean score per repo.
- Gate check: publish only if ≥100 rows, score ≥75 (target ≥80), 0 critical flags, 100% provenance → H3.

**Budget:** 3 pre-audits + 3 post-audits (no LLM) + ≤16 judge calls × ~450 tokens ≈ **≤16 LLM calls** (≤60 total).

---

## 4. Compute Budget Summary (Mac mini, ≤15 min/experiment)

| Experiment | LLM calls | max_tokens | Audit calls | Embeddings |
|---|---|---|---|---|
| Exp 1 | ≤16 (judge) | 450 | 12 | 0 |
| Exp 2 | ≤16 (judge) | 450 | 6 | ~300 texts (fast, no LLM) |
| **Total** | **≤32** | 450–600 | 18 | ~300 |

No hub-model calls required; `hemma-inkling-2-mini-v0.7` (local :8089) is the only LLM used, so no external latency risk. All audits stream ≤150 rows (zero heavy download).

---

## 5. Deliverables & Reproducibility

- `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl` (published via `publish_eu_dataset_repo`).
- `results/exp1_audit.json`, `results/exp2_quality.json`, `results/provenance.jsonl` (per-row `source_repo`, `license`, `languages`).
- Fixed query list, fixed seeds, bootstrap/permutation settings (n_boot=2000, n_perm=5000) recorded for re-run.

**Decision rule:** If H1 fails (<60% C1 candidates pass), fall back to the best-scoring real candidates and report the shortfall honestly rather than padding with synthetic rows. If H2 fails, publish the cleaned set anyway (gate is score ≥75) but flag the lift as unsupported. If H3 fails, do not publish — fix provenance and re-audit.