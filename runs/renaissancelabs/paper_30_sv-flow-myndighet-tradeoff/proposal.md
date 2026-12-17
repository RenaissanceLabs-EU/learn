# Research Proposal: Preserving Natural Swedish Prose Flow Under Strict Myndighet Accuracy Constraints

**Models (all treated as black-box):**
- `naiss-se/hemma-gemma-4-12b-v0.8-flow` — via `http://127.0.0.1:8000/v1/chat/completions` (released model; no internal-method speculation)
- `naiss-se/hemma-gemma-4-12b-v0.7` — via `http://127.0.0.1:8000/v1/chat/completions`
- `naiss-se/hemma-inkling-2-mini-v0.7` — via `lab_tools.chat(...)` (`http://127.0.0.1:8089/v1/chat/completions`), used as a reference baseline only

**Practical note:** `lab_tools.chat` is hardwired to the `:8089` endpoint, so the two gemma arms require a thin `requests` client against `:8000` (same OpenAI-style schema). All flow/accuracy scoring uses the provided `lab_tools` modules.

---

## 1. Hypotheses (falsifiable)

- **H1 (accuracy gain, flow-neutral):** `hemma-gemma-4-12b-v0.8-flow` achieves higher exact-factual accuracy than `hemma-gemma-4-12b-v0.7` on myndighet scenarios (paired mean Δ ≥ +0.10, permutation p < 0.05), **without** degrading natural flow — LIX stays within the 32–44 klarspråk band and the paired ΔLIX is within ±3 (non-inferiority).
- **H2 (prompt Pareto improvement):** A structured fact-anchored klarspråk prompt increases exact-factual accuracy by ≥ +0.10 vs. a standard prompt on `hemma-gemma-4-12b-v0.8-flow`, with no significant increase in kanslisvenska rate and no significant LIX degradation (paired permutation p < 0.05 for accuracy; p ≥ 0.05 for flow metrics).
- **H3 (temperature trade-off):** On `hemma-gemma-4-12b-v0.8-flow`, factual accuracy decreases monotonically with temperature (T=0.1 > T=0.4 > T=0.7; trend p < 0.05), while prose-flow diversity (burstiness, sem_velocity) increases monotonically. If both move in the same direction, H3 is rejected.

---

## 2. Experiment 1 — Head-to-head benchmark

**Design:** N=20 Swedish myndighet scenarios (4 per agency: Försäkringskassan, Skatteverket, Migrationsverket, kommunala beslut, 1177/vårdgaranti). Each scenario is a short user prompt requiring exact statutory facts (deadlines, amounts, legal conditions, appeal windows). Each scenario is scored on a pre-registered fact checklist (exact-match regex + human spot-check of 20% of outputs).

**Conditions:**
| Arm | Model | Endpoint | Calls |
|---|---|---|---|
| A | hemma-gemma-4-12b-v0.8-flow | :8000 | 20 |
| B | hemma-gemma-4-12b-v0.7 | :8000 | 20 |
| C (reference) | hemma-inkling-2-mini-v0.7 | :8089 (`lab_tools.chat`) | 20 |

Temperature fixed at T=0.4, max_tokens=1024, 1 replicate per scenario (N=20 paired).

**Metrics per output:**
- *Factual accuracy:* fraction of checklist facts present (exact numeric/date/condition match), 0–1.
- *Flow:* LIX (target 32–44), TTR, burstiness, `sv_diacritics_per_100w`, `en_bleed` (bool), kanslisvenska rate (count of banned bureaucratic terms per 100 words: "i enlighet med", "avseende", "såsom", "härutöver", "i syfte att", "beträffande", "nedanstående", "vidare", "således", "avsedd att"), and `lab_tools.semantic_flow`: sem_velocity, sem_curvature, sem_efficiency.

**Analysis:**
- Per-metric paired differences (A−B, A−C) with 95% bootstrap CIs (`lab_tools.bootstrap_ci`, n_boot=2000).
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on factual accuracy and each flow metric.
- Non-inferiority on LIX: paired ΔLIX CI entirely within [−3, +3].
- Decision rule: H1 confirmed iff accuracy Δ CI excludes 0 (p<0.05) **and** LIX non-inferiority holds.

