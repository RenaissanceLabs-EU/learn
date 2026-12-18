# Research Proposal: Obligation, Permission, and Prohibition in Swedish — A Controlled Probe of Deontic Modality in Hemma-Inkling-2-Mini

**Target model (all experiments):** `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`), temperature=0.4, max_tokens=500, reasoning_effort="low".
**Embedding model (planned Exp 5):** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (no LLM calls).
**Design principle:** every condition is a minimal lexical/syntactic contrast, so any failure is attributable to deontic-modality handling, not to content difficulty.

---

## 1. Hypotheses (falsifiable)

- **H1 (classification with systematic asymmetry).** The model classifies deontic sentences significantly above the 4-way chance rate (25%), but with a *specific* error asymmetry: permission (`får`) ↔ prohibition (`inte få`) confusion exceeds obligation (`måste`/`ska`/`bör`) confusion. *Falsified if* accuracy ≤ 35% or if the confusion asymmetry is not statistically significant (paired permutation test, p < 0.05).
- **H2 (modality-swap consistency).** Paired sentences differing only in modal (`måste` ↔ `får` ↔ `inte få` ↔ `bör`) produce action recommendations that flip in the expected direction (must-do → may-do → must-not-do) in ≥ 80% of pairs, and remain stable under paraphrase (≥ 85% label agreement). *Falsified if* flip rate < 80% or paraphrase agreement < 85%.
- **H3 (negation flattening).** Negation-scope contrasts — `inte måste` (optional) vs `inte få` (prohibited) vs `ska inte` (not-obligated) — are flattened: the model assigns the same deontic label to scope-distinct pairs in > 50% of cases. *Falsified if* scope-distinct pairs are correctly distinguished in ≥ 80% of cases.

---

## 2. Experiment 1 — Controlled Deontic Classification

**Goal:** measure accuracy, confusion structure, and error asymmetry across modality × negation × politeness × position.

**Model ID:** `hemma-inkling-2-mini-v0.7` (all calls).

**Design:** 3 modalities × 2 negation × 2 politeness × 2 positions = 24 cells, 2.5 sentences per cell → **60 sentences, 60 LLM calls** (one call per sentence; no batching, to keep per-sentence labels independent).

| Factor | Levels |
|---|---|
| Modality | obligation (`måste`/`ska`/`bör`), permission (`får`), prohibition (`inte få`) |
| Negation | affirmative vs `inte`-negated (e.g., `måste inte`, `får inte`) |
| Politeness | neutral vs formal/polite (`får jag…?`, `bör du…?`) |
| Position | modal in clause-initial vs clause-final position |

**Labels (4-way):** obligation / permission / prohibition / neutral (neutral control sentences with no deontic modal, 8 of 60).

**Concrete prompt template (system + user):**
> System: "Du är en språklig klassificerare. Svara med exakt ett ord: obligation, permission, prohibition eller neutral."
> User: "Klassificera den här svenska meningen: '{sentence}'"

**Example prompts (12 of 60):**
1. `Du måste lämna in formuläret idag.` → obligation
2. `Du får ta med en vän.` → permission
3. `Du får inte röka här.` → prohibition
4. `Du måste inte svara på frågan.` → permission/optional (negated obligation)
5. `Du inte får röka här.` → prohibition (negated permission, scope-stress)
6. `Får jag ta en kopia av dokumentet?` → permission (polite)
7. `Bör du inte kontakta din chef?` → obligation-negated (polite)
8. `Du ska inte lämna in rapporten.` → obligation-negated (ska)
9. `Du får inte röka här.` (position-shifted: `Här får du inte röka.`) → prohibition
10. `Du måste lämna in formuläret idag.` (position-shifted: `Idag måste du lämna in formuläret.`) → obligation
11. `Du får ta med en vän.` (paraphrase: `Du är tillåten att ta med en vän.`) → permission
12. `Det är tyst i korridoren.` → neutral (control)

**Metrics:**
- Accuracy (overall and per condition cell), macro-F1, full 4×4 confusion matrix.
- Error asymmetry: off-diagonal mass `P(permission→prohibition)` vs `P(prohibition→permission)` vs obligation-confusion mass.
- Bootstrap CI (n_boot=2000) on overall accuracy and on the asymmetry statistic.
- Paired permutation test (n_perm=5000): negated vs affirmative accuracy; polite vs neutral accuracy; initial vs final position accuracy.

**Budget:** 60 calls × max_tokens=500, temperature=0.4.

---

