# Research Proposal — Iteration 5: Cross-Repo Contamination Audit, Multilingual Balance & v0.2 Hardening

**Living Paper:** *Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models*
**Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`
**Primary tooling:** `lab_tools.list_org_datasets`, `search_hf_datasets`, `audit_hf_dataset_sample`, `audit_dataset_quality`, `publish_eu_dataset_repo`, `bootstrap_ci`, `paired_permutation_p`, `embed` (`naiss-se/sv-embed-saga-v2`)

---

## 1. Hypotheses (falsifiable)

- **H1 (Contamination):** Cross-repo 13-gram overlap between SFT/DPO/RL splits is non-trivial (>2% of 13-grams shared). *Falsified if* all pairwise overlaps ≤2% after v0.2 dedup.
- **H2 (Language balance):** Underrepresented EU languages (e.g., PL, NL, EL, HU) are under-covered relative to SV/DE/FR/EN in all three repos. *Falsified if* post-augmentation max/min language share ratio ≤2.0.
- **H3 (Quality gain):** Targeted deduplication + underrepresented-language augmentation raises the composite quality score (mean of audit dimensions, grade-A threshold ≥75) across all three repos vs. v0.1. *Falsified if* the paired v0.1→v0.2 improvement is not significant (paired permutation p ≥ 0.05) or any repo drops below 75.

---

## 2. Experiment 1 — Audit & Contamination (v0.1 baseline)

**Design.** Enumerate the three curated repos via `list_org_datasets("RenaissanceLabsEU")`; sample ≤150 rows per repo via `audit_hf_dataset_sample(repo_id, split="train")`; run `audit_dataset_quality(path, dtype=..., eval_path=<other repo>)` for all three pairwise contamination directions (SFT↔DPO, SFT↔RL, DPO↔RL), max_rows=2000.

**Concrete checks (N = 3 repos × 3 pairwise evals = 9 contamination runs + 3 single-repo audits):**
1. SFT vs DPO 13-gram overlap
2. SFT vs RL
3. DPO vs RL
4. Language distribution per repo (ISO-639-1 share; flag any language <5% share)
5. License compliance (permissive only: MIT/Apache-2.0/CC-BY; flag non-permissive or missing)
6. Quality dimensions: score, grade, critical_flags, top_issues per repo

**Metrics:** 13-gram overlap %, language share per ISO code, license pass rate, composite score (mean of audit dimensions), grade distribution.
**Stats:** `bootstrap_ci` (n_boot=2000, 95%) on per-repo composite scores; report overlap CIs.

---

## 3. Experiment 2 — Remediation & v0.2 Re-audit

**Design.** Apply targeted fixes: (a) remove/flag 13-gram-overlapping examples across repos; (b) augment underrepresented EU languages (PL, NL, EL, HU, RO, CS) via `search_hf_datasets(lang=...)` from `birgermoell`, `openeurollm`, `naiss-se`, `RenaissanceLabsEU`; (c) re-audit all three repos; (d) publish v0.2 via `publish_eu_dataset_repo(..., min_quality_score=75.0)` with full quality receipts.

**Concrete tasks (N = 12 augmentation/dedup actions + 3 re-audits + 3 publishes):**
1. Dedup SFT (remove cross-repo 13-gram hits) → re-audit
2. Dedup DPO (both chosen and rejected arms) → re-audit
3. Dedup RL (prompt + reward-signal text) → re-audit
4–9. One augmentation batch per underrepresented language per repo (6 batches, ≤150 rows each)
10–12. Re-audit SFT/DPO/RL composite scores; publish v0.2 with receipts

**Metrics:** Δ composite score per repo (v0.1→v0.2), overlap % after dedup, max/min language share ratio, license pass rate, publish gate pass/fail.
**Stats:** Paired per-repo v0.1 vs v0.2 composite deltas via `paired_permutation_p(a, b, n_perm=5000)`; bootstrap CIs on each repo's v0.2 composite; publish gate requires score ≥75 and overlap ≤2%.

---

## 4. Compute Budget (Mac mini, ≤15 min)

- **LLM calls:** 0 required for audits (pure data-quality tooling). Optional spot-check: 12 `chat_model` calls (e.g., `naiss-se/hemma-gemma-4-12b-v0.8-flow`) at max_tokens=450 for spot-checking 12 sampled examples for language/license sanity — well under 60.
- **Embeddings:** `embed` on ≤150-row samples per repo (~450 texts) — negligible.
- **Audits:** ~12 `audit_dataset_quality`/`audit_hf_dataset_sample` runs, max_rows=150–2000 — the dominant cost; each is streaming, no heavy downloads.
- **Total:** ≤60 LLM calls, ≤450–600 max_tokens, ~15 min wall-clock.

**Decision rule:** Publish v0.2 only if H1 and H2 pass (overlap ≤2%, ratio ≤2.0) and H3 shows significant paired improvement (p<0.05) with all repos ≥75; otherwise iterate with stricter dedup/augmentation and re-audit.