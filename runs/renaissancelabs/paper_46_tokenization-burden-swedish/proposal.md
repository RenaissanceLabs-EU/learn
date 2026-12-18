# Research Proposal: Tokenization Burden — Swedish Orthography vs. Token Stream

**Title:** Tokenization Burden: How Swedish Orthography and Compounding Fragment the Token Stream of a Native Swedish LLM
**Primary model (native Swedish):** `naiss-se/hemma-gemma-4-12b-v0.8-flow`
**Baseline model (English-centric):** `gemma-4-12b-base`
**Auxiliary reference:** `prelude-9b-base` (secondary baseline, optional)
**Embeddings:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`
**Analysis tools:** `lab_tools.text_metrics`, `lab_tools.semantic_flow`, `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`

---

## 1. Hypotheses (falsifiable)

**H1 (Fertility gap).** Swedish text exhibits systematically higher token fertility (tokens/word) than matched English text under the native Swedish model's tokenizer, and diacritic-bearing words + agglutinative compounds explain ≥30% of the gap beyond vocabulary-size effects.
*Falsification:* fertility gap not significant (paired permutation p ≥ 0.05), or feature-explained share < 30% (R² of feature regression on the gap).

**H2 (Diacritic effect).** ASCII transliteration (å/ä/ö → a/a/o) reduces Swedish fertility and shifts embedding geometry (cosine distance between original and transliterated text), and degrades downstream Swedish task accuracy by ≥5 percentage points.
*Falsification:* no significant fertility reduction, no significant accuracy drop, or cosine distance ≈ 0 (i.e., transliteration is semantically invisible).

**H3 (Fertility → per-token behavior).** Higher local fertility (tokens per clause/sentence) predicts higher per-token loss (proxy: prompt_tokens/completion_tokens ratio and repetition metrics) and more frequent degenerate/repetitive generation, controlling for text difficulty (LIX, TTR, diacritics/100w).
*Falsification:* no significant positive correlation after difficulty control (permutation p ≥ 0.05), or degenerate-generation rate flat across fertility strata.

---

## 2. Experiment 1 — Tokenization Burden (Fertility & Fragmentation)

**Design.** Matched Swedish/English sentence pairs, stratified by orthographic feature. Two phases.

**Phase A — tokenizer-only analysis (0 LLM calls).**
- Corpus: 16 matched Swedish/English sentence pairs (32 sentences), hand-curated from neutral registers (news/encyclopedia), stratified:
  - *Diacritic-bearing* (≥1 å/ä/ö): 8 pairs
  - *Compound-heavy* (≥3 morphemes, e.g., "sjukhusavdelningschef"): 4 pairs
  - *Inflection-heavy* (≥2 inflectional endings per clause): 4 pairs
- Tokenize with the tokenizer of `naiss-se/hemma-gemma-4-12b-v0.8-flow` (via `transformers.AutoTokenizer`); cross-check with `prompt_tokens` from `lab_tools.chat_model`.
- Metrics: tokens/word (fertility), mean token length (chars/token), segment-length distribution (histogram of token lengths), stratified by feature type.
- Test: paired permutation test on per-pair fertility difference (Swedish − English); bootstrap CI (n_boot=2000) on the mean gap; regression of the gap on diacritic/compound/inflection features to estimate the explained share (H1).

**Phase B — LLM-side measurement (≤ 32 calls).**
- Model: `naiss-se/hemma-gemma-4-12b-v0.8-flow` (primary) and `gemma-4-12b-base` (baseline).
- N = 16 concrete prompts (8 Swedish + 8 English, the same matched pairs, framed as "Summarize this passage in one sentence"):
  1. Swedish: "Sverige har en lång tradition av folkhemmet..." (diacritic-bearing)
  2. Swedish: "sjukhusavdelningschefen..." (compound-heavy)
  3. Swedish: "Hon hade redan skrivit..." (inflection-heavy)
  4. Swedish: "Det är viktigt att..." (neutral)
  5–8. Four further Swedish pairs (2 diacritic, 1 compound, 1 inflection)
  9–16. English translations of the same four passages (neutral, diacritic-free by construction)
- Conditions: (a) native Swedish model on Swedish text; (b) native Swedish model on English text; (c) `gemma-4-12b-base` on both.
- Metrics per call: `prompt_tokens`, `completion_tokens`, fertility proxy (`prompt_tokens` / word count), `text_metrics` (burstiness, TTR, `sv_diacritics_per_100w`, `kanslisvenska_count`), repetition rate (n-gram self-overlap in completion).
- Statistics: bootstrap CI on mean fertility gap; paired permutation test on per-pair fertility differences; regression with difficulty controls (LIX, TTR) for H3.

**Compute budget:** 16 prompts × 2 models = **32 LLM calls**, max_tokens=450, temperature=0.4.

---

## 3. Experiment 2 — Counterfactual Transliteration (Diacritic Effect)

**Design.** Same Swedish passages, original vs. ASCII-transliterated, isolating diacritics from compounding (transliteration preserves compound structure).

**Conditions.**
- *Original:* Swedish text with å/ä/ö intact.
- *Transliterated:* å→a, ä→a, ö→o (e.g., "sjukhusavdelningschef" → "sjukhusavdelningschef"; "förändring" → "forandring").

**N = 12 concrete tasks** (extractive QA + short-form generation), each with a known gold answer:
1. "Vad heter landet?" (extractive)
2. "Vilken stad nämns?" (extractive)
3. "Vilket årtal anges?" (extractive)
4. "Vilken person nämns?" (extractive)
5. "Vilken organisationsform beskrivs?" (extractive)
6. "Vilken åtgärd föreslås?" (extractive)
7. "Vad är huvudbudskapet?" (short generation)
8. "Ge en mening om textens tema" (short generation)
9. "Vilken grupp berörs?" (extractive)
10. "Vilken konsekvens nämns?" (extractive)
11. "Sammanfatta i en mening" (short generation)
12. "Vad skiljer detta från tidigare?" (short generation)

**Models:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (primary) and `gemma-4-12b-base` (baseline).

**Metrics.**
- Fertility delta: tokens/word(transliterated) − tokens/word(original).
- Embedding geometry: cosine distance between original and transliterated text via `lab_tools.embed` (L2-normalized, `naiss-se/sv-embed-saga-v2`).
- Downstream accuracy: exact-match / F1 of extracted answer vs. gold (extractive); semantic similarity to gold via embeddings (generation).
- `semantic_flow` (sem_velocity, sem_curvature, sem_efficiency) on both variants.

**Statistics.** Paired permutation test (n_perm=5000) on per-task accuracy difference and on cosine-distance delta; bootstrap CI (n_boot=2000) on mean accuracy drop.

**Compute budget:** 12 tasks × 2 conditions × 2 models = **48 LLM calls**, max_tokens=450, temperature=0.4.

---

## 4. Compute Budget Summary

| Experiment | Calls | max_tokens | Est. time (Mac mini) |
|---|---|---|---|
| Exp 1 (Phase A) | 0 (tokenizer-only) | — | < 1 min |
| Exp 1 (Phase B) | 32 | 450 | ~8–10 min |
| Exp 2 | 48 | 450 | ~10–12 min |
| Exp 3 (sketch) | ≤ 40 | 450 | ~8 min |
| Exp 4 (sketch) | ≤ 40 | 450 | ~8 min |

All experiments stay ≤ 60 LLM calls each and finish within 15 minutes.

---

## 5. Sketch of Experiments 3–4 (for completeness)

**Exp 3 — Fertility-conditioned loss.** 16 Swedish sentences stratified by local fertility (tokens/clause); compute per-token cross-entropy proxy via `prompt_tokens`/`completion_tokens` and repetition metrics; regress on fertility with LIX/TTR controls; permutation test on correlation. Budget: ≤ 40 calls.

**Exp 4 — Downstream cost of fragmentation.** Fixed Swedish extractive QA + short-form generation; compare accuracy vs. input fertility and vs. output length; decompose the Swedish–English gap into tokenization-attributable vs. knowledge/reasoning components (e.g., via transliteration-conditioned accuracy drop from Exp 2). Budget: ≤ 40 calls.

---

**Key falsifiable predictions:** (H1) Swedish fertility exceeds English by ≥0.3 tokens/word with ≥30% explained by diacritics/compounds; (H2) transliteration reduces fertility by ≥10% and drops accuracy ≥5 points; (H3) fertility–loss correlation positive after difficulty control. Any failure rejects the corresponding hypothesis.