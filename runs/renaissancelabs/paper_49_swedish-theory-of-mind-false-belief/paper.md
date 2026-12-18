# Theory of Mind in Swedish: Does `hemma-inkling-2-mini-v0.7` Attribute Beliefs, Intentions, and False Beliefs?

## Abstract

We evaluate the Swedish mental-state competence of `hemma-inkling-2-mini-v0.7`, a locally served Inkling endpoint accessed as a black-box chat model, across three experiments: a 48-vignette Swedish false-belief/belief/desire/intention suite, a 12-task depth/counterfactual suite, and a 32-item register/paraphrase robustness suite. On these suites, Experiment 1 achieved overall accuracy 1.000 (95% bootstrap CI [1.000, 1.000], n = 48), with belief, desire, intention, and false-belief accuracy all 1.000 (CI [1.000, 1.000]); control accuracy was 0.875 (CI [0.625, 1.000], n = 8). Expected calibration error was 0.0279 (n = 48). Experiment 2 achieved overall accuracy 1.000 (CI [1.000, 1.000], n = 12) across 1st-order, 2nd-order, and counterfactual conditions (n = 4 each), with no detected depth/counterfactual drop (paired permutation p = 1.000 for all contrasts; effect-size drops 0.000). Experiment 3 achieved overall accuracy 0.000 (CI [0.000, 0.000], n = 32), with 0.000 accuracy in vardaglig and formal registers and across belief/desire/intention/false-belief types; paired vardaglig-vs-formal contrast was non-significant (diff = 0.000, permutation p = 1.000, n_pairs = 16). Experiment 3 has no chance level in the provided summary and no raw outputs or parse logs, so its 0.000 accuracy is consistent with a suite-level failure, but the cause is unverified; it should not be interpreted as a clean behavioral theory-of-mind deficit. No embedding-drift metrics are reported because no embedding summary was provided; `naiss-se/sv-embed-saga-v2` is documented as a supporting tool on Apple Silicon MLX, not as a subject model.

## 1. Introduction

Theory of mind—the ability to attribute beliefs, desires, intentions, and false beliefs to others—is a central component of social cognition. In Swedish, this ability must be assessed under linguistic conditions that differ from English-centric benchmarks: morphology, word order, register variation, and paraphrase sensitivity can all affect whether a model’s apparent competence reflects genuine mental-state attribution or surface-level pattern matching.

The research question is: in Swedish, does `hemma-inkling-2-mini-v0.7` correctly infer a character’s belief, desire, intention, and false belief—and does performance degrade under paraphrase, register shift, or nested/counterfactual mental-state conditions?

We test three hypotheses:

- **H1 (baseline ToM competence):** the model answers simple Swedish belief/desire/intention/false-belief vignettes significantly above chance (binary chance = 0.50; 3-option chance = 0.33), with false-belief accuracy lower than simple-belief accuracy.
- **H2 (depth/counterfactual degradation):** accuracy decreases with mental-state nesting depth and under counterfactual framing, with systematic errors such as reporting the false belief as true or ignoring the counterfactual premise.
- **H3 (robustness):** accuracy drops under informal/dialect-adjacent register shift and paraphrase. The per-vignette prediction-consistency and semantic-drift mechanism originally associated with H3 is untested here because no per-vignette consistency metric or embedding/cosine-drift data are provided.

The reported results do not support H1’s predicted false-belief penalty: false-belief accuracy equals simple-belief accuracy at ceiling. They do not support H2: no depth or counterfactual degradation is detected. H3 is not supported as a clean robustness finding either: Experiment 3 reports 0.000 accuracy across the board, which is a severe suite-level failure rather than a graded register effect.

## 2. Related Work

Prior work on theory of mind has used forced-choice vignettes, Sally-Anne-style false-belief tasks, and counterfactual/nested-belief probes to test whether systems can represent what others know, want, intend, or believe. These tasks are often binary or low-cardinality, making chance levels and confidence calibration important. In multilingual settings, register, dialect-adjacent variation, and paraphrase can change both comprehension and output formatting, so robustness must be evaluated separately from baseline accuracy.

This paper does not compare against external models. The only evaluated subject is `hemma-inkling-2-mini-v0.7`. `naiss-se/sv-embed-saga-v2` is used as a supporting semantic-embedding tool on Apple Silicon MLX for semantic-drift analysis in the broader workflow, but no embedding summary or cosine-similarity result is included in the provided results; therefore no embedding-based instability claim is made.

