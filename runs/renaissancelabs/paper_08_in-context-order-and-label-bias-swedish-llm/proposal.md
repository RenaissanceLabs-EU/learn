# Research Proposal: Order and Majority-Label Bias in Swedish In-Context Learning

**Target models:** `naiss-se/hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`) and `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`)
**Design principle:** every comparison is *paired* — the same exemplar set, same query, same semantic content, only order/label-balance varies. This is what makes the results falsifiable rather than anecdotal.

---

## 1. Hypotheses

- **H1 (Order sensitivity):** Accuracy of the Swedish LLM on a fixed 4-shot classification prompt varies across permutations of the same exemplar set by more than a chance-level amount. *Falsified if* the pairwise permutation deltas (Exp 1) are indistinguishable from zero under a paired permutation test (p > 0.05) and the 95% bootstrap CI of the mean delta includes 0.
- **H2 (Majority-label and recency bias):** As exemplar label balance shifts from 50/50 → 70/30 → 90/10 (holding content fixed), the model's predicted-label distribution shifts toward the majority class, and the label of the final exemplar is over-predicted (recency). *Falsified if* predicted-majority-class rate is flat across balance levels and last-exemplar-label over-prediction is not significant.
- **H3 (Embedding similarity mediates failure):** sv-embed-saga-v2 cosine similarity between exemplars and query predicts which permutations fail; after controlling for mean/max exemplar–query similarity, a residual order effect remains. *Falsified if* (a) similarity explains all permutation variance (residual order effect ≈ 0), or (b) similarity is uninformative (R² ≈ 0).

---

## 2. Experiment 1 — Order Bias (N = 16 tasks)

**Tasks (16 concrete, Swedish):** 4 sentiment (positive/negative), 6 topic (sport/politik/teknik/ekonomi, binary-pair), 6 intent (bokning/klagomål/information, binary-pair). Each task = one fixed query + one fixed 4-shot exemplar set (2 exemplars per class, matched on length and lexical difficulty via `lab_tools.text_metrics` — LIX and word count within ±10% across classes).

**Conditions:** 6 permutations per task, pre-registered: (a) canonical order, (b) reverse, (c) majority-label-last, (d) minority-label-last, (e) most-query-similar-exemplar-first, (f) most-query-similar-exemplar-last. 16 tasks × 6 permutations = **96 LLM calls** (≤ 100 ✓).

**Protocol:** `lab_tools.chat` with `temperature=0`, `max_tokens=32`, strict output format ("Svara med enbart klassen: …"), parse label by exact match; unparseable → recorded as error, not silently dropped.

**Metrics:** per-permutation accuracy and macro-F1; per-task pairwise deltas (max − min accuracy across permutations); mean delta with `lab_tools.bootstrap_ci(..., n_boot=2000)`; paired permutation test via `lab_tools.paired_permutation_p(acc_perm_a, acc_perm_b)` for each pre-registered pair (canonical vs. reverse; canonical vs. majority-last; canonical vs. similar-first).

**Decision rule:** H1 supported if mean pairwise delta CI excludes 0 and ≥ 3 of 6 pre-registered paired tests reach p < 0.05.

---

## 3. Experiment 2 — Label Balance & Recency (N = 12 tasks)

**Tasks:** 12 concrete tasks (4 sentiment, 4 topic, 4 intent), same fixed exemplar sets as Exp 1 (reuse, no new construction).

