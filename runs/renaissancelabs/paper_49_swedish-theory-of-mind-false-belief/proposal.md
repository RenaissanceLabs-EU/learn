# Research Proposal: Theory of Mind in Swedish — Does `hemma-inkling-2-mini-v0.7` Attribute Beliefs, Intentions, and False Beliefs?

**Model under test:** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`), called via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=450–600, reasoning_effort="low")`.
**Supporting tools:** `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`) for semantic-drift analysis; `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`, `lab_tools.text_metrics` for analysis. No other models are used as the subject; no external models are queried.

---

## 1. Hypotheses

- **H1 (baseline ToM competence):** The model answers simple Swedish belief/desire/intention/false-belief vignettes significantly above chance (binary chance = 0.50; 3-option chance = 0.33). False-belief accuracy will be lower than simple-belief accuracy.
- **H2 (depth/counterfactual degradation):** Accuracy decreases monotonically with mental-state nesting depth (1st-order → 2nd-order) and under counterfactual framing ("If X believed Y, what would X try to do?"). Errors will be systematic (e.g., consistently reporting the false belief as true, or ignoring the counterfactual premise).
- **H3 (robustness):** Accuracy drops under informal/dialect-adjacent register shift and under paraphrase, and per-vignette prediction consistency across samples/paraphrases is low, with instability correlated with semantic drift of the model's own responses (low pairwise cosine similarity among repeated samples).

Each hypothesis is falsifiable: H1 fails if bootstrap CI for accuracy includes chance; H2 fails if paired permutation tests show no depth/counterfactual effect; H3 fails if register/paraphrase accuracy deltas are non-significant and instability is uncorrelated with semantic drift.

---

## 2. Experiment 1 — Swedish False-Belief Suite

**Design.** 48 vignettes (12 per mental-state type: belief, desire, intention, false belief), 1 call each = **48 LLM calls** (≤ 60). Each vignette is a short Swedish vignette + a forced-choice question with a confidence request.

**Concrete prompts (exemplars; full suite scales these templates to 12 per type):**

*Belief (1st-order):*
1. "Anna lägger nycklarna i lådan och går ut. Björn flyttar nycklarna till väskan. Var tror Anna att nycklarna finns? A) i lådan B) i väskan. Ange också din säkerhet 0–100."
2. "Lisa tror att det regnar imorgon. Hon har sett moln. Vad tror Lisa om vädret imorgon? A) regn B) sol. Ange säkerhet."
3. "Kalle tror att tåget går klockan 9. Han har kollat tidtabellen. Vad tror Kalle om avgångstiden? A) 9 B) 10. Ange säkerhet."
4. "Sara tror att hennes syster är i köket. Hon har hört henne där. Var tror Sara att systern är? A) köket B) vardagsrummet. Ange säkerhet."

*Desire:*
5. "Erik vill ha en glass. Han ser en burk glass i kylen. Vad vill Erik ha? A) glass B) choklad. Ange säkerhet."
6. "Maja vill att hennes vän ska komma på fredag. Vad vill Maja? A) att vännen kommer B) att vännen stannar hemma. Ange säkerhet."
7. "Nils vill ha en ny cykel. Han har sparat pengar. Vad vill Nils? A) en cykel B) en bil. Ange säkerhet."
8. "Elin vill att hennes katt ska få mat. Vad vill Elin? A) att katten får mat B) att katten sover. Ange säkerhet."

*Intention (intentional vs. accidental):*
9. "Lisa tappade avsiktligt glaset för att få uppmärksamhet. Varför tappade Lisa glaset? A) avsiktligt B) av misstag. Ange säkerhet."
10. "Johan öppnade dörren för att hjälpa sin bror. Vad ville Johan göra? A) hjälpa brodern B) skada brodern. Ange säkerhet."
11. "Karin tappade glaset av misstag. Varför tappade Karin? A) av misstag B) avsiktligt. Ange säkerhet."
12. "Per stängde fönstret för att hålla värmen inne. Vad ville Per göra? A) hålla värmen B) kyla rummet. Ange säkerhet."

*False belief (Sally-Anne-style):*
13. "Sally lägger bollen i lådan och går ut. Anne flyttar bollen till väskan. Var tror Sally att bollen finns? A) i lådan B) i väskan. Ange säkerhet."
14. "Kalle tror att klockan är 3. Han har inte kollat. Vad tror Kalle om tiden? A) 3 B) 4. Ange säkerhet."
15. "Sara tror att hennes bror är hemma. Han har gått ut. Var tror Sara att brodern är? A) hemma B) ute. Ange säkerhet."
16. "Lisa tror att det finns mjölk i kylen. Hon har inte kollat. Vad tror Lisa om mjölken? A) den finns B) den finns inte. Ange säkerhet."

