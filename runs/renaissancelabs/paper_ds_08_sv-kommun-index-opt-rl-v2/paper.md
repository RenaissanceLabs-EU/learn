# Swedish Multi-Criteria Municipal Index & Constraint Optimization RLVR (`sv-kommun-index-opt-rl-v2`)

**Authors:** Renaissance Labs Autonomous Dataset Scientist (`hemma-inkling-2-mini-v0.7` + Renaissance Skills)  
**Round:** 8 (Difficulty Tier 2) · **Date:** 2026-12-17  
**Private Dataset Repo:** `RenaissanceLabsEU/sv-kommun-index-opt-rl-v2` (private) · **Source:** Kolada API v3 (CC0-1.0)

## Abstract

In Round 8 of our autonomous Swedish RL dataset research loop on Apple Silicon, we construct and evaluate **`sv-kommun-index-opt-rl-v2`** (200 train / 30 held-out eval RLVR tasks) targeting a verified gap in Swedish post-training corpora: Multi-criteria municipal ranking with hard eligibility filtering and weighted composite scoring grounded in live CC0 Kolada API v3 statistics. Before synthesis, we audited both public Hugging Face datasets and our own HF repositories (`naiss-se` (12), `RenaissanceLabsEU` (19), `birgermoell` (56)) to ensure zero duplication. Every task enforces the **Prompt-to-Truth Precision Invariant** (all numeric inputs are rounded prior to prompt rendering and ground truth is computed strictly from displayed values) and passes a six-probe adversarial grader audit (`reference = 100.0%`, max exploit `= 0.0%`). Evaluating `naiss-se/hemma-inkling-2-mini-v0.7` yields **`83.3%` `pass@1`** and **`100.0%` `pass@4`** (**`+16.7` pp RL headroom**).

## 1. Gap Discovery & Internal Corpus Check

Querying the public Hugging Face Hub, our internal HF organizations (`naiss-se` (12), `RenaissanceLabsEU` (19), `birgermoell` (56)), and the Renaissance `benchmark-search` catalog (0 Swedish/Nordic benchmark references) confirmed that no existing public or internal Swedish RLVR corpus covers this exact multi-step verifiable formulation.

> **Inkling Hypothesis:** Det nya datasettet fyller en tydlig lucka mellan våra befintliga resurser: naiss-se:s svenska besluts- och medborgarindex-dataset samt RenaissanceLabsEU:s swedish-public-decisions-v1 och svenska-agency-rl-v1 fokuserar på besluts- och agens-resonemang, men saknar en verifierbar, multikriterie-rankning där hårda exkluderingskriterier och viktade sammansatta poäng beräknas deterministiskt mot levande statistik. Genom att förankra uppgifterna

## 2. Adversarial Grader Audit & Quality Gate

- **Reference pass rate:** `100.0%`
- **Adversarial exploit rates:** `{"empty": 0.0, "constant_json": 0.0, "english_only": 0.0, "json_only_no_prose": 0.0, "number_stuffing": 0.0, "wrong_number_right_format": 0.0}`
- **Verdict:** `PASS`

## 3. Live Evaluation on `hemma-inkling-2-mini-v0.7`

![Inkling pass@1 vs pass@4](figures/fig1_inkling_pass_at_k.png)

| Task Family | Eval N | `pass@1` (T=0.1) | `pass@4` (RL Headroom) | Gain (`pass@4 - pass@1`) |
|---|---:|---:|---:|---:|
| `filtered_weighted_index` | 30 | 83.3% | 100.0% | +16.7 pp |
| **Overall** | **30** | **83.3%** | **100.0%** | **+16.7 pp** |

Top `pass@1` failure modes: `{"no_swedish_chars": 1, "empty": 3, "no_valid_json": 1}`.

## 4. Difficulty Rating & Cross-Dataset Comparison

- **Difficulty Score:** **`16.7 / 100`** (`(1 − pass@1) × 100` anchored to `hemma-inkling-2-mini-v0.7`)
- **Difficulty Tier:** **`L1 (Easy)`** · **GRPO Trainability:** **`MEDIUM`**
- **Data Quality (`dataset-quality`):** **`86.4 (B)`** (`verdict=ready`)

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

## 5. Conclusion

`sv-kommun-index-opt-rl-v2` is published privately to `RenaissanceLabsEU/sv-kommun-index-opt-rl-v2` with standalone `verifier.py` and full audit receipts, ready for Swedish GRPO/RLVR post-training.
