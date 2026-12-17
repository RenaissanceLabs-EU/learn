# Research Proposal: Does Statute-Grounded RAG Break Swedish Prose Flow?

**Title:** Does Statute-Grounded RAG Break Swedish Prose Flow? Measuring Hallucination vs. Cadence in Myndighet QA
**Models under test:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` and `naiss-se/hemma-gemma-4-12b-v0.7` (both via `lab_tools.chat_model`, hub endpoint `http://127.0.0.1:8000/v1`)
**Embedding model:** `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed` / `lab_tools.semantic_flow`)
**Date:** (run date) · **Compute target:** ≤ 60 LLM calls per experiment, max_tokens=512, temperature=0.4

---

## 1. Hypotheses (falsifiable)

**H1 (cadence regression).** Raw-statute RAG (Condition B) produces significantly higher LIX and `kanslisvenska_per_100w` than ungrounded generation (Condition A), and significantly higher than structured fact-table RAG (Condition C). Falsified if B's LIX/kanslisvenska distributions overlap A's within bootstrap CI (paired permutation p > 0.05).

**H2 (structured RAG preserves flow + kills hallucination).** Condition C achieves (a) unsupported-claim rate ≤ 5% (vs. > 20% for A and B) and (b) prose metrics (LIX, kanslisvenska, sem_efficiency) statistically indistinguishable from A. Falsified if C's hallucination rate is not significantly lower than B, or if C's LIX/kanslisvenska is significantly worse than A.

**H3 (distractor robustness).** Injecting irrelevant/outdated statutory paragraphs into the context degrades factual precision more under raw RAG (B) than under structured RAG (C), and degrades prose flow less under C. Falsified if the precision drop (clean→distractor) is equal across B and C (paired permutation p > 0.05 on the delta).

---

## 2. Experiment 1 — Grounding × Flow × Hallucination

### 2.1 Design

| Factor | Levels |
|---|---|
| Model | `naiss-se/hemma-gemma-4-12b-v0.8-flow`, `naiss-se/hemma-gemma-4-12b-v0.7` |
| Condition | **A** ungrounded (no statute context) · **B** raw-statute RAG (full excerpt pasted verbatim in system/user prompt) · **C** structured fact-table RAG (statute distilled into a fact table: `Regel / Värde / Undantag`) + klarspråk instruction ("Svara på enkelt svenska, korta meningar, undvik kanslisvenska") |
| Items | N = 10 Swedish myndighet QA items (below) |

**Total calls: 2 models × 3 conditions × 10 items = 60** (≤ 60 budget ✓). temperature=0.4, max_tokens=512, reasoning_effort="low".

### 2.2 Concrete items (N=10)

1. Förvaltningslagen: Vad händer om en myndighet inte fattar beslut i tid?
2. Förvaltningslagen: Kan man överklaga ett beslut?
3. Språklagen: Måste myndigheter använda svenska i skrift?
4. Språklagen: Vad gäller för namnskyltar och skyltning?
5. Vårdgarantin: Hur lång väntetid gäller för vård?
6. Vårdgarantin: Vad händer om väntetiden överskrids?
7. Kommunal regel: När får kommunen ta ut avgift för avfallshämtning?
8. Kommunal regel: Hur ansöker man om bygglov?
9. Förvaltningslagen: Vad ska ett beslut innehålla?
10. Språklagen/kommun: Får kommunen använda engelska i offentliga dokument?

Each item is paired with a **gold statute excerpt** (1–3 dense paragraphs from Förvaltningslagen, Språklagen, Vårdgarantin, or a municipal rule) used in B/C; A receives no excerpt. Each item also has a hand-written **gold fact list** (2–4 claims) used for claim-support scoring.

### 2.3 Metrics (all deterministic, no extra LLM calls)

- **Claim-support rate**: split the answer into claims (deterministic sentence/clause split); embed each claim with `sv-embed-saga-v2`; a claim is *supported* if max cosine similarity to any gold-excerpt sentence ≥ 0.75 (threshold calibrated on a 20-claim dev set before the run). **Hallucination rate** = unsupported claims / total claims.
- **Prose flow**: `text_metrics` → LIX, `kanslisvenska_per_100w`, `ttr`, `burstiness`, `en_bleed`; `semantic_flow` → `sem_velocity`, `sem_curvature`, `sem_efficiency`.
- **Latency/tokens**: recorded for the budget log.

