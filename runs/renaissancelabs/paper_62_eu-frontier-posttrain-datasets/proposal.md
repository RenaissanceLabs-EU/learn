# Research Proposal: Curating a Frontier European Post-Training Dataset Suite (SFT / DPO / RLVR) for Sovereign Open Models

**Living Paper Iteration 13 | Renaissance Labs | Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`

---

## 0. Scope & Constraints

- **Data source:** Real, permissively licensed European post-training datasets only — SFT chat, DPO preference pairs, verifiable RLVR tasks. **No** pretrain web crawls (c4, Wikipedia, HPLT, openfoodfacts), **no** hand-coded synthetic toy rows. Every uploaded row carries verbatim `source_repo` provenance.
- **Discovery:** `lab_tools.semantic_search_hf_datasets(...)` (1.15M-dataset vector index) + `lab_tools.list_org_datasets('openeurollm')`, `('birgermoell')`, `('naiss-se')`, `('RenaissanceLabsEU')`.
- **Audit:** `lab_tools.audit_hf_dataset_sample(...)` (streams ≤150 rows, no heavy download) and `lab_tools.audit_dataset_quality(...)` (local JSONL, dtype `sft`/`preference`/`rl`).
- **Publish gate:** `lab_tools.publish_eu_dataset_repo(...)` — ≥100 real rows, score ≥75 (target ≥80), 0 critical flags.
- **Models (black-box, exact IDs):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (primary EU-sovereign SFT/DPO/RL verification judge), `naiss-se/hemma-gemma-4-12b-v0.7` (ablation), `gemma-4-12b-base` (base-model control), `hemma-inkling-2-mini-v0.7` (local Inkling, cheap spot-checks).

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** ≥80% of the top-12 semantically retrieved European post-training candidates pass `audit_hf_dataset_sample` with score ≥80 and 0 critical flags after cleaning/dedup. *Falsified if* <80% pass.
- **H2 (Quality lift):** Cleaned + deduplicated SFT/DPO/RL rows score significantly higher (audit score, per-row) than their raw pre-cleaning counterparts. *Falsified if* paired permutation test p ≥ 0.05.
- **H3 (RLVR verifiability):** Verifiable RLVR rows (math/code with checkable answers) achieve higher audit scores and lower critical-flag rates than non-verifiable preference/chat rows. *Falsified if* no significant score gap (paired permutation p ≥ 0.05).

---

## 2. Experiment 1 — Discovery & Audit of European Post-Training Candidates

**Design.** Semantic search over the full HF index, then audit the top candidates.

**Queries (run via `semantic_search_hf_datasets`, `open_only=True, permissive_only=True, min_rows=100`):**
1. `"European multilingual instruction chat SFT dataset"` (lang=sv, de, fr, es, it, pl, nl, en)
2. `"German French Swedish DPO preference pairs"` (lang=de, fr, sv)
3. `"verifiable math code reasoning RLVR dataset"` (lang=en, sv, de)
4. `list_org_datasets('openeurollm')` and `list_org_datasets('birgermoell')` (limit=40 each); filter to chat/preference/qa shapes.

**Conditions / N.** Audit the **top 12 real candidates** (≥4 SFT chat, ≥4 DPO preference, ≥4 RLVR/verifiable; drop any with license_class not permissive or rows <100). Each audit: `audit_hf_dataset_sample(repo_id, split="train", max_rows=150, out_jsonl=...)`.

**Metrics.** Per-dataset: `score`, `grade`, `verdict`, `critical_flags`, `dimensions` (per-dimension scores), `top_issues`. Aggregate: mean score with 95% bootstrap CI (`bootstrap_ci`, n_boot=2000); critical-flag rate.

**Statistical test.** Paired permutation test (`paired_permutation_p`, n_perm=5000) comparing EU-org-sourced candidates (`openeurollm`, `birgermoell`, `naiss-se`, `RenaissanceLabsEU`) vs. generic European candidates on audit score. H1 tested by pass-rate (≥80% with score ≥80, 0 critical flags).

**LLM calls:** 0 (audits are local `dataset_quality.py eval`).

---

## 3. Experiment 2 — Assembly, Quality Lift, and Publishing

**Design.** Assemble ≥300 real rows (≥100 per suite: SFT, DPO, RL) from the audited candidates, clean (dedupe via `embed` + cosine-similarity threshold on `naiss-se/sv-embed-saga-v2`), and verify quality lift before publishing.

**Conditions / N.**
- **N = 300 rows total** (≥100 each: SFT, DPO, RL), each with verbatim `source_repo` provenance.
- **Condition A (raw):** rows as audited (pre-cleaning). **Condition B (cleaned):** deduped + filtered (score ≥80, 0 critical flags, language-consistent).
- **Spot-check verification (LLM, N=12 prompts):** 4 SFT chat prompts, 4 DPO preference prompts, 4 RLVR math/code tasks, each run through `chat_model("naiss-se/hemma-gemma-4-12b-v0.8-flow", ..., temperature=0.4, max_tokens=450)`; correctness/verifiability judged by exact-answer match (RLVR) or rubric (SFT/DPO). Control: same 12 prompts on `gemma-4-12b-base` (base-model control) and `naiss-se/hemma-gemma-4-12b-v0.7` (ablation).

**Metrics.**
- Per-suite audit score (`audit_dataset_quality(path, dtype='sft'|'preference'|'rl')`), grade, critical flags, per-dimension scores.
- Quality lift: mean per-row score B − A, with bootstrap CI; paired permutation test (n_perm=5000) on per-row scores A vs. B (H2).
- RLVR verifiability: exact-match accuracy of the 4 RLVR prompts on v0.8-flow vs. base control (H3), paired permutation test on per-prompt correctness.
- Publish gate: `publish_eu_dataset_repo('sft'|'dpo'|'rl', ...)` — require ≥100 rows, score ≥75 (target ≥80), 0 critical flags.

**LLM calls:** 12 prompts × 3 models = **36 calls** (≤60 budget), max_tokens=450.

---

## 4. Compute Budget (Mac mini, ≤15 min/experiment)

| Component | Calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 discovery + audits | 0 LLM | — | 12 `audit_hf_dataset_sample` (≤150 rows streamed each) |
| Exp 2 embeddings (dedup) | 0 LLM | — | `embed` over ≤300 rows |
| Exp 2 spot-checks | 36 | 450 | 12 prompts × 3 models |
| **Total LLM calls** | **36** | ≤450 | Well under 60 cap |

---

## 5. Deliverables & Decision Rules

- `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl` — ≥100 real rows each, score ≥80, 0 critical flags, full `source_repo` provenance.
- If a suite fails the gate: re-audit with stricter filters (score ≥80, drop flagged rows) rather than relaxing the gate; if still <100 rows, report as inconclusive and do not publish.
- Pre-register: H1/H2/H3 pass/fail thresholds (≥80% pass rate; p<0.05 paired permutation; significant RLVR-vs-base gap) before running.