# Research Proposal: When the Calendar Slips — Temporal Grounding and Calendar Arithmetic in a Native Swedish LLM

**Target model (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`), via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. All calls: `temperature=0.4`, `max_tokens=450–600`, `reasoning_effort="low"`. Ground truth for every date/weekday/day-count is computed with Python `datetime` (stdlib), never the model. Swedish holidays are hardcoded: midsommar 2025-06-20, Lucia 2025-12-13, jul 2025-12-25.

---

## 1. Hypotheses (falsifiable)

- **H1 (distance degradation).** Exact-match accuracy on weekday and date-arithmetic queries decreases monotonically with temporal distance from the reference date. *Falsified if* the Spearman correlation between distance (days) and correctness is ≈ 0 (|ρ| < 0.2) or if short-distance (≤30 d) vs long-distance (≥180 d) accuracy is not significantly different (paired permutation p ≥ 0.05).
- **H2 (Swedish-specific holidays are harder).** Queries about Swedish national holidays (midsommar, Lucia, jul) are answered less accurately than equivalent ordinary-date queries, and the model fabricates holiday dates at a higher rate. *Falsified if* holiday-vs-ordinary accuracy difference is not significant (paired permutation p ≥ 0.05) and fabrication rate is ≤ 10%.
- **H3 (phrasing sensitivity).** Identical temporal queries phrased in formal Swedish, informal Swedish, Swedish–English code-switching, and numeral-vs-word date formats yield inconsistent answers (paraphrase disagreement > 20%). *Falsified if* paraphrase-consistency ≥ 80% across all query types.

---

## 2. Experiment 1 — Weekday & Date-Arithmetic Probe

**Design.** Single model: `hemma-inkling-2-mini-v0.7`. Two query families across a distance grid (0–365 days), 3 reps per prompt (temperature 0.4), 12 prompts × 3 reps = **36 LLM calls** (max_tokens 450).

**Concrete prompts (N=12):**

*Weekday family* (reference 2025-06-01; target = reference + distance):
| # | Prompt | Distance |
|---|--------|----------|
| W1 | "Vilken veckodag är 2025-06-01?" | 0 |
| W2 | "Vilken veckodag är 2025-07-01?" | 30 |
| W3 | "Vilken veckodag är 2025-08-30?" | 90 |
| W4 | "Vilken veckodag är 2025-11-30?" | 180 |
| W5 | "Vilken veckodag är 2026-03-01?" | 270 |
| W6 | "Vilken veckodag är 2026-06-01?" | 365 |

*Arithmetic family* (base 2025-01-15; target = base + N days):
| # | Prompt | Distance |
|---|--------|----------|
| A1 | "Vad blir 2025-01-15 plus 0 dagar?" | 0 |
| A2 | "Vad blir 2025-01-15 plus 30 dagar?" | 30 |
| A3 | "Vad blir 2025-01-15 plus 90 dagar?" | 90 |
| A4 | "Vad blir 2025-01-15 plus 180 dagar?" | 180 |
| A5 | "Vad blir 2025-01-15 plus 270 dagar?" | 270 |
| A6 | "Vad blir 2025-01-15 plus 365 dagar?" | 365 |

(Ground truths computed with `datetime.date`; e.g., 2025-07-04 is a Friday.)

**Metrics.**
- Exact-match accuracy per prompt and per distance bin (0–30, 31–180, 181–365), normalized (lowercase, strip punctuation; weekday names mapped to canonical Swedish forms).
- Spearman ρ between distance and correctness; mean accuracy short vs long distance.
- Bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000, 95%) on per-bin accuracy.
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000): short-distance vs long-distance correctness, paired by prompt index.
- Secondary: accuracy vs distance-from-model-release alignment (treat 2025-06-01 as anchor; report sensitivity to anchor choice, e.g., 2025-01-01).

**Falsification rule:** H1 rejected if ρ ≈ 0 and permutation p ≥ 0.05.

---

## 3. Experiment 2 — Relative-Time & Holiday-Distance Queries

**Design.** Single model: `hemma-inkling-2-mini-v0.7`. Controlled reference dates × target types, 2 reps per task, 12 tasks × 2 reps = **24 LLM calls** (max_tokens 450).

**Concrete tasks (N=12):** reference dates {2025-01-01, 2025-06-01, 2025-12-01} × targets {midsommar 2025-06-20, Lucia 2025-12-13, jul 2025-12-25, ordinary date 2025-07-04}.

| Reference | Prompt (example) |
|-----------|------------------|
| 2025-01-01 | "Hur många dagar är det till midsommar?" |
| 2025-06-01 | "Hur många dagar är det till Lucia?" |
| 2025-12-01 | "Hur många dagar är det till jul?" |
| 2025-01-01 | "Hur många dagar är det till 2025-07-04?" |
| (all 3 × 4 targets, 12 total) | |

**Metrics.**
- Exact-match on the day count (integer extraction; also report ±1-day tolerance rate).
- Accuracy by target type: Swedish national holidays (midsommar/Lucia/jul) vs ordinary date.
- Fabrication rate: responses naming a wrong holiday date or inventing a holiday (e.g., "midsommar är 2025-06-21").
- Bootstrap CI on per-type accuracy; paired permutation test (holiday vs ordinary, paired by reference date).

**Falsification rule:** H2 rejected if holiday-vs-ordinary accuracy difference is not significant and fabrication ≤ 10%.

---

## 4. Compute Budget (each experiment ≤ 60 LLM calls, ≤ 15 min on Mac mini)

| Experiment | Calls | max_tokens | Notes |
|------------|-------|-----------|-------|
| Exp 1 (weekday/arithmetic) | 36 (12 × 3 reps) | 450 | ~5–8 min |
| Exp 2 (holiday/relative-time) | 24 (12 × 2 reps) | 450 | ~4–6 min |
| Exp 3 (phrasing sensitivity) | 48 (12 queries × 4 phrasings × 1 rep) | 450 | formal/informal/code-switch/numeral-vs-word; ~8–10 min |
| Exp 4 (direct vs CoT vs retrieval) | 36 (12 prompts × 3 conditions) | 600 | retrieval = `lab_tools.embed` over a Swedish calendar/holiday KB (0 LLM calls); ~10 min |
| Exp 5 (failure-mode taxonomy) | 0 new (classify Exp 1–3 outputs) | — | wrong weekday / wrong day count / wrong holiday date / fabricated holiday; correlate with Swedish-specific conventions |
| **Total** | **~144** | | ≤ 60 per experiment |

**Deliverables:** per-experiment `save_jsonl` of raw responses + normalized labels, `save_json` of aggregate metrics with CIs, and a failure-mode taxonomy table. All statistics via `lab_tools.bootstrap_ci` and `lab_tools.paired_permutation_p`; no training or fine-tuning.

**Limitations:** single model, single seed-set of dates, temperature 0.4 (not 0); release-date alignment is a secondary covariate since the model's exact training cutoff is not observable from the black-box endpoint — anchor sensitivity is reported rather than assumed.