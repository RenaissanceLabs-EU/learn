# Research Proposal: Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper Iteration 15 | Renaissance Labs | Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery yield):** Targeted semantic search over the 1.15M-dataset HF index (`semantic_search_hf_datasets`, permissive-only, min_rows=100) returns ≥ 12 real, non-pretrain European post-training candidates (SFT chat / DPO preference / verifiable RLVR) across sv, de, fr, es, it, pl, nl, en — and ≥ 8 of them pass `audit_hf_dataset_sample` with score ≥ 80 and 0 critical flags. *Falsified if < 8 candidates clear the bar.*
- **H2 (Quality lift):** The assembled, cleaned, deduplicated SFT/DPO/RL suites score ≥ 80 (grade A/B) with 0 critical flags on `audit_dataset_quality`, and beat the raw-candidate mean by a statistically significant margin (paired permutation test, p < 0.05). *Falsified if the cleaned suite does not improve over the mean of its source candidates.*
- **H3 (Provenance integrity):** 100% of published rows carry a verifiable `source_repo` tag traceable to an audited HF dataset, and every published repo passes the publisher gate (≥ 100 rows, score ≥ 75, 0 critical flags). *Falsified if any row lacks provenance or any repo is rejected by the gate.*

---

## 2. Experiment 1 — Discovery & Audit of European Post-Training Candidates

**Objective:** Find and audit real, permissively licensed European SFT / DPO / RLVR datasets.

**Tooling (no LLM calls required for the core loop):**
- `lab_tools.semantic_search_hf_datasets(query, lang=..., limit=20, open_only=True, permissive_only=True, min_rows=100)` — targeted queries, e.g.:
  - `"European multilingual instruction chat SFT dataset"` (lang=sv, de, fr, es, it, pl, nl, en — 8 queries)
  - `"German French Swedish DPO preference pairs"` (lang=de, fr, sv — 3 queries)
  - `"verifiable math code reasoning RLVR dataset"` (lang=en, sv, de — 3 queries)
- `lab_tools.list_org_datasets('openeurollm')` and `lab_tools.list_org_datasets('birgermoell')` (and `naiss-se`, `RenaissanceLabsEU` for existing-repo state).
- `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, out_jsonl=...)` on the top **12** candidates (4 SFT, 4 DPO, 4 RLVR), each with a distinct `out_jsonl`.

**Conditions / N:** 14 semantic queries + 2 org listings + 12 audits = 28 tool calls; 12 audited candidates, each ≤ 150 streamed rows (zero heavy download). Concrete candidate selection rule: top-scoring per query, deduplicated by `repo_id`, excluding pretrain web crawls (c4, wikipedia, HPLT, openfoodfacts) and toy synthetic stubs.

**Metrics:** per-candidate `score`, `grade`, `verdict`, `critical_flags`, `dimensions`, `top_issues` from the audit; pass rate (score ≥ 80 ∧ 0 critical flags); language coverage (distinct ISO codes among passing candidates).

**Statistics:** bootstrap 95% CI on mean audit score across the 12 candidates (`lab_tools.bootstrap_ci`, n_boot=2000); pass-rate CI via Wilson interval. **Decision rule:** proceed to Exp 2 only if ≥ 8/12 candidates pass and the CI lower bound on mean score ≥ 75.

**LLM calls:** 0 (audits are local eval). Optional spot-check: 4 `chat_model("hemma-inkling-2-mini-v0.7", ...)` calls to sanity-check that sampled rows are genuinely instruction-like (not stubs) — capped at 4 calls, max_tokens=450.

---

## 3. Experiment 2 — Assembly, Quality Verification & Publishing

**Objective:** Build ≥ 300 real, cleaned, deduplicated rows across the three suites and publish/upgrade the three repos.

**Pipeline:**
1. From Exp 1 passing candidates, extract rows verbatim (no hand-coding) into three local JSONL files:
   - `eu-frontier-sft.jsonl` — SFT chat rows (target ≥ 120 rows; ≥ 100 required)
   - `eu-frontier-dpo.jsonl` — DPO preference pairs (target ≥ 90 rows; ≥ 100 required → pull from additional passing preference candidates if short)
   - `eu-frontier-rl.jsonl` — verifiable RLVR rows (target ≥ 90 rows; ≥ 100 required → same rule)
2. Cleaning: drop rows with empty/whitespace prompts or responses; deduplicate by normalized (prompt, response) hash; enforce per-suite language balance (sv/de/fr/es/it/pl/nl/en); attach `source_repo` provenance to every row.
3. Verify: `lab_tools.audit_dataset_quality(path, dtype='sft'|'preference'|'rl', max_rows=2000)` per suite; optionally `--eval-path` contamination check against a held-out reference slice.
4. Publish: `lab_tools.publish_eu_dataset_repo('sft'|'dpo'|'rl', local_jsonl, card_md, min_quality_score=75.0, min_rows=100)` — card documents provenance, license class, language mix, and audit scores.

**Conditions / N:** 3 suites × (1 audit + 1 publish) = 6 tool calls; ≥ 300 total rows (100/suite minimum, ~120/90/90 target); ~10–16 concrete spot-check tasks per suite (e.g., SFT: "Respond in Swedish to a short instruction"; DPO: "Rank two candidate answers"; RL: "Solve a verifiable math/code item") — spot-checked with `chat_model("hemma-inkling-2-mini-v0.7", ...)`, capped at 12 calls, max_tokens=450–600.

**Metrics:** per-suite audit `score` (target ≥ 80), `critical_flags` (target 0), row count, language coverage, provenance completeness (must equal 100%).

**Statistics:** paired comparison of cleaned-suite score vs. mean source-candidate score per suite via `lab_tools.paired_permutation_p(cleaned_scores, candidate_mean_scores, n_perm=5000)`; bootstrap 95% CI on each suite's mean score. **Decision rule:** publish only if score ≥ 80, 0 critical flags, ≥ 100 rows, and p < 0.05 for the quality-lift claim (H2); otherwise iterate cleaning (drop low-scoring rows, re-audit) and re-publish.

---

## 4. Compute Budget (Mac mini, ≤ 15 min/experiment)

| Component | Calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1: semantic search + org lists | 16 tool calls | — | No LLM |
| Exp 1: 12 dataset audits | 12 calls | — | ≤ 150 rows streamed each |
| Exp 1: optional spot-check | 4 `chat_model` | 450 | `hemma-inkling-2-mini-v0.7` |
| Exp 2: 3 audits + 3 publishes | 6 calls | — | Local eval only |
| Exp 2: spot-check tasks | 12 `chat_model` | 450–600 | `hemma-inkling-2-mini-v0.7` |
| **Total LLM calls** | **≤ 16 (≤ 60 budget)** | ≤ 600 | Well under 60-call cap |

**Risks & mitigations:** (a) < 8 candidates pass → widen queries, add `search_hf_datasets(lang=...)` fallback, relax min_rows to 100 (already set); (b) DPO/RL suites short of 100 rows → pull from additional passing preference/RLVR candidates rather than padding with synthetic rows (H3 forbids stubs); (c) publisher gate rejection → fix flags, re-audit, re-publish; never lower the gate.

**Deliverables:** `eu-frontier-sft.jsonl`, `eu-frontier-dpo.jsonl`, `eu-frontier-rl.jsonl` with provenance; audit JSONs; published/upgraded repos; this proposal + results as the living-paper artifact.