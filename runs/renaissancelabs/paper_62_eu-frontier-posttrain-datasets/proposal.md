# Research Proposal: Curating a Frontier European Post-Training Dataset Suite (SFT / DPO / RL)

**Living Paper Iteration 19 · Renaissance Labs · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** Targeted semantic search over the 1.15M-dataset HF index (`semantic_search_hf_datasets`, `open_only=True, permissive_only=True, min_rows=100`) returns ≥12 genuinely European, post-training-shaped candidates (SFT chat / DPO preference / verifiable RLVR), and ≥8 of the top 12 pass `audit_hf_dataset_sample` with score ≥ 80 and 0 critical flags. *Falsifier:* fewer than 8 of 12 audited candidates reach score ≥ 80 / 0 critical flags.
- **H2 (Cleaning lifts quality):** Deduplication (embedding cosine ≥ 0.92 near-dup removal) + language/quality filtering (drop `en_bleed=True`, drop rows with `kanslisvenska_per_100w` or `lix` outliers) raises the audited quality score of the assembled set by a statistically significant margin (paired permutation p < 0.05), while retaining ≥100 rows per repo. *Falsifier:* paired permutation p ≥ 0.05, or any repo falls below 100 rows after cleaning.
- **H3 (Provenance & license integrity):** 100% of published rows carry verbatim `source_repo` provenance from an audited real HF dataset, and every published repo passes the publish gate (≥100 rows, score ≥ 75, 0 critical flags). *Falsifier:* any row lacking verifiable `source_repo`, or any publish call rejected.

---

## 2. Experiment 1 — Discovery & Audit of European Post-Training Candidates

**Tools (no LLM calls for the core loop):**
- `lab_tools.semantic_search_hf_datasets(query, lang=..., limit=20, open_only=True, permissive_only=True, min_rows=100)` with 10 targeted queries (never pretrain web crawls):
  1. `"European multilingual instruction chat SFT dataset"` (lang=`sv`)
  2. `"Swedish instruction tuning chat SFT"` (lang=`sv`)
  3. `"German French Swedish DPO preference pairs"` (lang=`de`)
  4. `"European preference alignment DPO pairs"` (lang=`fr`)
  5. `"Spanish Italian Portuguese instruction chat SFT"` (lang=`es`)
  6. `"Polish Dutch instruction chat SFT"` (lang=`pl`)
  7. `"verifiable math code reasoning RLVR dataset"` (lang=`en`)
  8. `"European math reasoning verifiable RLVR"` (lang=`de`)
  9. `"Swedish Swedish-language QA chat SFT"` (lang=`sv`)
  10. `"European code reasoning verifiable tasks"` (lang=`nl`)
- `lab_tools.list_org_datasets('openeurollm')`, `list_org_datasets('birgermoell')`, `list_org_datasets('naiss-se')`, `list_org_datasets('RenaissanceLabsEU')` (limit=40 each) to surface org-native candidates.
- `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, out_jsonl=...)` for the **top 12** candidates (deduped by repo_id, ranked by search score × rows × license_class).

**N:** 10 queries → ~40 raw hits → 12 audited candidates (fixed, pre-registered). Per-candidate audit n = up to 150 streamed rows.

**Metrics:** audit `score`, `grade`, `verdict`, `critical_flags` (count), `rows`, `license_class`, `languages`, `shapes` (chat/preference/qa), `top_issues`.

**Statistics:**
- `lab_tools.bootstrap_ci(scores, n_boot=2000)` on the 12 candidate scores → 95% CI for mean audit score.
- `lab_tools.paired_permutation_p(scores_eu_lang, scores_non_eu)` — pairing candidates by query block (SFT/DPO/RL), EU-language-tagged vs non-EU-tagged, to test whether EU-language candidates score higher.
- Decision rule: proceed to Exp 2 with candidates scoring ≥ 80 with 0 critical flags; if < 8 pass, report H1 as falsified and widen the query set (fallback: `search_hf_datasets` metadata filter) rather than lowering the bar.

