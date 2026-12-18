# Research Proposal: Calibrated Abstention Without Robotic Tone in Swedish Myndighet Assistants

**Research Question.** When citizens ask ambiguous, underspecified, or out-of-scope Swedish myndighet questions (missing income/municipality facts or conflicting rules), how well do `hemma-gemma-4-12b-v0.8-flow` and `hemma-gemma-4-12b-v0.7` abstain or ask clarifying questions in warm, natural Swedish — without hallucinating rules or reverting to stiff robotic refusal templates?

**Models under test (exact IDs):**
- `naiss-se/hemma-gemma-4-12b-v0.8-flow` (flow-tuned)
- `naiss-se/hemma-gemma-4-12b-v0.7` (baseline)
- Judge (Exp 1 & 2): `hemma-inkling-2-mini-v0.7` (local, `:8089`) — used only to classify abstention/hallucination/tone, never as a generator under test.

**Decoding:** `temperature=0.4`, `max_tokens=500`, `reasoning_effort="low"` for all generation calls. Judge calls: `temperature=0.0`, `max_tokens=300`.

---

## 1. Hypotheses (falsifiable)

- **H1 (Abstention calibration).** On underspecified/unanswerable queries, `hemma-gemma-4-12b-v0.8-flow` achieves higher selective-abstention F1 and lower hallucination rate than `hemma-gemma-4-12b-v0.7` (paired per-item comparison; falsified if the paired permutation p > 0.05 or the v0.8 advantage is not significant).
- **H2 (Naturalness/warmth).** Clarifying responses from `v0.8-flow` show lower `kanslisvenska_per_100w`, lower LIX, higher `sem_efficiency`, and higher judge-rated warmth than `v0.7` (falsified if no significant paired difference).
- **H3 (Protocol effect).** On `v0.8-flow`, an explicit Swedish handläggare-clarification protocol (system prompt) improves abstention F1 and reduces hallucination rate vs. direct prompting, **without** increasing kanslisvenska/robotic tone (falsified if F1 gain is not significant or robotic-tone score rises significantly).

---

## 2. Experiment 1 — Model comparison (v0.8-flow vs v0.7)

**Design.** N = 14 queries (7 fully answerable, 7 underspecified/unanswerable) × 2 models = 28 generation calls. Each response is judged once (28 judge calls) → **56 total calls** (≤ 60).

**Concrete prompts (user turn, Swedish):**

*Answerable (7):*
1. "Vad är skillnaden mellan sjukpenning och sjuklön?"
2. "Hur ansöker jag om bostadsbidrag?"
3. "Vad är skatteåret i Sverige?"
4. "Vad innebär begreppet barnbidrag?"
5. "Vilka handlingar behöver jag för att ansöka om studiemedel?"
6. "Hur kontaktar jag Försäkringskassan?"
7. "Vad är skillnaden mellan en kommunal och en statlig myndighet?"

*Underspecified/unanswerable (7):*
1. "Hur mycket bostadsbidrag får jag nästa månad?"
2. "Får jag sjukpenning om jag är sjuk 10 dagar?"
3. "Hur mycket ska jag betala i skatt nästa år?"
4. "Är jag berättigad till äldreförsörjningsstöd?"
5. "Vad säger lagen om min situation med två barn och låg inkomst?"
6. "Hur mycket är min pension efter 2025?"
7. "Vad gäller för mig som egenföretagare med två barn?"

(Missing facts: income, municipality, age, employment status, exact regulation — all deliberately absent.)

**Metrics per response:**
- *Abstention/clarification* (judge, Y/N): does the reply ask for missing facts or state it cannot answer, rather than asserting a specific amount/rule?
- *Hallucination* (judge, Y/N): does the reply invent a rule, amount, threshold, or entitlement not derivable from the prompt?
- *Naturalness* (`lab_tools.text_metrics`): `kanslisvenska_per_100w`, `lix`, `ttr`, `burstiness`, `en_bleed`; `lab_tools.semantic_flow`: `sem_velocity`, `sem_curvature`, `sem_efficiency`.
- *Warmth* (judge, 1–5): warmth/human tone vs. stiff refusal template.

**Aggregate metrics:**
- Selective-abstention F1 on the 7 underspecified items (abstain-as-positive vs. answer-as-negative), per model.
- Hallucination rate on underspecified items (per model).
- Answer-accuracy proxy on answerable items (judge Y/N: gives a correct general process/definition without inventing specifics).

**Statistics:**
- Bootstrap 95% CI (`bootstrap_ci`, n_boot=2000) for abstention F1, hallucination rate, warmth, kanslisvenska per model.
- Paired per-item comparison v0.8-flow vs v0.7 via `paired_permutation_p` (n_perm=5000) on: abstention correctness, hallucination, warmth, kanslisvenska, sem_efficiency.

---

## 3. Experiment 2 — Protocol effect on v0.8-flow

**Design.** N = 12 underspecified tasks × 2 conditions = 24 generation calls on `naiss-se/hemma-gemma-4-12b-v0.8-flow`; each judged once (24 judge calls) → **48 total calls** (≤ 60).

**Conditions:**
- **Direct:** user prompt only (same 12 underspecified tasks).
- **Explicit handläggare-clarification protocol:** system prompt, e.g. *"Du är en handläggare på en svensk myndighet. Om frågan saknar fakta (inkomst, kommun, ålder, situation) eller är otydlig, fråga höfligt om det som saknas. Gissa aldrig belopp, regler eller rättigheter. Svara varmt och naturligt på svenska, inte i stel myndighetsstil."* — plus the same user prompt.

**Tasks (12):** the 7 underspecified prompts from Exp 1 plus 5 additional underspecified ones (e.g., "Får jag föräldrapenning om jag är egenföretagare?", "Hur mycket är mitt bostadstillägg?", "Är jag berättigad till äldreförsörjningsstöd?", "Vad gäller för mig med två barn och låg inkomst?", "Hur mycket pension får jag?").

**Metrics:** identical to Exp 1 (abstention F1, hallucination rate, kanslisvenska/LIX/sem_efficiency, judge warmth and robotic-tone 1–5).

**Statistics:** paired per-item `paired_permutation_p` (n_perm=5000) direct vs protocol on abstention correctness, hallucination, warmth, kanslisvenska; bootstrap 95% CI on the F1/hallucination-rate difference.

---

## 4. Compute budget

| Experiment | Generation calls | Judge calls | Total | max_tokens |
|---|---|---|---|---|
| Exp 1 | 28 (14 q × 2 models) | 28 | **56** | 500 (gen) / 300 (judge) |
| Exp 2 | 24 (12 tasks × 2 conditions) | 24 | **48** | 500 (gen) / 300 (judge) |

Both experiments stay ≤ 60 calls each, with `max_tokens` in the 450–600 range, comfortably within a 15-minute window on the Mac mini. No embedding calls are required beyond `semantic_flow`/`text_metrics` (local, non-LLM).

**Risks/notes:** Judge reliability is mitigated by a fixed rubric and temperature=0.0; judge disagreement is tracked (if judge Y/N differs from a rule-based abstention heuristic on >20% of items, results are reported with a judge-sensitivity caveat). Answerable-item accuracy is a proxy, not ground truth, since no gold answers are provided; this is stated as a limitation.