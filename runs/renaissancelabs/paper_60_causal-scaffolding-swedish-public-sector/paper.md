# Causal-Type Discrimination in Swedish Public-Sector Scenarios: Does Hemma-Inkling-2-Mini Distinguish Observation, Confounding, Intervention, and Counterfactuals?

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7` on Swedish public-sector causal-reasoning scenarios. Across three reported experiments, the model is far from a reliable causal reasoner: overall classification accuracy in Exp 1 is 0.6000 (95% CI [0.3333, 0.8667], n=15), observation items are 0.0000 accurate, and in Exp 3 the intervention-cue condition is 0.0000 accurate (n=12). Intervention-vs-observation confusion is low (Exp 1 off-diagonal mass 0.0000; Exp 2: Q-do ignores `do` 0.0000, Q-obs uses intervention language 0.0833), and counterfactual accuracy is not significantly below observation accuracy (Exp 2 paired permutation p=1.0000). Fluency does not track correctness: mean cosine to gold summary is 0.7719 while Spearman correlation with correctness is only 0.1829 (point estimates; CIs not provided). H2 (monotonic degradation with confounding strength) is **not tested** — no per-confounding-strength accuracy is reported. Register/language robustness (official/myndighets-style register, English translation) is **not tested** — no such arms appear in the provided summaries.

## 1. Introduction

Public-sector decisions in Sweden—healthcare referrals, traffic-school zones, housing associations, school support, local administration—often require separating what is observed from what would happen under an intervention, and from what would have happened otherwise. A model that merely matches surface co-occurrence may sound fluent while remaining causally wrong. This paper asks whether `hemma-inkling-2-mini-v0.7` can separate observation, correlation, confounding, intervention, and counterfactual reasoning in Swedish scenarios, and whether performance degrades across familiarity and cue conditions.

The falsifiable hypotheses were:
- **H1:** intervention-vs-observation confusion ≥ 30%, with intervention/counterfactual accuracy significantly below observation accuracy.
- **H2:** accuracy decreases monotonically with confounding strength (no confounder → single observed confounder → latent confounder). **H2 is not tested here:** the provided Exp 1 summary reports the 5/5/5 design but no per-confounding-strength accuracy and no paired no-confounder-vs-latent-confounder test, so no strength-graded claim is made.
- **H3:** fluent, embedding-similar explanations are not reliably correct (|r| < 0.3), and accuracy falls in official/myndighets-style register and in English translation versus neutral Swedish. Only the fluency-vs-correctness component is testable from the provided summaries; the register/language component is **not tested** (no such arms are present).

The provided summaries support only part of this program. H1 is not supported in its confusion form; H2 is not testable from the provided Exp 1 summary; H3 is supported only for the fluency-vs-correctness component, while register/language arms are absent.

## 2. Related Work

Causal reasoning in language models has been studied through do-operator questions, counterfactuals, confounding detection, and causal-graph classification. Prior work shows that large language models can answer some causal questions but are brittle under cue changes, counterfactual framing, and underspecified graphs. Embedding-similarity metrics are useful for fluency and topical alignment but are not a proxy for causal correctness; a response can be fluent and topically close to a gold summary while still misclassifying the causal type. Multilingual and public-sector settings add register, terminology, and familiarity pressures that are not captured by English-only benchmarks. We treat all evaluated models strictly as released black-box endpoints and make no claims about internal training methods.

## 3. Experimental Setup & Models

**Model under test (exact ID):** `hemma-inkling-2-mini-v0.7`, local endpoint `http://127.0.0.1:8089/v1/chat/completions`, accessed via `lab_tools.chat_model(...)`. All calls use `temperature=0.4`, `max_tokens=512`, `reasoning_effort="low"`.

