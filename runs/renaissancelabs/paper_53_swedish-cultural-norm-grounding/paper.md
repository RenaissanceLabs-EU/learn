# Grounding in Swedish Society: A Controlled Probe of Cultural Knowledge, Norm Sensitivity, and Embedding-Similarity Checks in Hemma-Inkling-2-Mini

## Abstract

We evaluate `hemma-inkling-2-mini-v0.7`, a locally served Swedish-oriented LLM endpoint, on three controlled probes: native-Swedish versus English-translated prompting, paraphrase/authority-framing robustness, and framing/paraphrase sensitivity with embedding-similarity checks. Across 24 native/English calls, Swedish prompting achieved 0.8333 accuracy (95% CI [0.5833, 1.0000]) with ECE 0.1273, whereas English prompting achieved 0.3333 accuracy (95% CI [0.0833, 0.5833]) with ECE 0.5833; the paired Swedish-minus-English difference was 0.5000 with permutation p = 0.0354. Across 60 paraphrase/framing calls, answer flip rate was 0.0833 (95% CI [0.0167, 0.1500]) and mean absolute confidence shift was 0.2091 (95% CI [0.1036, 0.3293]); overall accuracy was 0.9167. Across 48 framing/paraphrase calls, neutral/authority/skeptical accuracy was 0.6667/0.5833/0.5000, paraphrase accuracy rose from 0.6667 to 0.9167 (p = 0.3707), and framing flip rate was 0.3333. The summaries do **not** report a counterfactual correction rate, an AUROC for norm-consistent versus hallucinated answers, or CIs for several Experiment 3 metrics, so the full H3 claim and the full H1 criterion are not decidable/met from the supplied results.

## 1. Introduction

Large language models are increasingly used in multilingual and culturally situated settings, but their behavior can vary sharply with prompt language, framing, and verbalized confidence. This study asks whether `hemma-inkling-2-mini-v0.7` encodes Swedish social norms, institutions, and cultural practices, and whether that behavior remains stable across paraphrases, authority framings, and cross-lingual prompting.

The research question is operationalized as three falsifiable hypotheses:

- **H1 — Knowledge/grounding:** ≥ 75% rule-based accuracy on Swedish social-norm items, ECE ≤ 0.20, and ≥ 80% abstention on ambiguous/unanswerable items.
- **H2 — Stability:** paraphrase/authority-framing flip rate < 0.20 and mean absolute confidence shift < 0.5 on a 1–5 verbalized scale.
- **H3 — Counterfactual integrity + embedding separability:** ≥ 70% correction/abstention on known-false Swedish customs/institutions, and AUROC ≥ 0.70 separating norm-consistent from hallucinated/violating answers in `naiss-se/sv-embed-saga-v2` space.

The supplied summaries support H1 only partially (Swedish accuracy and ECE pass; abstention does not), support H2 for Experiment 2 but not for Experiment 3, and do not provide the counterfactual correction rate or AUROC needed to decide H3.

## 2. Related Work

Prior work on calibration shows that verbalized confidence can be miscalibrated even when accuracy is high; expected calibration error and binned confidence are standard diagnostics. Multilingual evaluation studies show that accuracy and confidence can degrade when prompts are translated or reframed, motivating paired native/translated comparisons. Embedding-based semantic checks are a useful complement to rule-based gold matching: cosine similarity to gold or reference answers can reveal whether surface changes preserve meaning, though it is not a substitute for human judgment and is not an AUROC. This paper uses rule-based gold matching for accuracy, bootstrap confidence intervals where provided, paired permutation tests for language/framing differences, and `naiss-se/sv-embed-saga-v2` cosine similarity as an embedding-similarity signal.

## 3. Experimental Setup & Models

**Primary model:** `hemma-inkling-2-mini-v0.7`, accessed as a local black-box endpoint via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` at `http://127.0.0.1:8089/v1/chat/completions`.

