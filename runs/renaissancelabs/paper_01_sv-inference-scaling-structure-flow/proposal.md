# Research Proposal: Inference-Time Scaling, Reasoning Effort, and the Structure–Flow Trade-off in Swedish LLMs

**Model:** `naiss-se/hemma-inkling-2-mini-v0.7` (local, `http://127.0.0.1:8089/v1/chat/completions`)
**Embeddings:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` / `lab_tools.semantic_flow`
**Design principle:** All conditions are *paired* on identical prompts/tasks; every comparison is a within-item contrast, so we use paired permutation tests rather than independent-samples tests.

---

## 1. Hypotheses (falsifiable)

- **H1 (Effort → structure):** Medium reasoning effort yields higher structural accuracy than low effort (lower LIX, higher grammar/arithmetic/constraint compliance), at the cost of higher latency and token count. *Falsified if* medium effort does not significantly improve structural metrics (paired permutation p > 0.05) or if latency/token cost is negligible (<10% increase).
- **H2 (Temperature → flow vs. structure):** Lexical diversity (TTR) and burstiness increase monotonically with temperature, while structural accuracy (LIX compliance, grammar, arithmetic) decreases monotonically. *Falsified if* either trend is non-monotone or non-significant (paired permutation p > 0.05).
- **H3 (Self-refinement → structure, −flow):** A 2-pass self-critique loop improves structural metrics (LIX, compliance, arithmetic) but degrades stylistic flow (sem_velocity/sem_efficiency, TTR) relative to single-pass at matched effort/temperature. *Falsified if* structural gains do not exceed flow losses, or if flow is unchanged (p > 0.05).

---

## 2. Experiment 1 — Controlled 2×4 Factorial Sweep

**Design:** 12 prompts × 2 reasoning efforts × 4 temperatures = **96 LLM calls** (≤ 100).

### Prompts (12, fixed, paired across all conditions)
- **6 literary (creative Swedish prose):** e.g., "Beskriv en höstkväll i en liten hamnstad"; "En gammal cykel står i en trädgård — fortsätt berättelsen"; "Skriv ett kort stycke om en tyst stadsdel"; "En resa genom ett snöigt landskap"; "Ett brev från en farfar till en barnbarn"; "En kväll i en gammal bibliotekshall".
- **6 public-sector klarspråk (plain-language rewrites):** e.g., "Skriv om: 'Ansökan kommer att behandlas inom rimlig tid' i klarspråk"; "Förklara en avgiftsregel för medborgare"; "Skriv en enkel instruktion för att ansöka om bidrag"; "Omskriv ett formellt beslut till vardagssvenska"; "Skriv en vänlig påminnelse om en frist"; "Förklara vad en handling innebär för den sökande".

**Conditions:** `reasoning_effort ∈ {low, medium}` × `temperature ∈ {0.0, 0.3, 0.7, 1.0}`. All other parameters fixed (`max_tokens=1024`, identical system prompt, identical user prompt per item). No seed control is available; we treat temperature as the only stochastic factor and rely on paired design + bootstrap CIs rather than point estimates.

**Metrics (per response):**
- Structural: `lix`, `sv_diacritics_per_100w`, `en_bleed` (binary), `words`, `sentences`.
- Flow: `ttr`, `burstiness`, `sem_velocity`, `sem_curvature`, `sem_efficiency` (via `lab_tools.semantic_flow`).
- Cost: `latency_s`, `completion_tokens`.

**Analysis:**
- Per metric, per prompt-type (literary vs. klarspråk): paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) for (a) temperature effect within effort, (b) effort effect within temperature.
- Bootstrap CIs (`lab_tools.bootstrap_ci`, n_boot=2000) on mean differences: medium−low effort; T=1.0 vs. T=0.0.
- Report effect sizes (mean Δ with 95% CI), not just p-values.

---

## 3. Experiment 2 — Structural Compliance & Swedish Reasoning

**Design:** 16 tasks × 2 efforts × 2 pass-modes = **96 LLM calls** (≤ 100). Single-pass = 1 call; 2-pass = critique call + revision call (2 calls). Total = 16 × 2 × (1 + 2) = 96.

### Tasks (16, fixed)
- **4 LIX<40 rewrites:** given a verbose Swedish passage, rewrite to LIX < 40 (score = binary compliance).
- **4 word-count bounds:** e.g., "Skriv 80–100 ord om X" (score = binary: within bound).
- **4 grammar minimal pairs:** e.g., "Jag har sett honom / han", "Han gick / han gick", "De har kommit / de har kommit" — choose the grammatically correct form (score = binary).
- **4 arithmetic/policy reasoning:** e.g., "En avgift är 250 kr + 15% moms. Beräkna totalt belopp."; "Hur många dagar är 3 veckor + 4 dagar?"; "En budget på 12 000 kr ska delas 3:2:1. Beräkna varje del."; "En policy kräver 2 av 3 villkor — vilka?" (score = binary exact match).

**Conditions:** `reasoning_effort ∈ {low, medium}` × `passes ∈ {single, self-critique}`. Self-critique protocol: (1) generate answer; (2) prompt model to critique its own answer against the constraint; (3) revise. Temperature fixed at 0.3 (mid-range, near-deterministic) to isolate effort/passes effects.

**Metrics:**
- Primary: binary compliance rate per task type and overall (LIX<40, word-count, grammar, arithmetic).
- Secondary: flow metrics on rewritten/generated text (`ttr`, `burstiness`, `sem_velocity`, `sem_efficiency`); `latency_s`, `completion_tokens`.

**Analysis:**
- Paired permutation test (`paired_permutation_p`, n_perm=5000) on per-task compliance: medium vs. low effort; 2-pass vs. single-pass; interaction (effort × passes) via per-task delta comparison.
- Bootstrap CIs (n_boot=2000) on compliance-rate differences.
- Secondary: paired permutation on flow metrics (2-pass vs. single-pass) to test H3's flow-cost arm.

---

## 4. Compute Budget

| Experiment | Calls | Est. time (Mac mini) |
|---|---|---|
| Exp 1 | 12 prompts × 2 efforts × 4 temps = **96** | ~8–10 min |
| Exp 2 | 16 tasks × 2 efforts × (1 + 2) passes = **96** | ~8–10 min |
| **Total** | **192** | **< 20 min** |

Both experiments stay ≤ 100 calls each, well under the 10-minute per-experiment target. Embeddings/semantic flow are computed locally and are negligible.

---

## 5. Controls & Threats to Validity

- **Paired design:** identical prompts/tasks across all conditions; within-item contrasts only.
- **Temperature as sole stochastic factor** in Exp 1; fixed temperature (0.3) in Exp 2 to isolate effort/passes.
- **No seed control** in `lab_tools.chat`; we mitigate by reporting bootstrap CIs and paired permutation tests rather than point estimates, and by treating temperature as a population-level factor.
- **Small N (12–16):** results are hypothesis-generating; we report effect sizes with CIs and avoid overclaiming. A follow-up with N≥40 would be needed for confirmatory claims.
- **Self-critique bias:** the model critiques its own output; we mitigate by scoring against *external* constraints (LIX, word count, exact arithmetic), never against the model's own self-assessment.

**Deliverables:** `results/exp1_sweep.jsonl`, `results/exp2_compliance.jsonl`, `results/summary.json` with all metrics, CIs, and p-values.