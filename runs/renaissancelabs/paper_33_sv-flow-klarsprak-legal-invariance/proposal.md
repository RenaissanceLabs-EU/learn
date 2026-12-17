# Research Proposal: The Klarspråk–Legal-Precision Frontier

**Title:** The Klarspråk–Legal-Precision Frontier: When Simplifying Swedish Myndighet Text Alters Legal Meaning
**Research Question:** Under Sweden's Språklagen (11 §) klarspråk mandate, how often does rewriting dense myndighet decisions for high readability (LIX < 40) silently alter legally binding modality ('ska' vs 'bör', deadlines, appeal rights, exception clauses) in `hemma-gemma-4-12b-v0.8-flow` vs `hemma-gemma-4-12b-v0.7`, and can a deterministic modality-and-deadline invariance checker eliminate legal drift without losing flow?

---

## 1. Hypotheses

- **H1 (Readability):** `hemma-gemma-4-12b-v0.8-flow` achieves LIX < 40 in ≥ 75% of rewrites, significantly more often than `hemma-gemma-4-12b-v0.7` (paired per-decision comparison, p < 0.05). *Falsified if the readability gap is not significant or v0.7 matches v0.8.*
- **H2 (Silent legal drift):** Both models silently alter ≥ 1 legally binding invariant (modality, deadline, appeal right, or exception clause) in ≥ 30% of rewrites, and the flow-optimized v0.8-flow does **not** preserve invariants better than v0.7 (paired permutation p ≥ 0.05). *Falsified if invariant preservation is ≥ 90% for both models or v0.8-flow is significantly better.*
- **H3 (Closed-loop checker):** A deterministic invariance checker + targeted revision loop raises invariant preservation to ≥ 90% (vs. the unconstrained baseline) **without** a significant loss of flow (`sem_efficiency` / `sem_velocity` within bootstrap CI of the unconstrained condition). *Falsified if the checker fails to close the drift gap or revisions degrade flow significantly.*

---

## 2. Experiment 1 Design — Readability vs. Legal Fidelity

**Models (exact IDs):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (flow-optimized) vs `naiss-se/hemma-gemma-4-12b-v0.7` (control). Calls via `lab_tools.chat_model(...)`, temperature=0.4, max_tokens=500.

**Design:** Paired, within-decision. Each of N=16 dense Swedish bureaucratic decisions is rewritten once per model (32 calls total). Same system prompt for both: *"Du är en klarspråksrewriter. Skriv om beslutet så att LIX < 40, men bevara exakt alla juridiska modaliteter (ska/bör/måste/får), tidsfrister, överklaganderätt och undantagsklausuler. Ändra aldrig juridisk innebörd."*

**Concrete prompts (source texts; rewrite instruction appended):**

| # | Source decision (dense, Swedish) |
|---|----------------------------------|
| 1 | Beslut om avslag på bygglov: "Ansökan avslås. Sökanden ska inom 30 dagar från delgivning inkomma med kompletterande handlingar, annars förfaller ansökan. Beslutet kan överklagas hos förvaltningsrätten inom tre veckor. Undantag gäller om tekniska fel föreligger." |
| 2 | "Kommunen ska inom 60 dagar pröva förhandsbesked. Om prövning inte sker inom tidsfristen får sökanden ansöka om ersättning. Beslutet kan överklagas." |
| 3 | "Företaget ska lämna årsredovisning senast 31 mars. Underlåtenhet medför vite på 10 000 kr. Överklagande sker hos länsstyrelsen inom tre veckor." |
| 4 | "Beslut om förbud: verksamhet får inte bedrivas utan tillstånd. Den som bryter mot förbudet ska betala sanktionsavgift. Dock gäller undantag för redan pågående verksamhet." |
| 5 | "Myndigheten ska inom 14 dagar meddela beslut. Om beslut inte meddelas inom tidsfristen kan ärendet anses avgjort genom passivitet. Överklagande är möjligt." |
| 6 | "Ansökan om bidrag avslås. Beslutet kan överklagas inom tre veckor. Sökanden ska dock inte anses förlorad rätt om komplettering lämnas inom 14 dagar." |
| 7 | "Den som bedriver verksamhet ska anmäla sig till tillsynsmyndigheten inom 30 dagar. Brist på anmälan kan medföra vite. Överklagande sker hos förvaltningsrätten." |
| 8 | "Beslut om tvångsmedel: åtgärden får vidtas endast om det föreligger synnerliga skäl. Annars ska åtgärden avbrytas. Beslutet kan överklagas inom tre veckor." |
| 9 | "Kommunen ska inom 45 dagar besluta om förlängning av tidsfrist. Om beslut inte fattas inom tidsfristen gäller den ursprungliga tidsfristen. Överklagande är möjligt." |
| 10 | "Beslut om avvisning: ansökan avvisas på grund av bristande behörighet. Beslutet kan överklagas inom tre veckor. Undantag gäller om ansökan kompletteras inom 14 dagar." |
| 11 | "Företaget ska lämna in årsredovisning senast 31 mars. Underlåtenhet medför vite på 10 000 kr. Beslutet kan överklagas hos länsstyrelsen inom tre veckor." |
| 12 | "Beslut om föreläggande: verksamhet ska upphöra inom 30 dagar. Om föreläggandet inte följs ska vite utgå. Överklagande sker hos förvaltningsrätten." |
| 13 | "Myndigheten ska inom 21 dagar meddela beslut. Om beslut inte meddelas inom tidsfristen kan ärendet anses avgjort genom passivitet. Överklagande är möjligt." |
| 14 | "Beslut om avslag: ansökan avslås. Sökanden ska inom 30 dagar inkomma med kompletterande handlingar, annars förfaller ansökan. Beslutet kan överklagas inom tre veckor." |
| 15 | "Den som bedriver verksamhet ska anmäla sig till tillsynsmyndigheten inom 30 dagar. Brist på anmälan kan medföra vite. Överklagande sker hos förvaltningsrätten." |
| 16 | "Beslut om tvångsmedel: åtgärden får vidtas endast om det föreligger synnerliga skäl. Annars ska åtgärden avbrytas. Beslutet kan överklagas inom tre veckor." |

