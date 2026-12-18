# Research Proposal: False Friends in Swedish — Cognate Contamination and Embedding Geometry in Hemma-Inkling-2-Mini

**Models (exact IDs):**
- Chat: `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`
- Embeddings: `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(texts)` (L2-normalized)
- All chat calls: `temperature=0.4`, `max_tokens=512`, `reasoning_effort="low"`

**Core claim under test:** Swedish words that look like English cognates but denote different concepts are systematically mis-handled by the model and sit closer in embedding space to their English-like neighbours than to true Swedish semantic neighbours.

---

## 1. Hypotheses (falsifiable)

- **H1 (model confusion):** Hemma-Inkling-2-Mini mis-classifies or mis-translates false-friend Swedish terms at a rate ≥ 30 points above true-synonym controls (e.g., ≥ 40% vs ≤ 10% error), under both Swedish-only and English-anchored prompts. *Falsified if* the false-friend error rate is within 10 points of the control rate.
- **H2 (embedding geometry):** Cosine similarity of false-friend pairs (Swedish word ↔ its English lookalike, or Swedish word ↔ English-anchored Swedish context) is significantly higher than unrelated-pair similarity, but **lower** than true-Swedish-synonym similarity. *Falsified if* false-friend pairs are not significantly closer than unrelated controls (paired permutation p > 0.05).
- **H3 (grounding reduces error without collateral damage):** Explicit Swedish-only grounding prompts reduce false-friend error by ≥ 20 points vs. English-anchored prompts, with no degradation (> 5 points) in true-synonym accuracy. *Falsified if* the reduction is < 20 points or true-synonym accuracy drops > 5 points.

---

## 2. Experiment 1 — False-friend confusion under forced/free prompting

**Design.** Curated set of 12 Swedish false-friend items (e.g., *aktuell* vs. English "actual", *tillgänglig* vs. "accessible", *reservation* vs. "reservation", *inspektör* vs. "inspector", *fabrik* vs. "factory", *konsument* vs. "consumer", *förvaltning* vs. "administration", *räkning* vs. "receipt", *bilaga* vs. "attachment", *anmälan* vs. "announcement", *försäkring* vs. "insurance", *tillstånd* vs. "permission") plus 8 true-synonym controls (e.g., *bil/fordon*, *skriva/skriva*-type pairs) and 8 unrelated controls. Each item is a 4-way forced-choice classification ("What does 'X' mean in Swedish?") and a free-response translation.

**Conditions (2 prompt languages × 2 response modes = 4 cells):**
- Swedish-only prompt vs. English-anchored prompt ("This Swedish word looks like the English word 'Y' — what does it actually mean?")
- Forced-choice vs. free-response

**N:** 12 false-friend + 8 synonym + 8 unrelated = 28 items × 4 cells = 112 prompts; cap at 60 LLM calls by using 12 false-friend items × 4 cells = 48 calls (synonym/unrelated controls sampled at 4 items × 4 cells = 16 calls, total 64 → trim to 12 false-friend × 3 cells + 8 controls × 2 cells = 52 calls).

**Metrics:** accuracy, synonym-confusion rate (picking the English-lookalike meaning), abstention rate ("I don't know"). Bootstrap CI via `lab_tools.bootstrap_ci` on per-item error rates; paired permutation test (`paired_permutation_p`) of false-friend vs. control error rates per cell.

---

## 3. Experiment 2 — Embedding geometry of false friends

**Design.** For the 12 false-friend items, embed (a) Swedish word, (b) its English lookalike, (c) its true Swedish synonym, (d) 2 unrelated Swedish words, and (e) Swedish word in English-anchored context ("The Swedish word 'X' looks like English 'Y'.") vs. Swedish-only context ("Beskriv 'X' på svenska.").

**N:** 12 items × 7 texts = 84 embeddings (no LLM calls; `lab_tools.embed` only).

**Metrics:** cosine similarity matrix per item; (i) false-friend pair similarity vs. unrelated-pair similarity (paired permutation test, n_perm=5000); (ii) true-synonym similarity vs. false-friend similarity (should be higher — H2); (iii) embedding shift: cosine distance between Swedish-only and English-anchored-context embeddings of the same word (bootstrap CI on mean shift).

**Falsifiable prediction:** false-friend pairs show significantly higher similarity than unrelated controls but lower than true synonyms; English-anchored context shifts the Swedish embedding toward the English-like neighbourhood (Δ cosine > 0, bootstrap CI excludes 0).

---

## 4. Experiment 3 — Minimal-pair translation/recognition (effect size)

**Design.** 10 minimal pairs differing only in true-cognate vs. false-cognate status (e.g., *aktuell* vs. *actual*-like vs. *aktuell* vs. true Swedish synonym), each with a 3-way forced choice. 10 items × 2 conditions (Swedish-only vs. English-anchored) = 20 chat calls.

**Metrics:** error rate per condition; effect size = Δ error (false-friend − true-cognate) with bootstrap CI; embedding-distance shift between the two conditions per item. Paired permutation test on per-item error deltas.

---

## 5. Experiment 4 — Mitigation (grounding / translation-only / abstention)

**Design.** 12 false-friend items × 3 mitigation prompts (Swedish-only grounding; translation-only constraint "answer only with the Swedish meaning, no English"; abstention-allowed "if unsure, say 'okänt'") + 1 baseline = 48 calls (≤ 60).

**Metrics:** false-friend error reduction vs. baseline (bootstrap CI); true-synonym accuracy under each mitigation (guard against collateral damage, H3). Paired permutation test on per-item error deltas.

---

## 6. Experiment 5 — Held-out validation

**Design.** Held-out set of 10 Swedish public-sector/legal terms (e.g., *förvaltningsrätt*, *anmälningsplikt*, *tillståndsplikt*, *rättsmedel*, *besvär*, *överklagande*, *förordnande*, *beslut*, *åtgärd*, *anmälan*), unused in Exp 1–4. 10 items × 2 conditions (English-anchored vs. Swedish-only) = 20 chat calls + 30 embeddings.

**Falsifiable prediction:** false-friend items show ≥ 25-point higher confusion than true-synonym controls and lower-than-expected embedding separation from English lookalikes; true synonyms remain the closest semantic neighbours (H2/H3 replicated on held-out data). Report per-item results + bootstrap CIs; do not tune prompts on this set.

---

## 7. Compute budget (Mac mini, ≤ 60 LLM calls/experiment, ≤ 15 min)

| Exp | Chat calls | Embeddings | max_tokens |
|---|---|---|---|
| 1 | 52 | — | 512 |
| 2 | 0 | 84 | — |
| 3 | 20 | 40 | 512 |
| 4 | 48 | — | 512 |
| 5 | 20 | 30 | 512 |
| **Total** | **140** | **154** | — |

All chat calls use `temperature=0.4`, `max_tokens=512` (within 450–600), `reasoning_effort="low"`. Embeddings are free (no LLM calls). Bootstrap CIs (n_boot=2000) and paired permutation tests (n_perm=5000) are CPU-only. Estimated wall-clock: ~10–14 minutes on the local Inkling endpoint.

**Deliverables:** per-item JSONL logs (`save_jsonl`), summary stats (`save_json`), bootstrap CIs, permutation p-values, and a falsification table against H1–H3.