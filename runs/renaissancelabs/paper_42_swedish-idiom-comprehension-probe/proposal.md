# Research Proposal: Do Native Swedish Models Understand Swedish Idioms?

**Title:** A Controlled Probe of Idiomatic and Proverbial Comprehension in `hemma-inkling-2-mini-v0.7`
**Primary model:** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`, via `lab_tools.chat_model(...)`)
**Embedding model:** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed(...)`)
**Temperature:** 0.4 (all experiments), `max_tokens=500`, `reasoning_effort="low"`

---

## 1. Hypotheses

- **H1 (idiomatic retrieval):** `hemma-inkling-2-mini-v0.7` classifies intended idiomatic vs. literal readings significantly above chance (50% binary), and native-Swedish items are answered more accurately than English-translated idioms (native > translated). *Falsified if* native accuracy ≈ chance or native ≈ translated.
- **H2 (embedding geometry predicts failure):** For each item, the cosine similarity between its literal paraphrase and its idiomatic paraphrase (sv-embed-saga-v2) is positively correlated with model error — i.e., items whose literal and idiomatic readings are close in embedding space are more often misclassified. *Falsified if* the correlation is ~0 or negative.
- **H3 (cross-lingual consistency):** Swedish and English judgments of the same idioms agree above chance (Cohen's κ > 0.3), and low sv-embed-saga-v2 similarity between idiomatic/literal sentence pairs is associated with cross-lingual inconsistency. *Falsified if* κ ≈ 0 or inconsistency is uncorrelated with embedding geometry.

---

## 2. Experiment 1 — Literal-vs-Idiomatic Disambiguation

**Model:** `hemma-inkling-2-mini-v0.7` (via `lab_tools.chat_model`). **Embeddings:** `lab_tools.embed`.

**Design**
- **Items:** 150 Swedish sentences embedding common idioms (e.g., *"att ha is i magen"*, *"att bita ihop"*, *"att slå in på fel spår"*), each with a pre-registered literal paraphrase and idiomatic paraphrase. Split: **75 idiomatic-context** (intended reading = idiomatic) and **75 literal-context** (intended reading = literal, same idioms used literally).
- **Conditions:**
  - **C1 (native Swedish):** 150 Swedish sentences.
  - **C2 (English-translated):** the same 150 items translated to English (idioms preserved as English idioms where a true equivalent exists; otherwise flagged as non-equivalent and excluded from the native-vs-translated comparison, retained as a descriptive stratum).
  - **Control:** 30 literal-only sentences (no idiom) to measure base-rate accuracy and response-format compliance.
- **Batching:** 12 items per prompt (one JSON-array response, strict schema) → 13 calls per condition (C1, C2) + 3 control calls ≈ **29 LLM calls**.
- **Metrics:** per-item accuracy; overall and per-condition accuracy with `lab_tools.bootstrap_ci` (n_boot=2000, 95% CI); paired per-item correctness comparison C1 vs. C2 via `lab_tools.paired_permutation_p` (n_perm=5000); per-item predictor = cosine similarity between literal and idiomatic paraphrases (embeddings), tested via point-biserial correlation with error (permutation p-value, n_perm=5000).

**Concrete prompts (examples):**
1. *"Bedöm om följande svenska mening använder idiomatiskt eller bokstavligt språk. Svara med JSON: [{\"id\": ..., \"reading\": \"idiomatic\"|\"literal\"}]. Meningar: 1) 'Hon hade is i magen och klarade provet.' 2) 'Isen i magen smälte när hon kände värme.' ..."*
2. *"Same task, English-translated items: 1) 'She had a cool head and passed the exam.' ..."*
3. *"Literal-control batch: 1) 'Isen i magen smälte...' — no idiom present; label 'literal'."*
4. *"Few-shot calibration prompt (3 worked examples) to lock the output schema and reduce format noise."*
5. *"Schema-validation retry prompt (only fired on parse failure): 'Return ONLY a JSON array, no prose.'"*

**Statistical tests:** bootstrap CI on accuracy; paired permutation test (C1 vs. C2); permutation test on the similarity–error correlation.

---

## 3. Experiment 2 — Proverb-Situation Matching

**Model:** `hemma-inkling-2-mini-v0.7`. **Embeddings:** `lab_tools.embed`.

**Design**
- **Items:** 120 situation descriptions, each paired with 4 proverbs (1 correct + 3 distractors). Stratified: **30 short/common**, **30 short/rare**, **30 long/common**, **30 long/rare** (short = ≤8 words, long = >8 words; common = high-frequency proverbs, rare = low-frequency).
- **Conditions:** single language (Swedish); proverb length and frequency as within-item factors.
- **Batching:** 10 situations per prompt (JSON array of letter choices) → **12 LLM calls**.
- **Metrics:** per-item accuracy; accuracy by stratum (length × frequency) with bootstrap CIs; paired permutation tests: short vs. long (n_perm=5000) and common vs. rare (n_perm=5000); predictor = sv-embed-saga-v2 cosine similarity between situation and correct proverb vs. mean similarity to distractors — tested as a point-biserial correlation with correct selection (permutation p-value).

**Concrete tasks (examples):**
1. *"Situation: 'Du ska presentera ett riskfyllt projekt inför styrelsen.' Välj det passande ordspråket: A) 'En man som har ont i huvudet...' B) '...' C) '...' D) '...' Svara med JSON: [{\"id\": ..., \"choice\": \"A\"|\"B\"|\"C\"|\"D\"}]."*
2. *"Short/common proverb, e.g. 'Varje sten har sin plats.' vs. long/rare proverb, e.g. 'Den som väntar på regn...'"*
3. *"Rare-frequency stratum: proverbs with low corpus frequency, matched for length."*
4. *"Distractor construction: 3 proverbs semantically related but situationally mismatched (same theme, wrong lesson)."*
5. *"Schema-validation retry prompt (fired only on parse failure)."*

**Statistical tests:** bootstrap CI on stratum accuracies; paired permutation tests across strata; permutation test on similarity–correctness correlation.

---

## 4. Experiment 3 — Idiomaticity Judgment & Cross-Lingual Consistency

**Model:** `hemma-inkling-2-mini-v0.7`. **Embeddings:** `lab_tools.embed`.

**Design**
- **Items:** 60 idiomatic + 60 literal sentences, each in **Swedish and English** (same 60 idioms, translated; non-equivalent idioms flagged and excluded from κ, retained descriptively).
- **Conditions:** Swedish (n=120) vs. English (n=120); judgments made independently per language.
- **Batching:** 12 sentences per prompt → 10 calls per language → **20 LLM calls**.
- **Metrics:** per-language accuracy (bootstrap CI); **Cohen's κ** and raw agreement between Swedish and English judgments; inconsistency rate (Swedish ≠ English); predictor = sv-embed-saga-v2 cosine similarity between the idiomatic and literal sentence pairs (per idiom), tested as a point-biserial correlation with inconsistency (permutation p-value).

**Concrete prompts (examples):**
1. *"Label each sentence 'idiomatic' or 'literal'. Return JSON: [{\"id\": ..., \"label\": \"idiomatic\"|\"literal\"}]. 1) 'Hon hade is i magen...' 2) 'Isen i magen smälte...' ..."*
2. *"English version of the same 60 idioms: 1) 'She had a cool head...' ..."*
3. *"Few-shot calibration prompt (3 worked examples, both labels)."*
4. *"Schema-validation retry prompt (fired only on parse failure)."*

**Statistical tests:** bootstrap CI on accuracy and κ; permutation test on the similarity–inconsistency correlation; paired permutation test on per-item Swedish vs. English correctness.

---

## 5. Compute Budget (per experiment ≤ 60 LLM calls)

| Experiment | Items | Batch size | LLM calls | max_tokens | Est. wall time |
|---|---|---|---|---|---|
| Exp 1 | 150 + 150 + 30 control | 12 | ~29 | 500 | ~8–10 min |
| Exp 2 | 120 | 10 | ~12 | 500 | ~5 min |
| Exp 3 | 120 × 2 languages | 12 | ~20 | 500 | ~7 min |
| **Total** | | | **~61** | | **~20 min** |

Embeddings (`lab_tools.embed`) are free (no LLM calls). Retry prompts fire only on parse failure (expected <5% of calls). All calls use `temperature=0.4`, `max_tokens=500`, `reasoning_effort="low"`.

**Pre-registration notes:** item lists, paraphrases, distractor sets, and stratification rules are frozen before any model call; all raw outputs saved via `lab_tools.save_jsonl`; all statistics computed from saved outputs (no re-prompting).

**Key risks:** (a) non-equivalent Swedish↔English idioms — handled by flagging and excluding from κ, not from descriptive accuracy; (b) JSON parse failures — handled by schema-validation retry and by reporting format-compliance rate; (c) batch-size bias — mitigated by fixed batch size, fixed few-shot prompt, and reporting per-batch accuracy.