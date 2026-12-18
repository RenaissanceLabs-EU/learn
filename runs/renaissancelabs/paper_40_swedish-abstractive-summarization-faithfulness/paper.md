# Faithful or Fluent? Measuring Factual Fidelity vs. Compression Strength in Swedish Abstractive Summarization

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7` as a released black-box Swedish abstractive summarizer, judged by an independent LLM judge (`naiss-se/hemma-gemma-4-12b-v0.8-flow`) and compared with an embedding-ranked extractive control using `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. Across three experiments, the compression–faithfulness gradient is **not** monotone: abstractive hallucination means are 0.3000 at 30%, 0.2000 at 50%, and 0.2750 at 70%, with 30% vs. 70% paired permutation p = 1.0 and Spearman r = −0.0245, p = 0.8978. The abstractive model is **more** entailment-accurate than the extractive control (0.7417 vs. 0.4511; paired permutation p = 0.004), but this is **not** a length-matched comparison: mean words are 0.8333 for abstractive vs. 23.7333 for extractive. Source-length effects in Experiment 2 are non-significant (Kruskal–Wallis H = 2.6538, p = 0.4481; Spearman length vs. hallucination r = 0.2978), and genre effects are inconsistent across experiments: Experiment 1 finds a significant genre difference (H = 12.2174, p = 0.0022), while Experiment 2 finds none (H = 0.4712, p = 0.7901). Topical similarity does not predict entailment (r = −0.1304, p = 0.4921). Experiment 3 is degenerate (all means 0.5, std 0.0, mean words 0.0) and is reported as non-informative rather than as evidence for fluency–precision decoupling.

## 1. Introduction

Abstractive summarization can produce fluent Swedish prose while omitting or distorting source facts. The central question is whether factual fidelity degrades as summaries are compressed, as sources lengthen, or as register becomes more morphology-rich. We test three hypotheses: H1, hallucination rises monotonically as compression tightens; H2, abstractive summaries are less entailment-accurate than extractive controls at matched length; H3, faithfulness degrades with source length and genre, and topical similarity does not predict factual precision. The results are **against** H1 and **against** H2 as stated, provide only weak/non-significant support for H3, and show that fluent-looking output cannot be equated with faithful output—especially because Experiment 3’s “fluent but unfaithful” counts are not interpretable.

Important qualification: the abstractive-vs-extractive comparison is **confounded by length and generation quality**. The JSON summaries report mean words of 0.8333 for abstractive vs. 23.7333 for extractive, so the comparison should not be described as matched-length. H2 is therefore rejected as a matched-length claim, not as a clean causal statement about abstractive summarization.

## 2. Related Work

Prior work on abstractive summarization distinguishes fluency from factuality: models can sound natural while introducing unsupported or contradicted claims. Evaluation has moved from surface overlap toward atomic-fact verification, entailment judgments, and human-annotated factuality. For Swedish, the relevant challenge is compounded by morphology, register variation, and limited high-quality factual benchmarks. In this study, embeddings from `naiss-se/sv-embed-saga-v2` are used only for topical-similarity/fluency-adjacent metrics and extractive ranking; they are **not** treated as a certified entailment classifier. Entailment is judged by the independent LLM judge.

## 3. Experimental Setup & Models

**Generation model:** `hemma-inkling-2-mini-v0.7`, accessed as a released black-box endpoint via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` at `http://127.0.0.1:8089/v1/chat/completions`.

**Judge model:** `naiss-se/hemma-gemma-4-12b-v0.8-flow`, accessed via `lab_tools.chat_model(...)`; used independently of the generator to avoid self-grading.

