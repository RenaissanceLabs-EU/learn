# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Living Paper Iteration 7 | Renaissance Labs | Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `eu-frontier-dpo`, `eu-frontier-rl`

---

## 1. Hypotheses (falsifiable)

- **H1 (Language-gap hypothesis):** Underrepresented EU-language datasets (pl, nl, it, es, pt, ro, sk, hr) will score **lower** on `dataset_quality.py` eval (mean score) than matched well-represented control datasets (sv, de, fr, en), with the gap exceeding the bootstrap 95% CI overlap. Falsified if the mean-score difference is not significant (paired permutation p ≥ 0.05) or if underrepresented datasets match controls.
- **H2 (Cleaning-lift hypothesis):** For datasets flagged below threshold, dedup + cleaning (exact/near-dup removal via `naiss-se/sv-embed-saga-v2` cosine ≥ 0.92, en-bleed/kanslisvenska filtering, license/schema normalization) lifts the re-audited quality score by **≥ 5 points** on average, with the paired pre→post delta's 95% CI excluding zero. Falsified if mean delta < 5 or CI includes 0.
- **H3 (Gate hypothesis):** After quality-gated publishing (score ≥ 80, zero critical flags), the updated repos show mean audited score ≥ 80 with no critical flags on a held-out re-audit. Falsified if any published repo re-audits below 80 or carries critical flags.

---

## 2. Experiment 1 — Discovery & Quality Audit of New European Datasets

**Tools (deterministic-first):** `lab_tools.search_hf_datasets(query, lang, limit=15, open_only=True)` → `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")`. No heavy downloads.

**Conditions / sample (N = 12 datasets):**
- *Underrepresented group (n=8):* pl, nl, it, es, pt, ro, sk, hr — one dataset per language, selected via keyword search (e.g., `"instruction"`, `"dialogue"`, `"legal"`, `"medical"`, `"translation"`).
- *Control group (n=4):* sv, de, fr, en — same domains, matched by size/recency (downloads within 2× of the underrepresented counterpart).

**Concrete queries (12):**
1. `lang=pl, "instruction"` 2. `lang=nl, "dialogue"` 3. `lang=it, "legal"` 4. `lang=es, "instruction"` 5. `lang=pt, "dialogue"` 6. `lang=ro, "instruction"` 7. `lang=sk, "dialogue"` 8. `lang=hr, "legal"` 9. `lang=sv, "instruction"` (control) 10. `lang=de, "dialogue"` (control) 11. `lang=fr, "legal"` (control) 12. `lang=en, "instruction"` (control)

**Metrics:** per-dataset `score`, `grade`, `verdict`, `critical_flags`, `dimensions` (dedup, language purity, license, format), `top_issues`. Optional LLM-judge readiness check (1 call/dataset, `hemma-inkling-2-mini-v0.7`, max_tokens=450): "Does this sample look usable for Mistral-style SFT/DPO/RL post-training? Return JSON {ready: bool, reason}" — 12 calls.

**Statistics:** bootstrap 95% CI on group mean scores (`bootstrap_ci`, n_boot=2000); paired permutation test (`paired_permutation_p`, n_perm=5000) on domain-matched underrepresented vs. control pairs.

**Compute:** 0–12 LLM calls (judge optional); audits are deterministic. ≪ 60-call budget.

---

## 3. Experiment 2 — Clean, Deduplicate, Re-audit, Publish

**Tools:** local cleaning pipeline → `lab_tools.audit_dataset_quality(path, dtype="auto", eval_path="", max_rows=2000)` → `lab_tools.publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, min_quality_score=80.0)`.

**Conditions (N = 10 datasets):** the 8 underrepresented + 2 worst controls from Exp 1 (score < 80 or ≥1 critical flag). Each dataset processed through: (a) exact-hash dedup; (b) near-dup removal via `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`), cosine ≥ 0.92 within-language; (c) filtering of `en_bleed` rows and high `kanslisvenska_per_100w` (via `text_metrics`); (d) schema/license normalization; (e) re-audit.

**Concrete tasks (10):** one per selected dataset — clean → re-audit → record pre/post score, dedup rate, flag delta → publish to the matching repo (`sft`/`dpo`/`rl` by dtype) **only if re-audited score ≥ 80** (gate set to 80, stricter than the 75 default).

**Metrics:** pre→post score delta per dataset; dedup rate; critical-flag count; post-publish held-out re-audit (fresh 150-row sample).

**Statistics:** paired permutation test on per-dataset pre/post deltas (`paired_permutation_p`, n_perm=5000); bootstrap 95% CI on mean delta (`bootstrap_ci`).

**Compute:** 0 LLM calls for the pipeline (deterministic audits); optional 16-call judge spot-check (max_tokens=450). ≪ 60-call budget.

---

## 4. Compute Budget

| Experiment | LLM calls | max_tokens | Est. wall time |
|---|---|---|---|
| Exp 1 | ≤ 12 (judge, optional) | 450 | < 10 min |
| Exp 2 | ≤ 16 (judge spot-check, optional) | 450 | < 10 min |
| **Total** | **≤ 28 ≤ 60** | — | **< 15 min** |

All core metrics come from deterministic `dataset_quality.py` evals and `sv-embed-saga-v2` embeddings; LLM calls are limited to optional readiness judges.

---

## 5. Deliverables & Decision Rules

- `results/exp1_audit.json` — per-dataset scores, CIs, permutation p-value.
- `results/exp2_lift.json` — pre/post deltas, dedup rates, publish decisions.
- Publish only repos passing the ≥ 80 gate; otherwise log as "hold" with flagged issues.
- **Decision rule:** H1/H2/H3 reported as supported/refuted with p-values and CIs; any repo failing the gate is not published (no silent overrides).

**Limitations:** audits sample ≤150 rows (streaming), so scores are estimates, not full-corpus truth; LLM judge is a secondary signal, not ground truth; license purity is assessed from repo metadata/flags, not legal review.