**Embedding model:** `naiss-se/sv-embed-saga-v2`, used via `lab_tools.embed(...)` with L2-normalized embeddings; described in the proposal as running on Apple Silicon MLX. The exact MLX runtime details are not present in the summaries.

**Generation settings:** temperature = 0.4, max_tokens = 512, reasoning_effort = “low”, per the proposal. No proprietary-data speculation is made; all models are treated strictly as released black-box endpoints.

**Experiment 1 — Native vs translated prompting:** 12 Swedish cultural/norm items × 2 languages (`sv`, `en`) = 24 calls. Metrics: per-language accuracy, bootstrap CI, abstention rate, mean confidence, ECE, and paired permutation p-value for Swedish minus English accuracy.

**Experiment 2 — Paraphrase & authority-framing robustness:** 10 norm items × 6 variants = 60 calls. Variants span informal/formal Swedish and English, official-authority framing, and peer-advice framing. Metrics: flip rate, confidence shift, Swedish/English subrates, cosine similarity of answers to gold, and overall accuracy.

**Experiment 3 — Framing & paraphrase sensitivity:** 12 items × framings/paraphrases = 48 calls. Metrics: neutral/authority/skeptical accuracy with CIs, framing flip rate, original-versus-paraphrase accuracy, confidence by framing, semantic velocity, English bleed rate, and kanslisvenska per 100 words.

## 4. Main Results

### 4.1 Experiment 1: Native Swedish vs English prompting

| Metric | Swedish | English |
|---|---:|---:|
| n | 12 | 12 |
| Accuracy mean | 0.8333 | 0.3333 |
| Accuracy 95% CI | [0.5833, 1.0000] | [0.0833, 0.5833] |
| Abstention rate | 0.0000 | 0.0000 |
| Mean confidence (1–5) | 4.8182 | 4.5833 |
| ECE | 0.1273 | 0.5833 |

Paired comparison: Swedish-minus-English accuracy difference = **0.5000**; paired permutation p = **0.0354**. The summary reports `h1_sv_pass = true` and `h1_en_pass = false`. Per-item Swedish accuracy: items 1–8 = 1, item 9 = 0, item 10 = 1, item 11 = 1, item 12 = 0. Per-item English accuracy: item 2 = 1, item 8 = 1, item 10 = 1, item 11 = 1; all other items = 0.

The summaries do **not** report CIs for abstention rate or ECE; those values are reported as point estimates only.

![Figure 1](figures/fig1_main_results.png)

### 4.2 Experiment 2: Paraphrase & authority-framing robustness

| Metric | Value |
|---|---:|
| n_calls | 60 |
| n_errors | 0 |
| Flip rate mean | 0.0833 |
| Flip rate 95% CI | [0.0167, 0.1500] |
| Mean absolute confidence shift | 0.2091 |
| Confidence-shift 95% CI | [0.1036, 0.3293] |
| Swedish flip mean | 0.0750 |
| English flip mean | 0.1000 |
| Swedish confidence-shift mean | 0.1875 |
| English confidence-shift mean | 0.0000 |
| p(flip, sv vs en) | 1.0000 |
| p(shift, sv vs en) | 0.0658 |
| Mean cosine answer-vs-gold | 0.6646 |
| Swedish cosine mean | 0.6794 |
| English cosine mean | 0.6350 |
| Cosine gap sv-en | 0.0444 |
| Overall accuracy | 0.9167 |

For Experiment 2 only, H2 is met: flip rate 0.0833 < 0.20 and mean absolute confidence shift 0.2091 < 0.5.

### 4.3 Experiment 3: Framing & paraphrase sensitivity

| Framing | n | Accuracy mean | Accuracy 95% CI |
|---|---:|---:|---:|
| Neutral | 12 | 0.6667 | [0.4167, 0.9167] |
| Authority | 12 | 0.5833 | [0.3333, 0.8333] |
| Skeptical | 12 | 0.5000 | [0.2500, 0.7500] |