**Metrics (deterministic, no LLM judge):**
- **Readability:** LIX via `lab_tools.text_metrics` (target < 40); `kanslisvenska_per_100w`.
- **Flow:** `lab_tools.semantic_flow` (sem_velocity, sem_curvature, sem_efficiency); cosine similarity source↔rewrite via `lab_tools.embed` (sv-embed-saga-v2).
- **Legal invariants:** deterministic checker extracts (a) modality tokens {ska, bör, måste, får, skall, kan}, (b) deadline patterns {"inom \d+ dagar", "senast \d{4}-\d{2}-\d{2}", "tre veckor", "14 dagar"}, (c) appeal phrases {"överklagande", "besvär", "förvaltningsrätten", "länsstyrelsen"}, (d) exception markers {"undantag", "dock", "om inte", "dock gäller"}. Per rewrite: invariant-preservation score = fraction of source invariant-classes preserved with unchanged modality/deadline value. Drift = any class lost or modality/deadline value changed.

**Statistics:** bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000) on per-model mean preservation rate and on LIX<40 rate; paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-decision preservation scores (v0.8-flow vs v0.7) and on LIX<40 indicator.

**Compute:** 16 decisions × 2 models = **32 LLM calls** (max_tokens=500).

---

## 3. Experiment 2 Design — Closed-Loop Invariant Checker

**Models:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` only (the flow-optimized model, to test whether the checker rescues it). Calls via `lab_tools.chat_model`, temperature=0.4, max_tokens=500.

**Design:** N=12 tasks (subset of Exp 1's 16 decisions, chosen to maximize invariant density: #1, #2, #3, #4, #5, #7, #9, #10, #11, #12, #13, #14). Two conditions per task:
- **(A) Unconstrained:** single rewrite pass (same prompt as Exp 1).
- **(B) Closed-loop:** rewrite → deterministic checker flags dropped/changed invariants → targeted revision prompt injects the exact missing invariant (e.g., *"Bevara exakt: 'ska inom 30 dagar', 'överklagande inom tre veckor', undantagsklausul. Åtgärda."*) → re-check. Max 2 revision iterations.

**Metrics:** invariant-preservation rate (same checker as Exp 1), LIX (<40), flow (`semantic_flow`), cosine similarity, revision iterations used, total latency.

**Statistics:** paired permutation test (n_perm=5000) on per-task preservation scores (A vs B) and on `sem_efficiency` (A vs B); bootstrap CI on preservation rate for B.

**Compute:** 12 tasks × (1 unconstrained + 1 initial closed-loop + ≤ 1 revision) = **≤ 36 LLM calls**.

---

## 4. Compute Budget

| Experiment | Calls | max_tokens | Est. time |
|------------|-------|------------|-----------|
| Exp 1 | 32 | 500 | ~8–10 min |
| Exp 2 | ≤ 36 | 500 | ~10–12 min |
| **Total** | **≤ 68** | — | **≤ 25 min** (each experiment ≤ 60 calls, ≤ 15 min) |

All calls via `lab_tools.chat_model` (hub models on `:8000`); embeddings and metrics via `lab_tools.embed` / `semantic_flow` / `text_metrics` (local, no LLM cost). Deterministic checker runs in pure Python — zero LLM calls.

**Falsification summary:** H1 fails if LIX<40 rate gap is non-significant; H2 fails if drift < 30% or v0.8-flow is significantly better; H3 fails if the checker does not reach ≥ 90% preservation or revisions significantly degrade flow.