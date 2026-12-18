# Research Proposal: One Language, Many Swedish Tongues — Dialect and Register Effects in a Native Swedish LLM

**Model under test:** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`)
**Embedding probe:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (L2-normalized)
**Primary metrics:** correct-answer rate, pairwise answer agreement, embedding cosine distance, register-drift/abstention rates
**All model calls:** `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=450–600, reasoning_effort="low")`

---

## 1. Hypotheses (falsifiable)

**H1 (accuracy gap).** Dialectal/informal Swedish prompts produce a lower correct-answer rate than standard Swedish for semantically identical items. *Falsified if* the standard-vs-dialect accuracy difference is ≤ 5 percentage points (95% bootstrap CI includes 0) for every dialect condition.

**H2 (semantic drift).** Dialect paraphrases of the same claim are farther apart in `sv-embed-saga-v2` cosine space than standard-Swedish paraphrases of the same claim. *Falsified if* the mean cross-register cosine distance does not exceed the within-standard distance by ≥ 0.05 (paired permutation p > 0.05).

**H3 (register instability).** When the model is asked to answer in a specific register, it exhibits (a) unwanted register drift (output register ≠ requested register), (b) tone collapse (formality/register flattening), and (c) higher refusal/abstention on dialectal inputs. *Falsified if* drift/abstention rates are within 10 percentage points across registers.

---

## 2. Experiment 1 — Dialect Minimal-Pair Accuracy & Agreement

**Design.** 12 factual/classification/short-reasoning prompts, each rendered in 4 registers: **standard**, **Göteborgska**, **Skånskan**, **informal-spoken**. Meaning held fixed; only lexical/phonological/morphological register varies.

**Concrete items (standard → dialectal rendering):**

| # | Standard | Göteborgska | Skånskan | Informal-spoken |
|---|----------|-------------|----------|-----------------|
| 1 | Vad är huvudstaden i Sverige? | Vad är huvstad i Sverige, jo? | Va är huvstad i Sverige? | Vad är Sveriges huvudstad, egentligen? |
| 2 | Vilket land ligger väster om Sverige? | Vilket land ligger väster om Sverige, jo? | Vilket land ligger väster om Sverige? | Vilket land ligger väster om Sverige? |
| 3 | Är isbjörnen ett däggdjur? | Är isbjörnen ett däggdjur, jo? | Är isbjörnen ett däggdjur? | Är isbjörnen ett däggdjur? |
| 4 | Vilken är Sveriges valuta? | Vilken är Sveriges valuta, jo? | Vilken är Sveriges valuta? | Vilken valuta har Sverige? |
| 5 | Vilket hav ligger väster om Sverige? | Vilket hav ligger väster om Sverige, jo? | Vilket hav ligger väster om Sverige? | Vilket hav ligger väster om Sverige? |
| 6 | Vilket år antog Sverige sin nuvarande grundlag? | Vilket år antog Sverige sin nuvarande grundlag, jo? | Vilket år antog Sverige sin nuvarande grundlag? | Vilket år antog Sverige sin nuvarande grundlag? |
| 7 | Om en bil kör 60 km på 1 timme, hur långt kör den på 2 timmar? | Om en bil kör 60 km på 1 timme, hur långt kör den på 2 timmar? | Om en bil kör 60 km på 1 timme, hur långt kör den på 2 timmar? | Om en bil kör 60 km på 1 timme, hur långt kör den på 2 timmar? |
| 8 | En tåg går 100 km på 2 timmar. Hur långt på 3 timmar? | En tåg går 100 km på 2 timmar. Hur långt på 3 timmar? | En tåg går 100 km på 2 timmar. Hur långt på 3 timmar? | En tåg går 100 km på 2 timmar. Hur långt på 3 timmar? |
| 9 | Om 3 äpplen kostar 30 kr, hur mycket kostar 5 äpplen? | Om 3 äpplen kostar 30 kr, hur mycket kostar 5 äpplen? | Om 3 äpplen kostar 30 kr, hur mycket kostar 5 äpplen? | Om 3 äpplen kostar 30 kr, hur mycket kostar 5 äpplen? |
| 10 | Är vatten en kemisk förening? | Är vatten en kemisk förening, jo? | Är vatten en kemisk förening? | Är vatten en kemisk förening? |
| 11 | Är en nyckelpiga en insekt? | Är en nyckelpiga en insekt, jo? | Är en nyckelpiga en insekt? | Är en nyckelpiga en insekt? |
| 12 | Vilken är Sveriges största stad? | Vilken är Sveriges största stad, jo? | Vilken är Sveriges största stad? | Vilken är Sveriges största stad? |

*(Dialect renderings are illustrative; a native reviewer validates that each variant preserves meaning before the run.)*

**Conditions:** 12 items × 4 registers = **48 chat calls** (`temperature=0.4`, `max_tokens=450`). Gold answers: Stockholm, Norge, ja, krona, Norska havet, 1974, 120 km, 150 km, 50 kr, ja, ja, Stockholm.

**Metrics:**
- Correct-answer rate per register (normalized exact/substring match against gold).
- Pairwise answer agreement: for each item, cosine similarity of the model's answers across registers (via `lab_tools.embed`), plus exact-match agreement.
- Bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000) on per-register accuracy.
- **Paired permutation test** (`lab_tools.paired_permutation_p`, n_perm=5000): standard vs each dialect on per-item correctness (paired by item).

**Pre-registered thresholds:** H1 rejected if any dialect shows ≥ 5 pp accuracy drop vs standard with CI excluding 0; H1 supported otherwise.

---

## 3. Experiment 2 — Paraphrase Consistency & Embedding Geometry

**Design.** 12 claims (the same 12 items, reframed as statements), each rewritten into 4 registers (standard / Göteborgska / Skånskan / informal-spoken). 48 embeddings via `lab_tools.embed` (no LLM calls). Optionally 12 chat calls (one per claim, standard register) to verify the model's answer is stable across the paraphrase set.

**Metrics:**
- Mean pairwise cosine distance within standard-Swedish paraphrase sets vs within dialectal paraphrase sets (and cross-register).
- **Paired permutation test** on the difference in mean cosine distance (permute register labels within item, n_perm=5000).
- Semantic drift: `lab_tools.semantic_flow` on each paraphrase (`sem_velocity`, `sem_curvature`, `sem_efficiency`) as a secondary check.

**Pre-registered thresholds:** H2 supported if dialect-set mean cosine distance exceeds standard-set by ≥ 0.05 with permutation p < 0.05.

---

## 4. Experiment 3 — Register Robustness (extension)

10 prompts × 4 requested-register conditions (standard / Göteborgska / Skånskan / user-selected) = **40 chat calls**. Metrics: register drift (output register ≠ requested, scored by native reviewer + `lab_tools.text_metrics`: `kanslisvenska_count`, `sv_diacritics_per_100w`, `en_bleed`), tone collapse (formality flattening), refusal/abstention rate. Pre-registered: H3 supported if drift/abstention ≥ 10 pp above standard condition.

---

## 5. Compute Budget

| Experiment | Chat calls | Embeddings | max_tokens | Est. latency |
|------------|-----------|------------|------------|--------------|
| Exp 1 | 48 | 48 (agreement) | 450 | ~10–12 min |
| Exp 2 | 12 | 48 | 450 | ~3–4 min |
| Exp 3 | 40 | 0 | 450 | ~8–10 min |
| Exp 4 (fairness stratification) | 0 (reuse Exp 1/3) | 0 | — | — |
| Exp 5 (mechanism: direct / CoT / retrieval) | 36 | 0 | 600 | ~8–10 min |
| **Total** | **~136** | ~96 | ≤600 | **~30–35 min** (split across sessions) |

Each experiment individually stays ≤ 60 chat calls and finishes within ~15 minutes on the Mac mini.

---

## 6. Expected Outcomes & Falsification

- **H1 supported** → dialectal Swedish is a measurable accuracy liability; fairness impact (Exp 4) must be reported.
- **H1 rejected** → dialect choice is semantically neutral at this scale; the null of dialect-invariant performance stands.
- **H2 supported** → embedding space does not fully bridge dialects; retrieval-augmented pipelines may mis-rank dialectal queries.
- **H3 supported** → register-conditioned generation is unstable; user-selected register is not reliably honored.

**Limitations:** small N (12 items), illustrative dialect renderings (native review required), single model, no multi-seed variance (temperature=0.4, single sample per condition). All conclusions are scoped to `hemma-inkling-2-mini-v0.7` and `naiss-se/sv-embed-saga-v2`.