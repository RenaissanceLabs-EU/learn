# Research Proposal: Semantic Trajectory Geometry of Native Swedish vs. English-Translated Prose Under sv-embed-saga-v2

**Models:** Generator/Judge: `naiss-se/hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`) · Embedder: `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed` / `lab_tools.semantic_flow`)
**Design:** Paired, topic-matched, position-swapped, falsifiable.

---

## 1. Hypotheses

**H1 (Translationese signature).** English-first→Swedish-translated prose (Condition B) exhibits measurably worse semantic trajectory geometry than native Swedish (Condition A): lower `sem_velocity` and `sem_efficiency`, higher `sem_curvature`, and higher `en_bleed`/lower `sv_diacritics_per_100w`. *Falsified if* paired permutation tests (A vs B) yield p > 0.05 after Holm correction for all three geometry metrics.

**H2 (Anti-translationese decoding closes the gap).** Native Swedish + explicit anti-translationese idiomatic guidance (Condition C) recovers Condition A geometry: C vs A differences are non-significant (p > 0.05) while B vs A remains significant. *Falsified if* C does not statistically converge toward A (e.g., C vs A still significant, or C ≈ B).

**H3 (Geometry predicts naturalness).** SagaV2-derived geometric features (`sem_velocity`, `sem_efficiency`, `sem_curvature`) predict blind Swedish naturalness preferences: texts preferred by blind judges are closer in embedding space to the native-A centroid, and feature values correlate with preference (Spearman ρ > 0.3, p < 0.05). *Falsified if* ρ is non-significant or preferences are order-inconsistent.

---

## 2. Experiment 1 — Paired Generation Study

### Conditions (all texts ~150–200 words, Swedish)

| Cond | Prompt strategy | LLM calls |
|------|----------------|-----------|
| **A** (native) | Single call: *"Skriv en text på naturligt, idiomatiskt svenska om ämnet: {topic}. Skriv direkt på svenska, utan att först tänka på engelska."* | 20 |
| **B** (translationese) | Two-stage: (B1) *"Write a short text in English about: {topic}"* → (B2) *"Translate the following English text into Swedish. Preserve wording closely:\n\n{B1 output}"* | 40 |
| **C** (anti-translationese) | Single call: *"Skriv en text på svenska om ämnet: {topic}. Undvik ordagrann översättning från engelska: använd naturliga svenska uttryck, idiom och ordföljd som en svensktalande författare skulle använda."* | 20 |

**N = 20 topics** (10 literary, 10 klarspråk), paired by topic across conditions:
- *Literary:* en kväll i en liten stad · minnet av en sommar · en gammal trädgård · tystnaden efter stormen · en resa hem · den sista blomningen · ett brev som aldrig skickas · skuggan av ett träd · midnatt i byn · en gammal melodi
- *Klarspråk:* hur man ansöker om sjukpenning · vad är en hyresförhandling · hur man rapporterar ett fel på en produkt · vad innebär en förmån · hur man bokar en tandläkartid · vad är en elräkning · hur man klagar på en tjänst · vad betyder ett avtal · hur man flyttar hemifrån · vad är en pensionsförsäkring

**Generation settings:** temperature 0.7, max_tokens 1024, reasoning_effort "low" (defaults). One sample per cell (n=20 per condition); paired by topic.

### Metrics (per text, via `lab_tools`)
- Geometry: `sem_velocity`, `sem_curvature`, `sem_efficiency` (`semantic_flow`)
- Surface: `lix`, `ttr`, `burstiness`, `sv_diacritics_per_100w`, `en_bleed` (`text_metrics`)

### Analysis
1. Per condition × metric: `bootstrap_ci(vals, n_boot=2000, ci=0.95)`.
2. Paired comparisons (A vs B, A vs C, B vs C) per metric: `paired_permutation_p(a, b, n_perm=5000)`, paired by topic; Holm correction across the 3 comparisons × ~8 metrics.
3. Report effect sizes (median Δ with 95% CI), not just p-values.

**LLM calls:** 80 (20 A + 40 B + 20 C). Embeddings/metrics are local, not LLM calls.

---

## 3. Experiment 2 — Position-Swapped Blind Self-Evaluation + Embedding-Distance Analysis

### Design
Reuse the 60 texts from Exp 1 (no new generation). Judge = same model, **blind to condition labels**.

**Tasks:** For each of the 20 topics, two comparisons:
- **Pair 1:** A vs B (does translationese look unnatural?)
- **Pair 2:** A vs C (does anti-translationese guidance help?)

Each pair is presented in **both orders** (A,B) and (B,A) → 2 orders × 2 comparisons × 20 topics = **80 judge calls**.

**Judge prompt (order-swapped):**
*"Du är en svensktalande läsare. Vilken av de två texterna låter mest naturligt och idiomatiskt på svenska? Svara endast med 'Text 1' eller 'Text 2'.\n\nText 1: {text_i}\n\nText 2: {text_j}"*

**Metrics:**
1. **Preference rate**: fraction of orders preferring the native-A text (Pair 1 and Pair 2).
2. **Order-consistency**: fraction of topics where both orders agree (controls position bias).
3. **Embedding-distance analysis**: mean SagaV2 embedding per condition; distance of each text to the A-centroid; Spearman correlation between (a) distance-to-A-centroid and (b) preference score (1 = preferred, 0 = not), per pair type.
4. **Geometry→preference link**: Spearman ρ between `sem_velocity`/`sem_efficiency` (higher = better) and preference score across all 40 A-vs-B texts and 40 A-vs-C texts.

**Statistical tests:**
- Preference rate vs 0.5: one-sided binomial test (or paired permutation against 0.5).
- Order-consistency vs 0.5: binomial test.
- Spearman ρ with permutation p-value (n=40 per pair type).
- Distance-to-centroid distributions: `paired_permutation_p` (A vs B, A vs C).

**LLM calls:** 80.

---

## 4. Compute Budget

| Stage | LLM calls | Notes |
|-------|-----------|-------|
| Exp 1 | 80 | 20 topics × (1 A + 2 B + 1 C) |
| Exp 2 | 80 | 20 topics × 2 comparisons × 2 orders |
| **Total** | **160** | Each experiment ≤ 100 ✓; ~<10 min per experiment on Mac mini |

Local-only (no LLM): `embed`, `semantic_flow`, `text_metrics`, `bootstrap_ci`, `paired_permutation_p` — 60 texts × ~3 metrics, negligible.

---

## 5. Limitations & Controls
- Single generator/judge model → self-preference bias risk; mitigated by position swap and by reporting consistency, but not eliminated.
- n=20 topics (10/10) is modest; literary vs klarspråk stratification reported separately (per-stratum permutation tests) to avoid Simpson's paradox.
- One sample per cell (temperature 0.7); seed sensitivity not fully characterized — flagged as future work (n=3 seeds).
- `en_bleed` is a binary surface flag; geometry metrics are the primary evidence, not surface lexicon.

**Deliverables:** `exp1_generations.jsonl`, `exp1_metrics.json`, `exp2_judgments.jsonl`, `exp2_analysis.json`, each via `lab_tools.save_json(l)`.