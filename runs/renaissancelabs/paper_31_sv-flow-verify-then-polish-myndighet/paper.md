# Verify-Then-Flow vs. Flow-Then-Verify: Two-Stage Pipelines for Correct Yet Natural Swedish Myndighet Decisions

**Abstract.** We evaluate three generation strategies for Swedish myndighet (administrative authority) citizen letters — single-pass (A), Flow-Then-Verify (B: draft naturally, then audit and patch), and Verify-Then-Flow (C: extract a strict fact checklist, then realize it in natural klarspråk) — on the black-box endpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow` (`http://127.0.0.1:8000/v1`). Across three experiments (N = 12, 5, and 4 tasks respectively), Flow-Then-Verify is the strongest pipeline in Experiment 1: 0.7500 mean factual retention (95% CI 0.6042–0.8958) vs. 0.1667 (0.0625–0.2917) for single-pass (paired p = 0.001) and 0.0000 for Verify-Then-Flow (paired p = 0.0008 vs. B). Verify-Then-Flow’s Experiment 1 factual failure is not reproduced in Experiments 2 and 3 (1.000 and 0.8875 mean factual retention) and is treated as a pipeline/prompt-level failed measurement, not an intrinsic property of the ordering. Joint scores favor B in Experiment 1 (0.7097, CI 0.6094–0.7888) and C in Experiment 2 (0.7667, CI 0.7000–0.8333), but the Experiment 2 difference is not significant (B vs. C joint p = 0.0609). H3 is untested: the blind judge returned zero valid ratings in Experiment 2 (n = 0) and no judge outputs are present in Experiment 3. We report all results, including null and failed-measurement outcomes, and discuss the implications for two-stage generation in regulated Swedish administrative text.

---

## 1. Introduction

Swedish myndighet letters — decisions from Försäkringskassan, Skatteverket, kommuner, and other authorities — must be simultaneously **correct** (exact SEK amounts, deadlines, appeal windows, legal criteria) and **natural** (klarspråk, readable, non-bureaucratic). A single LLM call must satisfy both constraints at once, which is a tension: the model may be fluent but factually wrong, or factually careful but stilted.

This paper asks whether a **two-stage pipeline** resolves the tension better than single-pass generation, and if so, in which order. We compare:

- **A — Single-Pass:** one call generates the full decision letter.
- **B — Flow-Then-Verify:** draft naturally, then audit against a gold checklist and patch the letter.
- **C — Verify-Then-Flow:** extract a strict machine-checkable fact list first, then realize it in natural Swedish.

All models are treated strictly as released black-box endpoints; no internal training details are assumed.

**Hypotheses (pre-registered):**
- **H1:** Both two-stage pipelines (B, C) beat single-pass (A) on deterministic factual retention.
- **H2:** C achieves the highest joint score (0.5 × factual + 0.3 × naturalness + 0.2 × semantic efficiency, min–max normalized per task).
- **H3:** B preserves naturalness better than C (C may sound stiff/checklist-like).

## 2. Related Work

Two-stage “generate-then-check” and “check-then-generate” decompositions are a recurring pattern in constrained generation: drafting followed by verification/repair (e.g., self-critique and revision loops), and constraint-first planning followed by realization (e.g., schema-constrained or checklist-driven generation). In low-resource and regulated domains, the dominant failure mode is factual drift in fluent text; deterministic fact-checking against gold checklists is a natural complement to fluency-oriented decoding. For Swedish administrative text specifically, the relevant quality dimensions are factual fidelity (SEK amounts, dates, appeal windows, legal criteria), readability (LIX), and semantic efficiency (embedding-based semantic velocity / efficiency), with klarspråk and low kanslisvenska (bureaucratese) density as secondary naturalness proxies. To our knowledge, no prior work has systematically compared the two orderings of a two-stage pipeline on Swedish myndighet decisions; this paper fills that gap.

## 3. Experimental Setup & Models