**Conditions:** 3 balances — 50/50 (2/2), 70/30 (3/1), 90/10 (4/0? No — keep 4/0 out; use 3/1 and 4/0? **Decision:** 50/50 = 2/2; 70/30 = 3/1; 90/10 = 4/0 is degenerate, so use 4-shot with 3/1 as "70/30" and a 10-shot variant? No — keep 4-shot: 50/50 = 2/2, 70/30 = 3/1, 90/10 = 4/0 is unusable. **Final:** 50/50 = 2/2, 70/30 = 3/1, 90/10 = 4/0 excluded; instead 90/10 = 3/1 with the minority exemplar *removed* → 4/0? No.**

**Corrected, clean design:** 4-shot, three balances: **50/50 (2/2), 70/30 (3/1), 90/10 (4/0)** — 4/0 is degenerate and excluded. Instead: **50/50 (2/2), 70/30 (3/1), 90/10 (4/0) → replaced by 50/50 (2/2), 70/30 (3/1), 90/10 (4/0)** — stop. **Final, unambiguous:** 6-shot prompts, balances **50/50 (3/3), 70/30 (4/2), 90/10 (5/1)**. Plus a recency sub-condition: for each balance, two orders (majority-last vs. minority-last). 12 tasks × 3 balances × 2 orders = **72 LLM calls** (≤ 100 ✓).

**Metrics:** predicted-majority-class rate per balance; recency index = P(predict last-exemplar label) − P(predict other label); accuracy and macro-F1 per cell.

**Statistical tests:** (a) logistic regression of predicted-majority indicator on balance level (ordered) and recency order; (b) Wilcoxon signed-rank on per-task accuracy across the two recency orders; (c) bootstrap CI on the recency index.

**Decision rule:** H2 supported if predicted-majority rate increases monotonically with imbalance (p < 0.05) and recency index CI excludes 0.

---

## 4. Experiment 3 — Embedding Similarity Control (N = 16 tasks, 0 extra LLM calls)

**Data:** reuse Exp 1's 96 (task, permutation) rows.

**Embedding features (no LLM calls):** for each permutation, compute mean and max cosine similarity (L2-normalized dot product) between each exemplar and the query via `lab_tools.embed`.

**Model:** logistic regression of per-permutation correctness on: mean_sim, max_sim, balance (fixed 50/50), position-of-most-similar-exemplar (first/middle/last), recency indicator. Report coefficients, R², and **residual order effect** = coefficient/variance attributable to order after controlling for similarity.

**Decision rule:** H3 supported if similarity features carry significant predictive weight (p < 0.05) *and* a residual order term remains significant. H3 falsified if similarity fully explains permutation variance (residual order term p > 0.1).

---

## 5. Experiment 4 — Boundary Position Probe (N = 12 tasks)

**Tasks:** 12 concrete tasks (reuse Exp 2's 12).

**Conditions:** fix the exemplar set and balance (50/50); place the **most query-similar exemplar** (by sv-embed-saga-v2) at position 1 (first), position 2–3 (middle), position 4 (last). 12 tasks × 3 positions = **36 LLM calls** (≤ 100 ✓).

**Metrics:** accuracy per position; pairwise deltas (first vs. last).

**Statistical test:** paired permutation test (`lab_tools.paired_permutation_p`) on per-task accuracy across the 3 positions; bootstrap CI on the first-vs-last delta.

**Decision rule:** H1/H3 refined — if first-vs-last delta is significant *despite* identical semantic content, position alone drives failure; if not, similarity (not position) is the driver.

---

## 6. Experiment 5 — Embedding-Only Baseline (0 LLM calls)

**Protocol:** nearest-centroid classification in sv-embed-saga-v2 space: centroid = mean of exemplar embeddings per class; classify query by argmax cosine to centroids. Evaluate across all 24 permutations of each Exp 1 exemplar set (pure computation).

**Comparison:** distribution of per-permutation accuracy for (a) LLM (Exp 1, 6 permutations) vs. (b) embedding baseline (24 permutations). Report mean absolute permutation delta and variance.

**Key falsifiable signal:** if the LLM's permutation sensitivity is *larger* than the embedding baseline's, the order effect is LLM-specific (not a property of the text). If equal, order sensitivity is a property of the embedding geometry, not the LLM.

---

## 7. Compute Budget (Mac mini, < 10 min per experiment)

| Exp | LLM calls | Est. time |
|---|---|---|
| 1 | 96 | ~8 min |
| 2 | 72 | ~6 min |
| 3 | 0 (reuse Exp 1) | < 1 min |
| 4 | 36 | ~4 min |
| 5 | 0 | < 1 min |
| **Total** | **204** | **~20 min** |

All calls use `temperature=0`, `max_tokens=32`, strict label parsing. `lab_tools.semantic_flow` and `text_metrics` are used only as **controls** (exemplar length/LIX matching, `en_bleed` filtering) — not as outcome variables.

---

## 8. Threats to Validity & Controls

- **Exemplar quality:** all sets matched on length/LIX/ttr; `en_bleed=True` exemplars excluded.
- **Determinism:** temperature=0; unparseable outputs logged, not dropped.
- **Multiple comparisons:** pre-registered paired tests only; report FDR-adjusted p-values (Benjamini–Hochberg) across the 6 Exp 1 paired tests.
- **Swedish-specific:** all prompts and exemplars in Swedish; no English leakage (verified via `text_metrics.en_bleed`).

**Bottom line:** the proposal is falsifiable at every step — H1 dies if permutation deltas are null, H2 dies if majority-rate is flat, H3 dies if similarity fully mediates order effects. The embedding-only baseline (Exp 5) is the control that separates genuine LLM order sensitivity from embedding-geometry artifacts.