# Research Proposal: Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper Iteration 14 | Renaissance Labs | Target repos: `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`**

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** Semantic search over the 1.15M-dataset HF corpus returns ≥12 real, permissively licensed European post-training candidates (SFT chat / DPO preference / verifiable RLVR) with `score ≥ 80` and 0 critical flags, across EU languages (sv, de, fr, es, it, pl, nl, en). *Falsified if <12 candidates pass the audit bar.*
- **H2 (Provenance lift):** Datasets from EU-affiliated orgs (`openeurollm`, `birgermoell`, `naiss-se`) score significantly higher on `dataset_quality.py eval` (score, dimensions) than general-search candidates matched on size/language. *Falsified if paired permutation p ≥ 0.05.*
- **H3 (Assembly quality):** After cleaning + deduplication (exact + near-dup via `embed` cosine ≥ 0.95), the assembled SFT/DPO/RL suites retain ≥ 100 rows each with `audit_dataset_quality` score ≥ 80 and 0 critical flags, and quality does not degrade vs. the raw candidate mean. *Falsified if any repo fails the publish gate or post-clean score < pre-clean mean − 2 points.*

---

## 2. Experiment 1 — Discovery & Audit of Real European Post-Training Candidates

**Tools (exact):**
- `lab_tools.semantic_search_hf_datasets(query, lang=..., limit=20, open_only=True, permissive_only=True, min_rows=100)`
- `lab_tools.list_org_datasets('openeurollm')` and `lab_tools.list_org_datasets('birgermoell')` (also `'naiss-se'`)
- `lab_tools.audit_hf_dataset_sample(repo_id, split='train', max_rows=150, out_jsonl=...)`

**Queries (N=12 concrete, one per candidate slot):**
1. `"European multilingual instruction chat SFT dataset"` (lang=sv)
2. `"German French Swedish DPO preference pairs"` (lang=de)
3. `"verifiable math code reasoning RLVR dataset"` (lang=en)
4. `"European chat SFT dataset"` (lang=fr)
5. `"preference pairs DPO European"` (lang=es)
6. `"RLVR verifiable reasoning European languages"` (lang=it)
7. `"Polish Dutch instruction chat SFT"` (lang=pl)
8. `"Dutch European chat SFT"` (lang=nl)
9. `"European preference dataset"` (lang=en)
10. `"Swedish instruction tuning SFT"` (lang=sv)
11. `"German verifiable reasoning RLVR"` (lang=de)
12. `"French preference pairs DPO"` (lang=fr)

Plus org-listing pass: `list_org_datasets('openeurollm', limit=40)` and `list_org_datasets('birgermoell', limit=40)`; union with search hits, dedupe by `id`, keep top **12 candidates** (≥100 rows, permissive license, real post-training shapes: chat/preference/qa).

**Conditions:**
- *Arm A (EU-org):* candidates from `openeurollm` / `birgermoell` / `naiss-se` orgs.
- *Arm B (general search):* top non-EU-org candidates from the 12 queries.
- Each candidate audited once (`max_rows=150`, streamed, zero heavy download).

**Metrics per candidate:** `score`, `grade`, `verdict`, `critical_flags`, `dimensions` (fluency, instruction-following, verifiability, dedup), `rows`, `license_class`.

**Statistics:**
- Bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000, 95%) over per-candidate scores within each arm.
- **Paired permutation test** (`lab_tools.paired_permutation_p`, n_perm=5000) on matched candidate pairs (Arm A vs Arm B on size/language) to test H2.
- Report effect size (mean Δ score) with CI.

**LLM calls:** 0 required (audits are local `dataset_quality.py eval`). Optional spot-check: ≤6 `chat_model` calls (`naiss-se/hemma-gemma-4-12b-v0.7`, temperature=0.4, max_tokens=450) to sanity-check verifiable RLVR answer correctness on 6 sampled rows — only if audit flags are ambiguous.

---

## 3. Experiment 2 — Assembly, Cleaning & Publishing

**Tools (exact):**
- `lab_tools.audit_hf_dataset_sample(..., out_jsonl=...)` → per-candidate raw JSONL
- `lab_tools.embed(texts)` (`naiss-se/sv-embed-saga-v2`) for near-duplicate detection (cosine ≥ 0.95 → drop)
- `lab_tools.text_metrics(text)` (kanslisvenska, en_bleed, LIX) for cleaning filters
- `lab_tools.audit_dataset_quality(path, dtype='sft'|'preference'|'rl', max_rows=2000)`
- `lab_tools.publish_eu_dataset_repo('sft'|'dpo'|'rl', local_jsonl, card_md, filename='data/train.jsonl', min_quality_score=75.0, min_rows=100)`

**Design:**
- **N=300+ real rows** total: ≥100 SFT (chat), ≥100 DPO (preference), ≥100 RL (verifiable), each row carrying exact `source_repo` provenance (verbatim from the audited HF dataset — no hand-coded rows).
- **Cleaning pipeline:** drop rows with critical flags; drop near-dups (embed cosine ≥ 0.95); drop rows failing language/license filter; keep exact `source_repo`, `license`, `split`, `row_idx`.
- **Conditions:** pre-clean vs post-clean audit of the same assembled JSONL (paired by row).
- **Metrics:** `audit_dataset_quality` score/grade/critical_flags per repo; row counts; per-language coverage.
- **Statistics:** bootstrap CI on post-clean scores; paired permutation test (pre vs post-clean, paired by row) to confirm cleaning does not degrade quality (H3).
- **Publish gate:** ≥100 rows, score ≥ 75 (target ≥80), 0 critical flags — else iterate (swap in next-best candidate) rather than force-publish.

**LLM calls:** ≤12 (`hemma-inkling-2-mini-v0.7`, temperature=0.4, max_tokens=450) for spot-verification of RLVR answer correctness on ~12 sampled RL rows; all other steps are local.

---

## 4. Compute Budget (Mac mini, ≤15 min/experiment)

| Component | Calls | max_tokens | Est. time |
|---|---|---|---|
| Exp 1: 12 searches + 2 org lists + 12 audits | 0 LLM | — | ~8–10 min (streaming) |
| Exp 1 optional spot-check | ≤6 | 450 | ~2 min |
| Exp 2: embeds + audits + publish | ≤12 | 450 | ~5–8 min |
| **Total LLM calls** | **≤18** | **≤450** | **≤15 min/experiment** |

Well under the 60-call / 15-minute ceiling. All discovery/audit/publish steps are local or streamed; no heavy downloads.

---

## 5. Deliverables & Success Criteria

- `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl` — each ≥100 real rows, score ≥80 (gate ≥75), 0 critical flags, full `source_repo` provenance, EU-language coverage (sv/de/fr/es/it/pl/nl/en).
- `results/exp1_audit.json` (per-candidate scores + CIs + permutation p), `results/exp2_assembly.json` (pre/post-clean audits + publish receipts), `results/provenance.jsonl` (row → source_repo map).
- **Falsification checklist:** H1 fails if <12 candidates pass; H2 fails if p ≥ 0.05; H3 fails if any repo misses the publish gate or post-clean score drops >2 points vs pre-clean.