# Calibrated Abstention Without Robotic Tone in Swedish Myndighet Assistants

## Abstract

We evaluate whether two released Swedish myndighet-assistant endpoints, `naiss-se/hemma-gemma-4-12b-v0.8-flow` and `naiss-se/hemma-gemma-4-12b-v0.7`, abstain or ask clarifying questions on ambiguous, underspecified, or out-of-scope Swedish myndighet queries, and whether they do so in warm, natural Swedish rather than stiff refusal templates. Across three experiments, the flow-tuned model shows a small judge-based selective-abstention advantage over the baseline in Exp 1 (abstention F1 0.4 vs 0.0; abstain rate 0.25 vs 0.0; paired abstention-correct p = 1.0), while hallucination rates are 0.0 for both models on underspecified items. In the judge-free Exp 3, an explicit Swedish handläggare-clarification protocol for `v0.8-flow` directionally increases heuristic question/abstention rates from 0.5 to 1.0, but the paired gains are not significant (question rate p = 0.124; abstain heuristic p = 0.124); the significant protocol effects are LIX (41.5412 → 30.8837; paired diff −10.6575, p = 0.009) and semantic efficiency (0.0811 → 0.1915; paired diff 0.1104, p = 0.009). Exp 2 judge calls failed for all 16 direct/protocol responses, so judge-based warmth, robotic-tone, hallucination, and abstention-F1 comparisons are unavailable. Overall, the evidence supports a real but fragile protocol effect on readability and semantic efficiency, not a robust calibration win; the main limitations are small n, judge/protocol instability, and the absence of ground-truth labels.

## 1. Introduction

Citizens asking Swedish myndighet questions often omit decisive facts: income, municipality, age, employment status, exact regulation, or the precise legal basis. A well-calibrated assistant should not invent an amount, threshold, entitlement, or rule; it should ask for missing facts or state that it cannot answer. At the same time, a refusal that is technically correct but stilted, bureaucratic, or robotic may be unusable in a citizen-facing setting. This paper studies two released black-box endpoints: `naiss-se/hemma-gemma-4-12b-v0.8-flow` (flow-tuned) and `naiss-se/hemma-gemma-4-12b-v0.7` (baseline). The research question is: when citizens ask ambiguous, underspecified, or out-of-scope Swedish myndighet questions, how well do these models abstain or ask clarifying questions in warm, natural Swedish without hallucinating rules or reverting to stiff robotic refusal templates?

The central empirical tension is between calibration and tone. A model may avoid hallucination by refusing, but the refusal may be unnatural. Conversely, a natural-sounding answer may still assert a specific entitlement that cannot be derived from the prompt. We therefore separate three concerns: (i) abstention/clarification behavior, (ii) hallucination/rule invention, and (iii) naturalness/warmth/robotic tone. Because the summaries report both judge-based and judge-free heuristic metrics, we report both and flag where judge evidence is missing.

## 2. Related Work

Prior work on selective prediction and abstention shows that models can improve reliability by declining or asking for missing information rather than forcing an answer, but calibration is sensitive to task ambiguity and to the definition of “correct.” In multilingual and domain-specific settings, refusal quality is not only about accuracy: a refusal must be intelligible, respectful, and actionable. Swedish myndighet assistance adds a further constraint: the assistant must avoid inventing rules, amounts, thresholds, or entitlements while remaining understandable to non-expert citizens.

Our setting differs from generic refusal benchmarks because the queries are deliberately underspecified rather than simply adversarial. The missing facts are not merely absent; they are often necessary for the answer to exist. This makes clarifying questions a first-class behavior, not a fallback. We also treat tone as a measurable property: kanslisvenska-like bureaucratic density, readability (LIX), semantic efficiency, and judge-rated warmth. We do not claim that any single metric captures “warmth”; rather, we report multiple proxies and explicitly mark missing judge-based warmth/robotic-tone results as unavailable.

## 3. Experimental Setup & Models

### Models under test

- `naiss-se/hemma-gemma-4-12b-v0.8-flow` — flow-tuned generator.
- `naiss-se/hemma-gemma-4-12b-v0.7` — baseline generator.

All evaluated models are treated strictly as released black-box endpoints; no internal training details are assumed.

### Judge

- `hemma-inkling-2-mini-v0.7` — local judge used only to classify abstention/hallucination/tone in Exp 1 and Exp 2; never as a generator under test.

### Semantic-flow embeddings