**Embeddings / similarity:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)`, cosine similarity; used for topical similarity and extractive sentence ranking only.

**Platform:** Apple Silicon MLX.

**Experiment 1:** 10 sources (3 news, 3 legal, 4 narrative), each summarized at 30%, 50%, and 70% length ratios; abstractive generations plus embedding-ranked extractive controls. The JSON reports `n_sources = 10` and `n_summaries = 30`; the per-ratio n values are 10 each and the abstractive genre n values sum to 30 (9 + 9 + 12), so **the 30 summaries are the abstractive generations** (10 sources × 3 ratios). The extractive controls are a separate comparison arm; their n is not reported in the JSON. Metrics: hallucination rate, omission rate, entailment accuracy, topical similarity, fluency proxies. Statistics: bootstrap 95% CIs, paired permutation tests, Spearman correlations.

**Experiment 2:** 12 tasks with source lengths 1–4 paragraphs and genres news/legal/narrative; 80 atomic facts total. Metrics: hallucination, omission, entailment, length/genre effects.

**Experiment 3:** 8 sources, 16 summaries, news vs. narrative at 30% and 70%; reported as a matched-length/genre check.

The JSON summaries do **not** report temperature, max_tokens, reasoning_effort, n_boot, n_perm, or the exact extractive-control construction; these are therefore not asserted here.

## 4. Main Results

![Figure 1](figures/fig1_main_results.png)

*Figure 1 is referenced as required; no image file was provided with the results, so the figure is not reproduced here.*

### Experiment 1: Compression gradient and abstractive vs. extractive

| Condition | n | Mean hallucination | 95% CI |
|---|---:|---:|---|
| 30% | 10 | 0.3000 | [0.0000, 0.6000] |
| 50% | 10 | 0.2000 | [0.0000, 0.5000] |
| 70% | 10 | 0.2750 | [0.0000, 0.5500] |

- Paired permutation, 30% vs. 70% hallucination: **p = 1.0**.
- Spearman, compression ratio vs. hallucination: **r = −0.0245, p = 0.8978**.
- Abstractive vs. extractive entailment: abstractive **0.7417** vs. extractive **0.4511**; paired permutation **p = 0.004**.
- Mean hallucination: abstractive **0.2583** vs. extractive **0.5489**.
- Mean topical similarity (abstractive): **0.1859**.
- Mean words: abstractive **0.8333** vs. extractive **23.7333**; English-bleed count abstractive **0**; judge errors **0**; generation errors **0**.
- Spearman, similarity vs. entailment: **r = −0.1304, p = 0.4921**.

Genre hallucination (abstractive): news **0.6667** [0.3333, 1.0000], n = 9; legal **0.1944** [0.0000, 0.4722], n = 9; narrative **0.0000** [0.0000, 0.0000], n = 12. Kruskal–Wallis genre test: **H = 12.2174, p = 0.0022**.

The abstractive mean word count (0.8333) is implausibly low for real summaries and is flagged as degenerate/non-normal. The JSON provides no per-source word counts and no per-output exclusions, so entailment/hallucination are reported **as computed on these outputs**, not after exclusion.

### Experiment 2: Source length and genre

| Length | n | Hallucination mean [95% CI] | Entailment mean [95% CI] |
|---:|---:|---|---|
| 1 | 3 | 0.3333 [0.0000, 1.0000] | 0.6667 [0.0000, 1.0000] |
| 2 | 3 | 0.1810 [0.0000, 0.4000] | 0.8190 [0.6000, 1.0000] |
| 3 | 3 | 0.6429 [0.4286, 1.0000] | 0.3571 [0.0000, 0.5714] |
| 4 | 3 | 0.4259 [0.0000, 0.7778] | 0.5741 [0.2222, 1.0000] |

Overall: hallucination/omission **0.3958** [0.1964, 0.6034], n = 12; entailment **0.6042** [0.3966, 0.8036]. Genre: news hallucination **0.4750** [0.1250, 0.8500], entailment **0.5250** [0.1500, 0.8750]; legal hallucination **0.3016** [0.0000, 0.6032], entailment **0.6984** [0.3968, 1.0000]; narrative hallucination **0.4107** [0.0714, 0.7857], entailment **0.5893** [0.2143, 0.9286].

- Kruskal–Wallis hallucination by length: **H = 2.6538, p = 0.4481**; omission identical (**H = 2.6538, p = 0.4481**).
- Kruskal–Wallis genre hallucination: **H = 0.4712, p = 0.7901**.
- Spearman length vs. hallucination/omission: **r = 0.2978**; length vs. entailment: **r = −0.2978**; n_tasks = 12; n_facts_total = 80.
- Pairwise length contrasts (raw p-values; no multiple-comparison correction is reported in the JSON): 1 vs. 2 p = 1.0; 1 vs. 3 p = 0.5903; 1 vs. 4 p = 1.0; 2 vs. 3 p = 0.1004; 2 vs. 4 p = 0.4979; 3 vs. 4 p = 0.6115.

### Experiment 3: Matched-genre check (degenerate)

| Genre | n | Hallucination mean [95% CI] | Entailment mean [95% CI] | Mean words | LIX | English bleed |
|---|---:|---|---|---:|---:|---:|
| News | 8 | 0.5000 [0.5000, 0.5000] | 0.5000 [0.5000, 0.5000] | 0.0 | 0.0 | 0 |
| Narrative | 8 | 0.5000 [0.5000, 0.5000] | 0.5000 [0.5000, 0.5000] | 0.0 | 0.0 | 0 |

Genre difference: **0.0**, permutation p = **1.0**; ratio effects at 30% and 70% are 0.5 for both genres; news/narrative ratio paired p = **1.0**; mean sentence-embedding velocity = 0.0; recorded “fluent unfaithful” counts = 8 news and 8 narrative. This experiment is **not interpretable** as evidence; it appears to reflect failed/empty generation or extraction rather than a real fluency–precision trade-off. The “fluent unfaithful” counts are reported only as recorded values and are **not** used as evidence for fluency–precision decoupling.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2 is referenced as required; no image file was provided with the results, so the figure is not reproduced here.*

The compression gradient is flat and non-monotone: the ordering of means is **50% (0.2000) < 70% (0.2750) < 30% (0.3000)**, and the 30% vs. 70% contrast is null (p = 1.0). H1 is therefore **against** the monotone-rise prediction. The abstractive model beats the extractive control on entailment (0.7417 vs. 0.4511, p = 0.004) and hallucination (0.2583 vs. 0.5489), but because the comparison is length-confounded (0.8333 vs. 23.7333 mean words), H2 is **against** the matched-length claim rather than evidence that abstractive summarization is generally superior. H3 is only weakly/non-significantly supported: Experiment 2 shows a positive length–hallucination Spearman (0.2978) but no significant Kruskal–Wallis effect (p = 0.4481), and genre is null in Experiment 2 (p = 0.7901) despite being significant in Experiment 1 (p = 0.0022). Similarity and entailment are not positively correlated (r = −0.1304, p = 0.4921), consistent with the possibility that topical fluency and factual precision decouple—but the degenerate Experiment 3 cannot substantiate this.

## 6. Discussion & Limitations

The main lesson is that fluent Swedish output is not evidence of factual fidelity. However, the strongest quantitative signal is not a compression gradient but a **model/control mismatch**: the abstractive generator outperformed the embedding-ranked extractive control on judge-verified entailment. This may reflect extractive selection failures, length-budget mismatch, or judge sensitivity to fluent phrasing; it should not be read as proof that abstractive summarization is generally superior. Experiment 1’s abstractive mean word count (0.8333) is implausibly low and likely indicates a degenerate generation/extraction path; it must not be interpreted as a normal summary length. Experiment 3 is entirely degenerate (all means 0.5, std 0.0, words/LIX/velocity 0.0) and is reported as invalid.

Sample sizes are small (Experiment 1: 10 sources/30 abstractive summaries; Experiment 2: 12 tasks/80 facts with n = 3 per length and n = 4 per genre; Experiment 3: 8 sources/16 summaries with n = 8 per genre), several CIs span [0, 1], and genre/length effects are inconsistent across experiments. No power analysis or sensitivity analysis is reported in the JSON; genre/length effects should be treated as exploratory, and no strong causal or generalization claims are made. The JSON summaries do not report bootstrap CIs for the entailment difference or for r/H, nor multiple-comparison-corrected p-values for the six pairwise length contrasts; only the raw statistics above are reported. All models are treated as released black-box endpoints; no internal training details are assumed.

## 7. Reproducibility Statement

All reported numbers come verbatim from `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json`. Generation used `hemma-inkling-2-mini-v0.7` via `lab_tools.chat_model`; judging used `naiss-se/hemma-gemma-4-12b-v0.8-flow`; embeddings used `naiss-se/sv-embed-saga-v2` via `lab_tools.embed`; platform Apple Silicon MLX. The JSON summaries do not report temperature, max_tokens, reasoning_effort, n_boot, n_perm, or the exact extractive-control construction, so those details are not asserted here. No figures were provided with the results; image placeholders are included for the required figure references.