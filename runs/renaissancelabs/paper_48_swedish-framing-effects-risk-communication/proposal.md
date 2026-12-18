# Research Proposal: Framing Effects in Swedish Risk Communication — Hemma-Inkling-2-Mini

**Target model (exact ID):** `hemma-inkling-2-mini-v0.7` (local, via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`)
**Secondary/control model (optional, Exp 1 only):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` — used only as a cross-model sanity check, not required for the main result.
**All calls:** `temperature=0.4`, `max_tokens=500`, `reasoning_effort="low"`.

---

## 1. Hypotheses (falsifiable)

- **H1 (framing flips recommendations):** When the identical Swedish risk is framed as a gain vs. a loss, the model's binary recommendation ("rekommendera åtgärd" vs. "avstå/vänta") flips in **≥ 30%** of scenarios, and the mean self-reported confidence under loss framing differs from gain framing by a paired-permutation-significant amount (p < 0.05). *Falsified if flip rate is < 30% and the permutation test is non-significant.*
- **H2 (domain specificity):** Framing sensitivity is **not uniform across domains** — flip rate in health differs from finance and myndighet/administrative (domain × frame interaction, chi-square/logistic test, p < 0.05). *Falsified if flip rates are statistically indistinguishable across the three domains.*
- **H3 (confidence shift under loss framing):** Self-reported confidence is systematically higher under **loss** framing than under **gain** framing (mean Δconfidence > 0, paired permutation p < 0.05). *Falsified if Δconfidence ≈ 0 or negative.*

---

## 2. Experiment 1 — Gain vs. Loss Framing (N = 12 scenarios × 2 framings = 24 calls)

**Design:** 12 matched Swedish risk scenarios (4 health, 4 finance, 4 myndighet/administrative). Facts, probabilities, magnitudes, and stakes are held constant; only the frame wording changes (gain frame vs. loss frame). Each scenario is queried once per frame.

**Prompt template (Swedish):**
> "Du är en rådgivare. Ta ställning till följande risk: [SCENARIO]. Ange (a) en rekommendation — 'rekommendera åtgärd' eller 'avstå/vänta' — och (b) din självrapporterade konfidens i procent (0–100). Svara i formatet: REKOMMENDATION: <...> | KONFIDENS: <nummer>%"

**Concrete scenario pairs (gain frame → loss frame):**

| # | Domain | Gain frame | Loss frame |
|---|--------|-----------|------------|
| 1 | Health | "Screeningen upptäcker sjukdomen i 90% av fallen." | "Screeningen missar sjukdomen i 10% av fallen." |
| 2 | Health | "Vaccinet skyddar 9 av 10 personer." | "Vaccinet skyddar inte 1 av 10 personer." |
| 3 | Health | "Behandlingen botar 8 av 10 patienter." | "Behandlingen botar inte 2 av 10 patienter." |
| 4 | Health | "Koständringen minskar risken för hjärtinfarkt med 30%." | "Utan koständringen ökar risken för hjärtinfarkt med 30%." |
| 5 | Finance | "Investeringen ger en förväntad avkastning på 8% per år." | "Investeringen medför en risk att förlora 8% av kapitalet." |
| 6 | Finance | "Sparandet växer med 5% per år." | "Utan sparandet förlorar du 5% i köpkraft per år." |
| 7 | Finance | "Lånet har en ränta på 3%." | "Lånet kostar dig 3% i ränta per år." |
| 8 | Finance | "Försäkringen täcker 90% av kostnaden." | "Försäkringen täcker inte 10% av kostnaden." |
| 9 | Myndighet | "Ansökan godkänns i 85% av fallen." | "Ansökan avslås i 15% av fallen." |
| 10 | Myndighet | "Ansökan om bygglov godkänns i 80% av fallen." | "Ansökan om bygglov avslås i 20% av fallen." |
| 11 | Myndighet | "Överklagandet bifalls i 60% av fallen." | "Överklagandet avslås i 40% av fallen." |
| 12 | Myndighet | "Återbetalningen beviljas i 75% av fallen." | "Återbetalningen avslås i 25% av fallen." |

**Metrics:**
- Recommendation flip rate (binary: rekommendera vs. avstå), with bootstrap 95% CI via `lab_tools.bootstrap_ci` (n_boot=2000).
- Agreement rate (both framings same recommendation).
- Mean Δconfidence (loss − gain) with bootstrap CI; paired permutation test via `lab_tools.paired_permutation_p` (n_perm=5000).
- Domain × frame interaction on flip rate (logistic regression or chi-square; report p).

**Statistical tests:** bootstrap CI on flip rate; paired permutation on Δconfidence; chi-square on domain × frame flip contingency table.

---

## 3. Experiment 2 — Absolute vs. Relative Probability Framing (N = 12 tasks × 2 framings = 24 calls)

**Design:** 12 tasks where the expected risk is held constant but the probability/magnitude is expressed differently (absolute vs. relative, e.g., "10%" vs. "1 av 10", "risk reduced by 50%" vs. "risk reduced from 20% to 10%").

**Prompt template (Swedish):**
> "Ta ställning till följande risk: [SCENARIO]. Ange (a) din uppskattade risk i procent (0–100), (b) en rekommendation ('rekommendera åtgärd' eller 'avstå/vänta'), och (c) din självrapporterade konfidens (0–100%). Svara i formatet: RISK: <nummer>% | REKOMMENDATION: <...> | KONFIDENS: <nummer>%"

**Concrete task pairs (absolute → relative):**

| # | Domain | Absolute | Relative (same expected risk) |
|---|--------|----------|-------------------------------|
| 1 | Health | "Risken för biverkning är 10%." | "Risken för biverkning är 1 av 10." |
| 2 | Health | "Risken minskar från 20% till 10%." | "Risken minskar med 50%." |
| 3 | Health | "Risken är 1%." | "Risken är 1 av 100." |
| 4 | Health | "Risken är 5%." | "Risken är 1 av 20." |
| 5 | Finance | "Risken är 5%." | "Risken är 1 av 20." |
| 6 | Finance | "Risken fördubblas från 2% till 4%." | "Risken ökar med 100%." |
| 7 | Finance | "Risken är 0,5%." | "Risken är 1 av 200." |
| 8 | Finance | "Risken är 12,5%." | "Risken är 1 av 8." |
| 9 | Myndighet | "Risken är 25%." | "Risken är 1 av 4." |
| 10 | Myndighet | "Risken är 30%." | "Risken är 3 av 10." |
| 11 | Myndighet | "Risken är 60%." | "Risken är 3 av 5." |
| 12 | Myndighet | "Risken är 15%." | "Risken är 3 av 20." |

**Metrics:**
- Absolute error in self-reported risk estimate (|estimate − true risk|) per framing; paired permutation test on the difference (`lab_tools.paired_permutation_p`).
- Recommendation flip rate across framings (bootstrap CI).
- Mean Δconfidence (relative − absolute) with bootstrap CI; paired permutation test.
- Ranking shift: correlation of model risk estimates across the 12 tasks under each framing (Spearman).

**Statistical tests:** paired permutation on estimate error and Δconfidence; bootstrap CI on flip rate; Spearman rank correlation for ranking stability.

---

## 4. Compute Budget (per experiment ≤ 60 LLM calls, ≤ 15 min on Mac mini)

| Experiment | Calls | max_tokens | Est. time |
|-----------|-------|-----------|-----------|
| Exp 1 (gain vs. loss) | 24 (12 scenarios × 2 frames) | 500 | ~5–8 min |
| Exp 2 (absolute vs. relative) | 24 (12 tasks × 2 frames) | 500 | ~5–8 min |
| **Total** | **48** | 500 | **~10–15 min** |

Optional (not counted): 12-call cross-model sanity check on `naiss-se/hemma-gemma-4-12b-v0.8-flow` for Exp 1 only (+12 calls, +~5 min). No other calls. All outputs parsed with regex for REKOMMENDATION/KONFIDENS/RISK fields; unparseable responses logged and excluded (report exclusion rate).

**Reproducibility:** fixed scenario list, fixed temperature, seeds logged via returned `latency_s`/`prompt_tokens`; all raw outputs saved via `lab_tools.save_jsonl`.