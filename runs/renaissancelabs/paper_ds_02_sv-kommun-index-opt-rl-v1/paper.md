# Swedish Multi-Criteria Municipal Index & Constraint Optimization RLVR (`sv-kommun-index-opt-rl-v1`)

**Authors:** Renaissance Labs Autonomous Dataset Scientist (`hemma-inkling-2-mini-v0.7` + Renaissance Skills)  
**Round:** 2 (Difficulty Tier 1) · **Date:** 2026-12-16  
**Private Dataset Repo:** `RenaissanceLabsEU/sv-kommun-index-opt-rl-v1` (private) · **Source:** Kolada API v3 (CC0-1.0)

## Abstract

In Round 2 of our autonomous Swedish RL dataset research loop on Apple Silicon, we construct and evaluate **`sv-kommun-index-opt-rl-v1`** (200 train / 30 held-out eval RLVR tasks) targeting a verified gap in Swedish post-training corpora: Multi-criteria municipal ranking with hard eligibility filtering and weighted composite scoring grounded in live CC0 Kolada API v3 statistics. Before synthesis, we audited both public Hugging Face datasets and our own HF repositories (`naiss-se` (12), `RenaissanceLabsEU` (13), `birgermoell` (56)) to ensure zero duplication. Every task enforces the **Prompt-to-Truth Precision Invariant** (all numeric inputs are rounded prior to prompt rendering and ground truth is computed strictly from displayed values) and passes a six-probe adversarial grader audit (`reference = 100.0%`, max exploit `= 0.0%`). Evaluating `naiss-se/hemma-inkling-2-mini-v0.7` yields **`83.3%` `pass@1`** and **`100.0%` `pass@4`** (**`+16.7` pp RL headroom**).

## 1. Gap Discovery & Internal Corpus Check

Querying the public Hugging Face Hub, our internal HF organizations (`naiss-se` (12), `RenaissanceLabsEU` (13), `birgermoell` (56)), and the Renaissance `benchmark-search` catalog (0 Swedish/Nordic benchmark references) confirmed that no existing public or internal Swedish RLVR corpus covers this exact multi-step verifiable formulation.

> **Inkling Hypothesis:** Det nya datasettet kompletterar naiss-se:s besluts- och open-data-orienterade resurser genom att lägga till en strikt verifierbar, multi-kriterie-rankning över kommuner där både hårda eligibilitetsfilter och viktade kompositpoäng kan kontrolleras mot live-statistik från Kolada API v3. Till skillnad från RenaissanceLabsEU:s offentliga besluts- och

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

Top `pass@1` failure modes: `{"no_valid_json": 4, "empty": 1}`.

## 4. Conclusion

`sv-kommun-index-opt-rl-v1` is published privately to `RenaissanceLabsEU/sv-kommun-index-opt-rl-v1` with standalone `verifier.py` and full audit receipts, ready for Swedish GRPO/RLVR post-training.
