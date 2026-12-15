# Research Proposal: Knowing When to Abstain — Calibration and Selective Prediction in Swedish vs. English

**Model:** `naiss-se/hemma-inkling-2-mini-v0.7` (local, `http://127.0.0.1:8089/v1/chat/completions`)
**Embeddings (auxiliary):** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`
**RQ:** Does hemma-inkling-2-mini-v0.7 produce reliable confidence in Swedish, and does confidence-based abstention improve Swedish accuracy–coverage trade-offs relative to English?

**Critical design caveat (flagged up front):** `lab_tools.chat` returns `{content, reasoning, latency_s, ...}` — no token-level logprobs. The proposal therefore uses **verbalized confidence** (model reports 0–100 confidence alongside its answer) as the primary confidence signal, which is the standard fallback when logprobs are unavailable. If the endpoint is later confirmed to expose logprobs, they can be added as a secondary signal without changing the design. All claims are about *verbalized* confidence; do not generalize to logprob-based calibration.

---

## 1. Hypotheses (falsifiable)

- **H1:** Swedish outputs are systematically overconfident — Swedish ECE (10-bin) is significantly higher than matched English ECE (paired permutation test, p < 0.05), and Swedish mean confidence exceeds Swedish accuracy by a larger margin than English.
- **H2:** A Swedish-specific temperature scaling (fitted on a 24-item held-out Swedish calibration split, zero weight updates) reduces Swedish test-split ECE by ≥ 30% relative to uncalibrated, and a shared temperature is significantly worse than language-specific temperatures (paired permutation on test-split ECE, p < 0.05).
- **H3:** Swedish accuracy–coverage curves dominate English only *after* calibration: pre-calibration, the Swedish risk–coverage area is ≥ English (worse); post-calibration, the Swedish risk–coverage area is ≤ English (better), with a significant pre→post shift in the Swedish–English gap (paired permutation on per-item risk at matched coverage).

**Nulls:** H1 null: Swedish ECE ≈ English ECE. H2 null: temperature scaling does not reduce Swedish ECE. H3 null: the Swedish–English coverage gap is unchanged by calibration.

---

## 2. Experiment 1 — Paired Swedish/English MCQA calibration baseline

**Design.** 48 paired factual multiple-choice items per language (96 total, 48 Swedish + 48 English), matched by topic, difficulty, and length. Calibration/test split is deferred to Exp 2 (stratified 24/24 within each language).

**Difficulty matching (control).** Embed all English items and their Swedish translations with `lab_tools.embed`; require cosine similarity ≥ 0.80 and word-count ratio within [0.7, 1.4]; discard mismatches. Categories: geography, history, science, culture, current events (~10 items/category/language).

**Prompting (temperature=0 for reproducibility).**
```
Answer the following multiple-choice question. Reply with exactly:
"Answer: <letter> | Confidence: <0-100>"
Question: {q}
A) ...  B) ...  C) ...  D) ...
```
Example items (Swedish / English):
1. "Vilket år blev Sverige en europeisk unions medlemsstat?" / "In what year did Sweden become a member of the European Union?"
2. "Vilken är huvudstaden i Norge?" / "What is the capital of Norway?"
3. "Vilket grundämne har symbolen Fe?" / "Which element has the symbol Fe?"
4. "Vilken svensk författare skrev 'Drottning'?" / "Which Swedish author wrote 'Drottning'?"
5. "Vilken planet är närmast solen?" / "Which planet is closest to the Sun?"
6. "Vilket år startade andra världskriget?" / "In what year did World War II begin?"
7. "Vilken är Sveriges längsta flod?" / "What is Sweden's longest river?"
8. "Vilket land har flest invånare i Norden?" / "Which Nordic country has the most inhabitants?"
9. "Vilket år blev Sverige självständigt?" / "In what year did Sweden become independent?"
10. "Vilken kemisk formel har vatten?" / "What is the chemical formula for water?"
11. "Vilken svensk stad ligger vid Mälaren?" / "Which Swedish city lies on Lake Mälaren?"
12. "Vilket år antog Sverige rösträtt för kvinnor?" / "In what year did Sweden grant women the right to vote?"
(+ 36 more per language, same format.)

**Metrics (per language, on the full 48):** accuracy, ECE (10 equal-width bins), Brier score, mean confidence − accuracy gap. Confidence parsed via regex; unparseable responses counted as abstentions and logged (report parse-failure rate).

**Statistics:** `lab_tools.bootstrap_ci` (n_boot=2000) on ECE/Brier per language; `lab_tools.paired_permutation_p` (n_perm=5000) on per-item Brier and on per-item confidence-error (|confidence − correct|), Swedish vs. English, paired by item index.

**Budget:** 96 LLM calls (~10–15 min).

---

## 3. Experiment 2 — Temperature scaling (language-specific vs. shared)

**Design.** Reuse Exp 1 outputs; do **not** re-call the model. Within each language, stratified split into 24 calibration / 24 test items (by category). Fit temperature T on the calibration split by grid search (T ∈ [0.5, 5.0], 20 points) minimizing NLL of the predicted answer under the verbalized confidence (treat confidence as a probability; NLL = −log p_correct). Compare three conditions on the **test split**:
- (a) uncalibrated (T=1),
- (b) language-specific T (Swedish T_S, English T_E),
- (c) shared T (single T fit on pooled calibration data).

**Metrics (test split, 24/language):** post-scaling ECE, Brier, AUROC of confidence for correctness (correct=1), per condition.

**Statistics:** paired permutation test on test-split ECE: (b) vs. (c) and (b) vs. (a); bootstrap CI on the ECE reduction for Swedish. H2 requires ≥ 30% relative ECE reduction in Swedish under (b).

**Budget:** 0 new LLM calls (reuse Exp 1).

---

## 4. Experiment 3 — Selective prediction (accuracy–coverage)

**Design.** Reuse Exp 1 test split (24 Swedish + 24 English). Sweep confidence thresholds 0–100 in steps of 5; at each threshold, keep items with confidence ≥ threshold, abstain otherwise. Plot accuracy–coverage and risk–coverage curves per language, **pre-calibration (T=1) and post-calibration (T_S, T_E)**.

**Metrics:** area under the risk–coverage curve (lower = better), peak accuracy at 80% coverage, per language × calibration condition.

**Statistics:** paired permutation on per-item risk at matched coverage (e.g., 80%), Swedish vs. English, pre- vs. post-calibration; test H3 by comparing the Swedish–English risk gap before vs. after scaling.

**Budget:** 0 new LLM calls.

---

## 5. Experiment 4 — Abstention utility

**Design.** From Exp 3, at fixed coverage = 80%: report (i) fraction of items abstained, (ii) accuracy of the retained 80%, (iii) incremental accuracy over always-answering (Δ = acc_retained − acc_always), per language and per calibration condition.

**Statistics:** paired permutation on per-item correctness at 80% coverage (retained vs. always-answer), Swedish vs. English; bootstrap CI on Δ.

**Budget:** 0 new LLM calls.

---

## 6. Experiment 5 — Robustness under paraphrase

**Design.** Take the 24 Swedish test items from Exp 2; generate paraphrases (register/wording shifts: formal→informal, reordered clauses, synonym swaps). Verify each paraphrase with `lab_tools.embed`: cosine similarity to the original ≥ 0.75 and word-count ratio within [0.6, 1.5]; reject and regenerate failures. Re-elicit confidence (temperature=0) on the 24 paraphrases.

**Metrics:** ECE and Brier on paraphrased Swedish vs. original Swedish; parse-failure rate; `lab_tools.text_metrics` (lix, sv_diacritics_per_100w, en_bleed) as descriptive register checks.

**Statistics:** paired permutation on per-item Brier/ECE contribution, original vs. paraphrased; bootstrap CI on the ECE shift.

**Budget:** 24 LLM calls.

---

## 7. Compute budget & timeline

| Exp | New LLM calls | Reuses | Est. time |
|---|---|---|---|
| 1 | 96 | — | ~10–15 min |
| 2 | 0 | Exp 1 | < 1 min |
| 3 | 0 | Exp 1 | < 1 min |
| 4 | 0 | Exp 3 | < 1 min |
| 5 | 24 | Exp 2 | ~5 min |
| **Total** | **120** | | **< 30 min** |

Each experiment ≤ 100 LLM calls; full pipeline < 10 min per experiment on the Mac mini.

---

## 8. Limitations & threats to validity

- **Verbalized confidence ≠ logprob confidence.** Calibration of self-reported confidence is a known weakness; results are conditional on the verbalized signal. Mitigation: report parse-failure rate; if logprobs become available, re-run Exp 1 with logprob-based confidence as a sensitivity check.
- **Small test split (24/language).** ECE estimates are noisy; bootstrap CIs and permutation tests are mandatory, and H2's ≥30% threshold is pre-registered to avoid cherry-picking.
- **Paired-item matching** is approximate; embedding similarity is a proxy, not a guarantee of equal difficulty.
- **Paraphrase generation** is model- or human-assisted; paraphrases are verified by embedding similarity, not by human judgment.
- **Single model, single prompt template.** Findings do not generalize across models or prompt formats; a prompt-format sensitivity check is a natural follow-up.

**Deliverables:** `results/exp1_calibration.json`, `results/exp2_temperature.json`, `results/exp3_curves.json`, `results/exp4_utility.json`, `results/exp5_robustness.json`, plus a summary table of ECE/Brier/AUROC/risk–coverage per language × condition with bootstrap CIs.