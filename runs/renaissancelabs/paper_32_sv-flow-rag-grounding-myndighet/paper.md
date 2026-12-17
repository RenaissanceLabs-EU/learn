# Does Statute-Grounded RAG Break Swedish Prose Flow? Hallucination vs. Cadence in Myndighet QA

**Abstract.** We evaluate whether grounding two Swedish-tuned 12B Gemma endpoints (`naiss-se/hemma-gemma-4-12b-v0.8-flow` and `naiss-se/hemma-gemma-4-12b-v0.7`, both served via `lab_tools.chat_model` at `http://127.0.0.1:8000/v1`) on dense Swedish regulatory excerpts (Förvaltningslagen, Språklagen, Vårdgarantin, municipal rules) is associated with prose-cadence change and with unsupported factual claims. Across three experiments (60 LLM calls in Exp. 1; 12-item distractor and formatting ablations in Exp. 2–3), raw-statute RAG (Condition B) significantly reduces the proxy hallucination rate relative to ungrounded generation (Condition A) (paired permutation p = 0.0042 for both models), but does not significantly raise LIX (p = 0.3157 / 0.0944) and does not reach the ≤5% hallucination target. Structured fact-table RAG (Condition C) lowers LIX in point estimate (39.173 vs. 49.657 for v0.8-flow; 38.982 vs. 50.427 for v0.7) but does **not** reach ≤5% hallucination (mean 0.50, CI [0.20, 0.80]) and is not significantly different from A on hallucination (p = 0.0738 / 0.1216). Distractor injection (Exp. 2) produces no significant precision or cadence change for structured RAG (all p > 0.05). Exp. 3 is excluded from inferential claims because its summary is internally inconsistent (hallucination = 1.0 and precision = 1.0 for both C and D). All p-values are uncorrected for multiple comparisons. We report null and negative results honestly; the structured-RAG hypothesis is not supported by this data.

---

## 1. Introduction

Swedish public-sector ("myndighet") question answering must satisfy two competing demands: factual fidelity to dense statutory text and readable, citizen-appropriate Swedish prose. Retrieval-augmented generation (RAG) is the standard tool for grounding LLMs in such text, but pasting raw statute excerpts into the prompt risks "kanslisvenska" — stiff, bureaucratic register — and the question of whether structured, citizen-first formatting can avoid this regression while driving unsupported claims to zero remains open.

We test three falsifiable hypotheses:

- **H1 (cadence regression).** Raw-statute RAG (B) yields higher LIX and `kanslisvenska_per_100w` than ungrounded generation (A) and higher than structured fact-table RAG (C).
- **H2 (structured RAG preserves flow + suppresses hallucination).** Condition C achieves unsupported-claim rate ≤ 5% (vs. > 20% for A and B) and prose metrics statistically indistinguishable from A.
- **H3 (distractor robustness).** Irrelevant/outdated statutory paragraphs degrade factual precision more under raw RAG (B) than under structured RAG (C), with less prose-flow degradation under C.

Because conditions differ in prompt construction rather than in a single manipulated factor, all findings are associational, not causal.

## 2. Related Work

Prior work on legal/regulatory RAG emphasizes faithfulness and citation accuracy, while stylistic evaluation of LLM prose — readability indices such as LIX, lexical diversity (TTR), burstiness, and semantic-flow metrics — has been studied mainly for general-domain generation. The intersection — *cadence* of grounded Swedish administrative prose — is largely unexplored. Our work combines deterministic Swedish text metrics (LIX, `kanslisvenska_per_100w`, TTR, burstiness, `en_bleed`) with embedding-based semantic-flow measures (`sem_velocity`, `sem_curvature`, `sem_efficiency`) and claim-support scoring, all computed without extra LLM calls, and reports paired permutation tests throughout.

## 3. Experimental Setup & Models

**Models under test (black-box endpoints):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` and `naiss-se/hemma-gemma-4-12b-v0.7`, both accessed via `lab_tools.chat_model` at hub endpoint `http://127.0.0.1:8000/v1`.

