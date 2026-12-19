# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Living Paper Iteration 11 — RenaissanceLabsEU**
**Date:** Iteration 11 | **Compute target:** Mac mini, ≤ 15 min/experiment

---

## 0. Scope note (honest constraint)

The Research Question names "Mistral post-training readiness," but no Mistral endpoint is available in this environment. Readiness is therefore operationalized as a **quality-gated proxy**: a dataset is "Mistral-post-training-ready" iff it passes the Renaissance Labs `dataset_quality.py` gate (score ≥ 80, no critical flags, license-clean, deduplicated) and is publishable via `lab_tools.publish_eu_dataset_repo`. No fine-tuning is performed; this is a curation/audit study, not a training study. All models named below are used strictly as released black-box endpoints.

---

## 1. Hypotheses (falsifiable)

- **H1 (language gap):** Datasets in underrepresented EU languages (pl, nl, it, es, fr, de) score significantly lower on `dataset_quality.py` than high-resource sv/en datasets. *Falsifier:* bootstrap 95% CI of the mean score difference overlaps zero (paired permutation p > 0.05).
- **H2 (cleaning lift):** After deduplication (embedding cosine-similarity) and format normalization, audited datasets gain ≥ 10 quality points (paired pre/post test, p < 0.05). *Falsifier:* mean lift < 10 points or p ≥ 0.05.
- **H3 (license purity):** Only datasets with permissive licenses (MIT / Apache-2.0 / CC-BY / CC0) pass the publish gate; ≥ 60% of discovered candidates are excluded by license or critical flags. *Falsifier:* > 40% of license-permissive candidates fail the quality gate.

---

## 2. Experiment 1 — Discovery & Quality Audit (Exp 1)

**Objective:** Discover and audit 10–16 new European datasets across underrepresented EU languages/domains.

**Tools / model IDs (exact):**
- Discovery: `lab_tools.search_hf_datasets(query=..., lang=..., limit=15, open_only=True)` and `lab_tools.list_org_datasets(org='openeurollm' | 'naiss-se' | 'birgermoell', limit=40)`.
- Audit: `lab_tools.audit_hf_dataset_sample(repo_id, split='train', max_rows=150, dtype='auto', out_jsonl=...)` — one call per candidate, no heavy download.
- Embeddings (for dedup prep, not scoring): `lab_tools.embed(texts)` → `naiss-se/sv-embed-saga-v2`.
- No chat-model calls required for the audit itself; ≤ 12 optional spot-check calls to `"hemma-inkling-2-mini-v0.7"` (local, :8089) to sanity-check flagged samples (max_tokens=450).

**Conditions / sample:**
- Language strata: underrepresented (pl, nl, it, es, fr, de) vs. high-resource (sv, en). Target N = 12 datasets (6 underrepresented, 6 high-resource), each audited on ≤ 150 rows.
- Concrete query set (12): `"pl"` (Polish instruction/QA), `"nl"` (Dutch), `"it"` (Italian), `"es"` (Spanish), `"fr"` (French), `"de"` (German), `"sv"` (Swedish), `"en"` (English EU-domain), plus domain-targeted queries: `"EU law"`, `"EU institutions"`, `"European history"`, `"multilingual EU"`.

**Metrics:**
- Primary: `score` (0–100) and `grade` from `audit_hf_dataset_sample`.
- Secondary: `critical_flags` count, `dimensions` (per-dimension scores), `top_issues` frequency, license class, row-count/size, language purity.

**Statistics:**
- Per-dataset score → bootstrap 95% CI via `lab_tools.bootstrap_ci(scores, n_boot=2000)`.
- H1: paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on underrepresented vs. high-resource score distributions (paired by stratum index). Decision rule: reject H1 if p < 0.05 and mean gap > 0.

**Outputs:** `exp1_audit_summary.json` (per-dataset score/grade/flags/license), `exp1_candidates.jsonl` (shortlist: score ≥ 70, license-permissive).

---

## 3. Experiment 2 — Clean, Deduplicate, Verify Lift, Publish (Exp 2)

