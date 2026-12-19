# Set-Valued Swedish Answers Under Public-Sector Constraints: Completeness, Precision, and Confidence Calibration in Hemma-Inkling-2-Mini

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7` on Swedish public-sector enumeration prompts (fees, required documents, conditions, appeal paths, contacts), asking whether the model recovers the correct item set, avoids inventing extra items, and expresses confidence that tracks set-level F1. Across three decoding conditions (free-form, constrained-list, JSON-schema) on 12 stratified prompts, JSON-schema decoding shows the highest mean embedding-oracle F1 (0.1878, 95% CI [0.0694, 0.3439]) and exact-match F1 (0.4033, 95% CI [0.3031, 0.5176]), but the paired permutation tests do not reach p < 0.05 against free-form decoding (constrained-list vs. free-form p = 0.1448; JSON-schema vs. free-form p = 0.0678; JSON-schema vs. constrained-list p = 0.4431), so the decoding-condition hypothesis is not confirmed (`h1_confirmed` = false). Hallucinated-item novelty is high in all conditions (0.9656 free-form, 0.7067 constrained-list, 0.8451 JSON-schema). In the confidence experiment, verbalized confidence is essentially uninformative about set-level quality (Pearson r = −0.0048 with embedding-oracle F1; mean confidence 0.6336 vs. mean F1 0.8393, gap −0.2819), and confidence-conditioned JSON decoding shows a higher mean F1 than items-only decoding (+0.2042 embedding-oracle, p = 0.159; +0.1165 exact, p = 0.0982) without reaching significance. A secondary stylometric comparison of two gemma-4-12b variants (exp_02) is reported for completeness; it is outside the set-valued research question. A cardinality/order-sensitivity experiment (H3) is not present in the provided summaries and is reported as untested.

---

## 1. Introduction

Public-sector Swedish text is often *set-valued*: a citizen asking "Vilka handlingar krävs…?" ("Which documents are required…?") expects an enumeration — a set of fees, conditions, required documents, appeal paths, or contacts — not a paragraph. This creates a distinct failure mode for language models: a fluent, plausible answer can still be wrong because it is incomplete (misses gold items), over-inclusive (invents items), or miscalibrated (states high confidence in a bad set). The research question is whether `hemma-inkling-2-mini-v0.7` recovers the correct set, avoids inventing extra items, and expresses confidence that tracks set-level F1 — or whether it collapses to a plausible but incomplete/over-inclusive answer with flat confidence.

We test three hypotheses:

- **H1 (decoding conditions):** Constrained-list and JSON-schema decoding beat free-form decoding on set-F1 (paired permutation p < 0.05) with lower novelty.
- **H2 (flat confidence):** Verbalized confidence is miscalibrated against set-level outcomes (low correlation with F1, large per-bin gaps).
- **H3 (cardinality/order sensitivity):** Recall and F1 degrade as gold-set size grows, and gold-set order permutation changes the returned set; sv-embed-saga-v2 cosine ≥ 0.85 recovers ≥ 80% of human-labeled item-equivalences. **H3 is untested** — no cardinality/order experiment is present in the provided summaries, and we say so explicitly rather than paper over it.

## 2. Related Work

Set-valued generation is a natural extension of sequence generation: the output is an unordered set, so precision/recall/F1 over items — not per-token likelihood — is the right unit of evaluation. Constrained decoding (schema- or grammar-constrained generation) has been shown to improve structured-output reliability; our setting tests whether that reliability translates into *set-level* correctness in Swedish public-sector text. Verbalized confidence — asking the model to state a 0–1 self-assessment — is a cheap proxy for calibrated uncertainty, but calibration of verbalized confidence is known to be poor in general (cf. the calibration literature, e.g., Guo et al., 2017), and we test it directly against set-level F1 rather than against a scalar correctness label. Embedding-based equivalence oracles (cosine similarity ≥ a threshold) are a practical way to score item-level matches without an LLM judge; here the verifier is `naiss-se/sv-embed-saga-v2`, run on Apple Silicon via MLX, not an LLM call. Finally, Swedish public-sector text (Skatteverket, Försäkringskassan, Migrationsverket, kommunal/myndighet domains) is a domain where precision and completeness are both safety-relevant: an invented fee or a missed required document can mislead a citizen.

## 3. Experimental Setup & Models

**JSON file ↔ paper-section mapping.** `exp_01_summary.json` → Experiment 1 (§3.1, §4.1); `exp_03_summary.json` → Experiment 2 (§3.2, §4.2); `exp_02_summary.json` → Experiment 3 (§3.3, §4.3). The paper's "Experiment 2" is `exp_03` and its "Experiment 3" is `exp_02`; the numbering above is the authoritative mapping.

**Model under test:** `hemma-inkling-2-mini-v0.7`, accessed as a released black-box endpoint via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. Per the proposal design: 12 stratified prompts (3 per domain: Skatteverket, Försäkringskassan, Migrationsverket, kommun/myndighet), each with a hand-verified gold item set (2–5 items); temperature 0.4; max_tokens 500.

**Verifier:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (not an LLM call), on Apple Silicon MLX. Scoring is two-tier: normalized string match (exact) and embedding cosine ≥ 0.85 (embedding oracle).

**Experiment 1 (set-valued benchmark pilot; `exp_01_summary.json`).** 12 prompts × 3 decoding conditions = 36 planned calls; the recorded `n_llm_calls` is **37** (one extra call, unexplained — see §5). Conditions: free-form ("Vilka [items] gäller för X? Svara i löpande text."), constrained-list ("List every item on its own line, one per line, no prose."), JSON-schema ("Return ONLY a JSON object: {\"items\": [\"...\", ...]}"). Metrics per prompt per condition: precision/recall/F1 (exact and embedding), novelty rate (fraction of returned items with cosine < 0.85 to every gold item), JSON parse failure rate. Statistics: per-condition mean F1 with 95% bootstrap CI (`lab_tools.bootstrap_ci`, n_boot = 2000); paired permutation tests (`lab_tools.paired_permutation_p`, n_perm = 5000) on per-prompt F1.

**Experiment 2 (confidence calibration; `exp_03_summary.json`).** 12 disjoint Swedish enumeration tasks (same domain mix, not used in Exp 1), 2 conditions, 24 LLM calls: `with_confidence` (JSON schema requesting items + confidence 0–1) vs. `without_confidence` (JSON schema requesting items only). Metrics: F1/precision/recall (exact and embedding), novelty, parse failure rate, mean confidence, Pearson correlation between confidence and embedding-oracle F1, binned calibration (low/mid/high confidence bins), and paired differences.

**Experiment 3 (secondary, stylometric; `exp_02_summary.json`).** The provided `exp_02_summary.json` compares two gemma-4-12b variants — `hemma-gemma-4-12b-v0.8-flow` (A) vs. `hemma-gemma-4-12b-v0.7-flow` (B) — on 8 prompts across stylometric metrics (burstiness, LIX, TTR, semantic-flow units/curvature/efficiency/velocity, sentences, words, sv_diacritics_per_100w, en_bleed, kanslisvenska). These models are **not** the set-valued model under test; we report this experiment in a clearly labeled secondary section because the models appear in the provided summaries.

**Models actually evaluated in the provided summaries:** `hemma-inkling-2-mini-v0.7` (exp_01, exp_03); `hemma-gemma-4-12b-v0.8-flow` and `hemma-gemma-4-12b-v0.7-flow` (exp_02). Verifier: `naiss-se/sv-embed-saga-v2`.

## 4. Main Results

### 4.1 Experiment 1 — decoding conditions (`exp_01_summary.json`)

| Condition | F1 (embed) | 95% CI | F1 (exact) | 95% CI | Precision (embed) | Recall (embed) | Novelty | Parse fail |
|---|---|---|---|---|---|---|---|---|
| Free-form | 0.0361 | [0.0062, 0.0679] | 0.1217 | [0.0572, 0.1882] | 0.0227 | 0.1042 | 0.9656 | 0.000 |
| Constrained-list | 0.1476 | [0.0470, 0.2618] | 0.2755 | [0.1685, 0.3785] | 0.1127 | 0.2153 | 0.7067 | 0.000 |
| JSON-schema | 0.1878 | [0.0694, 0.3439] | 0.