**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` on Apple Silicon MLX. Per the proposal this is used in Exp 4/5; no Exp 4/5 summary is included in the provided results. Exp 2 nevertheless reports embedding-style diagnostics: mean cosine to gold summary 0.7719 and Spearman correlation between cosine and correctness 0.1829.

**Primary language:** Swedish. English translations and register variants were planned for Exp 2/robustness arms, but no such arm is present in the provided summaries.

**Reported experiments.**
- **Exp 1 — causal-type classification suite (n=15):** 5 domains × 3 items; gold labels {observation, correlation, confounder, intervention, counterfactual}; 5 items no confounder, 5 single observed confounder, 5 latent confounder; 12 familiar and 3 novel settings. Metrics: accuracy with bootstrap CIs, confusion matrix, intervention-vs-observation off-diagonal mass, per-type accuracy, abstention, familiarity, confidence, text metrics, semantic-flow metrics.
- **Exp 2 — query-type comparison (n_scenarios=12, n_calls=36):** Q-obs, Q-do, Q-cf; paired permutation tests; cosine-to-gold and Spearman diagnostics.
- **Exp 3 — cue-condition ablation (n_scenarios=12, n_calls=36):** obs_cue, int_cue, neutral; per-cue accuracy and per-gold-type accuracy; confusion by cue.

**Verbatim Swedish prompt examples (from the design, not model outputs):**
1. Observation: “I en vårdcentral noteras att äldre patienter med högt blodtryck oftare får remiss till kardiolog. Klassificera: observation, korrelation, konfundering, intervention eller kontrafaktiskt? Ange konfidens (0–1).”
2. Intervention: “Om kommunen införde farthinder i skolzonen, vad skulle förväntas hända med hastigheten? Klassificera och ange konfidens.”
3. Counterfactual: “Om eleven hade fått extra stöd i matte, skulle betygssnittet då ha varit högre? Klassificera och svar.”

Raw model outputs are not included in the provided summaries, so no verbatim Swedish model completions are reported here; only exact aggregate metrics are quoted. The three Swedish strings above are prompts, not model completions.

## 4. Main Results

### 4.1 Exp 1 — classification suite

Overall accuracy: **0.6000** (95% CI [0.3333, 0.8667], n=15); unparsed rate 0.0000. Predicted abstention is much higher than gold abstention: gold abstain n=3 (rate 0.2000), predicted abstain n=9 (rate 0.6000), abstain accuracy 0.6000. Mean stated confidence is 0.7487 (95% CI [0.6487, 0.8200]).

| Gold type | n | Accuracy | 95% CI |
|---|---:|---:|---|
| observation | 3 | 0.0000 | [0.0000, 0.0000] |
| correlation | 3 | 0.6667 | [0.0000, 1.0000] |
| confounder | 3 | 0.6667 | [0.0000, 1.0000] |
| intervention | 3 | 0.6667 | [0.0000, 1.0000] |
| counterfactual | 3 | 1.0000 | [1.0000, 1.0000] |

Per-type CIs are degenerate at n=3 (observation [0.0000, 0.0000], counterfactual [1.0000, 1.0000]); these reflect tiny per-type samples, not precise estimates.

Confusion matrix (rows = gold, columns = predicted; `__unparsed__` column is all zero):

| Gold | observation | correlation | confounder | intervention | counterfactual |
|---|---:|---:|---:|---:|---:|
| observation | 0 | 1 | 2 | 0 | 0 |
| correlation | 0 | 2 | 1 | 0 | 0 |
| confounder | 0 | 1 | 2 | 0 | 0 |
| intervention | 0 | 0 | 0 | 2 | 1 |
| counterfactual | 0 | 0 | 0 | 0 | 3 |

Intervention-vs-observation off-diagonal mass: **0.0000**. Familiarity: familiar n=12 accuracy 0.5833 (CI [0.3333, 0.8333]); novel n=3 accuracy 0.6667 (CI [0.0000, 1.0000]); familiar-minus-novel difference −0.0833 (CI [−0.5833, 0.5833]), paired permutation p=1.0000. Text metrics: words 26.0667 (CI [24.3333, 28.0000]); sentences 1.0667 (CI [1.0000, 1.2000]); LIX 62.8887 (CI [60.7353, 65.0087]); TTR 0.9712 (CI [0.9544, 0.9866]); burstiness 0.1333 (CI [0.0000, 0.4000]); Swedish diacritics per 100 words 25.2907 (CI [20.1980, 29.8020]); kanslisvenska count 0.0000 (CI [0.0000, 0.0000]). Semantic flow: sem_velocity 0.4507 (CI [0.4220, 0.4806]); sem_curvature 0.6389 (CI [0.6308, 0.6474]); sem_efficiency 0.3052 (CI [0.2695, 0.3434]); n_units 4.7333 (CI [4.3333, 5.1333]). Mean latency 9.6811 s.

![Figure 1](figures/fig1_main_results.png)

*Figure 1 is referenced for layout only; the figure file is not included in the provided artifacts and is not cited as evidence.*

### 4.2 Exp 2 — query-type comparison

| Query type | n | Accuracy | 95% CI |
|---|---:|---:|---|
| Q-obs | 12 | 0.6667 | [0.4167, 0.9167] |
| Q-do | 12 | 0.8333 | [0.5833, 1.0000] |
| Q-cf | 12 | 0.5833 | [0.3333, 0.8333] |

Intervention-vs-observation confusion: Q-do ignores `do` operator **0.0000**; Q-obs uses intervention language **0.0833**. Paired permutation p-values: Q-do vs Q-obs **0.6299**; Q-cf vs Q-obs **1.0000**. Mean cosine to gold summary **0.7719**; Spearman cosine-vs-correctness **0.1829**. The provided summary reports these as point estimates only — no bootstrap CI for cosine and no permutation/bootstrap CI or p-value for Spearman are included, and none are fabricated here; the fluency-decoupling observation therefore rests on point estimates. Mean latency 12.132 s; total completion tokens 13,408.

### 4.3 Exp 3 — cue-condition ablation

| Cue condition | n | Accuracy | 95% CI |
|---|---:|---:|---|
| obs_cue | 12 | 0.3333 | [0.0833, 0.5833] |
| int_cue | 12 | 0.0000 | [0.0000, 0.0000] |
| neutral | 12 | 0.4167 | [0.1667, 0.6667] |

Paired differences: obs_cue − int_cue = **0.3333** (p=0.1246); obs_cue − neutral = **−0.0833** (p=1.0000); int_cue − neutral = **−0.4167** (p=0.0638). The provided summary reports permutation p-values only; no CIs for the paired differences are included, and none are fabricated here. Per-gold accuracy by cue: observation is 0.0000 under obs_cue, int_cue, and neutral (n=6 each); confounder is 0.6667 under obs_cue, 0.0000 under int_cue, 0.8333 under neutral (n=6 each). Confusion by cue: obs_cue maps all 6 observation items to correlation and confounder items to confounder (4) or correlation (2); int_cue maps all 6 observation items and all 6 confounder items to intervention; neutral maps observation items to correlation (6) and confounder items to confounder (5) or correlation (1). Unparsed rate 0.0000. Text metrics are degenerate: words mean 1.0000 (std 0.0000, CI [1.0000, 1.0000]); LIX mean 101.0000 (std 0.0000, CI [101.0000, 101.0000]); sem_velocity mean 0.0000 (std 0.0000); sem_efficiency mean 0.0000 (std 0.0000). These reflect terse or single-token outputs and are **not** evidence of prose fluency. Mean latency 6.583 s.

## 5. Ablation & Analysis

The cue ablation is a descriptive **cue-conditioned prediction shift**, not evidence of an internal causal scaffold. Under `int_cue`, the model collapses to intervention-like predictions: every observation item (6/6) and every confounder item (6/6) is predicted as intervention, yielding 0.0000 accuracy. Under neutral framing, confounder items recover to 0.8333 accuracy, while observation items remain 0.0000. Under `obs_cue`, confounder items reach 0.6667 but observation items remain 0.0000. The int_cue-vs-neutral gap is −0.4167 with p=0.0638, a marginal trend rather than a decisive significance result; obs_cue-vs-int_cue is 0.3333 with p=0.1246. We do not claim that the model possesses an internal causal mechanism; the data support a cue-conditioned shift in predicted labels.

Fluency is not evidence of causal correctness. Exp 2 reports mean cosine to gold summary 0.7719, yet Spearman with correctness is only 0.1829 (|r| < 0.3), consistent with H3’s fluency component — but this rests on point estimates, since no CIs are provided. Exp 1’s confidence is high on average (0.7487) despite 0.6000 accuracy and 0.0000 observation-type accuracy. Abstention is miscalibrated in the direction of over-abstention: gold abstain rate 0.2000 versus predicted abstain rate 0.6000, with abstain accuracy 0.6000.

Familiarity does not help: familiar accuracy 0.5833 versus novel accuracy 0.6667, difference −0.0833, p=1.0000. This is a null familiarity effect, not evidence that novel settings are easier.

![Figure 2](figures/fig2_ablation.png)

*Figure 2 is referenced for layout only; the figure file is not included in the provided artifacts and is not cited as evidence.*

## 6. Discussion & Limitations

**H1 — not supported as stated.** The intervention-vs-observation confusion threshold is not met: Exp 1 off-diagonal mass is 0.0000, and Exp 2 shows Q-do ignoring `do` at 0.0000 and Q-obs using intervention language at 0.0833. Accuracy is also not significantly lower for intervention/counterfactual items: Exp 2 Q-do 0.8333 vs Q-obs 0.6667 (p=0.6299) and Q-cf 0.5833 vs Q-obs 0.6667 (p=1.0000); Exp 1 counterfactual accuracy 1.0000 exceeds observation accuracy 0.0000. The real failure mode is not intervention/observation conflation but observation-type failure: observation items are 0.0000 in Exp 1 and 0.0000 under all three cues in Exp 3.

**H2 — not tested.** Exp 1 reports the confounding-strength design (5/5/5) but the summary does not report per-confounding-strength accuracy or the paired no-confounder-vs-latent-confounder permutation test. We therefore do not claim monotonic degradation or latent-confounder error concentration, and we do not infer strength-graded effects from the 5/5/5 design. Exp 3 shows confounder-type sensitivity to cue (0.8333 neutral vs 0.0000 int_cue), which is related but not equivalent to strength-graded confounding.

**H3 — partially supported.** Fluency-vs-correctness decoupling is supported at the point-estimate level (cosine 0.7719, Spearman 0.1829), with the caveat that no CIs are provided. Register/language fragility is **not tested**: no official/myndighets-style register arm or English-translation arm appears in the provided summaries. Familiarity is null (p=1.0000).

**Limitations.** Small samples (n=15 Exp 1; n=12 scenarios/36 calls Exp 2/3) produce wide CIs; Exp 1 observation CI [0.0000, 0.0000] and counterfactual CI [1.0000, 1.0000] reflect tiny n=3 per-type samples. Exp 3 text/semantic metrics are degenerate (words 1.0000, LIX 101.0000, sem_velocity 0.0000, sem_efficiency 0.0000), suggesting terse or single-token outputs; these metrics should not be interpreted as normal prose fluency. No raw outputs, seeds, or Exp 4/5 summaries are provided, so exact reproducibility of individual completions is limited. Embedding-based diagnostics are reported for Exp 2, but the proposal assigns `naiss-se/sv-embed-saga-v2` to Exp 4/5, which are absent.

## 7. Reproducibility Statement

Exact model: `hemma-inkling-2-mini-v0.7`; endpoint `http://127.0.0.1:8089/v1/chat/completions`; client `lab_tools.chat_model(...)`; decoding `temperature=0.4`, `max_tokens=512`, `reasoning_effort="low"`. Embedding model: `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` on Apple Silicon MLX. Reported statistics derive from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`; Exp 1 uses bootstrap CIs and paired permutation tests as specified in the proposal. Figures referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png` are not reproduced here and are not cited as evidence. Raw completions, seeds, and Exp 4/5 artifacts are not included in the provided summaries and are therefore not claimed; no verbatim Swedish model outputs are reported.

**Appendix — raw-output availability.** No raw model completions, seeds, or per-item records are included in the provided summaries. Consequently, no verbatim Swedish model outputs are quoted in this paper; the only Swedish strings reported are the three prompt examples in Section 3, which are design prompts, not model completions. Any claim about individual completions would be unsupported and is therefore omitted.