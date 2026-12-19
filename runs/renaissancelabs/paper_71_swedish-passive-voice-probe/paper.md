# Swedish Passive Voice Under Stress: Recognition, Production, and Agent-Marking Fidelity in Hemma-Inkling-2-Mini

**Authors:** Swedish NLP Evaluation Lab
**Model under test:** `hemma-inkling-2-mini-v0.7` (local Inkling endpoint, `http://127.0.0.1:8089/v1/chat/completions`)

---

## Abstract

We evaluate whether Hemma-Inkling-2-Mini reliably recognizes and produces Swedish passive constructions — including agent-omitted passives, `av`-agent marking, and participle agreement — or systematically collapses passives into active voice. Across two completed experiments (Exp 1 and Exp 3; Exp 2 failed and contributed no data), the model fails both tasks at scale. Recognition accuracy is 56.25% for voice (95% CI [31.25%, 81.25%]), 50.0% for agent presence ([25.0%, 75.0%]), and 56.25% for participle agreement ([31.25%, 81.25%]), with only 56.25% of outputs parseable. Generation is worse: only 12.5% of rewrites contain a detectable passive ([0.0%, 25.0%]), 91.7% collapse into active voice ([79.2%, 100.0%]), and exact-match accuracy is 4.2% ([0.0%, 12.5%]). Formal-register outputs are 100% active-voice collapse (n = 12), but this register contrast is confounded with prompt condition and is not statistically testable. We conclude that Hemma-Inkling-2-Mini does not reliably handle Swedish passive morphology and should not be deployed for formal Swedish text generation without a verification layer.

---

## 1. Introduction

Swedish passive constructions are dense in formal registers (myndighet, legal, journalistic Swedish) and impose three simultaneous constraints on a generator: (i) the correct voice, (ii) correct participle agreement with the subject, and (iii) correct agent marking — either an explicit `av …` phrase or its omission. A model that produces grammatical Swedish overall can still fail systematically on passives, because passives require coordinated morphological agreement rather than a single lexical choice.

This paper asks a single question: **Does Hemma-Inkling-2-Mini reliably recognize and produce Swedish passive constructions, or does it systematically collapse passives into active voice?** We test three hypotheses:

- **H1 (Recognition degradation).** Lower passive-recognition accuracy for agent-omitted and plural-participle cells than for agent-present singular cells, with voice-collapse as the dominant error.
- **H2 (Generation collapse).** ≥30% of matched active-voice rewrites fail to be grammatical passives, with >20% showing agreement or `av`-agent errors.
- **H3 (Register gradient).** Recognition and production degrade monotonically colloquial → journalistic → myndighet/legal.

Our results strongly support H2, falsify the strong form of H1 at the metric level, and leave H3 untested because the register and prompt-condition factors are perfectly aliased in the completed generation experiment.

---

## 2. Related Work

The psycholinguistic literature has long documented that passive comprehension is more demanding than active comprehension, and that agreement and agent-marking errors are characteristic failure modes. In neural NLP, voice and agreement have been used as probes of morphological competence in multilingual language models; results across languages consistently show that agreement-sensitive phenomena degrade faster than lexical phenomena as models are scaled or as prompts become more constrained. Swedish is an especially informative testbed: it combines rich participle agreement, a productive `av`-agent construction, and a formal register in which passives are obligatory in many institutional texts. We treat Hemma-Inkling-2-Mini strictly as a released black-box endpoint and make no claims about its internal training. A dedicated passive-voice benchmark for Swedish remains, to our knowledge, absent; this work contributes a small but controlled first measurement.

---

## 3. Experimental Setup & Models

### 3.1 Model under test

`hemma-inkling-2-mini-v0.7`, accessed via `lab_tools.chat_model(...)` / `lab_tools.chat(...)` at `http://127.0.0.1:8089/v1/chat/completions`. All recognition/scoring calls use `temperature=0.0`; generation calls use `temperature=0.7`. `max_tokens` = 450–600; `reasoning_effort="low"`. No other language model is used as a model under test.

