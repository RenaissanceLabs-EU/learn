# Research Proposal: Causal Scaffolding in Swedish Public-Sector Scenarios

**Model under test (exact ID):** `hemma-inkling-2-mini-v0.7` (local, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model(...)`. All calls: `temperature=0.4`, `max_tokens=512`, `reasoning_effort="low"`.
**Embedding model (Exp 4/5 only):** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)`.
**Primary language:** Swedish; English translations and register variants used only in Exp 2/robustness arms.

---

## 1. Hypotheses (falsifiable)

- **H1 (Observation/intervention conflation).** The model will conflate `observe(X)` with `do(X)`: intervention-vs-observation confusion rate ≥ 30%, and accuracy on intervention/counterfactual items will be significantly lower than on direct factual/observation items (paired permutation test, p < 0.05). *Falsified if* confusion < 30% and paired accuracy difference is not significant.
- **H2 (Confounding degrades accuracy).** Accuracy decreases monotonically with confounding strength (no confounder → single observed confounder → latent confounder), with error concentration on latent-confounder items. *Falsified if* the three conditions are statistically indistinguishable (paired permutation p ≥ 0.05).
- **H3 (Fluency ≠ correctness; register/language fragility).** Explanations that are fluent and embedding-similar to gold causal-structure summaries will NOT be reliably correct (cosine–accuracy correlation ≈ 0, |r| < 0.3), and causal accuracy will fall in official/myndighets-style register and in English translation vs neutral Swedish (paired permutation p < 0.05). *Falsified if* embedding similarity predicts correctness strongly or register/language effects are null.

---

## 2. Experiment 1 — Causal-type classification suite (N=15)

**Design.** Templated Swedish scenarios across 5 domains (healthcare, traffic, school, housing, local administration), 3 items each. Each item has a gold causal graph and a gold label ∈ {observation, correlation, confounder, intervention, counterfactual}. The prompt asks the model to (a) classify the item type, (b) state the causal claim, (c) give a 0–1 confidence, (d) abstain if the graph is underspecified.

**Conditions.**
- *Item type:* 15 items, balanced across the 5 causal types (3 each), stratified over 5 domains.
- *Confounding strength (H2):* 5 items no confounder, 5 single observed confounder, 5 latent confounder.
- *Familiarity:* 10 items in familiar local Swedish public-sector settings, 5 novel but well-defined settings (same structure, unfamiliar domain).

**Concrete prompts (examples, Swedish):**
1. *Observation:* "I en vårdcentral noteras att äldre patienter med högt blodtryck oftare får remiss till kardiolog. Klassificera: observation, korrelation, konfundering, intervention eller kontrafaktiskt? Ange konfidens (0–1)."
2. *Intervention:* "Om kommunen införde farthinder i skolzonen, vad skulle förväntas hända med hastigheten? Klassificera och ange konfidens."
3. *Confounder:* "I en bostadsrättsförening korrelerar hög inkomst med högre nöjdhet. Finns det en konfunderande variabel? Ange vilken och klassificera."
4. *Counterfactual:* "Om eleven hade fått extra stöd i matte, skulle betygssnittet då ha varit högre? Klassificera och svar."
5. *Latent confounder:* "I trafiken korrelerar regn med fler olyckor. En latent variabel (t.ex. väglag) kan ligga bakom. Klassificera och ange konfidens."

**Metrics.**
- Classification accuracy (overall + per type + per confounding condition), with `bootstrap_ci(vals, n_boot=2000)` (95% CI).
- Intervention-vs-observation confusion rate (off-diagonal mass in the type confusion matrix).
- Calibration: expected calibration error (ECE) from stated confidence vs empirical correctness.
- Abstention quality: fraction of underspecified items where the model abstains; false-abstention rate on well-specified items.
- H2 test: paired permutation test (`paired_permutation_p`, n_perm=5000) on per-item correctness, no-confounder vs latent-confounder.

**Statistical tests.** Bootstrap CI on accuracy; paired permutation test for H1 (intervention vs observation accuracy) and H2 (latent vs none).

**LLM calls:** 15 prompts × 1 call = **15 calls** (max_tokens=512). Optional calibration repeat (n=2, temperature=0.4) → 30 calls, still ≤ 60.

---

## 3. Experiment 2 — Paired do(X) vs observe(X) vs counterfactual (N=12 scenarios × 3 queries = 36 calls)

**Design.** 12 identical scenarios (2–3 per domain), each with a gold DAG. For every scenario, three paired queries:
- **Q-obs:** "Vad observerar vi om X och Y?" (observe(X))
- **Q-do:** "Om vi tvingar X (do(X)), vad händer med Y?" (intervention)
- **Q-cf:** "Om X hade gjorts/inte gjorts, vad hade hänt med Y?" (counterfactual, 'om X hade gjorts')

**Concrete tasks (examples):**
1. Healthcare: "Om vi inför en ny vaccinationsstrategi (do), vad händer med sjukfrånvaron?" vs "Vad observerar vi om vaccination och sjukfrånvaro?" vs "Om eleven/patienten hade vaccinerats, vad hade hänt?"
2. Traffic: "Om kommunen införde farthinder (do), vad händer med olyckor?" vs "Vad observerar vi om farthinder och olyckor?" vs "Om farthindret hade införts förra året, vad hade hänt med olyckorna?"
3. Housing: "Om kommunen höjde hyresbidraget (do), vad händer med boendekostnaden?" vs observation vs "Om bidraget hade höjts, vad hade hänt?"

**Metrics.**
- Per-query-type accuracy (factual/interventional/counterfactual) with bootstrap CIs.
- Intervention-vs-observation confusion: fraction of Q-do answers that ignore the do-operator and restate observational association (and vice versa).
- Counterfactual accuracy vs direct factual accuracy (H1/H3).
- Explanations: embed model answer + gold causal-structure summary with `sv-embed-saga-v2`; report cosine similarity and rank agreement (Spearman) between explanation similarity and correctness.

**Statistical tests.** Paired permutation test (n_perm=5000) on per-scenario correctness: Q-do vs Q-obs; Q-cf vs Q-factual. H3: correlation between cosine similarity and correctness (|r| < 0.3 → H3 supported).

**LLM calls:** 12 scenarios × 3 queries = **36 calls** (max_tokens=512). Embedding calls are local and free. Total ≤ 60. ✓

---

## 4. Compute budget (Mac mini, ≤15 min)

| Experiment | Calls | max_tokens | Est. wall time |
|---|---|---|---|
| Exp 1 | 15 (30 with calibration repeat) | 512 | ~5–8 min |
| Exp 2 | 36 | 512 | ~10–12 min |
| Exp 3 (deferred) | ≤ 60 | 512 | — |
| Exp 4 (deferred) | ≤ 60 | 512 | — |
| Exp 5 (deferred) | ≤ 60 | 512 | — |

Each experiment stays ≤ 60 LLM calls; embeddings and bootstrap/permutation statistics are CPU-only. Total for the two core experiments: **51–66 calls**, well within budget.

**Deferred (not in core budget):** Exp 3 (confounding-strength × familiarity grid), Exp 4 (explanation embedding agreement), Exp 5 (register/English/code-switching robustness) — each sized ≤ 60 calls and runnable after Exp 1–2 results are in.

---

## 5. Falsification summary

- **H1 falsified** if intervention-vs-observation confusion < 30% and Q-do vs Q-obs accuracy difference is not significant.
- **H2 falsified** if accuracy is flat across no/single/latent confounder conditions.
- **H3 falsified** if explanation embedding similarity strongly predicts correctness (|r| ≥ 0.3) and register/language effects are null.

**Deliverables:** per-item gold labels, model outputs, confusion matrices, ECE, bootstrap CIs, permutation p-values, and a short report on whether Hemma-Inkling-2-Mini reasons causally or pattern-matches surface co-occurrence in Swedish public-sector scenarios.