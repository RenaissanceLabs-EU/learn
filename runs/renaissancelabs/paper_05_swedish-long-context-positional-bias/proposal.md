# Research Proposal: Lost in the Middle, in Swedish

**Models under test:** `naiss-se/hemma-inkling-2-mini-v0.7` (LLM, via `lab_tools.chat`) and `naiss-se/sv-embed-saga-v2` (embeddings, via `lab_tools.embed`).
**Goal:** Determine whether the Swedish LLM exhibits position-dependent recall degradation (primacy/recency U-curve) in long contexts, whether this differs from English-translated contexts, and whether embedding-based re-ranking recovers the loss.

---

## 1. Hypotheses (falsifiable)

- **H1 (positional U-curve):** In native Swedish contexts, retrieval accuracy at middle positions (30–70% of context) is significantly lower than at edge positions (0–20% and 80–100%). *Falsifier:* per-position accuracy is flat (no middle-vs-edge gap; permutation p > 0.05).
- **H2 (language interaction):** The U-curve differs between native Swedish and English-translated contexts (e.g., English shows a flatter curve, or a different peak position). *Falsifier:* position × language interaction is non-significant (paired permutation p > 0.05).
- **H3 (recoverability):** `sv-embed-saga-v2` passage-similarity scores predict LLM answer correctness (AUROC ≥ 0.70), and re-ranking by embedding similarity improves middle-position accuracy by ≥ 10 percentage points over the LLM's raw per-position accuracy. *Falsifier:* AUROC < 0.70 or re-ranking gain < 10 pp.

**Null model (all experiments):** flat recall across positions; language-independent curve; embeddings uninformative.

---

## 2. Experiment 1 — Synthetic Needle-in-a-Haystack

### Design
- **Contexts:** 3 lengths — 2k, 4k, 8k tokens (Swedish filler text: synthetic Swedish paragraphs, `lab_tools.text_metrics` used to verify length/LIX/diacritics; English filler for the translation control).
- **Needles:** 11 positions: 0%, 10%, 20%, …, 100% of the context. Each needle is a unique factual string, e.g. *"Frågetecken-kod 7XQ-Δ: Astrids favoritfärg är mörkblå och hennes födelsedag är den 14 mars."* — unique per needle, non-semantically-related to filler.
- **Repetitions:** n = 3 independent needle instances per (position × length × language) cell.
- **Languages:** native Swedish (primary) + English-translated (control).
- **Total LLM calls:** 11 positions × 3 lengths × 2 languages × 3 reps = **198** — exceeds budget. **Budget-constrained version:** restrict to 4k and 8k tokens (drop 2k) → 11 × 2 × 2 × 3 = **132** — still over. Final: 11 positions × 2 lengths (4k, 8k) × 2 languages × 2 reps = **88 calls**. (2k is dropped; see Limitations.)

### Concrete prompts (N = 12 representative, all 88 generated programmatically)
1. Swedish 4k, needle at 0%: *"Kontext: {filler} [NEEDLE] {filler}. Fråga: Vad är Astrids favoritfärg? Svara bara med färgen."*
2. Swedish 4k, needle at 50%: same template, needle mid-context.
3. Swedish 4k, needle at 100%: needle at end.
4. Swedish 8k, needle at 0%.
5. Swedish 8k, needle at 50%.
6. Swedish 8k, needle at 100%.
7. English 4k, needle at 0% (translated control).
8. English 4k, needle at 50%.
9. English 4k, needle at 100%.
10. English 8k, needle at 0%.
11. English 8k, needle at 50%.
12. English 8k, needle at 100%.

### Metrics & statistics
- **Per-cell accuracy:** binary (needle fact correctly extracted, exact/normalized match).
- **Per-position mean accuracy** with `lab_tools.bootstrap_ci(vals, n_boot=2000)`.
- **H1 test:** paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) of edge-position accuracy (0–20%, 80–100%) vs. middle-position accuracy (30–70%), paired by (length, language, rep).
- **H2 test:** paired permutation test of Swedish vs. English accuracy at the 50% position (and at edges), paired by (length, rep).
- **Report:** full 11-position × 2-length × 2-language accuracy matrix with CIs; effect size (edge − middle gap in pp).

