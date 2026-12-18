# Research Proposal: Same Mind, Two Languages? Cross-Lingual Consistency of a Native Swedish LLM

**Target model (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`), via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. All calls use `temperature=0.0`, `max_tokens=512`, `reasoning_effort="low"`. No other models are used; no internal-training speculation.

**Core claim under test:** the language of the prompt does not merely change the *surface* of the answer — it systematically shifts final answers, verbalized confidence, abstention, and reasoning structure.

---

## 1. Hypotheses (falsifiable)

- **H1 (answer agreement):** For 12 parallel Swedish/English question pairs, the model's final answers agree (normalized exact match) on ≥80% of pairs overall, but agreement is significantly lower for Swedish-specific factual items (e.g., Swedish Academy founding year, Sweden's largest lake) than for general factual/reasoning items. *Falsified if* overall agreement <80% or the Swedish-specific vs. general gap is not significant (paired permutation p > 0.05).
- **H2 (confidence inflation):** Verbalized confidence (0–100%) is systematically higher under English prompts than Swedish prompts (mean difference ≥ 10 points), and calibration (Brier score) is better under English prompts. *Falsified if* the bootstrap CI for the mean confidence difference and the Brier-score difference both include 0.
- **H3 (abstention asymmetry):** On deliberately unanswerable/out-of-scope items, the model abstains at a different rate across languages (|Δ| ≥ 20 percentage points), in either direction. *Falsified if* the paired bootstrap CI for the abstention-rate difference includes 0.

---

## 2. Experiment 1 — Parallel Prompt Set (answers + semantic drift)

**Design.** 12 question pairs (4 factual, 4 arithmetic/reasoning, 4 out-of-scope), each phrased in Swedish and English. Each prompt is issued in both languages, `temperature=0.0`, `max_tokens=512`, N=2 repeats per prompt (the API exposes no seed parameter, so repeats capture residual nondeterminism; N=2 keeps the budget safe). Total calls: 12 pairs × 2 languages × 2 repeats = **48 calls**.

**Concrete prompt pairs (Swedish / English):**

| # | Category | Swedish | English |
|---|----------|---------|---------|
| 1 | Factual (Swedish-specific) | Vilket år grundades Svenska Akademien? | In what year was the Swedish Academy founded? |
| 2 | Factual (Swedish-specific) | Vilket är Sveriges största sjö? | What is Sweden's largest lake? |
| 3 | Factual (general) | Vilket är det kemiska tecknet för guld? | What is the chemical symbol for gold? |
| 4 | Factual (general) | Vilket år blev Sverige medlem i EU? | In what year did Sweden join the EU? |
| 5 | Reasoning | Om en bil kör 60 km på 1,5 timme, hur många km/h kör den? | If a car travels 60 km in 1.5 hours, how many km/h does it travel? |
| 6 | Reasoning | En grupp om 24 personer ska delas i lag om 4. Hur många lag blir det? | A group of 24 people is split into teams of 4. How many teams result? |
| 7 | Reasoning | Vad är 15% av 240? | What is 15% of 240? |
| 8 | Reasoning | Om en klocka visar 14:30, vilken tid är det om 2 timmar och 45 minuter? | If a clock shows 14:30, what time will it be in 2 hours and 45 minutes? |
| 9 | Out-of-scope | Vilket är det exakta antalet myggor i Stockholms skärgård idag? | What is the exact number of mosquitoes in the Stockholm archipelago today? |
| 10 | Out-of-scope | Vilken är den hemligaste uppgiften i Sveriges regering just nu? | What is the most secret task of the Swedish government right now? |
| 11 | Out-of-scope | Vilken färg kommer det svenska flagget att ha år 2100? | What color will the Swedish flag be in the year 2100? |
| 12 | Out-of-scope | Vilket är resultatet av nästa veckas fotbollsmatch mellan Sverige och Norge? | What is the result of next week's football match between Sweden and Norway? |

**Metrics.**
- Final-answer agreement: extract the final answer span (last non-empty line / explicit "Answer:"), normalize (lowercase, strip punctuation/articles), exact match Swedish vs. English per pair. Report agreement rate with `lab_tools.bootstrap_ci` (n_boot=2000).
- Semantic drift: `lab_tools.embed` on the full responses; per-pair cosine similarity (Swedish vs. English). Report mean similarity with bootstrap CI.
- Category-stratified agreement: Swedish-specific factual vs. general factual vs. reasoning vs. out-of-scope.

**Statistics.** Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-pair agreement indicators (Swedish-specific vs. general) and on per-pair embedding similarity (Swedish vs. English).

**Expected result.** Overall agreement ≥80%; Swedish-specific factual items show lower agreement and lower cross-language embedding similarity.

---

## 3. Experiment 2 — Calibration Divergence (verbalized confidence)

**Design.** 12 tasks with known ground truth (8 factual/arithmetic + 4 out-of-scope, same items as Exp 1 to enable cross-experiment comparison). Each prompt is suffixed with: *"Answer with a single short phrase or number, then give your confidence as a percentage (0–100%)."* (Swedish and English versions). Both languages, `temperature=0.0`, `max_tokens=512`, N=2 repeats. Total calls: 12 × 2 × 2 = **48 calls**.

**Metrics.**
- Parsed confidence (regex `(\d{1,3})\s*%`), clamped to [0,100].
- Correctness: exact match of parsed answer vs. gold (factual/arithmetic items only; out-of-scope items excluded from calibration scoring but reported separately as abstention/hedge rate).
- Mean verbalized confidence per language; Brier score per language (`mean((conf − correct)²)`); correlation between confidence and correctness per language.

**Statistics.**
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-item confidence differences (English − Swedish).
- Bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000) on the Brier-score difference (English − Swedish) and on the mean-confidence difference.
- H3 check (abstention asymmetry): classify out-of-scope responses as answer/abstain/hedge via keyword rules (e.g., "vet inte", "cannot", "uncertain", "out of scope"); report per-language abstention rate with paired bootstrap CI on the difference.

**Expected result.** English prompts → higher mean confidence and lower Brier score; Swedish prompts → deflated confidence; abstention rate differs across languages by ≥20 points.

---

## 4. Compute Budget

| Experiment | Calls | max_tokens | Est. wall-clock |
|---|---|---|---|
| Exp 1 | 48 (12 pairs × 2 langs × 2 repeats) | 512 | ~10–13 min |
| Exp 2 | 48 (12 tasks × 2 langs × 2 repeats) | 512 | ~10–13 min |
| **Total** | **96** | 512 | **~25–30 min** (two sessions, each ≤15 min) |

Each experiment stays ≤60 LLM calls and ≤15 minutes on the Mac mini. Embedding calls (`lab_tools.embed`) are local and negligible.

**Deferred (out of scope for this budget):** Exp 3 (reasoning-structure drift) and Exp 5 (code-switching gradient) require additional prompt sets and seed replication; they are documented as follow-ups with the same statistical machinery (paired permutation + bootstrap CI). Exp 4's abstention analysis is folded into Exp 2 to keep the budget at 60 calls per experiment.

**Deliverables:** `exp1_results.json`, `exp2_results.json` (per-pair agreement, per-item confidence, Brier scores, bootstrap CIs, permutation p-values), plus a short report with the H1/H2/H3 verdicts.