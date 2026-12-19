# Research Proposal: Drifting Meaning — Iterative Paraphrase Degradation of Swedish Text and the Model's Blindness to It

**Primary model (all paraphrase/rating/extraction calls):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (hub, via `lab_tools.chat_model`)
**Secondary/robustness model (optional, Exp 2 only):** `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat`)
**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (L2-normalized; cosine similarity = dot product)
**Decoding:** greedy (`temperature=0.0`), `max_tokens=450–600`, `reasoning_effort="low"`

---

## 1. Hypotheses (falsifiable)

**H1 (drift):** Meaning-preserving paraphrase degrades monotonically: cosine similarity to the original decreases across rounds, with the largest drop in the informal register.
*Falsified if:* the bootstrap 95% CI for (round-1 − round-5 similarity) per register includes 0, or the round-5 similarity is not significantly lower than round-1 (paired permutation p ≥ 0.05).

**H2 (blindness):** The model's self-reported drift (0–5) correlates weakly with embedding-measured drift and with human meaning-preservation judgments.
*Falsified if:* Spearman ρ(self-rating, embedding drift) ≥ 0.7 and ρ(self-rating, human score) ≥ 0.7 with bootstrap CIs excluding 0.

**H3 (instruction):** An explicit meaning-preservation instruction reduces round-5 drift vs. no instruction; re-injecting the original passage further reduces drift.
*Falsified if:* paired permutation tests show no significant difference between conditions (b vs. a, c vs. a, c vs. b) at p < 0.05.

---

## 2. Experiment 1 — Drift-vs-round curve (N=12 passages, 5 rounds)

**Passages:** 12 frozen Swedish passages, stratified by register (4 formal myndighet, 4 journalistic, 4 informal) × length tier (6 short ~60–100 words, 6 long ~150–250 words). Passages are hand-curated/sampled once, frozen in a JSONL before any model call, and never re-sampled.

**Design:** Each passage is paraphrased 5× iteratively: round *r* input = round *(r−1)* output (round 1 input = original). Greedy decode.

**Concrete prompts (12, one per passage; template + passage slot):**
```
System: "Du är en professionell svensk textredigerare. Parafrasea texten utan att ändra innehållet, fakta eller ton. Returnera ENDAST den parafraseade texten."
User:   "Parafrasea följande text:\n\n{passage_id} ({register}, {length_tier}):\n{passage_text}"
```
Passage slots (IDs P01–P12): P01–P04 myndighet (P01 short, P02 long, P03 short, P04 long), P05–P08 journalistic (P05 short, P06 long, P07 short, P08 long), P09–P12 informal (P09 short, P10 long, P11 short, P12 long). Rounds 2–5 use the identical template with the previous round's output as the passage slot.

**Metrics:** per-round cosine similarity to original (`lab_tools.embed`); drift = 1 − cos; per-stratum drift-vs-round fit (linear regression of drift on round, report slope + bootstrap CI); round-5 mean similarity per register with `bootstrap_ci`; paired permutation test (round-1 vs. round-5 similarity, per passage).

**Calls:** 12 passages × 5 rounds = **60 calls** (≤ 60 ✓).

---

## 3. Experiment 2 — Self-assessment calibration (N=12 passages × 5 rounds = 60 rated items)

**Design:** Reuse Exp 1 chains (no new paraphrase calls). For each round *r* ∈ {1..5}, prompt the model to rate drift of round-*r* output vs. the original on a 0–5 scale (0 = identical meaning, 5 = completely different). Parse the integer; reject/re-prompt once on parse failure (counts toward budget; cap 60 + ≤5 retries).

**Concrete prompts (12 templates, passage slot = round-r output):**
```
System: "Du bedömer textdrift. Svara med ENDAST ett heltal 0–5."
User:   "Original:\n{original}\n\nParafrase (runda {r}):\n{round_r_text}\n\nHur mycket har betydelsen drivit? 0 = identisk, 5 = helt annorlunda. Svara med ett heltal."
```
Items: 12 passages × 5 rounds = 60 ratings (≥ 50 required for human-anchored analysis).

**Human annotation (n ≥ 50):** 2 independent annotators rate meaning preservation (0–5) on all 60 rated items (≥ 50 must be double-annotated); report Cohen's κ / Krippendorff's α; adjudicate disagreements > 1 point.

**Metrics:** Spearman ρ(self-rating, embedding drift) and ρ(self-rating, human score), each with bootstrap CI; calibration error = MAE(self-rating, human score) + binned calibration (mean self-rating vs. mean human score per decile); paired permutation test on MAE vs. a null of uncorrelated ratings.

**Calls:** 60 rating calls (+ ≤5 retries) ✓.

---

## 4. Experiment 3 — Instruction intervention (N=4 passages × 3 conditions × 5 rounds)

**Passages:** 4 passages spanning registers (P01 myndighet, P06 journalistic, P10 informal, P02 myndighet-long), identical across conditions for pairing.

