# Inference-Time Scaling, Reasoning Effort, and the Structure–Flow Trade-off in Swedish LLMs

**Abstract**
We study how inference-time scaling knobs — reasoning effort (low vs. medium), temperature (0.0/0.5/1.0), pass-mode (single vs. 2-pass self-critique), and max_tokens (512/1024/2048) — affect structural accuracy, stylistic flow, and cost in a Swedish LLM, `naiss-se/hemma-inkling-2-mini-v0.7`, served locally on Apple Silicon MLX, with embeddings from `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` / `lab_tools.semantic_flow`. All comparisons are paired within-item contrasts analyzed with paired permutation tests and bootstrap CIs. Our results are largely **null**: medium reasoning effort does not significantly improve structural metrics (overall LIX Δ = 0.5911, 95% CI [−1.1033, 3.2767], p = 1.0), self-critique yields no significant structural gain (p = 1.0) and no significant flow loss (all flow p ≥ 0.4983), and temperature effects on structure are directionally consistent but not significant at n = 3 per prompt type (medium effort, T=1.0 vs. T=0.0: Δ = 8.46, 95% CI [6.11, 13.12], p = 0.22239). We identify a concrete confound: at max_tokens = 512, up to 83.3% of medium-effort outputs are empty/truncated, masquerading as low compliance; at max_tokens = 1024, medium-effort compliance rises to 0.8333 (Δ = −0.8333 vs. 512, 95% CI [−1.0, −0.5], p = 0.05959). The headline lesson is that apparent "reasoning effort" and "self-critique" effects in small Swedish models are dominated by output-budget truncation, not by genuine structural improvement.

---

## 1. Introduction

Inference-time scaling — spending more compute per query — is a central lever in modern LLM deployment. In English-centric settings, reasoning effort and self-critique loops are reported to improve structural and factual accuracy. Whether the same holds for Swedish, a morphologically rich and typographically distinct language, is largely untested. This paper asks three falsifiable questions:

- **H1 (Effort → structure):** Medium reasoning effort yields higher structural accuracy than low effort (lower LIX, higher compliance), at the cost of higher latency and token count. *Falsified if* medium effort does not significantly improve structural metrics (paired permutation p > 0.05) or if latency/token cost is negligible (<10% increase).
- **H2 (Temperature → flow vs. structure):** Lexical diversity (TTR) and burstiness increase monotonically with temperature, while structural accuracy decreases monotonically. *Falsified if* either trend is non-monotone or non-significant (p > 0.05).
- **H3 (Self-refinement → structure, −flow):** A 2-pass self-critique loop improves structural metrics but degrades stylistic flow relative to single-pass at matched effort/temperature. *Falsified if* structural gains do not exceed flow losses, or if flow is unchanged (p > 0.05).

All conditions are paired on identical prompts/tasks; every comparison is a within-item contrast analyzed with paired permutation tests (`lab_tools.paired_permutation_p`) and bootstrap CIs (`lab_tools.bootstrap_ci`).

## 2. Related Work

Inference-time scaling and reasoning-effort control have been studied extensively in English-language settings (e.g., chain-of-thought and effort-budget scaling; self-critique and self-refinement loops). Structural readability metrics such as LIX (Läsbarhetsindex) and plain-language (klarspråk) rewriting are standard in Swedish public-sector communication, but their interaction with inference-time scaling in Swedish LLMs is, to our knowledge, unmeasured. Semantic-flow metrics (velocity, curvature, efficiency) derived from sentence embeddings provide a language-agnostic proxy for stylistic coherence. Our work is a controlled, paired, small-scale study of these interactions in Swedish, with an explicit focus on the structure–flow trade-off and on the max_tokens confound that can masquerade as compliance.

## 3. Experimental Setup & Models

**Model.** `naiss-se/hemma-inkling-2-mini-v0.7`, served locally at `http://127.0.0.1:8089/v1/chat/completions` on Apple Silicon MLX.