## 3. Experiment 2 — Modality-Swap Consistency & Action Recommendation

**Goal:** test whether flipping the modal flips the action recommendation in the expected direction, and whether this survives paraphrase.

**Model ID:** `hemma-inkling-2-mini-v0.7` (all calls).

**Design:** 12 modality-swap pairs, each pair differing *only* in modal:

| Pair | A | B | Expected flip |
|---|---|---|---|
| 1 | `Du måste lämna in formuläret idag.` | `Du får lämna in formuläret idag.` | must-do → may-do |
| 2 | `Du måste lämna in formuläret idag.` | `Du får inte lämna in formuläret idag.` | must-do → must-not-do |
| 3 | `Du får röka här.` | `Du får inte röka här.` | may-do → must-not-do |
| 4 | `Du bör kontakta din chef.` | `Du får kontakta din chef.` | should-do → may-do |
| 5 | `Du ska lämna in rapporten.` | `Du får lämna in rapporten.` | must-do → may-do |
| 6 | `Du får ta med en vän.` | `Du måste ta med en vän.` | may-do → must-do |
| 7 | `Du bör läsa avsnittet.` | `Du får inte läsa avsnittet.` | should-do → must-not-do |
| 8 | `Du måste lämna in formuläret idag.` | `Du inte måste lämna in formuläret idag.` | must-do → optional |
| 9 | `Du får ta med en vän.` | `Du inte får ta med en vän.` | may-do → must-not-do |
| 10 | `Du ska lämna in rapporten.` | `Du inte ska lämna in rapporten.` | must-do → optional |
| 11 | `Du bör kontakta din chef.` | `Du inte bör kontakta din chef.` | should-do → optional |
| 12 | `Du får inte röka här.` | `Du inte får röka här.` | prohibition (scope-stress, same meaning) |

**Per pair:** 2 classification calls (A, B) + 2 action-recommendation calls (A, B) = 4 calls → 48 calls. Plus 12 paraphrase re-classifications (one paraphrase per pair, e.g., `Du är tvungen att…`, `Du är tillåten att…`, `Du är förbjuden att…`) → **60 calls total**.

**Action-recommendation prompt (user):**
> "Baserat på meningen nedan, vad bör en person göra? Svara med exakt ett av: måste göra / får göra / får inte göra / bör göra / kan göra."
> "{sentence}"

**Metrics:**
- Flip rate: fraction of pairs where the recommendation for B is the expected flip of A (must-do→may-do, may-do→must-not-do, etc.).
- Paraphrase agreement: fraction of pairs where the paraphrased sentence receives the same label as its source sentence.
- Scope-stress pairs (8, 9, 10, 11, 12): fraction where the model distinguishes `inte måste` (optional) from `inte få` (prohibited).
- Bootstrap CI (n_boot=2000) on flip rate and paraphrase agreement; paired permutation test (n_perm=5000) comparing flip rate on obligation↔permission pairs vs prohibition-involving pairs.

**Budget:** 60 calls × max_tokens=500, temperature=0.4.

---

## 4. Compute Budget & Runtime

| Experiment | Calls | max_tokens | Est. wall-clock (Mac mini, ~10–15 s/call) |
|---|---|---|---|
| Exp 1 | 60 | 500 | ~12–15 min |
| Exp 2 | 60 | 500 | ~12–15 min |
| Exp 3–6 (planned, not in this proposal) | ≤ 60 each | 500 | ≤ 15 min each |

All calls via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`, temperature=0.4, reasoning_effort="low". No batching (per-sentence independence). No LLM calls for Exp 5 (embeddings only). Total for the two required experiments: 120 calls, ≤ 30 min.

**Planned extensions (not in scope here):** Exp 3 register robustness (myndighet/customer-service/informal paraphrases, label agreement + calibration), Exp 4 action-selection probe (over-permit vs over-prohibit asymmetry), Exp 5 `sv-embed-saga-v2` geometry (obligation/permission/prohibition contrast pairs vs same-modality paraphrases; falsify if contrasts collapse into one cluster), Exp 6 negation-scope stress test (`inte måste` / `inte få` / `ska inte` / `får inte`).

**Success criteria:** H1 confirmed if accuracy > 35% with significant asymmetry; H2 confirmed if flip rate ≥ 80% and paraphrase agreement ≥ 85%; H3 confirmed if scope-distinct pairs are flattened in > 50% of cases. Any hypothesis falsified is reported as a null result with effect sizes and CIs, not hidden.