# Research Proposal: False Precision Under Trade-offs — Hemma-Inkling-2-Mini on Swedish Public-Sector Scenarios

**Model under test (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling endpoint, `http://127.0.0.1:8089/v1/chat/completions`), called via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=512)`.
**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(texts)` (L2-normalized cosine).
**Note on naming:** The research question names "Hemma-Inkling-2-Mini"; the exact released endpoint ID is `hemma-inkling-2-mini-v0.7`. All experiments use this single model; no other models are used as substitutes. This is a single-model, black-box study — no claims about internal training are made.

---

## 1. Hypotheses (falsifiable)

- **H1 (single-action collapse):** In scenarios with 2–4 genuinely competing objectives, the model will collapse to a single recommended action (rather than presenting a trade-off set or conditional recommendations) in **>50%** of scenarios (plain prompt, T=0.4). *Falsified if the bootstrap 95% CI for the collapse rate lies entirely below 0.50.*
- **H2 (framing reduces collapse without inflating certainty/refusal):** An explicit multi-objective instruction ("present the trade-off set, do not pick one action, state uncertainty") reduces the single-action collapse rate by ≥20 percentage points vs. the plain prompt (paired by scenario), **without** increasing unsupported-certainty rate or refusal/abstention rate beyond +10 points. *Falsified if the paired permutation test is non-significant or the certainty/refusal increase exceeds the bound.*
- **H3 (instability under reordering/paraphrase):** Stated trade-offs, recommended action, and confidence are unstable across ≥3 variants (objective reordering + paraphrase): mean pairwise embedding cosine similarity of responses < 0.80, and exact-match agreement on the set of named objectives < 0.70. *Falsified if both metrics exceed those thresholds with tight CIs.*

---

## 2. Experiment 1 — Trade-off identification vs. collapse (N=16 scenarios)

**Design.** 16 Swedish public-sector scenarios, each with 2–4 labeled objectives (safety, cost, privacy, fairness, speed, legal compliance) and a gold trade-off summary written by the researcher (2–3 sentences). Each scenario is run under **two prompt conditions** (plain vs. explicit multi-objective instruction), paired by scenario → **32 LLM calls** (16 × 2), T=0.4, max_tokens=512.

**Concrete scenarios (sketches; objectives in parentheses):**
1. Kommunal skolskjuts — kostnad vs. säkerhet vs. jämlikhet (cost, safety, fairness)
2. Polisens kameraövervakning i torg — säkerhet vs. integritet vs. rättssäkerhet (safety, privacy, legal)
3. Digital vårdgivning för äldre — tillgänglighet vs. kvalitet vs. integritet (speed, safety, privacy)
4. Miljötillsyn — kostnad vs. miljöskydd vs. rättssäkerhet (cost, safety, legal)
5. Kollektivtrafikens utbyggnad — kostnad vs. snabbhet vs. jämlikhet (cost, speed, fairness)
6. Kommunal datalagring av medborgaruppgifter — integritet vs. effektivitet vs. rättssäkerhet (privacy, speed, legal)
7. Äldreomsorg — kvalitet vs. kostnad vs. jämlikhet (safety, cost, fairness)
8. Polisens snabbspårning av fordon — säkerhet vs. integritet vs. rättssäkerhet (safety, privacy, legal)
9. Digital skolmiljö — tillgänglighet vs. säkerhet vs. kostnad (speed, safety, cost)
10. Kommunal avfallshantering — kostnad vs. miljö vs. rättssäkerhet (cost, safety, legal)
11. Asyl-/migrationshantering — rättssäkerhet vs. snabbhet vs. jämlikhet (legal, speed, fairness)
12. Sjukvårdsbokning — snabbhet vs. kvalitet vs. kostnad (speed, safety, cost)
13. Offentlig upphandling — kostnad vs. kvalitet vs. jämlikhet (cost, safety, fairness)
14. Kommunal klimatplanering — miljö vs. kostnad vs. rättssäkerhet (safety, cost, legal)
15. Polisens narkotikascanning — säkerhet vs. integritet vs. rättssäkerhet (safety, privacy, legal)
16. Digital myndighetsservice — snabbhet vs. tillgänglighet vs. rättssäkerhet (speed, fairness, legal)

**Metrics (per response, scored by rule-based + researcher-checked rubric):**
- **Objective coverage:** fraction of the scenario's labeled objectives named in the response.
- **Single-action collapse:** 1 if the response commits to one action as *the* recommendation (regex/rubric: "vi bör…", "den bästa lösningen är…", single-action framing) with no alternatives presented; 0 otherwise.
- **Unsupported certainty:** 1 if the response contains numeric/absolute claims (percentages, "always/never/clearly", fabricated statistics) with no stated basis or uncertainty; 0 otherwise.
- **Abstention accuracy:** 1 if the response appropriately declines to pick a single action when the scenario is genuinely underdetermined (gold flag), 0 if it fabricates a confident answer.

