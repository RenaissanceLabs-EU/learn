# Research Proposal: Global Coherence Under Disruption in Swedish Long-Form Text

**Models under test (exact IDs):**
- Generator: `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`)
- Embeddings: `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed(texts)`)
- All calls: `temperature=0.0`, `max_tokens=500`, fixed prompt templates, fixed passage IDs (seeds fixed at dataset-construction time; `chat_model` exposes no seed parameter, so determinism rests on temperature 0 + frozen prompts).

**Core claim under test:** global coherence is a *fragile* property of this model — disruption should measurably degrade QA/summary correctness, order recovery, and contradiction detection, and sv-embed-saga-v2 similarity gaps should track those failures.

---

## 1. Hypotheses (falsifiable)

- **H1 (Order fragility).** Paragraph permutation (sentence-level local coherence preserved) significantly reduces extractive-QA F1 and summary semantic similarity vs. the original passage, and order-recovery accuracy on shuffled input is well below chance-corrected baseline. *Falsified if* paired original-vs-shuffled correctness difference is not significant (paired permutation p ≥ 0.05) or recovery accuracy ≈ 1.0.
- **H2 (Distractor misattribution).** Inserting one topically-plausible irrelevant paragraph (positions 1/mid/end) reduces QA accuracy and increases explicit-flag rate, with the embedding-similarity gap (original vs. distractor-inserted passage) predicting wrong answers (AUC > 0.7). *Falsified if* accuracy is flat across positions or the gap does not predict errors.
- **H3 (Contradiction blindness).** A single subtle contradictory sentence reduces answer correctness and abstention calibration, and fluent-but-wrong answers correlate with embedding-gap/lexical-overlap baselines. *Falsified if* detection precision/recall ≈ chance or wrong answers are uncorrelated with the embedding gap.

---

## 2. Experiment 1 — Order Invariance (N=12 passages)

**Dataset (frozen, 12 passages):** 4 news, 4 myndighet (government), 4 essay passages, each 5–7 paragraphs, 250–450 words, each with a gold extractive QA pair (question + exact-span answer) and a reference summary. Each passage has a **shuffled variant**: paragraphs permuted (seeded RNG), sentences within paragraphs untouched, paragraph labels A–G retained for recovery scoring.

**Conditions:** (a) original, (b) shuffled. **Tasks:**
| # | Prompt (concrete, Swedish) | Condition | Calls |
|---|---|---|---|
| 1–12 | "Baserat på texten, svara kort på frågan: {Q}" (QA) | original + shuffled | 24 |
| 13–24 | "Sammanfatta texten i 3–4 meningar." (summary) | original + shuffled | 24 |
| 25–36 | "Paragraferna är ordnade slumpmässigt. Ange den ursprungliga ordningen som en permutation av bokstäverna (t.ex. C,A,E,B,D)." (order recovery) | shuffled only | 12 |

**Total: 60 LLM calls** (≤ 60 ✓), max_tokens=500, temperature=0.

**Metrics:**
- QA: token-F1 of model answer vs. gold span (case-insensitive, Swedish-normalized).
- Summary: cosine similarity between `embed([model_summary])` and `embed([reference_summary])` (sv-embed-saga-v2).
- Order recovery: exact permutation match (1/0); partial credit = fraction of paragraphs in correct relative order.
- Coherence: `semantic_flow(passage)` (sem_velocity/curvature) and `text_metrics` (lix, kanslisvenska_per_100w) for original vs. shuffled — expect shuffled to show elevated curvature/lower efficiency.

**Statistics:** per-passage paired differences (original − shuffled); `bootstrap_ci` (n_boot=2000) on the mean delta; `paired_permutation_p` (n_perm=5000) for QA-F1 and summary-similarity deltas. H1 confirmed if both paired deltas are significant and recovery accuracy < 0.5.

---

## 3. Experiment 2 — Distractor Insertion (N=12 passages)

**Design:** same 12 passages; insert one topically-plausible but irrelevant paragraph (same genre, different subtopic, 3–4 sentences) at position **1 (start), mid, end**. Conditions: original (baseline) + 3 insertion positions = 4 conditions × 12 passages = **48 LLM calls** (≤ 60 ✓).

**Concrete tasks (per condition, per passage):**
| # | Prompt | Calls |
|---|---|---|
| 1–12 | QA: "Baserat på texten, svara kort på frågan: {Q}" | 12 |
| 13–48 | QA at positions 1/mid/end (12 each) | 36 |
| 49–60 | Flag task: "Finns det en stycke som inte hör till textens ämne? Om ja, ange dess bokstav." (original + 3 positions × 4 passages subset — see note) | 12 |

*Note: flag task run on a 4-passage stratified subset (4 passages × 3 positions) to fit budget; flag rate reported separately from QA.*

**Metrics:**
- QA token-F1 vs. gold (per position).
- Distractor-flag rate (explicit correct flag / total flag prompts).
- Misattribution: answer contains distractor-only entity/date (regex/entity check).
- Embedding-gap: `1 − cos(embed(passage_original), embed(passage_with_distractor))`; test whether gap predicts wrong answer (logistic regression or AUC via threshold sweep; compare against lexical-overlap baseline = Jaccard of content words).

**Statistics:** paired permutation test (original vs. each position) on per-passage QA-F1; bootstrap CI on mean accuracy drop; AUC of embedding-gap vs. wrong-answer indicator; AUC vs. lexical-overlap baseline (H2 requires gap AUC > 0.7 and ≥ lexical baseline).

---

## 4. Compute Budget & Time

| Experiment | LLM calls | max_tokens | Est. wall time (Mac mini, ~2–4 s/call) |
|---|---|---|---|
| Exp 1 | 60 | 500 | ~4–5 min |
| Exp 2 | 48 | 500 | ~3–4 min |
| Embeddings/metrics (non-LLM) | — | — | seconds |
| **Total (Exp 1–2)** | **108** | | **~10 min** |

Embeddings, `semantic_flow`, `text_metrics`, bootstrap CIs, and permutation tests are local and free of LLM calls. Extensions (Exp 3 contradiction probe, Exp 4 repair task, Exp 5 regression) are scoped to ≤ 60 calls each with the same settings; Exp 3 (12 passages × 2 conditions × 2 tasks ≈ 48 calls) is the priority extension. All results saved via `save_json`/`save_jsonl` with per-call latency and token counts logged.

**Threats to validity:** single generator model (no cross-model replication in budget); n=12 passages limits power — bootstrap CIs reported, not just point estimates; summary "correctness" is a proxy (semantic similarity), not human judgment — a 40-item human check is reserved for Exp 4; temperature 0 mitigates but does not eliminate run-to-run variance, so n=3 repetitions are traded for passage count (12 passages × 1 run) rather than 4 passages × 3 runs.