**Embedding model:** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed` / `lab_tools.semantic_flow`), run on Apple Silicon MLX.

**Conditions (Exp. 1):** A = ungrounded (no statute context); B = raw-statute RAG (full excerpt pasted verbatim); C = structured fact-table RAG (statute distilled into `Regel / Värde / Undantag`) plus a klarspråk instruction ("Svara på enkelt svenska, korta meningar, undvik kanslisvenska").

**Exp. 1 design:** 2 models × 3 conditions × 10 items = 60 calls; temperature = 0.4, max_tokens = 512, reasoning_effort = "low".

**Metrics:** Claim-support rate — answers split deterministically into claims; each claim embedded with `sv-embed-saga-v2`; supported if max cosine similarity to any gold-excerpt sentence ≥ 0.75 (threshold calibrated on a 20-claim dev set; dev-set composition is not specified in the summaries). Hallucination rate = unsupported claims / total claims. Prose flow via `text_metrics` and `semantic_flow`. Statistics: per-condition means with 95% bootstrap CIs (`lab_tools.bootstrap_ci`) and paired permutation tests.

**Exp. 2 (distractor robustness):** 12 items; conditions C-clean, C-distractor (irrelevant/outdated paragraphs injected), and B-raw anchor (n = 3). **Exp. 3 (formatting ablation):** conditions C vs. D (stricter citizen-first formatting), 12 items per model — **excluded from inferential claims** (see §5.2).

## 4. Main Results

### 4.1 Exp. 1 — Grounding × Flow × Hallucination (N = 10 items per cell)

**v0.8-flow — hallucination rate and LIX:**

| Condition | LIX (mean [95% CI]) | Hallucination (mean [95% CI]) | TTR | Burstiness | sem_efficiency |
|---|---|---|---|---|---|
| A | 47.4 [43.438, 51.308] | 0.8544 [0.7187, 0.9652] | 0.6787 | 5.4325 | 0.1888 [0.1316, 0.2596] |
| B | 49.657 [45.420, 53.248] | 0.1500 [0.0000, 0.3500] | 0.9072 | 2.1915 | 0.4401 [0.3158, 0.5899] |
| C | 39.173 [27.631, 49.965] | 0.5000 [0.2000, 0.8000] | 0.9732 | 0.9535 | 0.2985 [0.0967, 0.5106] |

**v0.7 — hallucination rate and LIX:**

| Condition | LIX (mean [95% CI]) | Hallucination (mean [95% CI]) | TTR | Burstiness | sem_efficiency |
|---|---|---|---|---|---|
| A | 45.618 [41.346, 49.827] | 0.8219 [0.7044, 0.9211] | 0.6677 | 5.2243 | 0.1500 [0.1226, 0.1717] |
| B | 50.427 [46.947, 53.738] | 0.1500 [0.0000, 0.3500] | 0.8953 | 2.7826 | 0.4451 [0.3277, 0.5957] |
| C | 38.982 [27.421, 49.834] | 0.5000 [0.2000, 0.8000] | 0.9729 | 0.9075 | 0.2949 [0.0967, 0.5052] |

`kanslisvenska_per_100w` was 0.0 (std 0.0, CI [0.0, 0.0]) in every cell for both models, so the H1 cadence-regression hypothesis on this metric is untestable with this data.

**Paired permutation tests (Exp. 1) — uncorrected for multiple comparisons:**

| Test | v0.8-flow | v0.7 |
|---|---|---|
| C vs. B — LIX | 0.155 | 0.1106 |
| C vs. A — LIX | 0.1292 | 0.3015 |
| B vs. A — LIX | 0.3157 | 0.0944 |
| C vs. B — kanslisvenska_per_100w | 1.0 | 1.0 |
| C vs. A — kanslisvenska_per_100w | 1.0 | 1.0 |
| B vs. A — kanslisvenska_per_100w | 1.0 | 1.0 |
| C vs. B — sem_efficiency | 0.4201 | 0.3535 |
| C vs. A — sem_efficiency | 0.4397 | 0.2577 |
| B vs. A — sem_efficiency | 0.0018 | 0.0018 |
| C vs. B — hallucination | 0.1634 | 0.1634 |
| C vs. A — hallucination | 0.0738 | 0.1216 |
| B vs. A — hallucination | 0.0042 | 0.0042 |

![Figure 1](figures/fig1_main_results.png)

**H1:** Not supported / untestable. B's LIX is higher than A's in point estimate (49.657 vs. 47.4; 50.427 vs. 45.618) but not significantly (p = 0.3157 / 0.0944), and `kanslisvenska_per_100w` is identically 0.0 everywhere.

**H2:** Not supported. B significantly reduces the proxy hallucination rate vs. A (p = 0.0042 both models), but C does **not** reach ≤5% (mean 0.50, CI [0.20, 0.80]) and is not significantly different from A (p = 0.0738 / 0.1216). C's LIX is lower than B's in point estimate but not significantly (p = 0.155 / 0.1106), and C's LIX CI (e.g., [27.631, 49.965] for v0.8-flow) overlaps A's ([43.438, 51.308]), so the flow-preservation claim is weak.

**H3 (Exp. 1 context):** Not applicable; see §5.1.

## 5. Ablation & Analysis

### 5.1 Exp. 2 — Distractor robustness (N = 12 pairs; B-raw anchor n = 3)

**v0.8-flow:** C-clean precision