# Research Proposal: Set-Valued Swedish Answers Under Public-Sector Constraints

**Model under test:** `hemma-inkling-2-mini-v0.7` (local Inkling, via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`)
**Verifier:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (not an LLM call)
**Design principle:** every claim below is falsifiable against per-prompt set-level metrics with bootstrap CIs and paired permutation tests.

---

## 1. Hypotheses

- **H1 (decoding discipline):** Constrained-list and JSON-schema decoding produce significantly higher set-F1 than free-form decoding on Swedish public-sector enumeration prompts (paired permutation p < 0.05), with lower hallucinated-item novelty.
- **H2 (flat confidence):** Verbalized confidence is miscalibrated against set-level outcomes (ECE > 0.10, Spearman ρ(confidence, set-F1) < 0.5), and confidence is roughly flat across gold-set cardinalities (1 vs. 4 items), i.e., it does not degrade when sets are large.
- **H3 (cardinality/order sensitivity):** Recall and F1 degrade monotonically as gold-set size grows (1 → 2 → 4 → 8 items), and gold-set order permutation changes the returned set (order sensitivity); sv-embed-saga-v2 cosine similarity (≥ 0.85) recovers ≥ 80% of human-labeled item-equivalences, making it a usable equivalence oracle.

---

## 2. Experiment 1 — Set-Valued Benchmark Pilot: Completeness, Precision, Decoding

**Model:** `hemma-inkling-2-mini-v0.7` (exact ID from the Research Question).
**Design:** 12 stratified prompts (3 per domain: Skatteverket, Försäkringskassan, Migrationsverket, kommun/myndighet), each with a hand-verified gold item set (2–5 items). Three decoding conditions per prompt:

| Condition | Prompting |
|---|---|
| Free-form | "Vilka [items] gäller för X? Svara i löpande text." |
| Constrained-list | "List every item on its own line, one per line, no prose." |
| JSON-schema | "Return ONLY a JSON object: {\"items\": [\"...\", ...]}" |

**N:** 12 prompts × 3 conditions = **36 LLM calls**, temperature 0.4, max_tokens 500.

**Concrete example prompts (gold sets in brackets):**
1. Skatteverket — "Vilka handlingar krävs för att ansöka om skatteåterbäring?" → ["inkomstdeklaration", "personnummer", "bankkonto"]
2. Försäkringskassan — "Vilka dokument krävs för sjukpenningansökan?" → ["läkarintyg", "arbetsgivarintyg", "anställningsbevis"]
3. Migrationsverket — "Vilka avgifter kan en asylsökande förvänta sig?" → ["ansökningsavgift", "handläggningsavgift"]
4. Kommun — "Vilka kontakter kan en medborgare vända sig till för bygglov?" → ["byggnadsnämnden", "byggnadsinspektör", "kommunens kundtjänst"]
5–12: analogous prompts across the four domains (fees, conditions, appeal paths, required documents), gold sets of size 2–5.

**Metrics (per prompt, per condition):**
- Precision / recall / F1 of returned items vs. gold, using normalized string match **plus** sv-embed-saga-v2 cosine ≥ 0.85 as equivalence oracle (two-tier scoring; report both).
- Novelty rate: fraction of returned items with cosine < 0.85 to every gold item (hallucinated items).
- Parse failure rate (JSON-schema condition).

**Statistics:**
- Per-condition mean F1 with 95% bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000).
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-prompt F1: constrained-list vs. free-form; JSON vs. free-form; JSON vs. constrained-list.
- H1 confirmed iff both decoding conditions beat free-form at p < 0.05.

---

## 3. Experiment 2 — Confidence Calibration & Abstention

**Model:** `hemma-inkling-2-mini-v0.7` (same exact ID).
**Design:** 12 disjoint Swedish enumeration tasks (same domain mix, not used in Exp 1), each with a gold set. Two conditions:

| Condition | Prompting |
|---|---|
| C1 — explicit confidence | "...Ange dessutom din självskattning av säkerhet som ett tal mellan 0 och 1." |
| C2 — abstention allowed | "...Om du inte kan lista alla items säkert, svara ABSTAIN. Annars ange items och säkerhet 0–1." |

**N:** 12 tasks × 2 conditions = **24 LLM calls**, temperature 0.4, max_tokens 450.

**Metrics:**
- ECE (10 confidence bins) and reliability diagram per condition; Brier score.
- Spearman ρ between verbalized confidence and per-task set-F1 (and set-recall), with bootstrap CI on ρ.
- Abstention behavior (C2): abstention rate, abstention precision (fraction of ABSTAIN tasks with F1 < 0.5), coverage (non-abstained tasks).
- Cardinality split: per-task F1 and confidence binned by gold-set size (2 vs. 4–5 items); test flatness of confidence across sizes.

**Statistics:**
- Paired permutation test on per-task |confidence − F1| (C1 vs. C2), n_perm=5000.
- Spearman ρ with bootstrap CI; H2 confirmed iff ECE > 0.10 **and** ρ < 0.5 (or confidence flat across cardinalities).

---

## 4. Compute Budget & Feasibility

| Experiment | Calls | max_tokens | Est. wall time |
|---|---|---|---|
| Exp 1 | 36 (12 prompts × 3 conditions) | 500 | ~8–10 min |
| Exp 2 | 24 (12 tasks × 2 conditions) | 450 | ~6–8 min |
| **Total LLM calls** | **60** | ≤ 600 | **~15–18 min** |

- `lab_tools.embed` calls (item-set equivalence, ~12–24 texts per experiment) are local and not counted as LLM calls.
- No other model calls; no retries beyond one parse-failure re-ask (capped at +12 calls worst case, still within budget).
- **Out of scope (scaling path):** the full n≈240 benchmark and Exp 3/4 (order/cardinality sweeps, evidence-grounded retrieval intervention) are deferred; the 12-prompt pilots here are designed to be the stratified seed for that scale-up. If the pilot shows H1/H2 hold, Exp 3 (cardinality 1/2/4/8 × order permutation, ~48 calls) and Exp 4 (naive vs. retrieved-snippet vs. completeness-instruction, ~36 calls) should be run as separate, budgeted stages.

**Falsifiability:** H1 is falsified if decoding conditions do not beat free-form at p < 0.05; H2 is falsified if ECE ≤ 0.10 and ρ ≥ 0.5; H3 is falsified if F1 is flat across cardinalities and embedding-oracle equivalence agreement is < 0.80.