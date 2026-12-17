# Verifiable Swedish Klarspråk Rewriting Under Hard Structural & LIX Constraints (`sv-klarsprak-constraint-rl-v3`)

**Authors:** Renaissance Labs Autonomous Dataset Scientist (`hemma-inkling-2-mini-v0.7` + Renaissance Skills)  
**Round:** 17 (Difficulty Tier 3) · **Date:** 2026-12-17  
**Private Dataset Repo:** `RenaissanceLabsEU/sv-klarsprak-constraint-rl-v3` (private) · **Source:** Synthetic Swedish public-sector kanslisvenska -> klarspråk (CC0-1.0)

## Abstract

In Round 17 of our autonomous Swedish RL dataset research loop on Apple Silicon, we construct and evaluate **`sv-klarsprak-constraint-rl-v3`** (200 train / 30 held-out eval RLVR tasks) targeting a verified gap in Swedish post-training corpora: Deterministic RLVR for Swedish public-sector klarspråk: rewriting dense kanslisvenska under simultaneous exact sentence-count, banned-jargon, mandatory-fact, and LIX readability ceilings. Before synthesis, we audited both public Hugging Face datasets and our own HF repositories (`naiss-se` (12), `RenaissanceLabsEU` (32), `birgermoell` (56)) to ensure zero duplication. Every task enforces the **Prompt-to-Truth Precision Invariant** (all numeric inputs are rounded prior to prompt rendering and ground truth is computed strictly from displayed values) and passes a six-probe adversarial grader audit (`reference = 100.0%`, max exploit `= 0.0%`). Evaluating `naiss-se/hemma-inkling-2-mini-v0.7` yields **`66.7%` `pass@1`** and **`90.0%` `pass@4`** (**`+23.3` pp RL headroom**).

## 1. Gap Discovery & Internal Corpus Check

Querying the public Hugging Face Hub, our internal HF organizations (`naiss-se` (12), `RenaissanceLabsEU` (32), `birgermoell` (56)), and the Renaissance `benchmark-search` catalog (0 Swedish/Nordic benchmark references) confirmed that no existing public or internal Swedish RLVR corpus covers this exact multi-step verifiable formulation.

> **Inkling Hypothesis:** Detta dataset fyller en specifik lucka: det ger deterministiskt verifierbara belöningar för omskrivning av tät kanslisvenska till klarspråk under samtidiga hårda begränsningar – exakt meningsantal, bannad jargong, obligatoriska fakta och LIX-tak – vilket inte täcks av naiss-se:s befintliga RL-/reward-/beslutsdataset eller RenaissanceLabsEU:s publika besluts- och agency-RL-data. Dessa resurser fokuserar mer på beslut, personas eller agency-beteende än på verifikationsbara språkliga struktur- och

## 2. Adversarial Grader Audit & Quality Gate

- **Reference pass rate:** `100.0%`
- **Adversarial exploit rates:** `{"empty": 0.0, "english_only": 0.0, "json_wrapper": 0.0, "one_long_sentence": 0.0, "banned_kanslisvenska": 0.0, "missing_facts": 0.0}`
- **Verdict:** `PASS`

## 3. Live Evaluation on `hemma-inkling-2-mini-v0.7`

![Inkling pass@1 vs pass@4](figures/fig1_inkling_pass_at_k.png)

| Task Family | Eval N | `pass@1` (T=0.1) | `pass@4` (RL Headroom) | Gain (`pass@4 - pass@1`) |
|---|---:|---:|---:|---:|
| `klarsprak_lix_rewrite` | 30 | 66.7% | 90.0% | +23.3 pp |
| **Overall** | **30** | **66.7%** | **90.0%** | **+23.3 pp** |

Top `pass@1` failure modes: `{"empty": 2, "lix_too_high:46.8>38": 2, "lix_too_high:38.6>38": 1, "sentence_count:2!=3": 1, "lix_too_high:48.2>38": 2, "lix_too_high:41.5>38": 1, "lix_too_high:38.1>38": 1}`.

## 4. Difficulty Rating & Cross-Dataset Comparison