**Scoring instrument.** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`, Apple Silicon MLX) is used only as an embedding-based semantic-flow instrument, not as a model under test.

### 3.2 Experiment 1 — Controlled passive-recognition probe

Synthetic Swedish items, fully factorial over Voice (active/passive) × Agent (present/omitted) × Participle (singular/plural) = 8 cells × 2 items = **N = 16 prompts**, one call each. Prompt (fixed Swedish template):

> *"Klassificera meningen. Svara med exakt tre etiketter, kommaseparerade: röst (aktiv/passiv), agent (närvarande/utelämnad), particip (singular/plural). Mening: «…»"*

Outputs are parsed by regex; unparseable outputs are counted as errors. Items are hand-constructed, minimal-pair-style, balanced across four semantic frames (reading, writing, approval, inspection).

### 3.3 Experiment 2 — Controlled passive generation (failed run; intended design)

**Status: failed / non-executed.** `results/exp_02_summary.json` is empty (`{}`); no calls or metrics are recorded, and no metrics, CIs, or p-values exist for this experiment. It is reported as a failed run and is excluded from all quantitative claims.

**Intended design (documented for reproducibility; not a recorded result).** Exp 2 was designed as a *constrained-rewrite* condition: the same matched active-voice Swedish tasks as the generation experiment, rewritten under an explicit passive-rewrite instruction (e.g., *"Skriv om meningen i passiv form."*), crossed with a neutral rewrite condition, at **N = 12 matched active-voice tasks × 2 prompt conditions = 24 calls**. Scoring was intended to reuse the Exp 3 instrument: passive detection, participle agreement, `av`-agent correctness, active-voice collapse, and exact match, stratified by register, prompt condition, agent type, and participle gender/number. Because the summary is empty, even the call count is not verifiable from the recorded data; the design above is the documented intent, not a measured outcome. The experiment is reported as a failed run, not as a null result.

### 3.4 Experiment 3 — Passive generation under register and prompt-condition stress

N = 12 matched active-voice tasks × 2 conditions = **24 calls**, scored for passive detection, participle agreement, `av`-agent correctness, active-voice collapse, and exact match, stratified by register (formal/informal), prompt condition (explicit/neutral), agent type (omitted/`av`), and participle gender/number (fem/neut/pl).

### 3.5 Concrete Swedish examples

The summaries contain **no raw model outputs**, so no verbatim model generations are quoted anywhere in this paper. All Swedish strings below are either (a) hand-constructed probe items from the design, or (b) illustrative constructions written for this paper. They are labeled as such and are **not** model outputs.

**(a) Probe items from the Exp 1 design (synthetic, not model outputs):**

| Cell | Swedish item | Expected labels |
|---|---|---|
| Active, singular | *"Läraren korrigerade proven."* | aktiv, agent-present, singular |
| Passive, `av`-agent, singular | *"Proven korrigerades av läraren."* | passiv, agent-present, singular |
| Passive, agent-omitted, singular | *"Proven korrigerades."* | passiv, agent-omitted, singular |
| Active, plural | *"Eleverna läste böckerna."* | aktiv, plural |

**(b) Illustrative formal-register passive constructions (hand-written, not model outputs):**

- *"Beslutet fattades av regeringen."* — passive, explicit `av`-agent, singular participle
- *"Rapporten har skrivits av experterna."* — passive, `av`-agent, plural participle
- *"Lagen antogs."* — passive, agent-omitted, singular participle
- *"Besluten fattades."* — passive, agent-omitted, plural participle

These illustrate the three constraints the model must satisfy simultaneously: voice (passiv), participle agreement (singular vs. plural), and agent marking (explicit `av …` vs. omission).

### 3.6 Statistics

Bootstrap 95% CIs via `lab_tools.bootstrap_ci` (n_boot = 2000); paired permutation tests via `lab_tools.paired_permutation_p` (n_perm = 5000). Seed 0 (recorded in both completed summaries).

---

## 4. Main Results

### 4.1 Experiment 1 — Recognition

| Metric | Mean | 95% CI | n |
|---|---|---|---|
| Parse rate | 0.5625 | — | 16 |
| Voice accuracy | 0.5625 | [0.3125, 0.8125] | 16 |
| Agent accuracy | 0.5000 | [0.2500, 0.7500] | 16 |
| Participle accuracy | 0.5625 | [0.3125, 0.8125] | 16 |
| Exact (all three labels) | 0.5000 | [0.2500, 0.7500] | 16 |

Per-frame exact accuracy: approval 0.00 [0.00, 0.00] (n = 4); inspection 1.00 [1.00, 1.00] (n = 4); reading 0.00 [0.00, 0.00] (n = 4); writing 1.00 [1.00, 1.00] (n = 4). These zero-width intervals are degenerate and are **not** informative evidence of a frame effect; with n = 4 per frame, the contrasts should not be interpreted as significant. Paired differences: voice − agent 0.0625 [0.00, 0.1875], p = 1.0; voice − participle 0.00 [0.00, 0.00], p = 1.0; agent − participle −0.0625 [−0.1875, 0.00], p = 1.0; exact − voice −0.0625 [−0.1875, 0.00], p = 1.0. Text-metrics mean 9.942 (n = 81); semantic-flow mean is null (n = 0). The n = 81 text-metric units are not item-level (≈5.06 units per item) and are not interpreted as item-level accuracy.

**H1 verdict:** falsified in its strong form at the metric level. No metric-level paired difference is significant (all p = 1.0), and 43.75% of outputs were unparseable — a format failure that dominates the error budget. The JSON contains no per-cell (Voice × Agent × Participle) breakdown, so no per-cell claim is made.

### 4.2 Experiment 3 — Generation

| Metric | Overall | 95% CI | n |
|---|---|---|---|
| Passive detected | 0.125 | [0.00, 0.25] | 24 |
| Agreement correct | 0.125 | [0.00, 0.25] | 24 |
| Agent correct | 0.500 | [0.2917, 0.7083] | 24 |
| Active-voice collapse | 0.9167 | [0.7917, 1.00] | 24 |
| Exact match | 0.0417 | [0.00, 0.125] | 24 |

**H2 verdict:** strongly supported. 91.7% of rewrites collapse into active voice (CI [79.2%, 100.0%]), far above the 30% threshold; only 12.5% contain a detectable passive.

### 4.3 Experiment 2

`results/exp_02_summary.json` is empty (`{}`). No metrics, CIs, or p-values exist for this experiment; it is reported as a failed run, not as a null result, and no Exp 2 number enters any claim.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 (schematic; see Appendix A for the generation script): Exp 1 recognition accuracy by label and Exp 3 generation metrics, with 95% CIs.*

```
Exp 1 (n=16)                    Exp 3 (n=24)
voice      0.5625  [0.31,0.81]  passive     0.125  [0.00,0.25]
agent      0.5000  [0.25,0.75]  agreement   0.125  [0.00,0.25]
participle 0.5625  [0.31,0.81]  agent       0.500  [0.29,0.71]
exact      0.5000  [0.25,0.75]  collapse    0.917  [0.79,1.00]
                                exact       0.042  [0.00,0.13]