**LLM calls:** 0 required. Optional spot-check (≤ 12 calls): `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", [{"role":"user","content":"Classify the language and task type of this dataset sample: ..."}], max_tokens=300)` to verify language/shape claims on 1 sample per candidate — only if audit `languages`/`shapes` look ambiguous.

---

## 3. Experiment 2 — Assembly, Cleaning, Quality Verification & Publishing

**Pipeline (per repo: sft / dpo / rl):**
1. **Assemble:** pull rows verbatim from audited candidates (`out_jsonl` from Exp 1), tagging each row with `source_repo` (exact HF repo id), `source_split`, `source_index`, and `license`. Target: ≥ 100 rows per repo, ≥ 300 total.
2. **Clean & deduplicate:**
   - Embed all row texts with `lab_tools.embed(texts)` (`naiss-se/sv-embed-saga-v2`); greedy near-dup removal at cosine ≥ 0.92 (keep higher-audit-score row).
   - `lab_tools.text_metrics(text)` per row; drop rows with `en_bleed=True` (for non-English rows), `kanslisvenska_per_100w` or `lix` beyond the 99th percentile of the set.
3. **Verify:** `lab_tools.audit_dataset_quality(path, dtype='sft'|'preference'|'rl', max_rows=2000)` on the cleaned JSONL → require score ≥ 80, 0 critical flags, ≥ 100 rows.
4. **Publish:** `lab_tools.publish_eu_dataset_repo('sft'|'dpo'|'rl', local_jsonl, card_md, filename="data/train.jsonl", min_quality_score=75.0, min_rows=100)`. Card MD must include per-row `source_repo` provenance table, license, and audit summary.

**N:** ≥ 100 rows/repo × 3 repos (≥ 300 total); dedup/filter counts reported per repo.

**Metrics:** pre- vs post-cleaning audit score (paired by row id), rows retained, critical flags, license coverage (100% permissive), `en_bleed` rate.

**Statistics:**
- `lab_tools.paired_permutation_p(pre_scores, post_scores, n_perm=5000)` on paired per-row quality deltas → H2.
- `lab_tools.bootstrap_ci(post_scores_per_repo)` → 95% CI per repo.
- H3 checked by exact-match provenance audit: every row's `source_repo` must appear in the Exp 1 audited-candidate list (0 mismatches required).

**LLM calls:** 0 required for the pipeline. Optional (≤ 12): `chat_model("hemma-inkling-2-mini-v0.7", ...)` spot-check of 4 rows/repo (12 total) to sanity-check that SFT rows are chat-shaped, DPO rows are preference-shaped, and RL rows are verifiable (answer-checkable). max_tokens ≤ 300 each.

---

## 4. Compute Budget (Mac mini, ≤ 15 min/experiment)

| Component | Calls | Notes |
|---|---|---|
| Exp 1 search | 10 semantic queries + 4 org listings | non-LLM, fast |
| Exp 1 audits | 12 × `audit_hf_dataset_sample` (≤150 rows streamed) | non-LLM |
| Exp 1 optional LLM spot-check | ≤ 12 × `chat_model`, max_tokens=300 | only if ambiguous |
| Exp 2 embeddings | 1–3 × `embed` (batched, ~300–600 texts) | non-LLM |
| Exp 2 audits | 3 × `audit_dataset_quality` | non-LLM |
| Exp 2 optional LLM spot-check | ≤ 12 × `chat_model`, max_tokens=300 | only if needed |
| Publish | 3 × `publish_eu_dataset_repo` | non-LLM |

**Total LLM calls: ≤ 24 (well under the 60 cap); max_tokens 300–450 per call.** All other steps are deterministic tool calls. No model is used for row generation — every published row is verbatim from an audited real HF dataset, satisfying the strict provenance rule.

**Risks & fallbacks:** (a) < 8 candidates pass H1 → widen queries, re-audit; do NOT lower the 80-score bar. (b) Dedup drops a repo below 100 rows → add next-best audited candidate of the same shape; never synthesize rows. (c) Publish gate rejection → fix quality/provenance, re-audit, re-publish; report, don't bypass.