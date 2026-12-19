# Research Proposal: Curating a Frontier European Post-Training Dataset Suite (SFT / DPO / RL)

**Iteration:** Living Paper Iteration 8 · **Lab:** Renaissance Labs · **Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery/audit):** At least 6 of 12 newly discovered European datasets (underrepresented EU languages: `pl`, `nl`, `it`, `es`, `fr`, `de`, `fi`, `da`, `el`, `cs`) will score ≥ 70 on `dataset_quality.py eval` (via `lab_tools.audit_hf_dataset_sample`), and the mean score of underrepresented-language datasets will be statistically distinguishable from a matched control set of high-resource (`sv`/`en`) datasets.
- **H2 (Cleaning lift):** After deduplication (near-dup removal via `lab_tools.embed` + cosine threshold) and format normalization, the post-cleaning quality score of each candidate dataset will increase by ≥ 5 points vs. its pre-cleaning audit, with a paired permutation test p < 0.05.
- **H3 (Publish gate):** At least 3 of the 8 cleaned candidates will clear the `publish_eu_dataset_repo` quality gate (score ≥ 80, with `min_quality_score=75.0` as the hard floor), and published repos will retain a quality score ≥ 80 on a post-publish re-audit.

**Falsifiers:** H1 fails if < 6/12 datasets reach ≥ 70 or the paired test is non-significant; H2 fails if mean lift < 5 points or p ≥ 0.05; H3 fails if < 3 candidates pass the gate or any published repo re-audits below 80.

---

## 2. Experiment 1 — Discover & quality-audit new European datasets

**Tooling:** `lab_tools.search_hf_datasets(query=..., lang=<iso>, limit=15, open_only=True)` and `lab_tools.list_org_datasets(org='openeurollm'/'naiss-se'/'birgermoell', limit=40)` for discovery; `lab_tools.audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")` for auditing.

**Conditions (N = 12 datasets, 2 per target language family):**

| # | Language | Domain | Expected dtype |
|---|----------|--------|----------------|
| 1–2 | `pl` | instruction/SFT | sft |
| 3–4 | `nl` | instruction/SFT | sft |
| 5–6 | `it` | preference/DPO | preference |
| 7–8 | `es` | RL/verifiable | rl |
| 9–10 | `fr` | SFT | sft |
| 11–12 | `de` | DPO/RL | preference/rl |

**Control condition:** 4 matched high-resource datasets (`sv`/`en`, same dtype family, e.g. existing `RenaissanceLabsEU/eu-frontier-*` rows and `naiss-se` instruction sets) — used for the paired comparison, not for publishing.

**Metrics per dataset:** `score`, `grade`, `verdict`, `critical_flags`, `dimensions` (format/license/dedup/language purity), `top_issues`.

**Statistics:**
- Bootstrap 95% CI on the mean audit score (`lab_tools.bootstrap_ci(scores, n_boot=2000)`).
- Paired permutation test (`lab_tools.paired_permutation_p(underrep_scores, control_scores, n_perm=5000)`) on domain-matched pairs; H1 requires p < 0.05.
- License-purity screen: any dataset with non-permissive/ambiguous license is excluded from H1/H2 regardless of score.

**LLM calls:** 0 required for audits (local `dataset_quality.py`). Optional LLM-judge pass (`hemma-inkling-2-mini-v0.7`, temperature 0.4, max_tokens 450) on the 12 `top_issues` summaries to confirm flag validity — 12 calls, ≤ 5.4k tokens.

---

## 3. Experiment 2 — Clean, deduplicate, verify lift, publish

**Tooling:** `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`) for near-duplicate detection; local cleaning (dedup at cosine ≥ 0.92, format normalization, license/language filtering); `lab_tools.audit_dataset_quality(path, dtype=<sft|preference|rl>)` pre- and post-cleaning; `lab_tools.publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, min_quality_score=75.0)`.

**Conditions (N = 8 candidates):** the 8 highest-scoring, license-clean datasets from Exp 1 (2 per dtype: 4 SFT, 2 DPO, 2 RL). Each passes: (a) pre-clean audit → (b) dedup + normalize → (c) post-clean audit → (d) publish gate → (e) post-publish re-audit.

**Metrics:**
- Score lift: `post_score − pre_score` per dataset (H2 threshold: ≥ +5).
- Near-dup rate: fraction of rows removed by cosine ≥ 0.92 dedup.
- Gate outcome: published or rejected; post-publish re-audit score (H3 threshold: ≥ 80).

**Statistics:** paired permutation test on pre vs. post scores (`paired_permutation_p`, n_perm=5000, p < 0.05); bootstrap CI on mean lift (`bootstrap_ci`).

**LLM calls:** 0 required; optional 8-call judge re-check of post-clean `top_issues` (`hemma-inkling-2-mini-v0.7`, max_tokens 450).

---

## 4. Compute budget (Mac mini, ≤ 15 min/experiment)

| Component | Calls | max_tokens | Est. time |
|-----------|-------|-----------|-----------|
| Exp 1: discovery (2 searches + 2 org lists) | 0 LLM | — | ~1 min |
| Exp 1: 12 audits (≤150 rows each) | 0 LLM | — | ~5–8 min |
| Exp 1: optional judge pass | 12 | 450 | ~3 min |
| Exp 2: 8 pre + 8 post audits | 0 LLM | — | ~8–10 min |
| Exp 2: dedup embeddings (≤150 rows × 8) | 0 LLM (embed only) | — | ~2 min |
| Exp 2: optional judge re-check | 8 | 450 | ~2 min |
| **Total LLM calls** | **≤ 20** | ≤ 450 | **≤ 15 min/exp** |

**Hard cap:** 60 LLM calls total (actual plan ≤ 20), all at temperature 0.4–0.7, max_tokens 450–600. No training runs; all quality evaluation is local `dataset_quality.py` + `sv-embed-saga-v2` embeddings.

**Deliverables:** `exp1_audit_results.json` (per-dataset scores, CIs, paired p), `exp2_lift_results.json` (pre/post scores, lift, dedup rates), published repos (≥ 3 expected), and a one-page iteration-8 delta note appended to the living paper.