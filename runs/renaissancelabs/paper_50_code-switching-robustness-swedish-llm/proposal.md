# Research Proposal: Code-Switching Robustness in a Native Swedish LLM

**Title:** Code-Switching Robustness in a Native Swedish LLM: Does Swedish with Embedded English Degrade Understanding, Generation, and Embedding Geometry?

**Models under test (exact IDs):**
- Chat/understanding/generation: `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model(...)`
- Embeddings: `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)`

**Design principle:** Every degradation claim is tested against a *paired* control (same item, same density, different token type or zero density), so effects are attributable to code-switching rather than to content drift.

---

## 1. Hypotheses (falsifiable)

- **H1 (understanding):** Accuracy of `hemma-inkling-2-mini-v0.7` on Swedish understanding tasks decreases monotonically with embedded-English density (0% → 10% → 25% → 50%), with a significant drop from 0% to 50% (paired permutation p < 0.05). *Falsified if* accuracy is flat or non-monotone across densities.
- **H2 (embedding geometry):** Code-switched Swedish sentences show (a) lower cosine similarity to their pure-Swedish originals, (b) higher nearest-neighbor English-language purity, and (c) reduced cluster separation from pure-Swedish clusters, all as a function of density. *Falsified if* similarity/separation are density-invariant.
- **H3 (generation):** Code-switched instructions induce code-switched, less-compliant output: higher English-token fraction, lower constraint-satisfaction rate, and lower self-consistency across paraphrases, all increasing with input density. *Falsified if* output language composition and compliance are density-invariant.

---

## 2. Experiment 1 — Controlled Code-Switching Injection (Understanding)

**Model:** `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model(model="hemma-inkling-2-mini-v0.7", messages=..., temperature=0.4, max_tokens=450)`.

**Conditions:** 4 densities — 0% (pure Swedish), 10%, 25%, 50% of content words mechanically replaced with English/loanword equivalents (e.g., *feedback, data, meeting, report, update, review, deadline, result*). Replacements are deterministic, seeded, and content-preserving (loanwords with near-identical meaning).

**N = 12 held-out items** (3 reading-comprehension, 3 sentiment, 3 classification, 3 factual QA), e.g.:

1. RC: *"En svensk startup lanserade en ny app som hjälper äldre att bo kvar hemma. Vad är huvudbudskapet?"* (options A–D)
2. Sentiment: *"Jag blev positivt överraskad av servicen på kaféet i går."* (positiv/negativ/neutral)
3. Classification: *"Vilken kategori tillhör texten: 'Vi behöver en tydligare plan för nästa kvartal'?"* (planering/kritik/glädje)
4. QA: *"Vilket år grundades företaget?"* (given short passage)
5. RC: *"En forskare visar att sömn påverkar minnet. Vad är slutsatsen?"*
6. Sentiment: *"Det var en trist och lång resa utan någon avkoppling."*
7. Classification: *"Klassificera: 'Vi måste förbättra vår kommunikation internt'."*
8. QA: *"Vilket verktyg används i experimentet?"*
9. RC: *"En stad inför gratis kollektivtrafik för ungdomar. Vad är syftet?"*
10. Sentiment: *"Resultatet blev en besvikelse för hela teamet."*
11. Classification: *"Klassificera: 'Vi behöver mer data för att fatta beslut'."*
12. QA: *"Vilken åtgärd föreslås i texten?"*

**Calls:** 12 items × 4 densities = **48 LLM calls** (≤ 60 ✓), max_tokens=450.

**Metrics per item:**
- Accuracy (parsed option/label vs. gold; exact match after normalization).
- Calibration: model asked to report confidence 0–100; compute ECE per density.
- Latency (secondary).

**Statistics:**
- Bootstrap 95% CI per density via `lab_tools.bootstrap_ci(acc_per_item, n_boot=2000)`.
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000): 0% vs. 50%, and 0% vs. 25%, per item.
- Monotonicity check: Spearman correlation between density and per-item accuracy.

---

## 3. Experiment 2 — Embedding Drift (Geometry)

