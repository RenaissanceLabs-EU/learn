# Research Proposal: Curating a Frontier European Post-Training Dataset Suite (SFT / DPO / RL) for Sovereign Open Models

**Living Paper Iteration 20 | Renaissance Labs | ACL/NeurIPS standards**

---

## 0. Scope & Constraints

- **Target repos (publish/upgrade):** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`
- **Hard gates (from `publish_eu_dataset_repo`):** ≥ 100 real rows per repo, quality score ≥ 75 (target ≥ 80), 0 critical flags, every row verbatim from a real audited HF dataset with `source_repo` provenance — **no synthetic toy rows, no pretrain crawls (c4/wikipedia/HPLT/openfoodfacts)**.
- **Languages:** sv, de, fr, es, it, pl, nl, en (European-first, English as fallback for coverage).
- **Primary tools:** `semantic_search_hf_datasets`, `list_org_datasets('openeurollm'|'birgermoell'|'naiss-se')`, `audit_hf_dataset_sample`, `audit_dataset_quality`, `publish_eu_dataset_repo`.
- **LLM spot-checks (optional, bounded):** `hemma-inkling-2-mini-v0.7` (local, :8089) and `naiss-se/hemma-gemma-4-12b-v0.8-flow` (hub, :8000) for row-level verification only — never for row generation.

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** Semantic search over the 1.15M-dataset index returns ≥ 12 real, permissively-licensed (`license_class` ∈ {permissive, open}) post-training candidates (chat/preference/qa shapes) across the 8 target languages, of which ≥ 8 pass `audit_hf_dataset_sample` with score ≥ 75 and 0 critical flags. *Falsifier:* < 8 candidates pass the audit gate.
- **H2 (Quality lift):** The cleaned, deduplicated assembled suite scores ≥ 80 on `audit_dataset_quality` (dimensions: coherence, language purity, deduplication, format validity) versus the raw mean of the source candidates (paired by source_repo), with a paired permutation p < 0.05. *Falsifier:* no significant lift or score < 80.
- **H3 (Provenance integrity):** 100% of published rows carry a verifiable `source_repo` that re-audits cleanly (re-run `audit_hf_dataset_sample` on the source, score ≥ 75), and 0 rows are duplicated across repos or within a repo (exact + near-dup via embedding cosine ≥ 0.95 removed). *Falsifier:* any row failing re-audit or any residual duplicate cluster.

---

## 2. Experiment 1 — Discovery & Audit of European Post-Training Candidates

**Objective:** Find and audit real SFT/DPO/RL candidates; quantify yield and quality.

**Conditions / queries (N = 12 concrete queries, no LLM calls):**

| # | Query | lang | Shape target |
|---|-------|------|--------------|
| 1 | "European multilingual instruction chat SFT dataset" | "" | chat |
| 2 | "Swedish instruction chat SFT" | sv | chat |
| 3 | "German French instruction SFT" | de, fr | chat |
| 4 | "Spanish Italian Portuguese European chat SFT" | es, it | chat |
| 5 | "Polish Dutch European chat SFT" | pl, nl | chat |
| 6 | "German French Swedish DPO preference pairs" | de, fr, sv | preference |
| 7 | "European multilingual preference ranking DPO" | "" | preference |
| 8 | "verifiable math reasoning RLVR dataset" | "" | qa/rl |
| 9 | "European code reasoning verifiable RLVR" | de, fr, sv | qa/rl |
| 10 | "Swedish math word problem verifiable answer" | sv | qa/rl |
| 11 | `list_org_datasets('openeurollm')` + `list_org_datasets('birgermoell')` (top 20 each) | — | all |
| 12 | `search_hf_datasets(query="European RL verifiable", lang="sv")` + fallback per-language probes | sv, de, fr, es, it, pl, nl, en | qa/rl |

**Audit protocol:** Take the top 12 unique candidates (by score, deduped by repo id); run `audit_hf_dataset_sample(repo_id, split="train", max_rows=150, out_jsonl=...)` for each. Record `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues`, `rows`, `license_class`, `languages`, `shapes`.

**Optional LLM spot-check (bounded):** For the top 4 candidates, sample 3 rows each (N = 12 rows) and ask `hemma-inkling-2-mini-v0.7` (max_tokens=450, temp=0.4) to verify (a) language match to claimed `languages`, (b) format validity (chat/preference/rl), (c) absence of pretrain-crawl content. 12 calls total.

**Metrics:**
- Yield: # candidates passing gate (score ≥ 75, 0 critical flags, permissive license, ≥ 100 rows).
- Quality: mean audit score per candidate; bootstrap CI (`bootstrap_ci`, n_boot=2000) over per-candidate scores.
- Language coverage: # of the 8 target languages represented in passing candidates.

**Statistical test:** Bootstrap 95% CI on mean candidate score; paired comparison (per-candidate score, pre- vs post-dedup) via `paired_permutation_p` (n_perm=5000).

**Compute:** 0–12 LLM calls (≤ 12), no heavy downloads (streaming ≤ 150 rows/candidate).

---

## 3. Experiment 2 — Assembly, Quality Verification & Publication

**Objective:** Build ≥ 300 real rows (target: ≥ 100 per repo, ≥ 120 SFT / ≥ 100 DPO / ≥ 100 RL), verify quality lift, publish.

**Pipeline:**
1. **Assemble:** From passing candidates (Exp 1), extract rows verbatim (chat → SFT; preference → DPO; qa/rl with verifiable answers → RL). Attach `source_repo` + `source_split` + row index per row. No hand-coding.
2. **Clean & deduplicate:** Drop rows failing format validation; exact-dup removal on normalized text; near-dup removal via `lab_tools.embed` (sv-embed-saga-v2) cosine ≥ 0.95 within each repo; language-purity filter (drop rows with dominant non-target-language bleed).
3. **Verify:** `audit_dataset_quality(path, dtype='sft'|'preference'|'rl', max_rows=2000)` per repo; target score ≥ 80, 0 critical flags.
4. **Publish:** `publish_eu_dataset_repo('sft'|'dpo'|'rl', local_jsonl, card_md, min_quality_score=75.0, min_rows=100)`. Card MD documents provenance, language mix, audit scores, and license.

**Concrete tasks (N = 12 verification checks):**
- 3 SFT rows per language-cluster (sv, de/fr, es/it/pl/nl, en) — format + language check.
- 3 DPO rows (chosen/rejected both present, preference direction coherent).
- 3 RL rows (verifiable answer present, answer-checkable, not a pretrain crawl).
- 3 provenance re-audits: re-run `audit_hf_dataset_sample` on each repo's top source_repo; require score ≥ 75.

**Metrics & tests:**
- Per-repo: row count (≥ 100), audit score (≥ 80 target), critical flags (= 0), language coverage, dedup rate.
- **H2 test:** paired permutation test (`paired_permutation_p`, n_perm=5000) of assembled-suite score vs. source-candidate mean score, paired by source_repo; report p and bootstrap CI of the lift.
- **H3 test:** provenance re-audit pass rate (target 100%); residual duplicate cluster count (target 0).

**Optional LLM spot-check (bounded):** 12 rows × `hemma-inkling-2-mini-v0.7` (max_tokens=450) to confirm answer-verifiability of RL rows and preference coherence of DPO rows. 12 calls.

**Compute:** ≤ 12 LLM calls; ~300 rows streamed/audited locally.

---

## 4. Compute Budget (per experiment, Mac mini, ≤ 15 min)

| Component | LLM calls | max_tokens | Notes |
|-----------|-----------|------------|-------|
| Exp 1 audits (12 candidates) | 0 (tool-only) | — | Streaming ≤ 150 rows each |
| Exp 1 LLM spot-check | 12 | 450 | hemma-inkling-2-mini-v0.7 |
| Exp 2 assembly/dedup/audit | 0 (tool-only) | — | embed() is local, not LLM |
| Exp 2 LLM spot-check | 12 | 450 | hemma-inkling-2-mini-v0.7 |
| **Total per experiment** | **≤ 12–24** | ≤ 450 | Well under the 60-call cap |

**Fallback:** If `hemma-inkling-2-mini-v0.7` is unavailable, route spot-checks through `naiss-se/hemma-gemma-4-12b-v0.8-flow` via `chat_model` (same call count). If LLM spot-checks are skipped entirely, the proposal still stands on tool-based audits (H1–H3 are fully falsifiable without any LLM calls).

---

## 5. Deliverables & Decision Rules

- `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl` — each ≥ 100 real rows, score ≥ 80 (gate ≥ 75), 0 critical flags, full `source_repo` provenance.
- `results/exp1_audit.json`, `results/exp2_quality.json`, per-repo cards with audit scores + bootstrap CIs.
- **Go/no-go:** Publish only if H1 (yield), H2 (score ≥ 80, p < 0.05 lift), H3 (100% provenance re-audit, 0 residual dups) all pass. Otherwise: re-query with broader language/shape queries, drop failing candidates, and re-assemble — never pad with synthetic rows.

**Risks:** (a) Sparse permissive European DPO/RL data → fall back to `openeurollm`/`birgermoell` org lists and English-fallback rows clearly labeled; (b) near-dup false positives from multilingual embeddings → verify flagged clusters by hand; (c) audit-score variance → bootstrap CI reported, not point estimates.