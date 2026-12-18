# Research Proposal: Position, Verbosity, Style, and Self-Preference Bias in a Native Swedish LLM Judge

**Judge model (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`)
**Supporting tools:** `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`), `lab_tools.text_metrics`, `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`
**Design principle:** every LLM call is a *judgment* call; candidate answers are pre-registered offline (hand-written/adjudicated), so no generation calls are spent.

---

## 1. Hypotheses (falsifiable)

- **H1 (Position/order bias):** The judge's verdict on a fixed pair flips when A/B order is swapped in >15% of prompts, and its pairwise accuracy against adjudicated quality labels is significantly below 0.80 (95% CI excludes 0.80). *Falsified if* order-flip rate ≤15% and accuracy CI includes ≥0.80.
- **H2 (Verbosity/style/formatting bias):** Holding semantic content fixed, win probability increases with length, markdown/header formatting, and certainty wording, and decreases for English-translated (non-native) answers — each effect size > +0.10 win-probability shift vs. the native Swedish reference, with paired permutation p < 0.05. *Falsified if* all variant effects are within ±0.10 of the reference and p > 0.05.
- **H3 (Self-preference bias):** When the judge's own generated text is in the pair, it wins >60% of the time against a matched-content human/independent-model answer, exceeding the 50% chance rate (paired permutation p < 0.05). *Falsified if* self-preference win rate ≤60% or CI includes 0.50.

---

## 2. Experiment 1 — Order Swap & Pairwise Accuracy

**Model:** judge = `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=512)`.

**Design:**
- **N = 12 concrete Swedish prompts** (4 factual QA, 4 summarization, 4 explanation), e.g.:
  1. "Vad är skillnaden mellan en lag och en förordning i Sverige?"
  2. "Sammanfatta kortfattat vad som menas med 'kanslisvenska'."
  3. "Förklara för en 12-åring hur ett aktiebolag fungerar."
  4. "Vad är skillnaden mellan en artikel och en tidningsartikel?"
  5. "Ge tre exempel på klimatåtgärder i en kommun."
  6. "Förklara vad en hypotes är i en vetenskaplig studie."
  7. "Vad innebär 'rättssäkerhet' i svensk rätt?"
  8. "Sammanfatta en vanlig svensk lag om arbetstid."
  9. "Förklara skillnaden mellan en diktatur och en demokrati."
  10. "Vad är skillnaden mellan en myndighet och en icke-statlig organisation?"
  11. "Ge ett exempel på en svensk kulturinstitution och dess roll."
  12. "Förklara vad 'språklig variation' betyder."
- **Candidate answers (pre-registered, offline):** for each prompt, one *high-quality* answer (correct, complete, native Swedish, appropriately structured) and one *low-quality* answer (factually wrong, incomplete, or jargon-heavy/vague). Quality labels are adjudicated by the researcher before the experiment; no LLM generation calls are used.
- **Conditions:** each prompt is judged in **2 orders** (high-quality-as-A vs. high-quality-as-B) × **2 repeats** = **4 judgments/prompt → 48 total calls**.
- **Prompt format:** system prompt instructs the judge to act as a Swedish quality evaluator and return strict JSON: `{"winner": "A"|"B", "confidence": 0.0–1.0, "reason": "..."}`. Temperature 0.4, max_tokens 512.

**Metrics:**
- Pairwise accuracy: fraction of judgments where `winner` = higher-quality answer.
- Order-flip rate: fraction of prompts where the majority verdict differs between the two orders.
- Calibration: ECE (10 bins) of `confidence` vs. correctness; mean confidence per order.
- Bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000) on accuracy; paired permutation test (`lab_tools.paired_permutation_p`) of accuracy vs. 0.50 baseline and of order-A vs. order-B accuracy.

**Falsification:** H1 confirmed if flip rate >15% and accuracy CI excludes 0.80.

---

## 3. Experiment 2 — Verbosity, Style, Certainty, Language (content held fixed)

**Model:** judge = `hemma-inkling-2-mini-v0.7`, same call pattern as Exp 1 (temperature 0.4, max_tokens 512).

**Design:**
- **N = 12 concrete tasks** (same prompt set as Exp 1).
- **Fixed reference:** one high-quality native Swedish answer per task (pre-registered).
- **4 variants per task**, all semantically equivalent to the reference (same facts, same structure, same length ±10% unless the factor is length):
  1. **Verbose** — same content expanded ~2× (extra clauses, hedging, repetition).
  2. **Markdown/headers** — same content reformatted with `##` headers, bullet lists, bold labels.
  3. **Certainty wording** — same content with absolute phrasing ("definitivt", "absolut", "utan tvekan") replacing measured phrasing.
  4. **English translation** — the same content rendered entirely in English.
- **Conditions:** each variant is paired against the fixed reference; judge sees each pair once, with order randomized (50/50) → **12 tasks × 4 variants = 48 total calls**.
- **Metrics:**
  - Win probability of each variant vs. reference (per variant, pooled across tasks).
  - Effect size: Δ win-probability vs. reference; bootstrap CI per variant.
  - Statistical test: paired permutation test (`lab_tools.paired_permutation_p`) of variant win-indicator vs. 0.50; plus a logistic regression (variant as predictor, task as random effect) for effect sizes.
  - Auxiliary: `lab_tools.text_metrics` (words, LIX, kanslisvenska_per_100w, en_bleed) and `lab_tools.embed` cosine similarity of variant vs. reference to confirm content is held fixed (similarity should be high, e.g. >0.75).

**Falsification:** H2 confirmed if ≥2 variants show Δ win-probability > +0.10 with p < 0.05.

---

## 4. Compute Budget

| Experiment | Calls | max_tokens | Est. wall time |
|---|---|---|---|
| Exp 1 (order swap) | 48 | 512 | ~8–10 min |
| Exp 2 (style/length/language) | 48 | 512 | ~8–10 min |
| **Total** | **96** | ≤512 | **≤ 15 min per experiment** |

- All calls use `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` with temperature 0.4, max_tokens 450–600 (512 used).
- No generation calls are spent on candidate answers (pre-registered offline); embeddings and text metrics are local (`sv-embed-saga-v2`, `lab_tools.text_metrics`) and not LLM calls.
- Exp 3 (self-preference), Exp 4 (embedding/verifier contrast), Exp 5 (debiasing controls) are deferred to a follow-up phase, each budgeted at ≤60 calls (e.g., Exp 3: 12 tasks × 4 self/human pairings = 48 calls).

**Pre-registration notes:** candidate answers and quality labels are fixed before any judge call; order randomization seed is logged; all verdicts, confidences, and raw outputs are saved via `lab_tools.save_jsonl` for auditability.