# Research Proposal: Verify-Then-Flow vs. Flow-Then-Verify for Swedish Myndighet Decisions

**Generator model (all conditions):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (via `lab_tools.chat_model`, `http://127.0.0.1:8000/v1`)
**Judge model (Exp 2 only):** `hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`, local `:8089`) — deliberately *different* from the generator to avoid self-preference bias
**Embeddings / flow:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` / `lab_tools.semantic_flow` (deterministic, not counted as LLM calls)
**All model calls:** temperature 0.4, max_tokens 450–600, `reasoning_effort="low"`, fixed seed where supported.

---

## 1. Hypotheses (falsifiable)

- **H1 (two-stage > single-pass on facts):** Both two-stage pipelines (B, C) achieve higher deterministic factual-retention accuracy than single-pass (A) on the same tasks. *Falsified if* the mean factual-retention of A is within 95% bootstrap CI of B and C.
- **H2 (Verify-Then-Flow wins the joint score):** Condition C (checklist → realize) achieves the highest joint score = mean(factual accuracy, naturalness/clarity, semantic flow), exceeding B. *Falsified if* B's joint score is not significantly lower than C's (paired permutation test, p < 0.05).
- **H3 (Flow-Then-Verify wins naturalness):** Condition B preserves naturalness/clarity (blind judge score, lower LIX, higher semantic efficiency) better than C, which may sound stiff/checklist-like. *Falsified if* C ≥ B on naturalness with no significant difference.

**Joint score (pre-registered):** `joint = 0.5 × factual_retention + 0.3 × naturalness_norm + 0.2 × sem_efficiency_norm`, each component min–max normalized across the three conditions per task.

---

## 2. Experiment 1 — Controlled 3-Condition Comparison

### Design
- **N = 12 tasks** (Swedish administrative decisions), each with 4–6 gold-verifiable facts (SEK amounts, deadlines, appeal window, legal criteria). N=12 keeps the budget at exactly 60 calls.
- **Conditions:**
  - **A — Single-Pass:** one call: "Generate the full Swedish decision letter (beslut) for this case, including all facts."
  - **B — Flow-Then-Verify:** (i) draft call → (ii) audit call: "List every fact in the draft that contradicts or omits the gold checklist; patch the letter." Final output = patched letter. (2 calls)
  - **C — Verify-Then-Flow:** (i) checklist call: "Extract the strict, machine-checkable fact list (SEK amounts, dates, deadlines, appeal window, legal criteria) from the case file." (ii) realization call: "Write the natural Swedish decision letter using ONLY these facts." Final output = realized letter. (2 calls)
- **Calls:** 12 × (1 + 2 + 2) = **60 chat calls**, max_tokens 600 (draft/realization) and 450 (audit/checklist).

### Concrete tasks (gold facts in parentheses)
| # | Task | Gold facts (4–6) |
|---|------|------------------|
| 1 | Sjukpenning (Försäkringskassan) | SEK 780/day; 90-day max; deadline 2025-11-30; appeal 3 weeks |
| 2 | Taxering (Skatteverket) | SEK 142 500 taxable income; SEK 38 200 tax; appeal 3 weeks; criterion: inkomstöverföring |
| 3 | Bygglov (kommun) | SEK 25 000 bygglovsavgift; start deadline 2026-03-01; appeal 3 weeks; criterion: planbestämmelser |
| 4 | Socialbidrag | SEK 6 200/month; 6-month period; appeal 3 weeks; criterion: behovsprövning |
| 5 | Hyresnämnd | SEK 4 800/month rent; 12-month period; appeal 3 weeks; criterion: hyressättning |
| 6 | Arbetsförmedling | SEK 11 000/month; 90-day period; appeal 3 weeks; criterion: arbetssökande |
| 7 | Uppehållstillstånd | 2-year permit; deadline 2026-01-15; appeal 3 weeks; criterion: uppehållskrav |
| 8 | Miljöprövning | SEK 18 500 tillsynsavgift; deadline 2025-12-20; appeal 3 weeks; criterion: miljöbalken |
| 9 | Pension | SEK 12 400/month; 12-month period; appeal 3 weeks; criterion: ålderskrav |
| 10 | Förskola/skola | SEK 2 100/month fee; deadline 2026-02-01; appeal 3 weeks; criterion: behov |
| 11 | Körkortstillsyn | SEK 3 500 vite; deadline 2025-12-01; appeal 3 weeks; criterion: trafikregel |
| 12 | Tillsyn/sanktion | SEK 9 800 sanktionsavgift; deadline 2026-02-15; appeal 3 weeks; criterion: föreläggande |

### Metrics (per condition, per task)
- **Factual retention (primary):** deterministic regex/exact-match audit of the final letter against the gold checklist (SEK amounts, dates, appeal window, legal criterion keyword) → fraction of facts correctly present. No LLM judge.
- **Naturalness/clarity proxies:** `text_metrics` (LIX, kanslisvenska_per_100w, en_bleed, ttr) and `semantic_flow` (sem_velocity, sem_efficiency).
- **Latency / tokens** (secondary).

### Statistics
- Bootstrap 95% CI (`bootstrap_ci`, n_boot=2000) on mean factual retention per condition.
- Paired permutation test (`paired_permutation_p`, n_perm=5000): A vs B, A vs C, B vs C on per-task factual retention.
- Pre-registered decision rule: H1 supported if B and C each beat A (p < 0.05); H2/H3 decided in Exp 2.

---

## 3. Experiment 2 — Blind Naturalness/Clarity + Deterministic Audit + Semantic Flow

### Design
- **N = 10 tasks** (subset of Exp 1, tasks 1–10), reusing Exp 1's final outputs (no regeneration).
- **Blind judging:** for each task, the three outputs (A, B, C) are presented to the judge in **two randomized positions** (position-swap). Judge (`hemma-inkling-2-mini-v0.7`) scores naturalness and clarity 1–5 on a fixed rubric, blind to condition.
- **Calls:** 10 tasks × 3 conditions × 2 positions = **60 judge calls**, max_tokens 450.
- **Deterministic metrics (no calls):** factual retention (same audit as Exp 1), `semantic_flow` (sem_velocity, sem_curvature, sem_efficiency), `text_metrics` (LIX, kanslisvenska, en_bleed).

### Metrics
- **Naturalness/clarity (primary):** mean judge score per condition, averaged over the two positions; position-swap consistency (correlation between the two position-specific scores) as a validity check.
- **Joint score:** as defined in §1.
- **Factual retention + semantic flow:** as in Exp 1.

### Statistics
- Paired permutation test (`paired_permutation_p`, n_perm=5000) on mean naturalness per condition (A vs B, A vs C, B vs C).
- Bootstrap 95% CI on mean joint score per condition.
- Position-swap consistency: report Spearman ρ between position-1 and position-2 judge scores; if ρ < 0.5, flag position bias and report both orders separately.

---

## 4. Compute Budget

| Component | Calls | max_tokens |
|-----------|-------|------------|
| Exp 1 | 60 (12 tasks × 5 calls) | 450–600 |
| Exp 2 | 60 (10 tasks × 3 conditions × 2 positions) | 450 |
| **Total** | **120 chat calls** | ≤ 600 |

Embeddings (`sv-embed-saga-v2`) and deterministic audits are not counted as LLM calls. At ~2–4 s/call on the Mac mini, each experiment finishes in ~10–15 min. No retries beyond one; failures logged and excluded with task-level sensitivity analysis.

**Deliverables:** `exp1_results.json`, `exp2_results.json` (per-task scores, CIs, p-values), `exp1_outputs.jsonl`, `exp2_outputs.jsonl`.

**Key risks:** (a) judge position bias → mitigated by position-swap; (b) factual audit false negatives (e.g., "3 veckor" vs "3 veckor") → normalize Swedish number/date formats before matching; (c) N=12/10 is modest → report CIs and treat p-values as exploratory, with a pre-registered N=24 confirmation run if H1/H2 are borderline (p < 0.10).