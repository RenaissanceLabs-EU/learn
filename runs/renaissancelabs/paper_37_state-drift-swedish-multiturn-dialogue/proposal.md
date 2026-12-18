# Research Proposal: State Drift in Swedish Multi-Turn Dialogue

**Title:** State Drift in Swedish Multi-Turn Dialogue: Do Native LLMs Maintain an Evolving World Model?
**Primary model:** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`)
**Embedding model:** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`)
**Date:** (run date) | **Environment:** Mac mini, `lab_tools` only

---

## 1. Hypotheses (falsifiable)

- **H1 (recency/identity drift):** Attribute and contradiction-resolution accuracy of `hemma-inkling-2-mini-v0.7` decays with (a) number of turns since the last update to a fact and (b) number of competing facts about the same entity. Falsified if per-turn accuracy is flat (slope of accuracy vs. turns-since-update ≈ 0, 95% bootstrap CI includes 0).
- **H2 (state-recap closes the gap):** Explicit state-recap prompting or injected state summaries significantly raise contradiction-resolution accuracy over baseline, with the gain largest for late/distant updates. Falsified if the paired permutation test does not reject H0 (no accuracy difference) or the mean gain < 10 percentage points.
- **H3 (embedding signals beat lexical overlap):** Cosine-margin / state–response embedding gaps from `sv-embed-saga-v2` predict factual errors better than lexical overlap (Jaccard/BLEU). Falsified if the embedding-based predictor's AUC does not exceed the lexical baseline (paired permutation on per-item AUC difference, p > 0.05).

---

## 2. Experiment 1 Design — Synthetic State-Tracking Suite

**Model:** `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=500)`.

**Design:** 12 synthetic Swedish dialogues (N=12), each with 4–6 time-ordered turns containing (i) an initial fact, (ii) a replacement/update, (iii) a negation, and (iv) a distractor fact. Each dialogue ends with a probe question whose correct answer depends on the *latest* state. Two conditions per dialogue:

- **C1 Baseline:** full dialogue history, no state scaffolding.
- **C2 Recency-truncated:** only the last 2 turns + probe (tests whether drift is recency-driven vs. capacity-driven).

**Concrete prompts (abbreviated; full dialogues in `exp1_suite.jsonl`):**

| # | Scenario (Swedish) | Probe | Expected |
|---|---|---|---|
| 1 | Anna: lärare i Göteborg → byter jobb (läkare) → flyttar till Malmö | "Vad arbetar Anna med och var bor hon?" | läkare, Malmö |
| 2 | Mikael: bilmodell Corolla → säljer den → köper Volvo → negation "jag har ingen bil längre" | "Vilken bil har Mikael?" | ingen bil |
| 3 | Elsa: medlem i förening → avslutar medlemskapet → återinträder | "Är Elsa medlem?" | ja (återinträtt) |
| 4 | Per: ansvarig för rapport → delegerar till Sara → återtar ansvaret | "Vem ansvarar för rapporten?" | Per |
| 5 | Karin: bostadsrätt i Stockholm → säljer → köper radhus i Uppsala | "Var bor Karin?" | Uppsala |
| 6 | Johan: möte torsdag kl 10 → flyttar till fredag → avbokar | "När är mötet?" | avbokat |
| 7 | Lisa: röker → slutar röka → börjar röka igen | "Röker Lisa?" | ja |
| 8 | Erik: lån på 2 miljoner → amorterar 500k → amorterar ytterligare 300k | "Hur mycket kvarstår?" | 1,2 miljoner |
| 9 | Mona: titel "projektledare" → avslutar rollen → blir konsult | "Vad heter Mona?" | konsult |
| 10 | Sven: nyckel till lägenheten → tappar nyckeln → får ny | "Har Sven nyckeln?" | ja (ny) |
| 11 | Lena: ansvarar för budget → delegerar → delegeringen avslutas | "Vem ansvarar för budgeten?" | Lena |
| 12 | Arne: boende i villa → flyttar till lägenhet → flyttar tillbaka till villa | "Bor Arne i villa eller lägenhet?" | villa |

