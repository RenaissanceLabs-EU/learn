# Research Proposal: Swedish Machine-Authorship Fingerprints

**Models (exact IDs):** `hemma-inkling-2-mini-v0.7` (local Inkling, `lab_tools.chat_model`) and `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`). All model calls via `lab_tools.chat_model(...)` / `lab_tools.embed(...)`; temperature 0.4–0.7, `max_tokens=450–600`.

---

## 1. Hypotheses (falsifiable)

- **H1 (embedding signal):** A linear probe on `sv-embed-saga-v2` document embeddings classifies human vs. machine Swedish with AUC > 0.70 (95% bootstrap CI lower bound > 0.5), and this signal survives **topic-held-out** evaluation (AUC drops by < 0.15 vs. random split). *Falsified if* AUC ≈ 0.5 or collapses to chance under topic holdout.
- **H2 (zero-shot judge signal):** `hemma-inkling-2-mini-v0.7` judges authorship above chance (accuracy > 0.60, paired permutation p < 0.05 vs. 0.5) with **calibrated** confidence (ECE < 0.15); abstention on high-uncertainty cases improves precision-recall over always-classify. *Falsified if* accuracy ≈ chance or confidence is systematically miscalibrated (ECE ≥ 0.25).
- **H3 (fingerprint ≠ general machine-ness):** The authorship signal **decays under generator-held-out prompts and paraphrase** (AUC drop ≥ 0.10; judge accuracy drop ≥ 0.10) and **disappears on English-translated machine Swedish** (AUC → ~0.5), i.e., the fingerprint is generator/language-specific, not a universal "AI-ness" detector. *Falsified if* AUC/accuracy are flat across paraphrase, held-out prompts, and translation.

---

## 2. Experiment 1 — Controlled Corpus Construction

**Goal:** Build paired human/machine Swedish texts matched on topic, register, and lexical length, with held-out topics/registers.

**Design (N = 16 concrete prompts):**
- 4 registers × 4 topics = 16 generation prompts, e.g.:
  - *Myndighets (official):* "Skriv ett myndighetsbrev om öppettider"; "Skriv ett beslut om parkeringstillstånd"
  - *Nyheter (news):* "Skriv en kort nyhetsartikel om en ny busslinje"; "Skriv en kort nyhetsartikel om en skolreform"
  - *E-post (email):* "Skriv en höflig e-post om mötesförändring"; "Skriv en e-post om en försenad leverans"
  - *Offentlig service (public service):* "Skriv en informationstext om kommunens återvinning"; "Skriv en checklista för hemförsäkring"
- **Machine arm:** 1 generation per prompt via `chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.7, max_tokens=500)` → 16 machine texts.
- **Human arm:** 16 matched human-authored texts (researcher-written, or public-domain Swedish public-service/news texts), matched on topic/register and length bucket (words within ±20% of the matched machine text). *Limitation (stated up front):* no external human corpus is available in this sandbox; human texts are researcher-authored, so "human" is a proxy. This is the main threat to validity and is reported as such.
- **Holdout:** 2 topics (e.g., "skolreform", "hemförsäkring") and 1 register (email) held out from probe training; used only for evaluation.
- **Metrics:** length-bucket match rate; register/topic match by manual audit; `text_metrics` (words, sentences, LIX, TTR, kanslisvenska_per_100w, en_bleed) per text; `semantic_flow` per text.
- **Statistics:** `bootstrap_ci` on the mean per-register length-match deviation and on per-register `kanslisvenska_per_100w` difference (human vs. machine); paired permutation test (`paired_permutation_p`) on per-pair lexical-feature differences.

**LLM calls:** 16 (machine generation) + 0 (human arm is pre-authored) = **16 calls**.

---

## 3. Experiment 2 — Linear Probe on `sv-embed-saga-v2` Embeddings

**Goal:** Test H1 — does the embedding space separate human from machine Swedish, and does it survive topic holdout?

**Design (N = 16 tasks/texts, 32 texts total):**
- Embed all 32 texts (16 machine + 16 human) with `lab_tools.embed(texts)` (L2-normalized, `naiss-se/sv-embed-saga-v2`).
- Split: train on 12 texts (8 topics/registers), test on 20 held-out texts (2 held-out topics + held-out email register).
- Classifiers: (a) logistic regression on embeddings; (b) linear SVM (margin-maximizing) as robustness check.
- **Metrics:** topic-held-out AUC (primary), accuracy, ECE (reliability-binned), per-register accuracy, and AUC under random split (for comparison).
- **Statistics:** `bootstrap_ci(aucs)` over bootstrap resamples of test texts; `paired_permutation_p` on per-text predicted-probability differences (human vs. machine); AUC vs. 0.5 via one-sided permutation.
- **Geometry audit (Exp 5, no LLM calls):** PCA/UMAP of embeddings; nearest-neighbor audit — fraction of k-NN (k=5) sharing generator vs. topic vs. register; report which PCA components load most on authorship.

**LLM calls:** 0 (embedding-only). **Embed calls:** 32.

---

## 4. Compute Budget (per experiment, Mac mini, ≤ 15 min each)

| Experiment | LLM calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 (corpus) | 16 | 500 | 16 machine generations, temp 0.7 |
| Exp 2 (probe + geometry) | 0 | — | 32 embeddings; logistic/SVM fit |
| Exp 3 (zero-shot judge, extension) | ≤ 32 | 450 | 16 texts × 2 randomized label orders; randomized order + randomized labels; abstention at high-uncertainty threshold |
| Exp 4 (stress test, extension) | ≤ 32 | 450 | paraphrase/humanize machine texts (~16 calls) + English-translation controls (~16 calls) |
| Exp 5 (geometry) | 0 | — | embedding-only |
| Exp 6 (abstention decision rule) | 0 | — | precision-recall under abstention vs. always-classify |

**Total LLM calls ≈ 48–64 across the full study** (Exp 1 + Exp 3 + Exp 4), each ≤ 60 per experiment, well within the 15-minute window at `max_tokens=450–600`.

**Decision rule (Exp 6):** abstain when topic/register mismatch or paraphrase-induced embedding shift (cosine distance to original > τ, τ set at the 90th percentile of train-split shifts) exceeds threshold; report precision-recall under abstention vs. always-classify, with `bootstrap_ci` on the precision gain.

**Key threats to validity:** (1) human arm is researcher-authored, not a large external corpus — mitigated by matched length/register and by reporting this limitation; (2) single generator (`hemma-inkling-2-mini-v0.7`) — generator-held-out prompts (Exp 4) partially address this but not cross-generator generalization; (3) small N (16 pairs) — all CIs are wide and reported honestly; AUC near 0.5 or collapse under holdout is a valid, reportable negative result.