**Generator (all conditions):** `naiss-se/hemma-gemma-4-12b-v0.8-flow` via `lab_tools.chat_model` (`http://127.0.0.1:8000/v1`). Temperature 0.4, max_tokens 450–600, `reasoning_effort="low"`, fixed seed where supported.

**Judge (Exp 2 only):** `hemma-inkling-2-mini-v0.7` via `lab_tools.chat` (local `:8089`) — deliberately different from the generator to avoid self-preference bias. The Exp 3 JSON carries a `judge` field (`hemma-inkling-2-mini-v0.7`), but it contains no naturalness/clarity ratings; we therefore treat that field as unverified/spurious and do not report Exp 3 judge outputs.

**Embeddings / flow:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` / `lab_tools.semantic_flow` (deterministic, not counted as LLM calls), run on Apple Silicon MLX.

**Metrics:** deterministic factual retention (fraction of gold facts present), LIX readability, kanslisvenska per 100 words, semantic efficiency/velocity (sv-embed-saga-v2), joint score (0.5 × factual + 0.3 × naturalness + 0.2 × semantic efficiency, min–max normalized per task). Paired permutation tests on matched tasks.

**Sign convention.** Every paired difference is reported as **second − first** (e.g., “A vs. B” = B − A). This convention is applied uniformly across Experiments 1–3; Exp 2/3 JSON keys were re-labeled accordingly so that the quoted mean differences are unchanged.

**Experiments:**
- **Exp 1** (N = 12 tasks, 60 chat calls): controlled 3-condition comparison.
- **Exp 2** (N = 5 tasks): generator + independent judge; naturalness/clarity intended but unavailable (see §6).
- **Exp 3** (N = 4 tasks): ablation — B vs. B-draft (pre-patch), C vs. C-nocheck (realization without checklist), plus A.

**English bleed** is 0.0 in every condition and experiment and is omitted from tables as non-discriminating.

## 4. Main Results

### Experiment 1 (N = 12)

| Condition | Factual retention (mean, 95% CI) | LIX | Sem. eff. | Sem. vel. | Kanslisvenska/100w | Joint score (mean, 95% CI) | Latency (s) | Tokens |
|---|---|---|---|---|---|---|---|---|
| A — Single-pass | 0.1667 (0.0625–0.2917) | 49.96 | 0.0649 | 0.4117 | 0.1875 | 0.2465 (0.1333–0.3814) | 34.88 | 671.75 |
| B — Flow-Then-Verify | 0.7500 (0.6042–0.8958) | 48.99 | 0.0912 | 0.4129 | 0.0925 | 0.7097 (0.6094–0.7888) | 60.11 | 1675.50 |
| C — Verify-Then-Flow | 0.0000 (0.0000–0.0000) | 52.31 | 0.3395 | 0.4625 | 0.1192 | 0.3667 (0.2923–0.4376) | 18.06 | 638.75 |

Note: LIX, semantic efficiency/velocity, kanslisvenska, latency, and tokens are reported as bare means; the JSON summaries provide no CIs for these quantities.

Paired factual retention (second − first): A vs. B mean diff 0.5833, p = 0.001; A vs. C mean diff −0.1667, p = 0.0612; B vs. C mean diff −0.7500, p = 0.0008. Paired joint score: A vs. B mean diff 0.4632, p = 0.0026; A vs. C mean diff 0.1201, p = 0.2064; B vs. C mean diff −0.3431, p = 0.001.

![Figure 1](figures/fig1_main_results.png)

**Per-experiment verdicts (Exp 1).** H1: supported for B (p = 0.001) but **not** for C (p = 0.0612; C mean is 0.0000). H2: not supported — B’s joint score significantly exceeds C’s (B vs. C joint p = 0.001). H3: untestable in Exp 1 (no blind naturalness ratings); LIX and kanslisvenska are similar across conditions.

### Experiment 2 (N = 5)

| Condition | Factual retention (mean, CI) | Sem. eff. | Sem. vel. | LIX | Kanslisvenska/100w | TTR | Joint score (mean, CI) |
|---|---|---|---|---|---|