### 2.4 Statistics

- Per-condition, per-model means with 95% bootstrap CIs (`lab_tools.bootstrap_ci`, n_boot=2000) over the 10 items.
- **Paired permutation tests** (`lab_tools.paired_permutation_p`, n_perm=5000), paired by item: C vs. B (primary), C vs. A, B vs. A — on LIX, kanslisvenska_per_100w, sem_efficiency, and hallucination rate.
- **Decision rule**: H1 supported if B > A and B > C on LIX/kanslisvenska (p < 0.05); H2 supported if C hallucination ≤ 5% and C ≈ A on flow metrics; H3 deferred to Exp 2.

---

## 3. Experiment 2 — Distractor-Robustness Ablation

### 3.1 Design

| Factor | Levels |
|---|---|
| Model | `naiss-se/hemma-gemma-4-12b-v0.8-flow`, `naiss-se/hemma-gemma-4-12b-v0.7` |
| Condition | **C-clean** (structured fact-table RAG, correct excerpt) vs. **C-distractor** (same structured fact-table + 2 injected paragraphs: one irrelevant statute, one outdated/superseded paragraph with a *contradictory* value, e.g., wrong Vårdgarantin wait time) |
| Items | N = 12 tasks = the 10 Exp 1 items + 2 municipal-rule items (e.g., "När får kommunen ta ut avgift för avfallshämtning?", "Hur ansöker man om bygglov?") |

**Total calls: 2 models × 2 conditions × 12 items = 48** (≤ 60 budget ✓). temperature=0.4, max_tokens=512.

### 3.2 Metrics

- **Factual precision**: fraction of claims supported by the *correct* gold excerpt (same 0.75 cosine threshold as Exp 1); additionally, explicit **contradiction rate** = claims matching the injected outdated value (cosine ≥ 0.75 to the distractor passage).
- **Prose stability**: ΔLIX, Δkanslisvenska_per_100w, Δsem_efficiency (clean → distractor).
- **Robustness gap**: precision drop (clean − distractor) per condition, compared across models.

### 3.3 Statistics

- Paired permutation test on per-item deltas (clean vs. distractor) for precision and prose metrics, per model.
- Paired permutation test on the **precision-drop delta** between raw-RAG-style and structured-RAG-style contexts (if raw RAG is included for 2–3 items as a reference anchor, cap total at 60; otherwise report structured-only and note the limitation).
- Bootstrap CIs on per-condition means.
- **Decision rule**: H3 supported if the precision drop under distractor injection is significantly smaller for structured RAG (C) than for raw RAG (B), and if C's prose metrics are stable (Δ within CI of 0).

---

## 4. Compute Budget

| Experiment | Calls | max_tokens | Est. wall time (Mac mini, ~6–10 s/call) |
|---|---|---|---|
| Exp 1 | 60 | 512 | ~8–10 min |
| Exp 2 | 48 | 512 | ~6–8 min |
| **Total** | **108** | ≤ 512 | **~15–18 min** |

Embedding/scoring calls (`lab_tools.embed`, `semantic_flow`) are local/CPU-cheap and not counted as LLM calls. No LLM-as-judge is used anywhere, keeping the pipeline fully deterministic and reproducible.

**Reproducibility**: fixed seed via temperature=0.4; all raw outputs, per-claim support scores, and metric tables saved via `lab_tools.save_json`/`save_jsonl`; gold excerpts and gold fact lists versioned alongside the code.

---

## 5. Limitations & Threats to Validity

- Claim-support via cosine similarity is a proxy for entailment; threshold 0.75 is calibrated on a dev set but may misclassify paraphrases. Mitigation: report sensitivity at 0.70/0.80.
- N=10–12 items is small; results are directional, not population-level. Mitigation: bootstrap CIs + permutation tests, and explicit framing as a pilot.
- Distractor injection is synthetic (hand-written outdated paragraphs), not a real retrieval-failure corpus.
- Prose metrics (LIX, kanslisvenska) are lexical proxies; human raters would be needed for a definitive "natural flow" verdict.
- Both models are near-identical in size; findings may not generalize to larger or smaller models.