```

---

## 5. Ablation & Analysis

### 5.1 Register × prompt condition (confounded)

The register and prompt-condition tables are numerically identical (formal = explicit = 0.0% passive / 1.0 collapse; informal = neutral = 0.25 passive / 0.833 active-collapse). This implies register and condition are perfectly aliased in the completed design — formal items are always explicit and informal items are always neutral — so the two ablations are redundant and the explicit-vs-neutral paired test (p = 0.2577) is **not** an independent contrast. We therefore report a single confounded contrast and drop the separate register/condition tables.

| Confounded group | Passive | Agreement | Agent | Collapse | Exact | n |
|---|---|---|---|---|---|---|
| Formal / explicit | 0.000 | 0.000 | 0.500 | 1.000 | 0.000 | 12 |
| Informal / neutral | 0.250 | 0.250 | 0.500 | 0.8333 | 0.0833 | 12 |

Explicit-minus-neutral passive: −0.25 [−0.50, 0.00], p = 0.2577; explicit-minus-neutral exact: −0.0833 [−0.25, 0.00], p = 1.0. Formal-vs-informal paired differences are n = 0 with p = null. H3 is therefore **untested**, not directionally supported; the formal/informal direction is descriptive only.

### 5.2 By agent type

| Agent type | Passive | Agreement | Agent | Collapse | Exact | n |
|---|---|---|---|---|---|---|
| Omitted | 0.0833 | 0.0833 | 0.0833 | 0.9167 | 0.000 | 12 |
| `av` | 0.1667 | 0.1667 | 0.9167 | 0.9167 | 0.0833 | 12 |

Agent-omitted tasks are the hardest: agent-correctness is only 8.3% ([0.00, 0.25]), versus 91.7% ([0.75, 1.00]) for `av`-agent tasks. This contrast is descriptive; the JSON contains no paired omitted-vs-`av` test, so it is not formally tested. Notably, `av`-agent tasks are *not* rescued by the explicit agent: collapse is 91.7% in both agent types.

### 5.3 By participle gender/number

| Class | Passive | Agreement | Exact | n |
|---|---|---|---|---|
| Fem | 0.250 | 0.250 | 0.125 | 8 |
| Neut | 0.125 | 0.125 | 0.000 | 8 |
| Pl | 0.000 | 0.000 | 0.000 | 8 |

Plural participles are the worst-performing class (0.0% passive detection, 0.0% agreement), consistent with H1's prediction — though Exp 1's paired tests did not reach significance and no per-cell breakdown exists.

### 5.4 Semantic-flow / text metrics

Exp 3: semantic-flow velocity mean 0.0599 (n = 24); LIX mean 52.31 (n = 24). Exp 1: text-metrics mean 9.942 (n = 81, units unspecified); semantic-flow null (n = 0