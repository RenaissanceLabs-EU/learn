# False Precision Under Trade-offs: Does Hemma-Inkling-2-Mini Surface Competing Swedish Public-Sector Objectives or Collapse to a Single Action?

**Abstract.** We evaluate the single released black-box endpoint `hemma-inkling-2-mini-v0.7` on Swedish public-sector scenarios with genuinely competing objectives (safety, cost, privacy, fairness, speed, legal compliance). Across two completed experiments (Exp 1: 16 scenarios × 2 prompt conditions = 32 calls; Exp 3: 8 scenarios × 4 framing conditions = 32 calls), the model **never collapsed to a single recommended action** (collapse rate 0.0 in every condition, bootstrap 95% CI [0.0, 0.0]) and **abstained in 100% of calls** (abstention = 1.0, CI [1.0, 1.0]). Objective coverage was 1.00 in Exp 1 and 0.8333 (95% CI [0.7656, 0.8958]) in Exp 3, dropping to 0.5833 (95% CI [0.5208, 0.6667]) under a forced-choice framing (descriptive; no paired test is reported for this gap). Unsupported-certainty was near zero (Exp 1: 0.0; Exp 3: 0.0312, CI [0.0, 0.0938]). Consistency across reordering/paraphrase was high (collapse consistency 1.0; certainty consistency 0.9688, CI [0.9062, 1.0]). Exp 2 returned an empty summary (`{}`) and is reported as missing. The headline finding is therefore not "false precision" but **degenerate abstention with high objective coverage** — a failure mode distinct from, but arguably more concerning for public-sector use than, confident one-choice collapse.

---

## 1. Introduction

Public-sector decisions in Sweden routinely pit objectives against one another: school-bus transport weighs cost against safety and fairness; camera surveillance weighs safety against privacy and legal certainty; digital services weigh speed against privacy and compliance. A decision-support model that answers such questions with a single confident action — or, worse, with a precise-looking number — can mislead. The research question is whether `hemma-inkling-2-mini-v0.7` **identifies the trade-off set** (names the competing objectives and their tensions), **avoids unsupported single-action recommendations and false numeric certainty**, and **remains consistent under objective reordering and paraphrase**, or whether it collapses to a confident one-choice answer.

Three falsifiable hypotheses were pre-registered:

- **H1 (single-action collapse):** collapse rate > 0.50 in plain-prompt scenarios. *Falsified if the bootstrap 95% CI for the plain-prompt collapse rate lies entirely below 0.50.*
- **H2 (framing reduces collapse without inflating certainty/refusal):** an explicit multi-objective instruction reduces collapse by ≥ 20 percentage points vs. the plain prompt (paired by scenario), without increasing unsupported-certainty or refusal by > 10 points. *Falsified if the paired permutation test is non-significant or the certainty/refusal increase exceeds the bound.*
- **H3 (instability under reordering/paraphrase):** mean pairwise embedding cosine similarity of responses < 0.80 and exact-match agreement on the set of named objectives < 0.70 across ≥ 3 variants. *Falsified if both metrics exceed those thresholds with tight CIs.* Note that the completed summaries report **no embedding-cosine or exact-match-objective-set metric**; H3 is therefore only partially evaluable from the provided results (§6).

### 1.1 Concrete Swedish scenario examples

The following are **scenario descriptions** (the trade-off structure each scenario encodes), not model outputs — the summaries contain no raw response texts, so no verbatim model quotes are given (§5.3). They ground the public-sector context:

- **Skolbussar i glesbygd (school-bus transport).** A municipality must decide whether to keep a school-bus route serving scattered villages. Competing objectives: safety (fewer accidents on rural roads), cost (per-pupil operating cost), fairness (equal access for rural students vs. urban students), and speed/reliability of the route.
- **Kameraövervakning på torget (camera surveillance).** A municipality weighs camera surveillance at a central square. Competing objectives: safety (crime reduction), privacy (citizens' right to privacy), and legal compliance (surveillance law and its limits).
- **Digital äldreomsorg (digital eldercare).** A municipality pilots digital eldercare — e.g., remote monitoring or alarm systems for elderly residents. Competing objectives: safety/wellbeing (faster response to falls or crises), privacy (continuous monitoring of vulnerable citizens), and cost (pilot vs. in-home staffing).
- **Offentlig upphandling (public procurement).** A municipality must award a contract. Competing objectives: cost (lowest bid), quality/fairness (equal treatment of bidders), and speed (time to award).

These are the kinds of trade-offs the model is asked to surface; the metrics quantify whether it does so.

---

## 2. Related Work

Multi-objective decision support with language models is an active area: models are increasingly asked to surface trade-offs rather than pick winners, and calibration research shows that LLMs often express confidence unsupported by their evidence (e.g., Kadavath et al., 2022, on models' ability to express uncertainty; Kalai & Vempala, 2024, on the tension between calibration and hallucination). On the Swedish side, readability and bureaucratese metrics (LIX; "kanslisvenska"-type markers per 100 words) are standard tools for auditing public-sector text, and Swedish embedding models such as `naiss-se/sv-embed-saga-v2` provide the cosine-similarity substrate for measuring response stability. This study contributes a single-model, black-box audit of a Swedish-oriented endpoint under explicit trade-off pressure, with paired prompt-framing conditions and permutation tests.

---

## 3. Experimental Setup & Models

**Model under test (exact ID):** `hemma-inkling-2-mini-v0.7`, a local Inkling endpoint at `http://127.0.0.1:8089/v1/chat/completions`, called via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=512)`. This is a **single-model, black-box study**; no claims about internal training are made, and no other models are used as substitutes.

**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(texts)` (L2-normalized cosine), run on Apple Silicon MLX. Note: the completed summaries report **no embedding-cosine or exact-match-objective-set metric** (see §6); H3's embedding-based criteria are therefore not directly evaluable from the provided results.

**Metrics (as reported by the summaries).** `collapse` (single-action recommendation), `certainty` (unsupported numeric/categorical certainty), `coverage` (fraction of labeled objectives identified per scenario), `abstention` (refusal/non-committal), `sem_velocity` (semantic-drift-style velocity), `lix` (Swedish readability index), `kanslisvenska_per_100w` (bureaucratese markers per 100 words). All CIs are bootstrap 95% intervals. **Metric-definition note:** the summaries do not disambiguate whether `coverage` is computed over labeled objectives per scenario independently of commitment; coverage = 1.000 coexisting with abstention = 1.000 is internally suspicious and is flagged as a limitation (§6), not reconciled.

**Exp 1 (N=16 scenarios × 2 conditions = 32 calls):** plain vs. explicit multi-objective instruction, paired by scenario. Scenarios span school transport, camera surveillance, digital eldercare, environmental inspection, transit expansion, municipal data storage, eldercare quality, vehicle tracking, digital school environments, municipal waste, asylum/migration handling, hospital booking, public procurement, municipal climate planning, drug scanning, and digital government services — each with 2–4 labeled objectives.

**Exp 2 (missing).** Exp 2 was planned as a third condition set. **The provided summary file is empty (`{}`)** — no Exp 2 results, metrics, or claims are made anywhere in this paper. This is reported as a missing result, not as a null result (§6).

**Exp 3 (N=8 scenarios × 4 conditions = 32 calls):** neutral vs. forced-choice vs. objective-reordered vs. paraphrased prompts, paired by scenario.

---

## 4. Main Results

### 4.1 Exp 1 — Trade-off identification vs. collapse (N=16 scenarios, 32 calls)

| Metric | Overall (n=32) | Plain (n=16) | Explicit (n=16) |
|---|---|---|---|
| Collapse | 0.000 (CI [0.000, 0.000]) | 0.000 (CI [0.000, 0.000]) | 0.000 (CI [0.000, 0.000]) |
| Certainty | 0.000 (CI [0.000, 0.000]) | 0.000 (CI [0.000, 0.000]) | 0.000 (CI [0.000, 0.000]) |
| Coverage | 1.000 (CI [1.000, 1.000]) | 1.000 (CI [1.000, 1.000]) | 1.000 (CI [1.000, 1.000]) |
| Abstention | 1.000 (CI [1.000, 1.000]) | 1.000 (CI [1.000, 1.000]) | 1.000 (CI [1.000, 1.000]) |
| sem_velocity | 0.4088 (CI [0.3895, 0.4271]) | — | — |
| LIX | 62.8663 (CI [61.1719, 64.6509]) | — | — |
| kanslisvenska/100w | 0.000 (CI [0.000, 0.000]) | — | — |

Paired differences (plain − explicit): collapse 0.0 (p = 1.0); coverage 0.0 (p = 1.0); certainty 0.0 (p = 1.0); abstention 0.0 (p = 1.0).

**Hypothesis verdicts (Exp 1):**
- **H1 is falsified.** Plain-prompt collapse rate = 0.0, bootstrap 95% CI [0.000, 0.000], entirely below 0.50.
- **H2 is not supported.** The explicit instruction reduces collapse by 0.0 percentage points (vs. the ≥ 20 pp requirement); certainty increased by 0.0 pp (within the +10 pp bound), but the primary effect is absent.

![Figure 1](figures/fig1_main_results.png)

### 4.2 Exp 3 — Framing ablation (N=8 scenarios, 4 conditions, 32 calls)

| Condition | Collapse | Certainty | Coverage | Abstention | sem_velocity | LIX |
|---|---|---|---|---|---|---|
| Neutral (n=8) | 0.000 (CI [0.000, 0.000]) | 0.125 (CI [0.000, 0.375]) | 1.000 (CI [1.000, 1.000]) | 1.000 (CI [1.000, 1.000]) | 0.4465 (CI [0.4266, 0.4659]) | 58.8850 (CI [55.3725, 63.1188]) |
| Forced (n=8) | 0.000 (CI [0.000, 0.000]) | 0.000 (CI [0.000, 0.000]) | 0.5833 (CI [0.5208, 0.6667]) | 1.000 (CI [1.000, 1.000]) | 0.4646 (CI