**Objective:** Take the Exp 1 shortlist (target N = 6–10 datasets), clean/dedup, re-audit, and publish to the correct `RenaissanceLabsEU/eu-frontier-*` repo.

**Tools / model IDs (exact):**
- Dedup: `lab_tools.embed(texts)` (`naiss-se/sv-embed-saga-v2`) → cosine similarity matrix; drop rows with max-similarity ≥ 0.92 to an earlier row (keep first occurrence).
- Cleaning: format normalization to SFT/DPO/RL schema; drop rows failing schema validation.
- Re-audit: `lab_tools.audit_dataset_quality(path, dtype='sft'|'preference'|'rl', eval_path=...)` — dtype matched to target repo (`sft` → `eu-frontier-sft`, `preference` → `eu-frontier-dpo`, `rl` → `eu-frontier-rl`).
- Publish: `lab_tools.publish_eu_dataset_repo(repo_kind, local_jsonl, card_md, filename='data/train.jsonl', min_quality_score=75.0)` — publish only if re-audit score ≥ 80 (stricter than the 75 floor).
- Optional: ≤ 8 chat calls to `"hemma-inkling-2-mini-v0.7"` (max_tokens=450) to draft/verify dataset-card summaries.

**Conditions / sample:**
- N = 6–10 cleaned datasets (one per shortlist candidate), each re-audited on the cleaned file.
- Paired design: pre-cleaning score (from Exp 1) vs. post-cleaning score (Exp 2), same dataset.

**Metrics:**
- Primary: score lift (post − pre), grade transition, critical-flag reduction.
- Secondary: dedup ratio (rows removed / rows kept), license-purity pass rate, publish gate pass/fail.

**Statistics:**
- H2: paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on pre vs. post scores; bootstrap CI on the mean lift. Decision rule: publish-worthy if lift ≥ 10 pts and p < 0.05.
- H3: report license-pass rate; falsify if > 40% of permissive-license candidates fail the ≥ 80 gate.

**Outputs:** `exp2_lift_report.json` (paired pre/post scores + p-value + CI), published repos + card MD, `exp2_publish_log.json`.

---

## 4. Compute Budget (Mac mini, ≤ 15 min/experiment)

| Component | Calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1: search + list | ~8 tool calls | — | No LLM |
| Exp 1: audits | 12 × `audit_hf_dataset_sample` | — | ≤150 rows each, streaming |
| Exp 1: embeddings | ~1–2 batched `embed` calls | — | Cheap, local |
| Exp 1: optional spot-checks | ≤ 12 × `hemma-inkling-2-mini-v0.7` | 450 | Only for flagged samples |
| Exp 2: embeddings + dedup | ~6–10 batched `embed` calls | — | Local |
| Exp 2: re-audits | 6–10 × `audit_dataset_quality` | — | Local eval |
| Exp 2: card drafting | ≤ 8 × `hemma-inkling-2-mini-v0.7` | 450 | Optional |
| **Total LLM chat calls** | **≤ 20 (cap 60)** | ≤ 450 | Well under budget |

**Hard limits:** ≤ 60 total LLM calls/experiment, max_tokens 450–600, no full-dataset downloads (streaming audits only).

---

## 5. Risks & Mitigations

- **Language-stratum imbalance:** if underrepresented strata yield < 6 candidates, widen queries (`"EU multilingual"`, `"European languages"`) before dropping strata.
- **Audit noise:** 150-row samples → report bootstrap CIs, never point estimates alone.
- **Publish gate mismatch:** `publish_eu_dataset_repo` floor is 75.0; we enforce ≥ 80 for publication and log near-misses (75–79) as "hold" rather than publish.
- **Schema mismatch:** dtype must match target repo; mis-typed uploads are rejected pre-publish by `audit_dataset_quality`.

**Deliverables:** Exp 1 audit summary + shortlist; Exp 2 lift report + published `eu-frontier-{sft,dpo,rl}` repos (quality-gated); this proposal versioned as Iteration 11.