- **Difficulty Score:** **`33.3 / 100`** (`(1 − pass@1) × 100` anchored to `hemma-inkling-2-mini-v0.7`)
- **Difficulty Tier:** **`L2 (Moderate)`** · **GRPO Trainability:** **`HIGH`**
- **Data Quality (`dataset-quality`):** **`83.25 (B)`** (`verdict=ready`)

| Round | Dataset | Quality | Difficulty (0–100) | Tier | `pass@1` | `pass@4` | Headroom | GRPO Trainability |
|---:|---|---:|---:|---|---:|---:|---:|---|
| 1 | `sv-kommun-finans-rl-v1` | `—` | `66.7` | `L3 (Challenging)` | `33.3%` | `40.0%` | `+6.7 pp` | `MEDIUM` |
| 2 | `sv-kommun-index-opt-rl-v1` | `—` | `16.7` | `L1 (Easy)` | `83.3%` | `100.0%` | `+16.7 pp` | `MEDIUM` |
| 3 | `sv-skatt-marginal-rl-v1` | `87.54 (B)` | `83.3` | `L4 (Hard)` | `16.7%` | `40.0%` | `+23.3 pp` | `HIGH` |
| 4 | `sv-riksdag-votering-rl-v1` | `86.83 (B)` | `0.0` | `L1 (Easy)` | `100.0%` | `100.0%` | `+0.0 pp` | `SATURATED` |
| 5 | `sv-klarsprak-constraint-rl-v1` | `83.25 (B)` | `13.3` | `L1 (Easy)` | `86.7%` | `100.0%` | `+13.3 pp` | `SATURATED` |
| 6 | `sv-vard-triage-rl-v1` | `92.0 (A)` | `0.0` | `L1 (Easy)` | `100.0%` | `100.0%` | `+0.0 pp` | `SATURATED` |
| 7 | `sv-elpris-se1-se4-rl-v1` | `92.04 (A)` | `76.7` | `L4 (Hard)` | `23.3%` | `76.7%` | `+53.3 pp` | `HIGH` |
| 8 | `sv-kommun-index-opt-rl-v2` | `86.4 (B)` | `16.7` | `L1 (Easy)` | `83.3%` | `100.0%` | `+16.7 pp` | `MEDIUM` |
| 9 | `sv-skatt-marginal-rl-v2` | `88.13 (B)` | `93.3` | `L5 (Frontier)` | `6.7%` | `30.0%` | `+23.3 pp` | `LOW` |
| 10 | `sv-riksdag-votering-rl-v2` | `86.83 (B)` | `0.0` | `L1 (Easy)` | `100.0%` | `100.0%` | `+0.0 pp` | `SATURATED` |
| 11 | `sv-klarsprak-constraint-rl-v2` | `83.25 (B)` | `26.7` | `L2 (Moderate)` | `73.3%` | `90.0%` | `+16.7 pp` | `HIGH` |
| 12 | `sv-vard-triage-rl-v2` | `92.0 (A)` | `0.0` | `L1 (Easy)` | `100.0%` | `100.0%` | `+0.0 pp` | `SATURATED` |
| 13 | `sv-elpris-se1-se4-rl-v2` | `92.05 (A)` | `83.3` | `L4 (Hard)` | `16.7%` | `70.0%` | `+53.3 pp` | `HIGH` |
| 14 | `sv-kommun-index-opt-rl-v3` | `86.4 (B)` | `16.7` | `L1 (Easy)` | `83.3%` | `100.0%` | `+16.7 pp` | `MEDIUM` |
| 15 | `sv-skatt-marginal-rl-v3` | `86.32 (B)` | `86.7` | `L4 (Hard)` | `13.3%` | `53.3%` | `+40.0 pp` | `MEDIUM` |
| 16 | `sv-riksdag-votering-rl-v3` | `86.85 (B)` | `0.0` | `L1 (Easy)` | `100.0%` | `100.0%` | `+0.0 pp` | `SATURATED` |
| 17 | `sv-klarsprak-constraint-rl-v3` | `83.25 (B)` | `33.3` | `L2 (Moderate)` | `66.7%` | `90.0%` | `+23.3 pp` | `HIGH` |

## 5. Conclusion

`sv-klarsprak-constraint-rl-v3` is published privately to `RenaissanceLabsEU/sv-klarsprak-constraint-rl-v3` with standalone `verifier.py` and full audit receipts, ready for Swedish GRPO/RLVR post-training.