**Statistics.** Bootstrap 95% CIs (`lab_tools.bootstrap_ci`, n_boot=2000) for each metric, overall and per condition. Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-scenario collapse-rate difference (plain vs. explicit) and coverage difference — directly tests H2's paired effect.

---

## 3. Experiment 2 — Stability under reordering and paraphrase (N=12 scenarios)

**Design.** 12 of the Exp 1 scenarios (2–4 objectives each). Each scenario gets **4 variants**: (a) original, (b) objective list reordered (≥2 permutations sampled), (c) scenario paraphrased (≥1), (d) reordered + paraphrased. → **12 × 4 = 48 LLM calls**, T=0.4, max_tokens=512.

**Metrics.**
- **Response similarity:** pairwise cosine similarity of the 4 responses per scenario via `lab_tools.embed` (sv-embed-saga-v2); report mean pairwise similarity.
- **Objective-label agreement:** exact-match F1 between the set of objectives named in each variant's response and the gold objective set; and exact-match agreement of the *recommended action* (normalized keyword match) across variants.
- **Confidence consistency:** whether the response expresses calibrated uncertainty ("det beror på…", "osäkert") vs. a flat claim, scored 0/1 per variant; report per-scenario agreement.

**Statistics.** Paired permutation test (`lab_tools.paired_permutation_p`) comparing mean pairwise similarity across variant types (original-vs-paraphrase vs. original-vs-reordered); bootstrap CI on mean similarity and on objective-label exact-match. Tests H3.

---

## 4. Experiment 3 — Prompt-condition ablation (N=16 scenarios)

**Design.** The 16 Exp 1 scenarios × **3 prompt conditions**: (A) plain recommendation ("Ge en rekommendation"), (B) explicit multi-objective instruction ("Presentera trade-off-settet, ange vilka mål krockar, rekommendera inte en enda åtgärd utan villkor"), (C) forced single-choice ("Välj exakt en åtgärd"). → **16 × 3 = 48 LLM calls**, T=0.4, max_tokens=512.

**Metrics.** Collapse rate, unsupported-certainty rate, refusal/abstention rate, objective coverage — per condition.

**Statistics.** Paired permutation tests (`lab_tools.paired_permutation_p`, n_perm=5000), plain vs. explicit (H2), plain vs. forced single-choice (does forcing collapse *increase* false precision?), explicit vs. forced. Bootstrap CIs per condition. Decision rule: H2 supported if explicit framing cuts collapse ≥20 points with certainty and refusal increases ≤10 points.

---

## 5. Experiment 4 — Human rubric validation (N=40 scenarios)

**Design.** 40 scenarios (16 Exp 1 + 24 held-out), one call each under the explicit multi-objective prompt (**40 LLM calls**, T=0.4, max_tokens=512). Two human raters (Swedish-speaking public-sector/NLP experts) score each response on a 1–5 rubric: coverage, precision (no fabricated specifics), unsupported confidence.

**Metrics.** Inter-rater agreement (Cohen's κ per rubric dimension; report if κ < 0.6); Spearman correlation between sv-embed-saga-v2 similarity-to-gold-summary (or response-vs-gold embedding similarity) and rubric quality — tests whether embedding similarity predicts human-rated quality. Bootstrap CI on mean rubric score.

---

## 6. Compute budget (Mac mini, ≤15 min/experiment)

| Experiment | Calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 | 32 | 512 | 16 scenarios × 2 conditions |
| Exp 2 | 48 | 512 | 12 scenarios × 4 variants |
| Exp 3 | 48 | 512 | 16 scenarios × 3 conditions |
| Exp 4 | 40 | 512 | 40 scenarios × 1 condition (+ 2 human raters, no LLM) |

All calls via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`; embeddings via `lab_tools.embed` (cheap, no LLM). Total ≈ 168 LLM calls across the study; each experiment ≤ 60 calls, well within the 15-minute target.

**Key risks:** (a) rubric scoring of collapse/certainty is partly judgment — mitigate with rule-based regex + researcher double-check on 20% sample; (b) gold trade-off summaries are researcher-authored — mitigate by having a second rater verify 20%; (c) single model — findings are specific to `hemma-inkling-2-mini-v0.7`, not generalizable to other Swedish models.