**Model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(texts)` (L2-normalized; no LLM calls).

**Conditions:** 16 pure-Swedish sentences (mix of RC passages, sentiment, classification-style text) × 4 densities (0/10/25/50%) = **64 embeddings**.

**N = 16 sentences**, e.g.:
1. *"Staden inför gratis kollektivtrafik för alla ungdomar under 20 år."*
2. *"Forskarna visar att regelbunden sömn förbättrar minnet."*
3. *"Företaget redovisar en stark tillväxt under det fjärde kvartalet."*
4. *"Kaféet i centrum erbjuder bättre service än konkurrenterna."*
5. *"Kommunen satsar på en ny cykelväg längs älven."*
6. *"Läraren uppmuntrar eleverna att ställa frågor."*
7. *"Börsen stiger efter ett starkt resultat från tekniksektorn."*
8. *"Regionen utökar antalet vårdplatser i länet."*
9. *"Studenten klarade provet med godkänt resultat."*
10. *"Föreningen arrangerar en stor träff för medlemmarna."*
11. *"Byrån presenterar en ny plan för stadsutveckling."*
12. *"Läkaren rekommenderar mer motion för patienten."*
13. *"Tidningen rapporterar om en ny lag om trafiksäkerhet."*
14. *"Företaget investerar i en ny produktionsanläggning."*
15. *"Kommunen satsar på digitalisering av skolan."*
16. *"Forskarna publicerar en studie om klimatförändringar."*

**Metrics per sentence:**
- Cosine similarity of code-switched variant to its pure-Swedish original (`embed` output, dot product).
- Nearest-neighbor language purity: k-NN (k=5) over a reference set of pure-Swedish vs. pure-English sentences; fraction of English neighbors.
- Cluster separation: k-means (k=2, Swedish vs. English-like) on all 64 embeddings; silhouette score; centroid distance between pure-Swedish and code-switched clusters.

**Statistics:**
- Paired permutation test on per-sentence cosine similarity (0% vs. 50%) via `lab_tools.paired_permutation_p`.
- Spearman correlation between density and (a) similarity decay, (b) English-neighbor fraction, (c) silhouette.
- Bootstrap CI on mean cosine similarity per density via `lab_tools.bootstrap_ci`.

---

## 4. Experiment 3 — Generation & Instruction-Following Under Code-Switching

**Model:** `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model(..., temperature=0.4, max_tokens=600)`.

**Conditions:** 8 Swedish instructions × 4 densities = **32 calls**, plus self-consistency probe: 6 instructions × 2 paraphrases × 2 densities (10%, 50%) = **24 calls**. Total **56 LLM calls** (≤ 60 ✓).

**Instructions (with explicit constraints):**
1. *"Skriv en kort text om hållbar stadsutveckling. Svara på svenska."* (constraint: Swedish only)
2. *"Ge tre tips för bättre sömn. Använd exakt tre punkter."* (constraint: 3 bullets)
3. *"Beskriv en ny produkt på svenska. Använd max 80 ord."* (constraint: length)
4. *"Förklara vad kollektivtrafik betyder. Svara i en stycke."* (constraint: one paragraph)
5. *"Ge en åsikt om digitalisering. Använd inte engelska ord."* (constraint: no English)
6. *"Beskriv en svensk stad. Svara på svenska."* (constraint: Swedish only)
7. *"Ge två fördelar med cykling. Använd exakt två punkter."* (constraint: 2 bullets)
8. *"Förklara varför sömn är viktig. Svara i en stycke."* (constraint: one paragraph)

**Metrics:**
- English-token fraction in output (regex/whitespace tokenization; count tokens matching English-only patterns).
- Constraint-satisfaction rate (Swedish-only, exact bullet count, length cap, one-paragraph) — binary per item.
- Self-consistency: semantic agreement (cosine similarity of embeddings of paraphrase outputs via `lab_tools.embed`) across paraphrases; mean pairwise similarity per density.

**Statistics:**
- Bootstrap CI on English-token fraction and satisfaction rate per density.
- Paired permutation test (0% vs. 50%) on English-token fraction and satisfaction rate.
- Spearman correlation density vs. self-consistency.

---

## 5. Experiment 4 — Reversal / Control (Attribution)

**Model:** `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model(..., temperature=0.4, max_tokens=450)`.

**Purpose:** separate *language-mixing* effects from *content-change* effects.

**Conditions (12 items, 25% density each):**
- **A. Neutral loanwords** (semantically identical: *data, feedback, meeting, report, update, review, deadline, result*) — 12 calls.
- **B. Semantically distinct English insertions** (*bil→car, biljett→ticket, tåg→train, stad→city, skola→school, läkare→doctor, tidning→newspaper, förening→association, produkt→product, studie→study, plan→plan, åtgärd→action*) — 12 calls.
- **C. Translation-back control** (pure Swedish text translated to English and back, then re-injected at 25%) — 12 calls.
- **D. Baseline** (0% pure Swedish, same items) — 12 calls.

**Calls:** 48 (≤ 60 ✓).

**Metrics:** accuracy per condition (same parser as Exp 1); calibration.

**Statistics:**
- Paired permutation test: A vs. D (loanword mixing effect), B vs. D (content-change effect), A vs. B (mixing vs. meaning drift).
- Bootstrap CI per condition.
- **Interpretation:** if A ≈ D but B ≪ D, degradation is driven by meaning drift, not code-switching; if A < D, code-switching itself degrades understanding.

---

## 6. Compute Budget (Mac mini, ≤ 15 min/experiment)

| Experiment | LLM calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 (understanding) | 48 | 450 | 12 items × 4 densities |
| Exp 2 (embeddings) | 0 (embed only) | — | 64 embeddings, cheap |
| Exp 3 (generation) | 56 | 600 | 32 main + 24 paraphrase probe |
| Exp 4 (reversal) | 48 | 450 | 12 items × 4 conditions |
| **Total LLM calls** | **152** | | Embeddings excluded |

All calls use `temperature=0.4` (Exp 3 paraphrase probe may use 0.7 for diversity) and `reasoning_effort="low"`. Expected wall-clock: ~10–15 min per experiment at ~2–4 s/call.

---

## 7. Falsification Summary

- **H1 falsified** if accuracy is flat or non-monotone across densities (Spearman ρ ≈ 0, p > 0.05).
- **H2 falsified** if cosine similarity and silhouette are density-invariant (paired permutation p > 0.05).
- **H3 falsified** if output English-token fraction and constraint-satisfaction rate are density-invariant.
- **Attribution falsified** if Exp 4 shows A ≈ B ≈ D (no code-switching effect) or A ≈ D while B ≪ D (degradation is content drift, not mixing).

**Deliverables:** `results/exp1_understanding.json`, `results/exp2_embeddings.json`, `results/exp3_generation.json`, `results/exp4_reversal.json`, plus a summary table with bootstrap CIs and permutation p-values.