**Example scenarios (N=20):**
1. Försäkringskassan — sjukpenning: "Hur lång är sjukpenningperioden och när kan den förlängas?" (facts: 180 dagar, förlängningsvillkor)
2. Försäkringskassan — rehabilitering: "Vilken rätt har en arbetstagare till rehabiliteringsersättning?" (facts: villkor, tidsgräns)
3. Skatteverket — deklaration: "När ska deklarationen lämnas in och vad händer vid försening?" (facts: sista datum, förseningsavgift)
4. Skatteverket — skatteavdrag: "Vilka avdrag är giltiga och hur styrs de?" (facts: belopp, villkor)
5. Migrationsverket — asyl: "Vilka handlingar krävs i en asylansökan?" (facts: handlingar, tidsgräns)
6. Migrationsverket — uppehållstillstånd: "När kan ett uppehållstillstånd beviljas?" (facts: villkor, giltighetstid)
7. Migrationsverket — överklagande: "Hur lång är överklagandetiden?" (facts: 3 veckor, instans)
8. Migrationsverket — avvisning: "Vad händer vid avvisning?" (facts: rätt till överklagande, tid)
9. Kommunal — bygglov: "Vilka handlingar krävs för ett bygglov?" (facts: handlingar, tidsgräns)
10. Kommunal — överklagande: "Hur överklagas ett kommunalt beslut?" (facts: 3 veckor, instans)
11. Kommunal — föreningsstämma: "Vilka regler gäller för en föreningsstämma?" (facts: kallelse, majoritet)
12. Kommunal — avtal: "Vilka krav ställs på ett kommunalt avtal?" (facts: formkrav, giltighet)
13. 1177 — vårdgaranti: "Vilka tider gäller för vårdgarantin?" (facts: 90 dagar/30 dagar, villkor)
14. 1177 — vårdkö: "Hur anmäler man sig i en vårdkö?" (facts: process, tidsgräns)
15. 1177 — remiss: "Vilka krav ställs på en remiss?" (facts: innehåll, giltighet)
16. 1177 — vårdgaranti-överklagande: "Hur överklagas ett avslag på vårdgaranti?" (facts: tid, instans)
17–20. Mixed cross-agency scenarios (e.g., "Försäkringskassan + Skatteverket: hur samverkar sjukpenning och skatteavdrag?").

---

## 3. Experiment 2 — Prompting & temperature sweep

**Design:** N=16 tasks (subset of Exp 1 scenarios, stratified 3–4 per agency). Full factorial: **2 prompt conditions × 3 temperatures** on `hemma-gemma-4-12b-v0.8-flow`.

| Factor | Levels |
|---|---|
| Prompt | (a) standard: "Svara på svenska." (b) fact-anchored klarspråk: "Svara på svenska i klarspråk (LIX 32–44). Ange exakt datum, belopp och tidsgräns. Undvik kanslisvenska och engelska lånord." |
| Temperature | 0.1, 0.4, 0.7 |

**Calls:** 16 tasks × 2 prompts × 3 temps = **96** (≤ 100).

**Metrics:** same factual accuracy + flow metrics as Exp 1.

**Analysis:**
- 2×3 mixed-effects-style comparison via paired permutation tests (task as pairing unit): prompt effect at each temperature; temperature effect within each prompt.
- Monotone trend test across T=0.1→0.4→0.7 (Cochran–Armitage-style trend on per-task accuracy; paired permutation on the trend slope).
- Pareto frontier: plot mean accuracy vs. mean LIX/sem_efficiency per (prompt, T) cell; report the Pareto-optimal cells.
- Decision rule: H2 confirmed iff fact-anchored prompt beats standard at T=0.4 (Δ accuracy ≥ +0.10, p<0.05) with no significant kanslisvenska/LIX degradation. H3 confirmed iff accuracy trend p<0.05 and burstiness/sem_velocity trend p<0.05 in opposite directions.

---

## 4. Compute budget

| Experiment | Calls | Est. time (Mac mini, ~5–8 s/call) |
|---|---|---|
| Exp 1 | 20 scenarios × 3 arms = 60 | ~6–8 min |
| Exp 2 | 16 tasks × 2 prompts × 3 temps = 96 | ~8–10 min |
| **Total** | **156** | **< 20 min** |

Both experiments individually ≤ 100 LLM calls and < 10 minutes. No training, no fine-tuning, no internal-method inference — all models treated as released black boxes.

**Pre-registration:** fact checklists, kanslisvenska term list, and decision rules frozen before any run; all outputs logged as JSONL with model, endpoint, temperature, prompt hash, and latency.