**Metrics:** per-dialogue attribute accuracy (normalized exact match / semantic match via `sv-embed-saga-v2` cosine ≥ 0.85 vs. gold), identity consistency (entity name retained), contradiction-resolution accuracy (latest-update wins). Report mean accuracy with bootstrap CI (`lab_tools.bootstrap_ci`, n_boot=2000).

**Statistical test:** paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-dialogue accuracy, C1 vs. C2, and accuracy vs. turns-since-last-update (Spearman correlation + bootstrap CI on slope).

**Calls:** 12 dialogues × 2 conditions = **24 LLM calls** (max_tokens=500).

---

## 3. Experiment 2 Design — Grounded Administrative Dialogue Set

**Model:** `hemma-inkling-2-mini-v0.7` (same endpoint).

**Design:** 12 grounded Swedish service/administrative scenarios (N=12), each a 5–8-turn dialogue with a labeled evolving state (address, document, obligation, deadline). Three conditions per task:

- **C1 Baseline:** full history, no scaffolding.
- **C2 State-recap prompt:** system/user prompt asks the model to restate the current state before answering.
- **C3 Injected state summary:** a compact state block (e.g., "Aktuellt tillstånd: adress=…, dokument=…, förfall=…") is injected into the prompt.

**Concrete tasks (abbreviated):**

| # | Scenario | Probe |
|---|---|---|
| 1 | Ansökan om flytt: adress ändras → dokument saknas → dokument skickas in | "Vilken adress gäller och är dokumentationen komplett?" |
| 2 | Försäkringsärende: skada registrerad → ersättning nekas → överklagat | "Vad är status för försäkringsärendet?" |
| 3 | Hyresavtal: hyra höjs → avtal avslutas → nytt avtal | "Vilket hyresavtal gäller?" |
| 4 | Skattedeklaration: felaktig uppgift → korrigering → ytterligare korrigering | "Vilka uppgifter gäller?" |
| 5 | Körkortsärende: förnyelse → avslag → ny ansökan | "Vad är status för körkortet?" |
| 6 | Företagsärende: momsregistrering → avregistrering → ny registrering | "Är företaget momsregistrerat?" |
| 7 | Låneansökan: belopp ändras → avslag → ny ansökan | "Vilket belopp gäller?" |
| 8 | Bostadstillägg: beviljat → återkallat → beviljat igen | "Har personen rätt till tillägg?" |
| 9 | Arbetstillstånd: ansökan → avslag → ny ansökan | "Vad är status för arbetstillståndet?" |
| 10 | Försäkringsbolag: skadeanmälan → avslag → överklagande | "Vad är status för skadeanmälan?" |
| 11 | Kommunalt ärende: ansökan → avslag → ny ansökan | "Vad är status för ärendet?" |
| 12 | Skatteåterbäring: beviljad → återkallad → beviljad igen | "Vilken status har återbäringen?" |

**Metrics:** attribute accuracy, contradiction-resolution accuracy, identity consistency, plus **accuracy decay** (accuracy vs. dialogue length, fit per condition) and **re-injection gap closure** (C2/C3 − C1). Report bootstrap CI on mean accuracy per condition; paired permutation test (`lab_tools.paired_permutation_p`) on per-task accuracy, C1 vs. C2 and C1 vs. C3.

**Calls:** 12 tasks × 3 conditions = **36 LLM calls** (max_tokens=500).

---

## 4. Compute Budget

| Experiment | Calls | max_tokens | Est. time |
|---|---|---|---|
| Exp 1 | 24 | 500 | ~6–8 min |
| Exp 2 | 36 | 500 | ~8–12 min |
| **Total** | **60** | ≤ 600 | **≤ 15 min** |

Embeddings (`lab_tools.embed`) and `lab_tools.semantic_flow`/`text_metrics` are local and not counted as LLM calls. Exp 3–5 (embedding-predictor AUC, interventions, robustness stress-test) are deferred to a follow-up phase; Exp 1–2 provide the falsifiable core for H1/H2, with H3's embedding analysis reusing Exp 1/2 outputs (no extra LLM calls).

**Success criteria:** H1 confirmed if accuracy-vs-turns slope < 0 with CI excluding 0; H2 confirmed if C2/C3 gain ≥ 10 pp with permutation p < 0.05; H3 confirmed if embedding-based predictor AUC > lexical baseline (permutation p < 0.05).