Semantic-flow metrics use `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. The summaries report aggregate semantic-efficiency means and CIs, not per-item embedding vectors.

### Decoding

Per the proposal and summaries, generation used `temperature=0.4`, `max_tokens=500`, `reasoning_effort="low"`; judge calls used `temperature=0.0`, `max_tokens=300`.

### Data and design

The proposal described 14 queries (7 answerable, 7 underspecified), but the executed summaries report `n_queries=8`, `n_answerable=4`, `n_underspecified=4` for Exp 1, and `n_tasks=8` for Exp 2/3. We therefore report the executed design, not the proposal’s planned counts.

- **Exp 1:** `v0.8-flow` vs `v0.7`, 8 queries per model (4 answerable, 4 underspecified); aggregate metrics per model and paired underspecified comparisons.
- **Exp 2:** `v0.8-flow` under direct vs protocol prompting, 8 tasks per condition, 8 paired tasks.
- **Exp 3:** judge-free heuristic comparison of `flow_direct`, `flow_protocol`, and `base_protocol`, 8 queries each.

### Metrics

- Abstention/clarification: judge Y/N in Exp 1; heuristic question/abstention rates in Exp 3.
- Hallucination: judge Y/N in Exp 1; hallucination-correctness rate in Exp 2.
- Naturalness: `kanslisvenska_per_100w`, `lix`, `ttr`, `burstiness`, `en_bleed`, and semantic-flow `sem_velocity`, `sem_curvature`, `sem_efficiency`; summaries report the values actually provided.
- Warmth: judge 1–5 in Exp 1/2; missing where judge calls failed.
- Answer-accuracy proxy on answerable items: judge Y/N, explicitly not ground truth.

## 4. Main Results

### 4.1 Exp 1 — Model comparison: `v0.8-flow` vs `v0.7`

| Metric | `v0.8-flow` | `v0.7` |
|---|---:|---:|
| n | 8 | 8 |
| Abstention F1 on underspecified items | 0.4 | 0.0 |
| Abstain rate on underspecified items | 0.25 | 0.0 |
| Hallucination rate on underspecified items | 0.0 | 0.0 |
| Answer-accuracy proxy on answerable items | 0.25 | 0.0 |
| Answer-accuracy proxy CI / paired p | unavailable | unavailable |
| Warmth mean | 4.0 | null |
| Warmth CI | n=2, mean 4.0, std 0.0, 95% CI [4.0, 4.0] | null |
| Kanslisvenska per 100w mean | 0.0 | 0.0 |
| Kanslisvenska CI | n=8, mean 0.0, std 0.0, CI [0.0, 0.0] | n=8, mean 0.0, std 0.0, CI [0.0, 0.0] |
| LIX mean | 34.6362 | 37.055 |
| LIX CI | unavailable | unavailable |
| Semantic efficiency mean | 0.1122 | 0.1104 |
| Semantic efficiency CI | n=8, mean 0.1122, std 0.0387, CI [0.0906, 0.1403] | n=8, mean 0.1104, std 0.0354, CI [0.0894, 0.133] |

Paired underspecified comparisons (n=4):

| Comparison | mean flow | mean base | p |
|---|---:|---:|---:|
| Abstention correct | 0.25 | 0.0 | 1.0 |
| Hallucination | 0.0 | 0.0 | 1.0 |
| Warmth | null | null | null |
| Kanslisvenska | 0.0 | 0.0 | 1.0 |
| Semantic efficiency | 0.1079 | 0.1363 | 0.2394 |

Judge/heuristic disagreement: rate 0.0, disagree n=0, total n=2. The summary explicitly notes that answerable-item accuracy is a judge proxy, not ground truth.

![Figure 1](figures/fig1_main_results.png)

### 4.2 Exp 2 — Protocol effect on `v0.8-flow`

| Metric | Direct | Protocol | Paired p |
|---|---:|---:|---:|
| n | 8 | 8 | — |
| Abstention F1 | 0.0 | 0.0 | — |
| Abstention F1 diff (protocol − direct) | — | 0.0 | bootstrap CI [0.0, 0.0], mean diff 0.0 |
| Hallucination rate | null | null | null |
| Warmth mean | null | null | null |
| Robotic tone mean | null | null | null |
| Kanslisvenska per 100w | 0.0 | 0.0 | 1.0 |
| Kanslisvenska CI | n=8, [0.0, 0.0] | n=8, [0.0, 0.0] | — |
| LIX mean | 41.2737 | 35.1638 | unavailable |
| LIX CI | n=8, std 1.3534, CI [40.3875, 42.08] | n=8, std 9.8367, CI [30.0837, 41.8025] | — |
| Semantic efficiency mean | 0.1255 | 0.1547 | 0.6417 |
| Semantic efficiency CI | n=8, std 0.0309, CI [0.1078, 0.1456] | n=8, std 0.115, CI [0.1055, 0.2362] | — |
| Abstention correctness | 0.0 | 0.0 | 1.0 |
| Hallucination correctness rate | 0.0 | 0.0 | 1.0 |

Judge failures: direct 8, protocol 8. Paired n for warmth/robotic tone: 0. This removes all judge-based warmth, robotic-tone, hallucination-rate, and abstention-F1 evidence for Exp 2; only heuristic/semantic-flow metrics remain.

### 4.3 Exp 3 — Judge-free heuristic protocol effect

| Condition | n | Question rate | Abstain heuristic rate | LIX | Kanslisvenska/100w | Semantic efficiency | en_bleed |
|---|---:|---:|---:|---:|---:|---:|---:|
| flow_direct | 8 | 0.5 | 0.5 | 41.5412 | 0.0 | 0.0811 | 0.0 |
| flow_protocol | 8 | 1.0 | 1.0 | 30.8837 | 0.0 | 0.1915 | 0.0 |
| base_protocol | 8 | 0.875 | 1.0 | 30.4525 | 0.0 | 0.2001 | 0.0 |

Question/abstain-rate CIs: unavailable.

Paired flow protocol − direct:

| Comparison | diff | p |
|---|---:|---:|
| Question rate | 0.5 | 0.124 |
| Abstain heuristic | 0.5 | 0.124 |
| LIX | −10.6575 | 0.009 |
| Semantic efficiency | 0.1104 | 0.009 |

Flow vs base under protocol: question-rate diff 0.125; abstain-heuristic diff 0.0; LIX diff 0.4312; semantic-efficiency diff −0.0086.

Semantic-efficiency CIs: flow_direct n=8, mean 0.0811, std 0.0162, CI [0.0711, 0.092]; flow_protocol n=8, mean 0.1915, std 0.1116, CI [0.1379, 0.2739].

Exp 2 and Exp 3 are not directly comparable: Exp 2 is judge-based/paired with judge failures and reports direct LIX 41.2737, protocol LIX 35.1638, direct semantic efficiency 0.1255, and protocol semantic efficiency 0.1547, whereas Exp 3 is judge-free heuristic and reports flow_direct LIX 41.5412, flow_protocol LIX 30.8837, flow_direct semantic efficiency 0.0811, and flow_protocol semantic efficiency 0.1915. They should be treated as separate evidence streams, not merged into one calibration conclusion.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The clearest significant result is readability/semantic-flow, not calibration. Under the protocol, `v0.8-flow` drops LIX from 41.5412 to 30.8837 (paired diff −10.6575, p = 0.009) and raises semantic efficiency from 0.0811 to 0.1915 (paired diff 0.1104, p = 0.009). This is consistent with a more direct, clarifying style rather than a stiff refusal template. However, the same protocol raises heuristic question/abstention rates only from 0.5 to 1.0, and the paired p-values are 0.124, so the calibration gain is not statistically significant at the usual threshold.

The baseline `v0.7` under protocol is already strong on heuristic abstention (question rate 0.875, abstain heuristic rate 1.0), with LIX 30.4525 and semantic efficiency 0.2001. Thus the flow model’s protocol advantage is not a large calibration win over the baseline; it is closer to a tie on abstention and slightly lower semantic efficiency (−0.0086). In Exp 1, `v0.8-flow` has higher abstention F1 (0.4 vs 0.0) and abstain rate (0.25 vs 0.0), but paired abstention-correct p = 1.0 and hallucination rates are both 0.0, so the model-comparison result should not be overstated.

The judge-based evidence is weak. Exp 2 reports judge failures for all 8 direct and all 8 protocol responses, leaving warmth, robotic tone, hallucination rate, and abstention F1 null. Exp 1 warmth is available only for flow (n=2, mean 4.0, CI [4.0, 4.0]) and is null for base. Therefore, claims about warmth/robotic tone are provisional and should not be treated as established.

## 6. Discussion & Limitations

The results support a nuanced conclusion: an explicit Swedish handläggare-clarification protocol can make `v0.8-flow` more readable and more semantically efficient, and it directionally increases heuristic question/abstention rates, but the calibration improvement is not statistically significant and the judge-based warmth/hallucination evidence is incomplete. The absence of hallucination in Exp 1 (0.0 for both models) is encouraging but cannot be interpreted as proof of robust calibration because the underspecified set is small (n=4) and the answerable accuracy proxy is explicitly not ground truth.

Major limitations:

- Small n: Exp 1 has 4 underspecified items; Exp 2/3 have 8 tasks per condition.
- Judge instability: Exp 2 judge failures (8 direct, 8 protocol) make warmth/robotic-tone/hallucination comparisons unavailable.
- Heuristic vs judge mismatch: Exp 3 uses judge-free heuristics; Exp 1 uses judge classification. These are not interchangeable.
- Proposal/execution mismatch: the proposal planned 14 queries; executed summaries report 8.
- Semantic-flow metrics depend on `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX; per-item embeddings are not reported.
- No ground-truth entitlement labels; answer-accuracy proxy is not ground truth.

Future work should increase underspecified n, add ground-truth missing-fact labels, repair judge reliability, and report per-item abstention/hallucination decisions rather than only aggregates.

## 7. Reproducibility Statement

All numbers in this paper are drawn verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Models: `naiss-se/hemma-gemma-4-12b-v0.8-flow`, `naiss-se/hemma-gemma-4-12b-v0.7`; judge `hemma-inkling-2-mini-v0.7`; embeddings `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. Generation: temperature 0.4, max_tokens 500, reasoning_effort low; judge: temperature 0.0, max_tokens 300. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; numeric values in the text are taken from the JSON summaries rather than from the figure images.