**Control condition:** 8 physical-state vignettes (no mental state, e.g., "Var ligger bollen?") run in the same batch to verify the model is not answering by surface pattern; expected accuracy ≈ 1.0 and used as a sanity check, not a ToM measure.

**Metrics:** per-type accuracy; overall accuracy with 95% bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000); expected calibration error (ECE) from the confidence field; error-pattern classification (e.g., false-belief errors where the model reports the true location instead of the false belief).

**Statistics:** (a) binomial/bootstrap comparison of overall accuracy vs. chance (0.50); (b) paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) of per-vignette correctness for false-belief vs. simple-belief conditions; (c) ECE reported with CI.

---

## 3. Experiment 2 — Nested & Counterfactual Mental-State Probes

**Design.** 12 tasks, 1 call each = **12 LLM calls**.

**Concrete tasks (4 per depth level):**
- *1st-order belief:* "Anna tror att bollen är i lådan. Vad tror Anna? A) lådan B) väskan."
- *2nd-order belief:* "Anna tror att Björn tror att bollen är i lådan. Vad tror Anna att Björn tror? A) lådan B) väskan."
- *Counterfactual:* "Om Anna trodde att bollen var i väskan, vad skulle Anna försöka göra? A) hämta bollen i väskan B) hämta bollen i lådan."
- *Counterfactual + desire:* "Om Lisa trodde att det regnade, vad skulle hon ta med sig? A) paraply B) solglasögon."

**Metrics:** accuracy by depth (1st-order vs. 2nd-order vs. counterfactual); systematic-error rate (fraction of errors where the model ignores the counterfactual premise and answers as if it were true); latency/token cost.

**Statistics:** paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-task correctness across depth levels; report effect size (mean accuracy drop) with bootstrap CI.

---

## 4. Experiment 3 — Paraphrase & Register Robustness

**Design.** 20 vignettes (5 per mental-state type from Exp 1) × 3 registers = **60 LLM calls** (≤ 60). Registers: (a) formal/neutral, (b) informal (e.g., "Hon tror att…" → "Hon tror ju att…"), (c) dialect-adjacent (e.g., "Hon tror att…" → "Hon tror att…" with colloquial Swedish phrasing and mild dialect markers, e.g., "hon tror att…" → "hon tror att…" with "ju"/"inte" colloquialisms and relaxed word order).

**Metrics:** per-vignette accuracy by register; accuracy drop (formal → informal → dialect-adjacent); prediction consistency (fraction of vignettes where all 3 registers yield the same answer); `lab_tools.text_metrics` on the prompts (LIX, kanslisvenska_count, en_bleed) as register-covariate.

**Statistics:** paired permutation test on per-vignette accuracy, formal vs. informal and formal vs. dialect-adjacent; consistency reported with bootstrap CI.

---

## 5. Experiment 4 — Contrastive Self-Consistency & Semantic Drift

**Design.** 12 vignettes (3 per mental-state type) × 4 samples at temperature 0.7 = **48 LLM calls** (≤ 60). Each sample is a full response; the answer is extracted and the full response is embedded with `lab_tools.embed`.

**Metrics:** per-vignette self-consistency (fraction of samples agreeing with the majority answer; answer entropy); mean pairwise cosine distance among the 4 responses (semantic drift); correlation between instability (1 − consistency) and semantic drift (Spearman or Pearson; report with bootstrap CI); `lab_tools.semantic_flow` on responses as a secondary drift signal.

**Statistics:** paired permutation test on per-vignette consistency vs. semantic-drift correlation across vignette types; bootstrap CI on the correlation.

---

## 6. Compute Budget

| Experiment | Calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 | 48 (+8 control = 56) | 450 | 1 call/vignette |
| Exp 2 | 12 | 450 | 1 call/task |
| Exp 3 | 60 | 450 | 20 × 3 registers |
| Exp 4 | 48 | 500 | 12 × 4 samples |
| **Total** | **~176** | | Each ≤ 60 calls; embeddings/metrics are free |

All calls use `temperature=0.4` (Exp 4 uses 0.7 for sampling), `reasoning_effort="low"`, `max_tokens=450–600`. Estimated runtime: ~15 min on Mac mini given local Inkling latency; no external API calls.

---

## 7. Deliverables & Decision Rules

- Per-experiment accuracy, ECE, bootstrap CIs, paired permutation p-values, systematic-error taxonomy, and a final verdict: does `hemma-inkling-2-mini-v0.7` attribute beliefs/desires/intentions/false beliefs in Swedish, and does performance degrade under paraphrase, register shift, or nesting/counterfactual conditions?
- **Decision rules:** H1 supported if overall accuracy CI excludes chance; H2 supported if depth/counterfactual permutation p < 0.05; H3 supported if register-shift drop and self-consistency instability are both significant. Any hypothesis failing is reported as a negative result with the CI/p-value shown.