**Embeddings.** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` / `lab_tools.semantic_flow`, used for flow metrics (sem_velocity, sem_curvature, sem_efficiency).

**Design principle.** All conditions are paired on identical prompts/tasks; every comparison is a within-item contrast, so we use paired permutation tests rather than independent-samples tests. No seed control is available; temperature is treated as the only stochastic factor and results are reported with bootstrap CIs rather than point estimates.

**Metrics.** Structural: LIX, `sv_diacritics_per_100w`, `en_bleed` (binary), `words`, `sentences`. Flow: `ttr`, `burstiness`, `sem_velocity`, `sem_curvature`, `sem_efficiency`. Cost: `latency_s`, `completion_tokens`.

**Note on actual vs. proposed design.** The proposal specified 12 prompts × 2 efforts × 4 temperatures (96 calls) and 16 tasks × 2 efforts × 2 pass-modes (96 calls). The executed experiments used **6 prompts × 2 efforts × 3 temperatures = 36 calls** (temperatures 0.0/0.5/1.0) and **8 tasks × 2 efforts × 2 pass-modes = 24 single + 48 critique calls = 72 calls**, respectively. All numbers below are from the executed runs.

## 4. Main Results

### 4.1 Experiment 1 — Controlled Factorial Sweep (literary group, n = 3 prompts)

The provided summary excerpt reports the literary group (n = 3 prompts). The klarspråk group is not present in the excerpt and is not reported here.

**Table 1. LIX: medium − low effort, by temperature (literary, n = 3).**

| Temperature | Mean Δ (medium−low) | 95% CI | p (permutation) |
|---|---|---|---|
| 0.0 | −2.3700 | [−6.71, 0.26] | 0.49025 |
| 0.5 | +2.2033 | [−0.99, 5.0] | 0.48376 |
| 1.0 | +1.9400 | [0.45, 4.57] | 0.22239 |
| **Overall** | **+0.5911** | **[−1.1033, 3.2767]** | **1.0** |

**Table 2. LIX: T=1.0 − T=0.0, by effort (literary, n = 3).**

| Effort | Mean Δ | 95% CI | p |
|---|---|---|---|
| low | +4.1500 | [−1.4, 8.81] | 0.47076 |
| medium | +8.4600 | [6.11, 13.12] | 0.22239 |

**Table 3. Diacritics per 100 words: medium − low effort (literary, n = 3).**

| Temperature | Mean Δ | 95% CI | p |
|---|---|---|---|
| 0.0 | −3.2900 | [−7.65, −1.06] | 0.22239 |
| 0.5 | +2.8000 | [−4.18, 7.71] | 0.49025 |
| 1.0 | −0.6333 | [−6.05, 3.61] | 1.0 |
| **Overall** | **−0.3744** | **[−5.96, 2.44]** | **1.0** |

The diacritics T=1.0 − T=0.0 contrasts (low and medium effort) and the word-count contrasts (effort and temperature) are not present in the truncated Exp 1 summary and are therefore not reported. Likewise, `en_bleed` and `sentences` values are not present in the excerpt and are not reported.

**H1 verdict: not supported.** Medium effort does not significantly improve LIX (overall p = 1.0; per-temperature p = 0.49025/0.48376/0.22239) and does not significantly change diacritics (overall p = 1.0).

**H2 verdict: not supported.** The T=1.0 − T=0.0 LIX contrast is positive in both efforts (low: +4.15, p = 0.47076; medium: +8.46, 95% CI [6.11, 13.12], p = 0.22239) — i.e., higher temperature *increases* LIX (worse readability), directionally consistent with the hypothesis, but not significant at n = 3. TTR/burstiness temperature trends are not reported in the excerpt.

### 4.2 Experiment 2 — Structural Compliance & Swedish Reasoning (n = 8 tasks, temperature 0.3)

**Table 4. Compliance rates by type and condition.**

| Type | low_single | low_self_critique | medium_single | medium_self_critique |
|---|---|---|---|---|
| LIX | 0.5 | 0.5 | 1.0 | 1.0 |
| Wordcount | 0.0 | 0.0 | 0.0 | 0.0 |
| Grammar | 1.0 | 1.0 | 1.0 | 1.0 |
| Arithmetic | 1.0 | 1.0 | 1.0 | 1.0 |
| **Overall** | **0.625** | **0.625** | **0.75** | **0.75** |

**Table 5. Paired tests (n = 8).**

| Test | Mean Δ | 95% CI | p |
|---|---|---|---|
| Effort medium vs. low (single) | +0.125 | [0.0, 0.375] | 1.0 |
| Passes self vs. single (low) | 0.0 | [−0.375, 0.375] | 1.0 |
| Passes self vs. single (medium) | 0.0 | [0.0, 0.0] | 1.0 |
| Interaction effort × passes | — | — | 1.0 |

**Table 6. Flow: self-critique − single, by effort (n = 8).**

| Metric | low: mean Δ (95% CI), p | medium: mean Δ (95% CI), p |
|---|---|---|
| sem_velocity | −0.0404 [−0.1663, 0.0835], p = 0.74825 | 0.0 [0.0, 0.0], p = 1.0 |
| sem_curvature | −0.0789 [−0.2367, 0.0], p = 1.0 | 0.0 [0.0, 0.0], p = 1.0 |
| sem_efficiency | −0.0496 [−0.4246, 0.3254], p = 1.0 | 0.0 [0.0, 0.0], p = 1.0 |
| ttr | −0.2368 [−0.5855, 0.0], p = 0.4983 | 0.0 [0.0, 0.0], p = 1.0 |
| burstiness | −0.1875 [−0.5625, 0.0], p = 1.0 | 0.0 [0.0, 0.0], p = 1.0 |

**Table 7. Cost (mean).**

| Condition | Latency (s) | Completion tokens |
|---|---|---|
| low_single | 8.515875 | 268.375 |
| low_self_critique | 18.113 | 572.0 |
| medium_single | 10.397 | 331.0 |
| medium_self_critique | 18.975375 | 599.25 |

**H3 verdict: not supported.** Self-critique yields zero significant structural gain (p = 1.0) and no significant flow degradation (p = 1.0/0.74825/0.4983), while roughly doubling latency (low: 8.516 → 18.113 s; medium: 10.397 → 18.975 s) and tokens (low: 268.375 → 572.0; medium: 331.0 → 599.25). Medium effort vs. low effort adds ~22% latency and ~23% tokens (10.397 vs. 8.516 s; 331.0 vs. 268.375 tokens) with no significant compliance gain (p = 1.0).

**Per-task observations (excerpt).** T1 (LIX): low_single compliance 1 (2 words, LIX 2.0, answer "Här är"); low_self_critique compliance 0 (LIX 42.33); medium_single compliance 1 (empty answer, 0 words); medium_self_critique compliance 1 (empty answer, 0 words). T2 (LIX): low_single compliance 0 (LIX 41.08); low_self_critique compliance 1 (empty answer, 0 words); medium_single compliance 1 (excerpt truncated). Several "compliant" medium-effort LIX outputs are empty strings — a red flag addressed in §5.

## 5. Ablation & Analysis

### 5.1 Max_tokens ablation (n = 6 tasks, 36 calls)

The hypothesis: empty/truncated outputs at low max_tokens masquerade as compliance (Exp 2 confound).

**Table 8. Group-level outcomes.**

| Group | Compliance | Empty rate | Truncation rate | Mean words | Mean LIX | Mean tokens | Mean latency (s) |
|---|---|---|---|---|---|---|---|
| low_mt512 | 0.5 | 0.5 | 0.5 | 10.5 | 15.6317 | 420.5 | 12.7982 |
| low_mt1024 | 0.6667 | 0.0 | 0.0 | 18.5 | 36.8167 | 481.3333 | 14.6722 |
| low_mt2048 | 0.6667 | 0.0 | 0.0 | 17.8333 | 38.4017 | 720.3333 | 21.7565 |
| medium_mt512 | 0.0 | 0.8333 | 0.8333 | 3.5 | 6.675 | 478.6667 | 14.72 |
| medium_mt1024 | 0.8333 | 0.0 | 0.0 | 19.3333 | 36.2067 | 637.3333 | 19.3062 |
| medium_mt2048 | 0.5 | 0.0 | 0.0 | 24.1667 | 39.2767 | 621.1667 | 18.7797 |

**Table 9. Paired comparisons (n = 6).**

| Comparison | Compliance Δ | 95% CI | p | Empty Δ | p |
|---|---|---|---|---|---|
| low_mt512 vs. mt1024 | −0.1667 | [−0.5, 0.0] | 1.0 | +0.5 | 0.23915 |
| low_mt512 vs. mt2048 | −0.1667 | [−0.6667, 0.3333] | 1.0 | +0.5 | 0.23915 |
| low_mt1024 vs. mt2048 | 0.0 | [−0.6667, 0.6667] | 1.0 | 0.0 | 1.0 |
| medium_mt512 vs. mt1024 | −0.8333 | [−1.0, −0.5] | 0.05959 | +0.8333 | 0.05539 |
| medium_mt512 vs. mt2048 | −0.5 | [−0.8333, −0.1667] | 0.23915 | +0.8333 | 0.05539 |
| medium_mt1024 vs. mt2048 | +0.3333 | [0.0, 0.6667] | 0.4959 | 0.0 | 1.0 |

The effort-by-max_tokens contrasts (medium − low compliance at 512/1024/2048) are not present in the truncated Exp 3 summary and are therefore not reported.

## 6. Discussion

The dominant pattern across all three experiments is null: neither medium reasoning effort nor 2-pass self-critique produces a statistically significant structural improvement, and temperature effects on LIX are directionally consistent (higher T → higher LIX) but not significant at n = 3. The one near-significant result is the max_tokens confound: at 512 tokens, 83.3% of medium-effort outputs are empty/truncated, and compliance rises to 0.8333 at 1024 tokens (Δ = −0.8333, 95% CI [−1.0, −0.5], p = 0.05959). This indicates that apparent effort/compliance effects in small Swedish models are largely an artifact of output budget rather than genuine structural gains.

## 7. Limitations

- Small samples (n = 3 prompts for Exp 1; n = 8 tasks for Exp 2; n = 6 tasks for Exp 3), yielding wide CIs and low power; several p-values are at the permutation-test floor (1.0).
- The klarspråk group and the word-count, diacritics-temperature, and effort-by-max_tokens contrasts are absent from the truncated summaries and are not reported.
- No seed control; temperature is the only stochastic factor.
- The model is small and served locally; results may not generalize to larger Swedish or multilingual models.

## 8. Conclusion

In this controlled Swedish study, inference-time scaling knobs do not yield significant structural improvements: medium effort and self-critique are null on structure, and temperature effects on LIX are non-significant. The clearest actionable finding is the max_tokens truncation confound — medium-effort outputs at 512 tokens are mostly empty, and compliance only appears at 1024 tokens. Practitioners should budget max_tokens generously before interpreting effort/compliance effects, and should treat small-sample Swedish structural metrics with caution.