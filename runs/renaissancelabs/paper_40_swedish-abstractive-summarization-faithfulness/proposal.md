# Research Proposal: Faithful or Fluent? Factual Fidelity vs. Compression Strength in Swedish Abstractive Summarization

**Target model (generation):** `hemma-inkling-2-mini-v0.7` (Local Inkling, `http://127.0.0.1:8089/v1/chat/completions`, via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`)
**Judge model (independent, non-self-grading):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (Hub, via `lab_tools.chat_model(...)`)
**Embeddings / similarity:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (cosine similarity; note: this is a similarity model, not a certified entailment classifier — entailment is judged by the LLM judge, embeddings are used for topical-similarity/fluency-adjacent metrics only)
**All calls:** `temperature=0.4`, `max_tokens=450–600`, `reasoning_effort="low"`

---

## 1. Hypotheses (falsifiable)

- **H1 (compression–faithfulness gradient):** Factual-error rate (unsupported/contradicted atomic claims per summary) rises monotonically as compression tightens (70% → 50% → 30% summary-length ratio). *Falsified if* the 30% condition does not exceed the 70% condition (paired permutation p > 0.05) or if the ordering is non-monotone.
- **H2 (abstractive < extractive at equal length):** Abstractive summaries score lower on judge-verified entailment than extractive baselines (embedding-ranked sentence selection, no LLM) at matched token length. *Falsified if* the paired difference in entailment accuracy is ≤ 0 with p > 0.05.
- **H3 (source-side degradation + fluency–precision trade-off):** Faithfulness degrades with (a) source length (1→4 paragraphs) and (b) legal/morphology-rich register vs. neutral news prose, and (c) gains in topical similarity (sv-embed-saga-v2 cosine) do not predict gains in factual precision — i.e., fluent summaries can remain unfaithful. *Falsified if* length/genre effects are null (Kruskal–Wallis p > 0.05) or if similarity and precision are positively correlated (r > 0.3, bootstrap CI excludes 0).

---

## 2. Experiment 1 — Compression gradient & abstractive vs. extractive baseline

**Design.** N = 10 source texts (3 news, 3 legal, 4 narrative), each pre-annotated with 5–8 human-verified atomic facts (offline annotation, not counted in LLM budget). Each source is summarized at three compression ratios (summary ≈ 30%, 50%, 70% of source word count).

**Conditions (per source):**
- Abstractive: `hemma-inkling-2-mini-v0.7`, Swedish prompt, e.g.:
  > "Sammanfatta följande text på svenska. Behåll alla faktiska uppgifter (namn, siffror, negationer). Mål: ca {30|50|70}% av källans längd. Skriv enbart sammanfattningen."
- Extractive baseline (control, **0 LLM calls**): rank source sentences by cosine similarity to the source (sv-embed-saga-v2), greedily select sentences until the target length budget is met.

**LLM calls:** 10 sources × 3 ratios = **30 generations** (`hemma-inkling-2-mini-v0.7`, max_tokens=450) + **30 judge calls** (`naiss-se/hemma-gemma-4-12b-v0.8-flow`, max_tokens=300). Judge prompt: given source + summary + atomic-fact list, return per-fact verdict (supported / contradicted / unsupported) as JSON.

**Metrics:**
- Hallucination rate = (contradicted + unsupported claims) / total claims, per summary.
- Omission rate = missing key facts / total key facts.
- Entailment accuracy = supported / total atomic facts (judge).
- Topical similarity = cosine(summary, source) via `lab_tools.embed`.
- Fluency proxies: `lab_tools.text_metrics` (LIX, ttr, `kanslisvenska_per_100w`, `en_bleed`).

**Statistics:**
- Bootstrap 95% CI on mean hallucination rate per ratio (`lab_tools.bootstrap_ci`, n_boot=2000).
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000): 30% vs. 70%; abstractive vs. extractive at equal length.
- Monotone trend: Spearman correlation between compression ratio and hallucination rate across the 30 summaries.

**Falsifiable prediction:** error rate at 30% > 50% > 70%; abstractive entailment < extractive entailment at equal length.

---

## 3. Experiment 2 — Source-side degradation (length × genre × entity density)

**Design.** N = 12 tasks: 4 length conditions (1, 2, 3, 4 paragraphs) × 3 genres (news, legal, narrative), each source containing ≥3 named entities, ≥2 numbers, ≥1 negation (controlled via annotation). One abstractive summary per source at 50% compression (fixed ratio to isolate source-side effects).

**LLM calls:** 12 generations (`hemma-inkling-2-mini-v0.7`, max_tokens=450) + 12 judge calls (`naiss-se/hemma-gemma-4-12b-v0.8-flow`, max_tokens=300) = **24 calls**.

**Metrics:** omission rate and hallucination rate per condition (judge-verified atomic facts); `lab_tools.text_metrics` on sources (LIX, `kanslisvenska_per_100w`, `sv_diacritics_per_100w`) as morphology/register covariates; `lab_tools.semantic_flow` (sem_velocity, sem_efficiency) as a fluency/coherence covariate.

**Statistics:**
- Kruskal–Wallis test across the 4 length conditions (omission, hallucination); Dunn-style pairwise comparisons with permutation p-values.
- Genre comparison: paired permutation test (news vs. legal; news vs. narrative) on hallucination rate.
- Regression/correlation: hallucination rate ~ source LIX + kanslisvenska_per_100w (Spearman).

**Falsifiable prediction:** omission/hallucination increase with paragraph count and are highest for legal-register sources; morphology-rich sources (high LIX/kanslisvenska) show higher hallucination than neutral news prose.

---

## 4. Compute budget (Mac mini, ~15 min per experiment)

| Experiment | Generation calls | Judge calls | Total | max_tokens | Est. time |
|---|---|---|---|---|---|
| Exp 1 (compression gradient) | 30 | 30 | **60** | 450 / 300 | ~6–8 min |
| Exp 2 (length × genre) | 12 | 12 | **24** | 450 / 300 | ~4 min |
| Exp 3 (prompting/grounding, if run) | 24 (6 sources × 4 conditions) | 24 | **48** | 450 / 300 | ~6 min |
| Exp 4 (self-reported coverage, if run) | 8 | 8 | **16** | 450 / 300 | ~3 min |

**Rules:** every call via `lab_tools.chat_model(...)` with `temperature=0.4`, `max_tokens=450–600`; extractive baseline and all embedding/metric computations are local (0 LLM calls); no retries beyond one; all outputs logged to `lab_tools.save_jsonl` for reproducibility.

**Controls & threats to validity:** extractive baseline isolates abstractive-specific error; judge is a different model family than the generator to reduce self-grading bias; atomic-fact annotation is human-verified and frozen before generation; Swedish-only outputs enforced via prompt + `en_bleed` check; temperature fixed at 0.4; compression ratios enforced by word-count target in the prompt and verified post-hoc (summaries outside ±10% of target are flagged, not silently re-run).

**Expected outcome:** H1–H3 confirmed or refuted with bootstrap CIs and permutation p-values; the central claim — that fluent Swedish summaries (high topical similarity, low LIX) can still be factually unfaithful — is directly testable via the similarity-vs-precision correlation in Exp 1/3.