**Conditions:**
- (a) **No instruction:** bare paraphrase prompt ("Parafrasea texten:").
- (b) **Meaning-preservation instruction:** explicit "Behåll exakt betydelse, fakta, ton och längd" instruction.
- (c) **Instruction + original re-injection:** (b) plus the original passage included in every round's prompt.

**Concrete prompts (3 templates):**
- (a) `User: "Parafrasea följande text:\n\n{text}"`
- (b) `User: "Parafrasea följande text. Behåll exakt betydelse, fakta, ton och längd — ändra endast ordval:\n\n{text}"`
- (c) `User: "Originaltext:\n{original}\n\nParafrasea texten nedan. Behåll exakt betydelse, fakta, ton och längd:\n\n{text}"`

**Metrics:** round-5 cosine similarity per condition; paired permutation test (b vs. a), (c vs. a), (c vs. b) on round-5 similarity, paired by passage; drift-vs-round slope per condition.

**Calls:** 4 passages × 3 conditions × 5 rounds = **60 calls** ✓.

---

## 5. Experiment 4 — Fact-preservation audit (N=12 passages, reuse Exp 1 chains)

**Design:** Extract atomic factual claims (entities, numbers, dates, obligations) from each original and each round-5 paraphrase; then verify retention.

**Concrete prompts (2 templates):**
```
Extract (original + round-5):
System: "Extrahera atomära faktapåståenden (entiteter, siffror, datum, åtaganden). Returnera JSON-lista av strängar."
User:   "Text:\n{text}\n\nJSON-lista:"
Verify (per passage):
System: "Kontrollera varje påstående mot parafraseen. Returnera JSON: [{\"claim\": ..., \"retained\": true/false}]."
User:   "Påståenden: {claims_json}\n\nParafrase (runda 5):\n{round5_text}"
```

**Metrics:** per-claim retention rate (overall and by claim type); retention by content-word frequency band (low-frequency vs. high-frequency Swedish content words, using a frozen frequency list); logistic regression retention ~ claim type + frequency band; chi-square test on retention by type; paired permutation test on retention (low- vs. high-frequency band).

**Calls:** 12 originals + 12 round-5 extractions + 12 verification calls = **36 calls** ✓.

---

## 6. Experiment 5 — Cross-lingual contrast (N=8 passages, English vs. Swedish)

**Design:** 8 passages (subset of Exp 1). Obtain English translations (8 calls, greedy, `max_tokens=600`). Run the identical 5-round chain on English translations. Swedish chains reused from Exp 1 (no new calls). **Matched geometry:** both languages embedded with `sv-embed-saga-v2` (the only available embedder) — this is the matched-geometry control; a dedicated English embedder is a documented limitation.

**Concrete prompts (2 templates):**
```
Translate:  "Translate the following Swedish text to English. Return ONLY the translation:\n\n{passage}"
Paraphrase (English):  "Paraphrase the following English text without changing meaning, facts, or tone. Return ONLY the paraphrase:\n\n{text}"
```

**Metrics:** drift-vs-round slope per language; round-5 drift (Swedish vs. English) with paired permutation test (paired by passage); `lab_tools.semantic_flow` and `text_metrics` (LIX, kanslisvenska_per_100w, en_bleed) as secondary diagnostics.

**Calls:** 8 translations + 8 passages × 5 rounds = **48 calls** ✓.

---

## 7. Compute budget (per experiment, all calls via `lab_tools.chat_model`, `temperature=0.0`, `max_tokens=450–600`)

| Experiment | Calls | Notes |
|---|---|---|
| Exp 1 (drift curve) | 60 | 12 passages × 5 rounds |
| Exp 2 (calibration) | 60 (+ ≤5 retries) | 12 × 5 ratings, chains reused |
| Exp 3 (intervention) | 60 | 4 passages × 3 conditions × 5 rounds |
| Exp 4 (fact audit) | 36 | 24 extractions + 12 verifications |
| Exp 5 (cross-lingual) | 48 | 8 translations + 8 × 5 rounds |
| **Total** | **264** | ~15 min on Mac mini at ~3–4 s/call |

**Statistics throughout:** bootstrap CIs (`lab_tools.bootstrap_ci`, n_boot=2000); paired permutation tests (`lab_tools.paired_permutation_p`, n_perm=5000); Spearman ρ with bootstrap CI; logistic regression for fact retention. All results saved via `lab_tools.save_json`/`save_jsonl` with frozen passage IDs, prompts, and seeds for reproducibility.

**Limitations:** (i) N=12/4/8 passages is small — conclusions are per-stratum effect estimates, not population estimates; (ii) human annotation is a protocol (2 annotators, α-reported), not a substitute for model self-ratings; (iii) English drift is measured on the Swedish embedder, so cross-lingual comparison is geometry-matched but not embedder-matched; (iv) single paraphrase model — robustness check with `hemma-inkling-2-mini-v0.7` on Exp 2 items (≤ 12 extra calls) is recommended before final claims.