---

## 3. Experiment 2 — Multi-Needle with Distractors

### Design
- **Tasks:** 15 concrete tasks (5 per language: native Swedish, English-translated, back-translated). Each task: 4 needles (4k tokens) or 6 needles (8k tokens) interleaved among topically related Swedish/English distractor paragraphs (e.g., Swedish municipal-planning text).
- **Distractor count:** 8 distractor paragraphs per task (fixed), varying needle count (4 vs. 6) and length (4k vs. 8k).
- **Languages:** native Swedish vs. English-translated vs. back-translated (Swedish→English→Swedish) — tests whether translation artifacts (`en_bleed`, `sv_diacritics_per_100w` via `lab_tools.text_metrics`) explain the curve.
- **Total LLM calls:** 15 tasks × 2 lengths = **30 calls** (each call returns all needles in one prompt; per-needle accuracy extracted from the response).

### Concrete tasks (N = 15)
1–5. Native Swedish: 4 needles at positions {10%, 40%, 60%, 90%}, 4k tokens, 8 distractors.
6–10. English-translated: identical structure, English filler/needles.
11–15. Back-translated: Swedish filler, needles re-translated to English then back.

### Metrics & statistics
- **Per-needle accuracy** as a function of position, distractor count, and length.
- **H2 test:** paired permutation test (`lab_tools.paired_permutation_p`) of native-Swedish vs. English vs. back-translated per-needle accuracy, paired by task index.
- **H1 confirmation:** same edge-vs-middle paired permutation test as Exp 1, now with distractors.
- **Report:** per-language accuracy-by-position curves with bootstrap CIs; language × position interaction (descriptive, since n=5 tasks/language is small).

---

## 4. Experiment 3 — Retrieval-Score Calibration

### Design
- **Data:** reuse Exp 1/2 outputs (no new LLM calls) plus 30 fresh calibration queries (LLM calls: **30**).
- **Procedure:** split context into passages (~100 tokens each); embed query + all passages with `lab_tools.embed`; compute cosine similarity (L2-normalized → dot product).
- **Metrics:**
  - **AUROC** of embedding similarity vs. LLM answer correctness (needle passage vs. distractor passages).
  - **Re-ranking:** select top-k passages by embedding similarity, re-prompt the LLM with only those (30 fresh calls), measure accuracy gain vs. raw per-position accuracy.
- **H3 test:** AUROC ≥ 0.70 and ≥ 10 pp accuracy gain at middle positions.
- **Report:** AUROC with bootstrap CI; accuracy-by-position before/after re-ranking.

---

## 5. Compute Budget & Runtime

| Experiment | LLM calls | Embedding calls | Est. runtime (Mac mini) |
|---|---|---|---|
| Exp 1 | 88 | ~0 | ~8 min |
| Exp 2 | 30 | ~0 | ~4 min |
| Exp 3 | 30 (fresh) + reuse | ~30 × 50 passages | ~5 min |
| **Total** | **~148** | ~1500 | **< 20 min** |

All experiments ≤ 100 LLM calls individually; each finishes in < 10 minutes.

---

## 6. Limitations & Falsifiability Notes

- **n = 2–3 per cell** in Exp 1 is underpowered for fine-grained position effects; the edge-vs-middle contrast is the primary inferential target, not per-position comparisons. n=50/cell (as originally suggested) would require ~660 calls and is incompatible with the 100-call budget; we flag this as a limitation and report CIs honestly.
- **2k tokens dropped** to fit budget; 4k/8k are the primary lengths.
- **Back-translation** is a noisy control; `en_bleed` and diacritics metrics are reported as covariates, not used for adjustment.
- **Falsifiability:** H1 is falsified by flat per-position accuracy (permutation p > 0.05); H2 by non-significant language interaction; H3 by AUROC < 0.70 or < 10 pp re-ranking gain. All three are testable with the proposed data.

**Deliverables:** `results/exp1_needle.json`, `results/exp2_multi_needle.json`, `results/exp3_calibration.json`, each containing per-cell accuracy, bootstrap CIs, permutation p-values, and the full accuracy matrix.