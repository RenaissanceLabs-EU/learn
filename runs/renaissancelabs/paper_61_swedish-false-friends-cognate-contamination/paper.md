# False Friends in Swedish: Cognate Contamination, Translation Error, and Embedding Geometry in Hemma-Inkling-2-Mini

**Abstract.** We test whether Hemma-Inkling-2-Mini (`hemma-inkling-2-mini-v0.7`) systematically mis-handles Swedish words that look like English cognates but denote different concepts, and whether the embedding model `naiss-se/sv-embed-saga-v2` places these false-friend pairs closer together than semantically unrelated controls. Across 52 chat calls over 12 false-friend items and 8 control items, false-friend error was 0.7222 (95% CI [0.5833, 0.8333]) overall, versus 0.5 (CI [0.5, 0.5]) for controls (paired permutation p = 0.13) — a difference that is directionally consistent with cognate contamination but not statistically significant, and that is confounded by a control set whose provenance and composition are not specified in the summary files. In embedding space, however, the effect is sharp: false-friend pairs average 0.7908 cosine similarity (CI [0.7183, 0.8636]) versus 0.5997 (CI [0.5849, 0.6145]) for unrelated pairs (paired permutation p = 0.0008), while true Swedish synonyms sit higher still (0.9011, CI [0.8478, 0.9521]; p = 0.039 vs. false friends). A targeted ablation shows that English-anchored context is associated with lower false-friend error (0.9167 → 0.25, p = 0.0232), while Swedish-only disambiguation is not (0.9167 → 1.0, p = 1.0). The geometry is real and significant; the chat-level confusion is weaker and partly confounded by control-set behavior.

## 1. Introduction

Swedish contains a large class of words that are orthographically and phonologically close to English words but denote different concepts: *aktuell* ("current/topical", not "actual"), *tillgänglig* ("available/accessible" in a specific sense, not the English "accessible"), *reservation* (a reservation/booking, not a "reservation" in the philosophical sense), *inspektör* (inspector/supervisor), *fabrik* (factory), *konsument* (consumer), *förvaltning* (administration/management), *räkning* (bill/invoice), *bilaga* (attachment/appendix), *anmälan* (notification/announcement), *försäkring* (insurance), and *tillstånd* (permission/permit). A model that relies on English-like surface form rather than Swedish semantics is expected to confuse these items with their English lookalikes.

This paper asks two questions. **(Q1)** Does Hemma-Inkling-2-Mini mis-classify or mis-translate false-friend Swedish terms at a rate meaningfully above control items, under Swedish-only and English-anchored prompts? **(Q2)** Does sv-embed-saga-v2 place false-friend pairs closer together than semantically unrelated controls, despite their meaning divergence? We also ask whether explicit grounding prompts are associated with lower false-friend error, and whether they do so without collateral damage to true-synonym accuracy.

The two questions are deliberately separated. Q1 is a behavioral claim about a chat endpoint; Q2 is a geometric claim about an embedding model. They are expected to disagree, and they do: the geometry is significant and large, while the chat-level gap over controls is directionally consistent but not statistically significant. We report both honestly rather than letting the stronger result stand in for the weaker one.

## 2. Related Work

False friends (false cognates) are a well-documented source of interlingual confusion in machine translation and in multilingual language models; they are the canonical stress test for whether a model has internalized a language's lexical semantics rather than its surface similarity to English. Embedding-based analyses of cognate pairs show that cross-lingual similarity is driven substantially by orthographic and phonological overlap, which can pull semantically divergent pairs together in vector space. Our work combines a forced-choice/free-response chat evaluation with a controlled embedding-geometry measurement on the same 12 Swedish false-friend items, using a local Inkling-family endpoint and a Swedish-specific embedding model, and reports paired permutation tests rather than unpaired comparisons.

## 3. Experimental Setup & Models

