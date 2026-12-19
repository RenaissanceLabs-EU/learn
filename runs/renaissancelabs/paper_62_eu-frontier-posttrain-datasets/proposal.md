# Research Proposal: Curating a Frontier European Post-Training Dataset Suite

**Living Paper Iteration 9 · Renaissance Labs · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

**Scope note (honesty constraint):** No Mistral endpoint is available in the tool registry. "Mistral post-training readiness" is therefore operationalized as (a) `dataset_quality.py` structural/format dimensions via `audit_hf_dataset_sample`, and (b) a proxy format-compliance probe using the closest available tuned hub model, `naiss-se/hemma-gemma-4-12b-v0.8-flow`, with `gemma-4-12b-base` as the base-model control. No internal Mistral behavior is assumed.

---

## 1. Hypotheses (falsifiable)

- **H1 (language gap):** Underrepresented-language European datasets (pl, nl, es, it, cs, hu, ro) score ≥ 5 points lower on `dataset_quality.py` mean score than high-resource sv/en datasets, matched by domain. *Falsifier:* bootstrap 95% CI for the paired gap includes 0.
- **H2 (cleaning lift):** Deduplication (cosine ≥ 0.95 via `naiss-se/sv-embed-saga-v2`) + license/format filtering lifts per-dataset quality score by ≥ 8 points on average. *Falsifier:* paired permutation p ≥ 0.05 or CI on mean lift includes 0.
- **H3 (publish gate):** ≥ 60% of datasets audited at score ≥ 70 pass the `publish_eu_dataset_repo` gate (score ≥ 80) after cleaning, and format-compliance (proxy) is positively correlated with quality score (Spearman ρ ≥ 0.5). *Falsifier:* gate pass rate < 60% or ρ < 0.5.

---

## 2. Experiment 1 — Discovery & Quality Audit (N = 12 datasets)

**Discovery:** `search_hf_datasets(lang=…, limit=15, open_only=True)` for `['pl','nl','es','it','cs','hu','ro']` (underrepresented) and `['sv','en']` (high-resource control); `list_org_datasets('openeurollm')` and `list_org_datasets('naiss-se')` for candidate SFT/DPO/RL rows. Select **12 datasets**, stratified: 8 underrepresented-language + 4 high-resource (sv/en), matched by domain (legal, health, finance, general instruction) and by type (SFT/DPO/RL).

**Conditions:**
- Each dataset audited once: `audit_hf_dataset_sample(repo_id, split="train", max_rows=150, dtype="auto")`.
- 12 readiness-probe prompts (one per dataset, drawn from the audited sample; see below) run through `chat_model("naiss-se/hemma-gemma-4-12b-v0.8-flow", …, temperature=0.4, max_tokens=450)`; base control: same 12 prompts through `chat_model("gemma-4-12b-base", …, temperature=0.4, max_tokens=450)`.

**Metrics:** quality `score`/`grade`/`critical_flags`/`dimensions`/`top_issues`; license purity (permissive vs. non-permissive flag); dedup estimate (fraction of rows with cosine ≥ 0.95 to any earlier row, via `embed`); format compliance (0/1 per probe: instruction-adherent, non-empty, no en_bleed for non-English targets — via `text_metrics`); `sem_velocity`/`sem_efficiency` as coherence covariates.

**Statistics:**
- Bootstrap CI (`bootstrap_ci`, n_boot=2000) on mean score per group (underrepresented vs. high-resource).
- Paired permutation test (`paired_permutation_p`, n_perm=5000) on per-domain score gaps (underrepresented − high-resource).
- Spearman ρ between quality score and format-compliance rate.

**Concrete prompts (N=12, one per dataset):**
1. pl: "Summarize this Polish legal notice in plain language." 2. nl: "Answer this Dutch customer-service question with a concrete next step." 3. es: "Extract the key obligations from this Spanish contract clause." 4. it: "Classify this Italian health-record note by severity." 5. cs: "Translate this Czech instruction into standard Czech." 6. hu: "Answer this Hungarian finance question with a number and unit." 7. ro: "Summarize this Romanian public-administration notice." 8. pl (DPO): "Rank two Polish answers by helpfulness and justify." 9. es (RL): "Give a verifiable final answer to this Spanish math word problem." 10. sv (control): "Answer this Swedish instruction without English bleed." 11. en (control): "Answer this English instruction with a structured final line." 12. sv (control): "Classify this Swedish support ticket by intent."

---

## 3. Experiment 2 — Clean, Deduplicate, Re-audit, Publish (N = 10–12 datasets)

**Design:** For the 12 audited datasets (or the 10 with the highest pre-clean scores), apply:
1. **License filter:** drop rows/repos flagged non-permissive in audit `dimensions`/`top_issues`.
2. **Dedup:** `embed` all sampled rows; drop rows with max cosine ≥ 0.95 to an earlier row (keep first occurrence).
3. **Re-audit:** `audit_dataset_quality(local_jsonl, dtype=<sft|preference|rl>, max_rows=2000)`.
4. **Publish gate:** `publish_eu_dataset_repo(kind, local_jsonl, card_md, min_quality_score=80.0)` for `sft`/`dpo`/`rl` as appropriate.

**Metrics:** dedup rate; pre→post score delta per dataset; gate pass rate (score ≥ 80); license-purity pass rate; readiness re-probe (12 prompts, `hemma-gemma-4-12b-v0.8-flow`, max_tokens=450) measuring format-compliance lift.

**Statistics:** paired permutation test (`paired_permutation_p`, n_perm=5000) on per-dataset score deltas (pre vs. post); bootstrap CI on mean lift; gate pass rate with Wilson 95% CI; Spearman ρ between post-clean score and format compliance (H3).

**Concrete tasks (N=12):** 12 per-dataset cleaning/re-audit/publish decisions (one per Exp-1 dataset), each with a card_md summarizing language, license, dedup rate, pre/post scores, and gate outcome.

---

## 4. Compute Budget (Mac mini, ≤ 15 min/experiment)

| Component | LLM calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 audits (12) | 0 | — | `audit_hf_dataset_sample`, streaming ≤150 rows |
| Exp 1 probes (12 × 2 models) | 24 | 450 | tuned + base control |
| Exp 2 re-audits (12) | 0 | — | local JSONL, ≤2000 rows |
| Exp 2 probes (12) | 12 | 450 | tuned model only |
| Embeddings / text_metrics / bootstrap | 0 | — | local |
| **Total LLM calls** | **36** | ≤ 450 | ≤ 60 cap per experiment; ~36 total |

**Time estimate:** ~36 calls × ~15–25 s ≈ 10–15 min per experiment; audits and embeddings are I/O-bound and parallelizable. **Risks:** HF rate limits (mitigate: ≤150 rows/audit, `open_only=True`); gate rejection (expected, not a failure — report as gate-pass rate); no Mistral endpoint (readiness proxied, stated as limitation).

**Deliverables:** `results/exp1_audit.json`, `results/exp2_lift.json`, per-dataset cards, and updated `RenaissanceLabsEU/eu-frontier-{sft,dpo,rl}` repos for all datasets clearing the ≥ 80 gate.