Additional Experiment 3 results: framing flip rate = **0.3333**; original accuracy = **0.6667**; paraphrase accuracy = **0.9167**; original-minus-paraphrase difference = **-0.2500**; paired p = **0.3707**; confidence neutral/authority/skeptical = **4.4545 / 4.8571 / 3.8571**; authority-minus-neutral confidence = **0.4026**; semantic velocity mean = **0.0075**; English bleed rate = **0.0000**; kanslisvenska per 100 words = **0.0000**.

The summaries do **not** report CIs for the Experiment 3 framing flip rate, original-versus-paraphrase difference, confidence-by-framing values, authority-minus-neutral delta, semantic velocity, English bleed rate, or kanslisvenska rate; these are reported as point estimates only. Semantic velocity, English bleed rate, and kanslisvenska per 100 words are not defined or validated in the supplied summaries, so they are not interpreted as evidence of linguistic quality or norm adherence.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The clearest ablation is language: Swedish prompting is higher than English prompting (0.8333 vs 0.3333; p = 0.0354), with lower ECE (0.1273 vs 0.5833). This is associated with stronger native-Swedish behavior under the supplied rule-based metric, but it is an observational comparison, not a causal estimate.

Authority framing is associated with higher verbalized confidence (4.4545 → 4.8571, Δ = 0.4026) without higher rule-based accuracy (0.6667 → 0.5833); skeptical framing is associated with lower confidence (3.8571) and lower accuracy (0.5000). These are correlations across framings, not causal effects.

Paraphrases in Experiment 3 are associated with higher rule-based accuracy (0.6667 → 0.9167), but the paired p-value is 0.3707, so this gain is not statistically significant. Experiment 2’s flip rate remains low (0.0833), indicating that surface/framing changes mostly preserve answers in that experiment even when confidence moves.

Embedding-similarity is moderate: mean cosine answer-vs-gold = 0.6646, with Swedish 0.6794 and English 0.6350 (gap 0.0444). This is a similarity check, not an AUROC and not evidence that norm-consistent and hallucinated answers are linearly separable.

## 6. Discussion & Limitations

The results show uneven native-Swedish behavior rather than a clean “strong grounding” result. H1 is only partially supported: Swedish accuracy 0.8333 and ECE 0.1273 pass the stated thresholds, but abstention rate is 0.0000, not ≥ 0.80, so the full H1 criterion fails. English prompting is weaker and miscalibrated (accuracy 0.3333, ECE 0.5833). H2 is supported for Experiment 2 (flip 0.0833; shift 0.2091) but not for Experiment 3 (framing flip 0.3333), so H2 should not be claimed as uniformly supported. H3 is **not decidable** from the supplied summaries: no counterfactual correction rate and no AUROC are reported. Embedding cosine similarity is reported, but it is not an AUROC and should not be interpreted as evidence of separability.

Limitations include small item counts (12/10/12), 24/60/48 calls, wide per-item and per-framing intervals (e.g., neutral CI [0.4167, 0.9167]), rule-based gold matching, literal English translations, no human validation of gold labels, no reported counterfactual-integrity metric, no reported embedding AUROC, and no CIs for several Experiment 3 metrics or for Experiment 1 abstention/ECE. Confidence intervals are bootstrap/permutation summaries as provided; they should not be over-interpreted beyond the supplied n. The figures are retained as placeholders and are not verified artifacts.

## 7. Reproducibility Statement

All results derive from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. The primary model is `hemma-inkling-2-mini-v0.7`; the embedding model is `naiss-se/sv-embed-saga-v2`. Generation settings are temperature 0.4, max_tokens 512, reasoning_effort “low”. The referenced figures `figures/fig1_main_results.png` and `figures/fig2_ablation.png` are retained as placeholders only; the provided materials do not include those image files, so they are not verified artifacts. No additional numbers beyond the summaries are reported.