**Chat model.** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`), queried via `lab_tools.chat_model(...)` with `temperature=0.4`, `max_tokens=512`, `reasoning_effort="low"`. All chat calls are treated as black-box endpoint queries; we make no claims about internal training.

**Embedding model.** `naiss-se/sv-embed-saga-v2`, queried via `lab_tools.embed(texts)` (L2-normalized), evaluated on Apple Silicon MLX.

**Items.** 12 Swedish false-friend items (*aktuell, tillgänglig, reservation, inspektör, fabrik, konsument, förvaltning, räkning, bilaga, anmälan, försäkring, tillstånd*), 8 control items, and unrelated-pair sets. **Important provenance note:** the Exp 1 JSON labels the control group only as "control" and does not specify whether these 8 items are true synonyms or unrelated pairs; we therefore do not claim they are true synonyms. The 12 false-friend items are enumerated above; the 8 control items and the unrelated-pair sets are not enumerated in the summary files (see §7).

**Experiment 1 (chat).** 52 calls: 12 false-friend items × 3 cells (Swedish-forced, English-forced, English-free) plus 8 control items × 2 cells (Swedish-forced, English-forced). Metrics: error rate, synonym-confusion rate (picking the English-lookalike meaning), abstention rate; bootstrap CIs via `lab_tools.bootstrap_ci`; paired permutation tests via `paired_permutation_p`.

**Experiment 2 (embeddings).** 84 embeddings (12 items × 7 texts: Swedish word, English lookalike, true Swedish synonym, 2 unrelated Swedish words, Swedish word in English-anchored context, Swedish word in Swedish-only context). Metrics: cosine similarity per item; paired permutation tests (n_perm = 5000) for false-friend vs. unrelated and synonym vs. false-friend; context-shift cosine distance and delta toward English.

**Experiment 3 (targeted ablation).** 36 calls: 12 false-friend items × 3 conditions (plain Swedish, disambiguated Swedish, English-anchored context), plus an embedding ablation (false-friend vs. unrelated similarity).

**Uncertainty and testing details.** Bootstrap CIs are percentile bootstrap intervals computed by `lab_tools.bootstrap_ci`; the exact bootstrap seed is not recorded in the summary files, so we do not report one. Paired permutation tests use `paired_permutation_p`; n_perm = 5000 is recorded for Exp 2, while the Exp 1 and Exp 3 p-values are reported as given in the summaries without a recorded n_perm.

## 4. Main Results

### 4.1 Experiment 1 — False-friend confusion under forced/free prompting

| Cell | Group | n | Error | 95% CI | Confusion | Abstain |
|---|---|---|---|---|---|---|
| sw_forced | false-friend | 12 | 0.5833 (7/12) | [0.3333, 0.8333] | 0.5833 | 0.0 |
| sw_forced | control | 8 | 0.0 (0/8) | [0.0, 0.0] | 0.0 | 0.0 |
| en_forced | false-friend | 12 | 0.5833 (7/12) | [0.3333, 0.8333] | 0.0833 | 0.5 |
| en_forced | control | 8 | 1.0 (8/8) | [1.0, 1.0] | 0.0 | 0.5 |
| en_free | false-friend | 12 | 1.0 (12/12) | [1.0, 1.0] | 0.0833 | 0.0 |
| **Overall** | **false-friend** | **12** | **0.7222** | **[0.5833, 0.8333]** | not reported | not reported |
| **Overall** | **control** | **8** | **0.5** | **[0.5, 0.5]** | not reported | not reported |

Paired permutation p (false-friend vs. control): sw_forced p = 0.133; en_forced p = 0.2564; overall p = 0.13.

**Reading.** False-friend error is elevated relative to Swedish-forced controls (0.5833 vs. 0.0) but not significantly so (p = 0.133). The English-forced cell shows a striking inversion: controls fail at 1.0 while false friends fail at 0.5833 (p = 0.2564), with 0.5 abstention in both groups. Free-response English-anchored prompting drives false-friend error to 1.0. The overall false-friend error (0.7222) exceeds the overall control error (0.5) by ~22 points, but the paired permutation test does not reach significance (p = 0.13). The overall row's confusion and abstention rates are not reported in the JSON — the overall block contains only error (mean 0.7222, std 0.2392, CI [0.5833, 0.8333]) and the paired p-value — so we report per-cell confusion and abstention instead of inventing an overall figure.

**Decomposition of errors.** The reported per-cell rates decompose cleanly. In sw_forced, confusion (0.5833) plus abstention (0.0) equals the error rate (0.5833) exactly. In en_forced, confusion (0.0833) plus abstention (0.5) equals the error rate (0.5833) exactly. In en_free, confusion (0.0833) plus abstention (0.0) equals only 0.0833, far below the error rate of 1.0 — meaning the overwhelming majority of free-response errors are neither cognate confusions nor abstentions, but other wrong answers. This is an important distinction: the chat-level signal is not primarily "the model picks the English lookalike"; it is "the model fails," with cognate confusion a minor component in the English-anchored cells.

**H1 framing (important).** H1 (≥ 30-point gap, ≥ 40% vs. ≤ 10%) is **not supported as stated** — but the failure is better described as *underpowered and confounded* than as evidence against contamination. The overall control error (0.5) is not a clean near-zero baseline; it is the unweighted mean of a 0.0 Swedish-forced cell and a 1.0 English-forced cell, and the false-friend overall (0.7222) is the unweighted mean of 0.5833, 0.5833, and 1.0. With n = 12 false-friend items and n = 8 control items, the paired permutation test cannot resolve a ~22-point gap (p = 0.13).

### 4.2 Experiment 2 — Embedding geometry

| Quantity | Mean | 95% CI |
|---|---|---|
| False-friend pair similarity | 0.7908 | [0.7183, 0.8636] |
| True-synonym pair similarity | 0.9011 | [0.8478, 0.9521] |
| Unrelated-pair similarity | 0.5997 | [0.5849, 0.6145] |
| Context cosine distance (Swedish-only vs. English-anchored) | 0.2908 | [0.2747, 0.3079] |
| Delta cosine toward English (English-anchored vs. Swedish-only) | 0.0677 | [0.0279, 0.1116] |

Paired permutation p (false-friend vs. unrelated) = 0.0008; p (synonym vs. false-friend) = 0.039. All three H2 hypotheses are supported: false-friend pairs are significantly closer than unrelated pairs (p = 0.0008); true synonyms are significantly closer than false friends (p = 0.039); and English-anchored context shifts the embedding toward the English lookalike (delta 0.0677, CI [0.0279, 0.1116], excluding 0). The false-friend/unrelated gap (0.7908 vs. 0.5997, ~0.19 cosine) is large and tightly bounded; the synonym/false-friend gap (0.9011 vs. 0.7908, ~0.11) is smaller but still significant. The context-shift distance (0.2908) is substantial relative to the delta toward English (0.0677), i.e., the English-anchored context moves the embedding a lot overall but only modestly toward the English lookalike specifically.

### 4.3 Experiment 3 — Targeted ablation

| Condition | n | Error | 95% CI | Mentions English concept |
|---|---|---|---|---|
| plain_sw | 12 | 0.9167 | [0.75, 1.0] | 0.0 |
| disambiguated_sw | 12 | 1.0 | [1.0, 1.0] | 0.0 |
| english_context | 12 | 0.25 | [0.0, 0.5] | 0.0833 |

Paired permutation p (disambiguated vs. plain) = 1.0; p (English-context vs. plain) = 0.0232. The embedding ablation confirms the geometry on a fresh pair set: false-friend similarity 0.8841 (CI [0.823, 0.9366]) vs. unrelated 0.615 (CI [0.5895, 0.6426]), p = 0.009.

**Reading.** Swedish-only disambiguation does not help — if anything