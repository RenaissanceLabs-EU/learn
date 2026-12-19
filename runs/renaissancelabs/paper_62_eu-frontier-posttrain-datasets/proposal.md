# Research Proposal — Living Paper Iteration 2: Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL)

**Title:** Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models
**Iteration:** 2 (Broad European HF SFT Discovery, Cleaning & Publishing v0.1 of `RenaissanceLabsEU/eu-frontier-sft`)
**Target repo:** `RenaissanceLabsEU/eu-frontier-sft` (v0.1), with DPO/RL suites staged for later iterations
**Primary model family under test:** Mistral-class post-training targets (audited via released black-box endpoints; no internal-training speculation). Local judge: `hemma-inkling-2-mini-v0.7` (`http://127.0.0.1:8089/v1/chat/completions`). Hub-side audits run through `lab_tools.audit_hf_dataset_sample` / `audit_dataset_quality` (no LLM calls).

---

## 1. Hypotheses (falsifiable)

- **H1 (Discovery):** Across the four source orgs (`birgermoell`, `openeurollm`, `naiss-se`, `RenaissanceLabsEU`) plus broad HF search, at least **8 of 16** candidate permissively-licensed European SFT datasets (sv, de, fr, es, it, pl, nl, en) pass a ≥75/100 `dataset_quality.py` audit on a ≤150-row stream. *Falsified if <8 pass.*
- **H2 (Cleaning lift):** Normalizing to unified chat `messages` JSONL + dedup + boilerplate/HTML/English-bleed filtering raises the audited quality score by **≥10 points** (paired, before vs. after) with **0 critical flags**, and the lift is statistically significant (paired permutation test, p < 0.05). *Falsified if lift <10 pts or p ≥ 0.05.*
- **H3 (Grade-A publishability):** After cleaning, the assembled `eu-frontier-sft` v0.1 reaches **≥85/100 with 0 critical flags** and passes the `publish_eu_dataset_repo('sft', ...)` quality gate (min_quality_score=75 default; we target 85). *Falsified if final audit <85 or any critical flag remains.*

---

## 2. Experiment 1 — Discovery & Audit of European SFT Candidates

**Design.** Screen candidate datasets without heavy downloads; audit each on a ≤150-row stream.

**Sources (exact):**
- `lab_tools.list_org_datasets('birgermoell')`, `('openeurollm')`, `('naiss-se')`, `('RenaissanceLabsEU')` — take all public repos with permissive license (MIT/Apache-2.0/CC-BY family) and SFT-compatible schema.
- `lab_tools.search_hf_datasets(query='instruction', lang=L, limit=15, open_only=True)` for L ∈ {sv, de, fr, es, it, pl, nl, en} — dedupe by repo id.

**Sample:** N = **16 candidate datasets** (target 2 per language, 8 languages; trim to 16 by downloads/likes if more qualify). Each audited with `lab_tools.audit_hf_dataset_sample(repo_id, split='train', max_rows=150, dtype='sft')`.

**Metrics per candidate:** `score`, `grade`, `critical_flags`, `dimensions` (schema/language/contamination/quality), `top_issues`. Also record license, language, row count, downloads.

**Statistics:** Bootstrap 95% CI on the mean audit score across the 16 candidates (`lab_tools.bootstrap_ci(scores, n_boot=2000)`); report fraction ≥75 (H1). No LLM calls — pure tool audit.

**LLM calls:** 0 (audits are deterministic tool runs).

---

## 3. Experiment 2 — Cleaning Lift & Grade-A Publishing (SFT v0.1)

**Design.** Take the top-scoring permissive candidates from Exp 1 (target 6–8 repos, ~2,000–4,000 rows), normalize, clean, re-audit, publish.

**Conditions:**
- **Before:** raw normalized-but-unfiltered sample (`dtype='sft'`).
- **After:** unified chat `messages` JSONL with provenance metadata (`source_repo`, `language`, `license`, `row_id`), plus:
  - exact + near-dedup (embedding-cosine via `lab_tools.embed`, threshold ≥0.95 on normalized text),
  - boilerplate/HTML/English-bleed filtering via `lab_tools.text_metrics` (`en_bleed`, `kanslisvenska_count`, `lix`, `ttr`) and `lab_tools.semantic_flow` (reject degenerate low-`sem_efficiency` rows),
  - schema enforcement: single `messages` list, user+assistant turns, no empty/oversized turns.

**Sample:** N = **12 concrete prompt/task seeds** for the LLM-judged coherence check (see below) + the full cleaned row set for the quality audit.

**Metrics:**
- `lab_tools.audit_dataset_quality(path, dtype='sft')` before vs. after (score, grade, critical_flags, dimensions).
- **Paired permutation test** on per-row/per-batch quality deltas (`lab_tools.paired_permutation_p(before_scores, after_scores, n_perm=5000)`); H2 requires p < 0.05 and mean lift ≥10 pts.
- Bootstrap CI on the mean lift.
- LLM-judge coherence (small, budget-capped): for 12 sampled cleaned rows, `lab_tools.chat_model('hemma-inkling-2-mini-v0.7', messages=[judge prompt with the row], temperature=0.4, max_tokens=450)` scoring 1–5 coherence/relevance; report mean ± 95% CI. This is the only LLM-dependent metric and is reported separately from the deterministic audit.

**Publishing gate:** `lab_tools.publish_eu_dataset_repo('sft', cleaned_jsonl, card_md, filename='data/train.jsonl', min_quality_score=85.0)` — publish only if H3 holds (≥85/100, 0 critical flags). Card MD documents sources, licenses, languages, cleaning pipeline, and before/after audit numbers.

**LLM calls:** 12 (judge) + 0 for audits = **12 total**.

---

## 4. Compute Budget (Mac mini, ≤15 min/experiment)

| Component | Calls | max_tokens | Est. time |
|---|---|---|---|
| Exp 1 audits (16 datasets) | 0 LLM (tool-only) | — | ~5–8 min |
| Exp 2 cleaning + re-audit | 0 LLM | — | ~3–5 min |
| Exp 2 LLM judge (12 rows) | 12 | 450 | ~3–4 min |
| Bootstrap/permutation (2000/5000 reps) | 0 LLM | — | <1 min |
| **Total LLM calls** | **12** (≤60 budget) | ≤450 | **~12–15 min** |

No DPO/RL repos are published in this iteration (SFT-only scope); DPO/RL suites are staged as follow-ups with the same audit/publish pipeline.

---

## 5. Risks & Falsification Plan

- **Language coverage gap:** if `search_hf_datasets` returns <2 qualifying repos for some language, report the gap honestly and down-weight that language rather than padding with non-permissive data.
- **Audit/judge disagreement:** if the LLM judge (mean <4.0/5) disagrees with the deterministic audit (≥85), trust the deterministic audit for the publish gate and flag the judge as a secondary signal.
- **Gate failure:** if the cleaned set lands in 75–84, do NOT publish; iterate cleaning (stricter dedup threshold, drop low-`sem_efficiency` rows) and re-audit once before declaring H3 falsified.

**Decision rule:** publish v0.1 only if H2 (p<0.05, ≥10-pt lift) and H3 (≥85/100, 0 critical flags) both hold; otherwise report negative result and keep the suite unpublished.