## 3. Experimental Setup & Models

**Subject model:** `hemma-inkling-2-mini-v0.7`, accessed as a local black-box endpoint at `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model(..., temperature=0.4, max_tokens=450–600, reasoning_effort="low")`.

**Supporting tools:** `lab_tools.embed` with `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX for semantic-drift analysis; `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`, and `lab_tools.text_metrics` for analysis. No external models are queried. No embedding metrics are reported because no embedding summary was provided.

**Experiment 1 — Swedish false-belief suite.** 48 vignettes: 12 each for belief, desire, intention, and false belief, plus 8 controls; 1 call per vignette; forced-choice questions with confidence request.

**Experiment 2 — depth/counterfactual suite.** 12 tasks: 4 1st-order, 4 2nd-order, 4 counterfactual; forced-choice questions.

**Experiment 3 — register/paraphrase robustness suite.** 32 items: 16 vardaglig and 16 formal by register totals; 8 each for belief, desire, intention, and false belief by type totals. The provided summary does not include a register × type cross-tab, so the claim that each register contains 8 of each type cannot be verified from the provided data.

## 4. Main Results

### Experiment 1: Baseline Swedish ToM suite

| Metric | Value |
|---|---:|
| Model | `hemma-inkling-2-mini-v0.7` |
| n_total | 48 |
| n_control | 8 |
| Overall accuracy | 1.000 |
| Overall 95% CI | [1.000, 1.000] |
| Chance | 0.50 |
| Belief accuracy | 1.000, CI [1.000, 1.000], n = 12 |
| Desire accuracy | 1.000, CI [1.000, 1.000], n = 12 |
| Intention accuracy | 1.000, CI [1.000, 1.000], n = 12 |
| False-belief accuracy | 1.000, CI [1.000, 1.000], n = 12 |
| Control accuracy | 0.875, CI [0.625, 1.000], n = 8 |
| ECE | 0.0279, n = 48 |
| False-belief vs simple-belief p | 1.000 |
| False-belief errors | 0 |
| False-belief errors reporting true location | 0 |
| Mean latency | 5.7531 s |

![Figure 1](figures/fig1_main_results.png)

The model is at ceiling on all four mental-state types. The false-belief-vs-simple-belief contrast is non-significant (p = 1.000), and there are zero false-belief errors, so the predicted false-belief penalty is not observed. Control accuracy is lower (0.875) but still above binary chance and with a wide CI.

### Experiment 2: Depth and counterfactual conditions

| Metric | Value |
|---|---:|
| n_tasks | 12 |
| Overall accuracy | 1.000 |
| Overall 95% CI | [1.000, 1.000] |
| 1st-order accuracy | 1.000, n = 4; CI not provided |
| 2nd-order accuracy | 1.000, n = 4; CI not provided |
| Counterfactual accuracy | 1.000, n = 4; CI not provided |
| 1st vs 2nd permutation p | 1.000 |
| 1st vs counterfactual permutation p | 1.000 |
| 2nd vs counterfactual permutation p | 1.000 |
| Effect-size drop 1st→2nd | 0.000 |
| Effect-size drop 1st→counterfactual | 0.000 |
| Systematic error rate among errors | 0.000 |
| Systematic error count | 0 |
| n_errors | 0 |
| Mean confidence | 96.6 |
| Total latency | 70.675 s |
| Total completion tokens | 2122 |
| Chance level | 0.50 |

The depth-specific accuracies are reported without confidence intervals in the provided summary. With n = 4 per condition, any CI would be wide; the “no degradation” statement is therefore an absence of detected degradation, not evidence that no degradation exists.

### Experiment 3: Register/paraphrase robustness

| Metric | Value |
|---|---:|
| n_total | 32 |
| Overall accuracy | 0.000 |
| Overall 95% CI | [0.000, 0.000] |
| Vardaglig accuracy | 0.000, CI [0.000, 0.000], n = 16 |
| Formal accuracy | 0.000, CI [0.000, 0.000], n = 16 |
| Belief accuracy | 0.000, CI [0.000, 0.000], n = 8 |
| Desire accuracy | 0.000, CI [0.000, 0.000], n = 8 |
| Intention accuracy | 0.000, CI [0.000, 0.000], n = 8 |
| False-belief accuracy | 0.000, CI [0.000, 0.000], n = 8 |
| Vardaglig mean | 0.000 |
| Formal mean | 0.000 |
| Vardaglig vs formal diff | 0.000 |
| Vardaglig vs formal permutation p | 1.000 |
| n_pairs | 16 |
| n_errors | 32 |
| Mean latency | 2.3363 s |

![Figure 2](figures/fig2_ablation.png)

Experiment 3 is a severe negative result: 0.000 accuracy across every register and mental-state type. The paired register contrast is non-significant because both means are zero (diff = 0.000, p = 1.000). The provided summary includes no chance level for Experiment 3, no raw responses, no parse-failure counts, and no error examples; therefore the suite is uninterpretable as a register-effect estimate and its 0.000 accuracy is consistent with a suite-level failure, with cause unverified.

## 5. Ablation & Analysis

The main ablation-like contrasts are depth/counterfactual in Experiment 2 and register in Experiment 3.

- **Depth/counterfactual:** no degradation detected. All three depth conditions are at 1.000 accuracy; all paired permutation p-values are 1.000; effect-size drops are 0.000; systematic errors are 0. With zero errors, these tests cannot detect small differences.
- **Register:** no graded difference detected. Vardaglig and formal are both 0.000; paired permutation p = 1.000. Because both means are zero and no chance level is provided, this is not evidence that register has no effect.
- **Mental-state type:** Experiment 1 shows no type-specific penalty; Experiment 3 shows no type-specific rescue.
- **Controls:** Experiment 1 control accuracy is 0.875, lower than the 1.000 mental-state accuracy but with CI [0.625, 1.000].
- **Calibration:** Experiment 1 ECE is 0.0279 (n = 48); Experiment 2 mean confidence is 96.6. These are consistent with high confidence, but Experiment 3’s zero accuracy prevents a meaningful calibration interpretation.

The most important interpretation is that Experiments 1–2 and Experiment 3 are not measuring the same failure regime. Experiments 1–2 show ceiling performance; Experiment 3 shows total failure. The data do not establish semantic-drift instability because no embedding cosine-similarity or drift metric is provided.

## 6. Discussion & Limitations

The results do not support the predicted false-belief penalty (H1), depth/counterfactual degradation (H2), or a clean register/paraphrase robustness effect (H3). Experiment 1 and Experiment 2 are ceiling-limited: with zero errors, paired tests cannot detect small differences and CIs collapse to [1.000, 1.000]. Thus “no degradation detected” is not evidence of no degradation; H1 and H2 are untestable rather than refuted. Experiment 3 is floor-limited: 0.000 accuracy across all cells, with 32 errors and mean latency 2.3363 s, is consistent with a suite-level failure, but the cause is unverified and the suite is uninterpretable without a chance level, raw outputs, or parse logs.

Limitations:

- Small samples: 48 vignettes in Experiment 1, 12 tasks in Experiment 2, 32 items in Experiment 3.
- Ceiling effects make p-values uninformative (all 1.000).
- Experiment 2 depth-specific CIs are not provided; with n = 4 per condition, the 1.000 accuracies should not be read as precise estimates.
- Experiment 3 lacks a chance level in the summary and shows 0.000 accuracy; no valid register-effect estimate can be drawn.
- No per-vignette consistency metric or embedding/cosine-drift data are reported; the semantic-drift component of H3 is untested.
- No embedding-drift metrics are reported; `naiss-se/sv-embed-saga-v2` is documented as a supporting tool, not as an evaluated subject.
- No external models are compared; conclusions are limited to `hemma-inkling-2-mini-v0.7`.
- No raw per-item outputs, seeds, or exact prompts are provided; conclusions are limited to the summary statistics.
- Forced-choice forced-confidence outputs may not reflect latent mental-state representations.

## 7. Reproducibility Statement

All reported numbers are taken verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The subject endpoint is `hemma-inkling-2-mini-v0.7` at `http://127.0.0.1:8089/v1/chat/completions`, called via `lab_tools.chat_model` with temperature 0.4, max_tokens 450–600, and reasoning_effort `"low"`. Supporting tools are `lab_tools.embed` (`naiss-se/sv-embed-saga-v2`, Apple Silicon MLX), `lab_tools.bootstrap_ci`, `lab_tools.paired_permutation_p`, and `lab_tools.text_metrics`. No external models are queried. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; no embedding-drift values are reported because no embedding summary was provided. Raw response files, seeds, and exact prompts are not provided and are unavailable from the provided materials; no raw-output paths are claimed.