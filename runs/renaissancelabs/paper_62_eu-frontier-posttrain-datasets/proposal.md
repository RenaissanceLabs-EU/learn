# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Living Paper Iteration 6 | RenaissanceLabsEU | Target repos:** `eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`

---

## 1. Hypotheses (falsifiable)

- **H1 (Quality lift):** After language-aware cleaning + embedding-based dedup, audited datasets improve their `dataset_quality.py` score by ≥ 5 points (mean, paired across the same N datasets), with a 95% bootstrap CI on the delta excluding 0.
- **H2 (License purity):** ≥ 70% of newly discovered underrepresented-EU-language datasets (pl, nl, es, it, fr, de) pass a license-purity screen (open license, no non-commercial/gated flags); the remainder are excluded from publish.
- **H3 (Post-training readiness):** ≥ 60% of cleaned datasets reach quality score ≥ 80 (publish gate) and pass a Mistral-readiness check (SFT/DPO/RL format conformance), and the publish gate (`min_quality_score=80`) rejects 100% of pre-cleaning failures.

---

## 2. Experiment 1 — Discovery & Quality Audit

**Goal:** Audit 10–12 new European datasets across underrepresented EU languages/domains.

**Models / tools (exact IDs):**
- Audit engine: `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")` — no LLM calls.
- Discovery: `lab_tools.search_hf_datasets(query=..., lang=..., limit=15, open_only=True)` and `lab_tools.list_org_datasets("openeurollm"/"naiss-se"/"birgermoell")`.
- Mistral post-training readiness spot-check (LLM): `"naiss-se/hemma-gemma-4-12b-v0.8-flow"` (via `lab_tools.chat_model`, temperature=0.4, max_tokens=450) — one call per dataset (N=12), asking the model to classify format conformance (SFT / DPO / RL / pretrain) and flag Mistral-incompatible fields.
- Dedup signal: `lab_tools.embed(...)` (`naiss-se/sv-embed-saga-v2`) on sampled text rows; cosine-similarity pairs > 0.92 flagged as near-duplicates.

**Conditions / N:**
- N = 12 datasets: 2 each from `pl`, `nl`, `es`, `it`, `fr`, `de` (underrepresented-leaning), plus 2 `sv` controls from `naiss-se`.
- Per dataset: ≤150 rows audited; 1 LLM readiness call; ~100 embedded rows for dedup.
- LLM calls: 12 (well under 60).

**Metrics:** quality score, grade, critical_flags, dimensions (format/language/dedup/license), near-dup rate, readiness verdict.

**Statistics:** bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000) on mean quality score per language group; paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) comparing `sv` control vs. underrepresented-language group mean scores.

---

## 3. Experiment 2 — Clean, Deduplicate, Verify Lift, Publish

**Goal:** Clean the surviving datasets, verify quality lift, and update the corresponding `RenaissanceLabsEU/eu-frontier-*` repo only if score ≥ 80.

**Models / tools:**
- Cleaning: local JSONL rewrite (drop near-dups from Exp 1, normalize language tags, strip license-flagged rows).
- Re-audit: `lab_tools.audit_dataset_quality(path, dtype=<sft|preference|rl>, max_rows=2000)` pre- vs. post-cleaning (paired on the same dataset IDs).
- Publish: `lab_tools.publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, min_quality_score=80.0)` — `'sft'` → `eu-frontier-sft`, `'dpo'` → `eu-frontier-dpo`, `'rl'` → `eu-frontier-rl`.
- Optional contamination check: `audit_dataset_quality(..., eval_path=<held-out eval file>)`.

**Conditions / N:**
- N = 8–10 datasets surviving H2 license screen (target: 3 SFT, 3 DPO, 2 RL).
- Each: pre-audit → clean → post-audit → publish gate.
- LLM calls: 0–4 (only optional readiness re-check; ≤ 60 budget respected).

**Metrics:** Δ quality score (post − pre), grade transition, publish acceptance rate, near-dup rate reduction.

**Statistics:** paired permutation test on Δ scores (n_perm=5000); bootstrap CI on mean Δ; report publish-gate precision (fraction of accepted repos with score ≥ 80).

---

## 4. Compute Budget

| Experiment | LLM calls | max_tokens | Est. wall time |
|---|---|---|---|
| Exp 1 | 12 (1 per dataset) | 450 | < 10 min |
| Exp 2 | 0–4 | 450–600 | < 10 min |
| **Total** | **≤ 16** | — | **< 15 min** on Mac mini |

No heavy downloads (streaming audit, ≤150 rows); embeddings batched; all artifacts saved via `lab_tools.save_json` / `save_jsonl`.

**Decision rule:** Publish only datasets with post-cleaning score ≥ 80 and zero critical license/format flags; otherwise quarantine and log for iteration 7.