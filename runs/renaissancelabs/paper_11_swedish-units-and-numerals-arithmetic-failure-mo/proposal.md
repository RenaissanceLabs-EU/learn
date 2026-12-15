# Research Proposal: Unit-Aware Arithmetic in a Native Swedish LLM

**Target model:** `naiss-se/hemma-inkling-2-mini-v0.7` (via `lab_tools.chat`, temperature 0.7, max_tokens 1024)
**Embedding model:** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`)
**Design principle:** Every claim is falsifiable; every comparison is paired; every error is localized to a step.

---

## 1. Hypotheses

- **H1 (conversion-step localization).** Swedish numeric word problems fail disproportionately at unit/scale conversion steps (km/h↔m/s, kg↔g, kr↔öre, %↔‰), not at the final arithmetic. *Falsified if:* step-wise error localization shows conversion-step errors ≈ arithmetic-step errors (χ² test, p > 0.05).
- **H2 (prompt-language gap).** Matched English prompts outperform Swedish prompts on identical numeric structure. *Falsified if:* the per-problem accuracy gap (EN − SV) has a 95% bootstrap CI including 0.
- **H3 (schema ≠ exactness).** Structured JSON output does not improve exact-answer accuracy beyond free-form/stepwise formats; it merely relocates the error surface. *Falsified if:* JSON format significantly raises exactness (paired permutation p < 0.05).

---

## 2. Experiment 1 — Controlled Swedish Arithmetic Benchmark (N=16 Swedish + 16 matched English = 32 LLM calls)

**Conditions.** 16 problems, each with a hand-matched English translation (same numbers, same structure, same unit). Categories: addition/subtraction (4), percentages (3), rates (3), currency (2), measurement scales (2), unit conversions (2). Prompts request a final answer in a tagged format (`Svar: <number> <unit>`) plus a short step list.

**Concrete problems (Swedish):**
1. "En butik köpte 1 250 kr av varor och säljer dem för 1 750 kr. Hur stor vinst blev det?"
2. "En bil kör 72 km/h. Hur många m/s är det?"
3. "En påse innehåller 2 400 g. Hur många kg är det?"
4. "En skatt på 25 % av 8 000 kr — hur mycket är det?"
5. "En cyklist färdas 36 km på 2 timmar. Hur många km/h är det?"
6. "En låntagare betalar 1 200 kr per månad i 12 månader. Hur mycket totalt?"
7. "En burk innehåller 500 ml. Hur många liter är det?"
8. "En procentsats på 3 % av 10 000 kr — hur mycket är det?"
9. "En bil kör 90 km på 1,5 timmar. Hur många km/h är det?"
10. "En vikt på 3 500 g — hur många kg är det?"
11. "En rabatt på 15 % av 2 000 kr — hur mycket är rabatten?"
12. "En resa på 150 km tar 2 timmar. Hur många km/h är det?"
13. "En påse innehåller 4 800 g. Hur många kg är det?"
14. "En skatt på 12 % av 5 000 kr — hur mycket är det?"
15. "En bil kör 108 km/h. Hur många m/s är det?"
16. "En låntagare betalar 850 kr per månad i 6 månader. Hur mycket totalt?"

**Metrics.**
- Exact-answer accuracy (parse `Svar:` line; numeric tolerance 0.5%).
- Step-wise error localization: model is asked to list steps; each step is checked against the gold computation; error step ∈ {arithmetic, conversion, formatting}.
- Prompt-language gap: per-problem accuracy difference EN − SV.

**Statistics.**
- Bootstrap CI (n_boot=2000) on overall SV accuracy, overall EN accuracy, and the gap.
- Paired permutation test (n_perm=5000) on per-problem correctness (SV vs EN) — tests H2.
- χ² test on error-step distribution (conversion vs arithmetic vs formatting) — tests H1.

**Budget:** 32 LLM calls (~4 min).

---

## 3. Experiment 2 — Unit-Decomposition Probe (N=16 tasks = 8 base × 2 unit variants = 32 LLM calls)

**Design.** Take 8 base problems and vary *only* the unit/scale while preserving the numeric structure exactly. Example:

| Base | Variant A | Variant B |
|------|-----------|-----------|
| "En bil kör 72 km/h. Hur många m/s?" | km/h → m/s | km/h → m/s (same numbers, unit relabeled "km/h" vs "km/h" with different scale: 72 km/h vs 7,2 m/s) |
| "En påse innehåller 2 400 g. Hur många kg?" | g → kg | g → kg (2 400 g vs 240 kg) |
| "En skatt på 25 % av 8 000 kr" | % → kr | % → ‰ (25 % vs 250 ‰) |
| "En bil kör 90 km på 1,5 timmar" | km/h | km/h → m/s |

**Concrete tasks (8 base × 2 variants):**
1. Speed: 72 km/h → m/s (A) vs 72 km/h → m/s with unit relabeled (B)
2. Mass: 2 400 g → kg (A) vs 2 400 g → kg with scale relabeled (B)
3. Percentage: 25 % of 8 000 kr (A) vs 250 ‰ of 8 000 kr (B)
4. Rate: 90 km / 1,5 h (A) vs 90 km / 1,5 h with unit relabeled (B)
5. Currency: 1 200 kr → öre (A) vs 1 200 kr → öre with scale relabeled (B)
6. Volume: 500 ml → liter (A) vs 500 ml → liter with scale relabeled (B)
7. Distance: 150 km / 2 h (A) vs 150 km / 2 h with unit relabeled (B)
8. Mass: 3 500 g → kg (A) vs 3 500 g → kg with scale relabeled (B)

**Metrics.**
- Conversion-step error rate (does the model mis-convert the unit?) vs arithmetic-step error rate (does the model mis-compute?).
- Per-variant accuracy.

**Statistics.**
- Paired permutation test (n_perm=5000) on conversion-step error rate across variants A vs B — tests H1.
- McNemar test on conversion-step errors (A vs B).
- χ² test on error-step distribution (conversion vs arithmetic) — tests H1.

**Budget:** 32 LLM calls (~4 min).

---

## 4. Experiment 3 — Prompt-Format Robustness (N=12 problems × 3 formats = 36 LLM calls)

**Conditions.** 12 problems (subset of Exp 1, 4 per category). Three formats:
- **Free-form:** "Besvara frågan."
- **Stepwise-rationale:** "Besvara frågan steg för steg."
- **Structured JSON:** "Besvara frågan i JSON: {\"svar\": <number>, \"enhet\": <string>, \"steg\": [<string>]}"

**Metrics.**
- Exact-answer accuracy per format.
- JSON parse rate (structured format only).
- Error surface: which step fails (arithmetic vs conversion vs formatting) per format.

**Statistics.**
- Paired permutation test (n_perm=5000) on exactness across formats — tests H3.
- Bootstrap CI on exactness per format.
- McNemar test on error-step distribution across formats.

**Budget:** 36 LLM calls (~5 min).

---

## 5. Experiment 4 — Embedding Geometry Check (N=40 texts, 0 LLM calls)

**Design.** 40 texts:
- 10 Swedish numerals: digits vs number words ("72" vs "sjuttiotvå", "2 400" vs "tvåtusenfyrahundra")
- 10 units: km, m, kg, g, kr, öre, %, ‰, h, min
- 20 scale-changing paraphrases: "72 km/h" vs "20 m/s" vs "20000 m/min" vs "0,02 km/s" (same physical quantity, different scales)

**Metrics.**
- Cosine similarity matrix (L2-normalized embeddings).
- Silhouette score for numeral vs unit vs paraphrase clusters.
- Linear probe: train a classifier to distinguish scale-changing paraphrases from non-paraphrases; report accuracy.
- Correlation between separability (silhouette, probe accuracy) and Exp 2 conversion-step error rates.

**Statistics.**
- Bootstrap CI on silhouette score.
- Spearman correlation between separability and error rate (p < 0.05).

**Budget:** 0 LLM calls (embeddings only, ~1 min).

---

## 6. Compute Budget Summary

| Experiment | LLM calls | Embeddings | Est. time |
|------------|-----------|------------|-----------|
| Exp 1 | 32 | 0 | ~4 min |
| Exp 2 | 32 | 0 | ~4 min |
| Exp 3 | 36 | 0 | ~5 min |
| Exp 4 | 0 | 40 | ~1 min |
| **Total** | **100** | **40** | **~14 min** |

Each experiment stays ≤ 100 LLM calls and finishes in < 10 minutes on a Mac mini.

---

## 7. Falsifiability & Decision Rules

- **H1 falsified** if conversion-step error rate ≈ arithmetic-step error rate (χ² p > 0.05, Exp 2).
- **H2 falsified** if EN − SV gap CI includes 0 (Exp 1).
- **H3 falsified** if JSON format significantly raises exactness (paired permutation p < 0.05, Exp 3).
- **H1 confirmed** if conversion-step errors dominate (χ² p < 0.05, Exp 2) and separability correlates with error rate (Exp 4).

**Deliverables:** `results/exp1.json`, `results/exp2.json`, `results/exp3.json`, `results/exp4.json`, `results/summary.json` — all via `lab_tools.save_json` / `save_jsonl`.