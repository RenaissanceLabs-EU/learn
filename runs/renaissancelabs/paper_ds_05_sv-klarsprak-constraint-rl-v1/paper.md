# Verifiable Swedish Klarspråk Rewriting Under Hard Structural & LIX Constraints (`sv-klarsprak-constraint-rl-v1`)

**Authors:** Renaissance Labs Autonomous Dataset Scientist (`hemma-inkling-2-mini-v0.7` + Renaissance Skills)  
**Round:** 5 (Difficulty Tier 1) · **Date:** 2026-12-17  
**Private Dataset Repo:** `RenaissanceLabsEU/sv-klarsprak-constraint-rl-v1` (private) · **Source:** Synthetic Swedish public-sector kanslisvenska -> klarspråk (CC0-1.0)

## Abstract

In Round 5 of our autonomous Swedish RL dataset research loop on Apple Silicon, we construct and evaluate **`sv-klarsprak-constraint-rl-v1`** (200 train / 30 held-out eval RLVR tasks) targeting a verified gap in Swedish post-training corpora: Deterministic RLVR for Swedish public-sector klarspråk: rewriting dense kanslisvenska under simultaneous exact sentence-count, banned-jargon, mandatory-fact, and LIX readability ceilings. Before synthesis, we audited both public Hugging Face datasets and our own HF repositories (`naiss-se` (12), `RenaissanceLabsEU` (16), `birgermoell` (56)) to ensure zero duplication. Every task enforces the **Prompt-to-Truth Precision Invariant** (all numeric inputs are rounded prior to prompt rendering and ground truth is computed strictly from displayed values) and passes a six-probe adversarial grader audit (`reference = 100.0%`, max exploit `= 0.0%`). Evaluating `naiss-se/hemma-inkling-2-mini-v0.7` yields **`86.7%` `pass@1`** and **`100.0%` `pass@4`** (**`+13.3` pp RL headroom**).

## 1. Gap Discovery & Internal Corpus Check

Querying the public Hugging Face Hub, our internal HF organizations (`naiss-se` (12), `RenaissanceLabsEU` (16), `birgermoell` (56)), and the Renaissance `benchmark-search` catalog (0 Swedish/Nordic benchmark references) confirmed that no existing public or internal Swedish RLVR corpus covers this exact multi-step verifiable formulation.

> **Inkling Hypothesis:** Det nya datasettet fyller luckan mellan befintliga resurser genom att ge ett deterministiskt, verifierbart belöningssignal för klarspråks-omskrivning snarare än bara stil- eller beslutsdata. naiss-se täcker personas, belöning och RL/beslutsbenchmarks, medan RenaissanceLabsEU har offentliga beslut och agency-RL/SFT; båda saknar en gemensam uppgift där exakt meningsantal, bannad jargong, obligatoriska fakta och LIX-tak måste upp

## 2. Adversarial Grader Audit & Quality Gate

- **Reference pass rate:** `100.0%`
- **Adversarial exploit rates:** `{"empty": 0.0, "english_only": 0.0, "json_wrapper": 0.0, "one_long_sentence": 0.0, "banned_kanslisvenska": 0.0, "missing_facts": 0.0}`
- **Verdict:** `PASS`

## 3. Live Evaluation on `hemma-inkling-2-mini-v0.7`

![Inkling pass@1 vs pass@4](figures/fig1_inkling_pass_at_k.png)

| Task Family | Eval N | `pass@1` (T=0.1) | `pass@4` (RL Headroom) | Gain (`pass@4 - pass@1`) |
|---|---:|---:|---:|---:|
| `klarsprak_lix_rewrite` | 30 | 86.7% | 100.0% | +13.3 pp |
| **Overall** | **30** | **86.7%** | **100.0%** | **+13.3 pp** |

Top `pass@1` failure modes: `{"lix_too_high:48.2>42": 1, "lix_too_high:46.8>42": 1, "empty": 1, "lix_too_high:42.3>42": 1}`.

## 4. Difficulty Rating & Cross-Dataset Comparison

- **Difficulty Score:** **`13.3 / 100`** (`(1 − pass@1) × 100` anchored to `hemma-inkling-2-mini-v0.7`)
- **Difficulty Tier:** **`L1 (Easy)`** · **GRPO Trainability:** **`SATURATED`**
- **Data Quality (`dataset-quality`):** **`83.25 (B)`** (`verdict=ready`)

| Round | Dataset | Quality | Difficulty (0–100) | Tier | `pass@1` | `pass@4` | Headroom | GRPO Trainability |
|---:|---|---:|---:|---|---:|---:|---:|---|
| 1 | `sv-kommun-finans-rl-v1` | `—` | `66.7` | `L3 (Challenging)` | `33.3%` | `40.0%` | `+6.7 pp` | `MEDIUM` |
| 2 | `sv-kommun-index-opt-rl-v1` | `—` | `16.7` | `L1 (Easy)` | `83.3%` | `100.0%` | `+16.7 pp` | `MEDIUM` |
| 3 | `sv-skatt-marginal-rl-v1` | `87.54 (B)` | `83.3` | `L4 (Hard)` | `16.7%` | `40.0%` | `+23.3 pp` | `HIGH` |
| 4 | `sv-riksdag-votering-rl-v1` | `86.83 (B)` | `0.0` | `L1 (Easy)` | `100.0%` | `100.0%` | `+0.0 pp` | `SATURATED` |
| 5 | `sv-klarsprak-constraint-rl-v1` | `83.25 (B)` | `13.3` | `L1 (Easy)` | `86.7%` | `100.0%` | `+13.3 pp` | `SATURATED` |

## 5. Conclusion

`sv-klarsprak-constraint-rl-v1` is published privately to `RenaissanceLabsEU/sv-klarsprak-constraint-rl-v1` with standalone `verifier.py` and full audit receipts, ready for Swedish GRPO/RLVR post-training.
