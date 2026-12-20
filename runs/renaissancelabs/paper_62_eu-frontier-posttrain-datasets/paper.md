# Curating a Frontier European Post-Training Dataset Suite (SFT, DPO, RL) for Sovereign Open Models

**Living Paper — Iteration 18 · RenaissanceLabsEU · Target repos:** `RenaissanceLabsEU/eu-frontier-sft`, `RenaissanceLabsEU/eu-frontier-dpo`, `RenaissanceLabsEU/eu-frontier-rl`

> **Iteration 18 status (read first).** The current `results/exp_01_summary.json`, `results/exp_02_summary.json`, and `results/exp_03_summary.json` supersede the iteration-17 excerpt. Every number below is reported verbatim from those three files; nothing is estimated. This iteration is a **mixed, mostly negative** one: the SFT suite is the only suite that clears the publish gate (pushed, score 95.73–96.98, grade A), the DPO suite is **blocked** by the quality gate (score 66.76, grade D, verdict `needs_cleaning`), and the RL suite is **not published** (gate crashed with an `IndexError`; score 0.0 reflects the crash, not a measured quality failure). The RL-format plain-vs-boxed ablation from earlier iterations is **not present** in the current JSONs and is not re-verified here.

**Judge model.** All audits, model ratings, and judge ratings in all three experiments use a single model: `naiss-se/hemma-gemma-4-12b-v0.8-flow`. No independent judge or human evaluation is used anywhere in this work; all quality signals derive from this one model.

## 1. Motivation and scope

Sovereign European post-training data is scarce: most public SFT/DPO/RL corpora are English-centric, and the European-language candidates that do exist are often small, templated, or unverified. This work curates three suites — supervised fine-tuning (SFT), direct preference optimization (DPO), and reinforcement learning with verifiable rewards (RL) — from Hugging Face candidates, audits them with a single local judge, and gates publication on a quality receipt. The Swedish angle is concrete throughout: the DPO candidate pool includes `FrancophonIA/Swedish_Social_Insurance_Agency`, a Swedish social-insurance-agency-derived preference dataset, and the SFT pool includes bilingual candidates such as `nassimjp/Bilingual-SFT-Dataset`. These are the closest things to genuinely Swedish-language post-training material in the pool, and the results below show exactly how they fared.

## 2. Method

Three experiments were run. Exp 1 audited 2 SFT, 2 DPO, and 2 RL candidates and attempted publication of all three suites. Exp 2 re-audited 3 SFT, 3 DPO, and 3 RL candidates with gate-enforced publication. Exp 3 re-audited 4 RL candidates, produced 100 clean RL rows, and re-checked SFT as a reference. All audits use `naiss-se/hemma-gemma-4-12b-v0.8-flow`. Publication is gated on a quality score ≥ 80.0 with zero critical flags; receipts record per-dimension scores (schema, dedup, heuristics, diversity, safety, posttrain) with weights 0.15/0.16/0.15/0.14/0.12/0.28.

## 3. Results

### 3.1 Results table (verbatim from the three JSONs)

| Suite | Exp | Candidates | Clean rows | Audit mean (CI) | Publish | Score / grade / verdict |
|---|---|---|---|---|---|---|
| SFT | 1 | 2 (`Yxanul/yxanul-instruct-small`, `BSC-LT/ALIA-2606-SFT`) | 200 deduped | 97.16 (94.63–99.69, n=2) | pushed=true | 95.73 / A / ready |
| DPO | 1 | 2 (`eternis/1en-dpo-preference-pairs`, `pyamy/dpo-pairrm-preferences-llama3`) | 170 deduped | 84.855 (79.38–90.33, n=2) | pushed=true (stale) | 81.75 / B / ready |
| RL | 1 | 2 (`RV-CodeBase/dataset`, `Raviteja546/reasoning-rlvr-samples`) | 0 deduped | 0.0 (0.0–0.0, n=2) | published=false | "no cleaned rows" |
| SFT | 2 | 3 (+`nassimjp/Bilingual-SFT-Dataset`) | 300 | 98.0567 (94.63–99.85, n=3) | pushed=true | 96.98 / A / ready |
| DPO | 2 | 3 (`DebasishDhal99/German_Names_Central_And_Eastern_Europe`, `FrancophonIA/Swedish_Social_Insurance_Agency`, `gustawdaniel/ngram-google-2012`) | 250 | 58.2667 (0.0–93.0, n=3) | pushed=false | 66.76 / D / needs_cleaning |
| RL | 2 | 3 (+`sungyub/big-math-rl-verl`) | 0 | 0.0 (0.0–0.0, n=3) | pushed=false | row-count gate (0 < min_rows=100) |
| RL | 3 | 4 (+`AmanPriyanshu/rlvr-guru-raw-data-extended`) | 100 | 0.0 (all F) | pushed=false | 0.0 / F / error (gate crash) |
| SFT | 3 (reference) | — | 150 | 96.98 | — | judge ratings 1.0 (n=8) |

### 3.2 SFT — the only suite that clears the gate

Exp 1: 200 deduped rows from 2 candidates; audit mean 97.16 (CI 94.63–99.69, n=2, std 3.578); row words mean 298.5 (CI 271.9067–333.0867, n=150); row LIX mean 47.0984 (CI 45.4442–48.7468, n=150); row TTR mean 0.4861 (CI 0.4699–0.5024, n=150); pushed=true, score 95.73, grade A, verdict `ready` (`RenaissanceLabsEU/eu-frontier-sft`). Exp 2: 3 candidates, audit scores [99.69, 94.63, 99.85], mean 98.0567 (CI 94.63–99.85, n=3, std 2.9687), 0 critical flags, 300 clean rows, model ratings [0.0, 4.0] (mean 2.0, CI 0.0–4.0, n=2), LIX mean 46.808, sem velocity mean 0.3326 (n=5); pushed=true, score 96.98, grade A, verdict `ready`. Exp 3 reference: audit 96.98, 150 clean rows, judge ratings [1.0 ×8] (mean 1.0, CI 1.0–1.0), LIX 46.808, sem velocity 0.3326 (n=5).

### 3.3 DPO — blocked, not published

Exp 2 is the governing record. Candidates: `DebasishDhal99/German_Names_Central_And_Eastern_Europe` (audit 93.0), `FrancophonIA/Swedish_Social_Insurance_Agency` (audit 0.0), `gustawdaniel/ngram-google-2012` (audit 81.8); mean 58.2667 (CI 0.0–93.0, n=3, std 50.7702); 0 critical flags; 250 clean rows; model ratings [0.0, 0.0] (mean 0.0, CI 0.0–0.0, n=2); LIX mean 61.0, sem velocity mean 0.0 (n=5). The receipt (`exp_02_dpo_clean.jsonl`, 250/250 rows evaluated, seed 42) reports quality_score 66.76, grade D, verdict `needs_cleaning`, with per-dimension scores: schema 55.0 (250/250 rows missing required content, 100.0%), dedup 55.0 (249/250 exact duplicates, 99.6%; prompt_duplicate_rate 0.996), heuristics 75.0 (250/250 rows below 4 words, 100.0%), diversity 45.0 (MATTR-50 0.000; distinct-2 0.000; script_distribution {None: 1.0}), safety 100.0, posttrain 72.0 (chosen longer than rejected in 0.0% of pairs; median len ratio 1.00x; mean token Jaccard 0.0). Top issues: posttrain preference_length_bias (−28.0, weighted impact 7.84), dedup exact_duplicates (−45.0, 7.2), schema invalid_or_empty_fields (−45.0, 6.75), diversity low_lexical_diversity (−30.0, 4.2), heuristics very_short_examples (−25.0, 3.75), diversity low_bigram_diversity (−25.0, 3.5). Exp 1's pushed=true record (81.75, B, ready) is stale and must not be cited as evidence of a published DPO suite.

### 3.4 RL — not published

Exp 1: 0 deduped rows from `RV-CodeBase/dataset` and `Raviteja546/reasoning-rlvr-samples`; audit mean 0.0 (n=2); published=false, reason "no cleaned rows". Exp 2: 3 candidates (+`sungyub/big-math-rl-verl`), audit scores [0.0, 0.0, 0.0], 0 clean rows, model ratings [] (mean null), text stats null (n=0); pushed=false, reason "Row-count gate blocked upload: 0 rows (< min_rows=100). Curate real HF dataset rows, never toy stubs." Exp 3: 4 candidates audited — `RV-CodeBase/dataset` (0.0, F, 0 raw rows, cc-by-4.0), `Raviteja546/reasoning-rlvr-samples` (0.0, F, 0 raw rows, apache-2.0), `sungyub/big-math-rl-verl` (0.0, F, 0 raw rows, apache-2.0), `AmanPriyanshu/rlvr-guru-raw-data-extended` (0.0, F, verdict `error`, 100 raw rows, odc-by). 100 clean RL rows were produced from the 100-row candidate, but the publish receipt shows the quality gate crashed: `eval_posttrain` raised `IndexError: list index out of range` at `answers.most_common(1)[0][0][:40]`; score 0.0, grade F, verdict `error`; pushed=false, reason "Quality gate blocked upload: score=0.0 (< 80.0) or critical_flags=0". Exp 3 judge ratings: SFT [1.0 ×8] (mean 1.0, CI 1.0–1.0), RL [1.0 ×8] (mean 1.0, CI 1.0–1.0); text stats SFT LIX 46.808 / sem velocity 0.3326 (n=5), RL LIX 38.624 / sem velocity 0.4327 (n=5).

### 3.5 Paired comparisons

Exp 2 (model rating ×10 vs audit mean, per category): diffs [−78.0567, −58.2667], mean −68.1617, permutation p=0.4909, n_pairs=2. Exp 3: diffs [−86.98, +10.0], mean −38.49, permutation p=1.0, n_pairs=2. Model ratings systematically undershoot audit means for SFT; RL's +10.0 diff is uninformative given the gate crash and n=2.

## 4. Qualitative analysis of the DPO and RL failures

**Why DPO failed.** The governing exp_02 receipt shows a suite that is structurally unusable, not merely mediocre. The schema dimension (55.0) reports 250/250 rows missing required content (100.0%); the dedup dimension (55.0) reports 249/250 exact duplicates (99.6%) with prompt_duplicate_rate 0.996; heuristics (75.0) report 250/250 rows below 4 words (100.0%); diversity (45.0) reports MATTR-50 0.000 and distinct-2 0.000 with script_distribution {None: 1.0} — i.e., no detectable script content at all; posttrain (72.0) reports chosen longer than rejected in 0.0% of pairs with median len ratio 1.00x, the classic verbosity-hacking failure mode. The audit mean of 58.2667 is dominated by one strong candidate (93.0) and one zero (`FrancophonIA/Swedish_Social_Insurance_Agency`, audit 0.0); the Swedish social-insurance candidate is the single worst performer in the pool, and its 0.0 audit score is consistent with the receipt's finding that the cleaned rows carry no usable content. The Swedish angle is therefore sobering: the one genuinely Swedish-language preference candidate in the pool scored 0.0 and contributed nothing to a publishable suite. Safety (100.0) is the only clean dimension, but it cannot rescue a suite whose rows are empty, duplicated, and sub-4-word.

**Why RL failed.** Three of four exp_03 candidates (`RV-CodeBase/dataset`, `Raviteja546/reasoning-rlvr-samples`, `sungyub/big-math-rl-verl`) returned 0 raw rows and score 0.0/F; only `AmanPriyanshu/rlvr-guru-raw-data-extended` (odc-by, 100 raw rows) produced 100 clean rows. The gate then crashed in `eval_posttrain` because the answers list was empty (`answers.most_common(1)[0][0][:40]` → IndexError), so the 100 cleaned rows were never scored or published. The failure is therefore two-fold: (i) candidate scarcity — three of four RL candidates yielded zero raw rows, and (ii) a gate bug that turned a real 100-row dataset into a 0.0/F/error receipt. Exp 1 (0 deduped rows) and exp 2 (0 clean rows, row-count gate) are consistent with the absence of usable RL candidates; the exp_03 100 rows are real but unpublished and unverified by the gate.

**Judge degeneracy.** In exp_03, judge ratings are [1.0 ×8] for both SFT and RL (mean 1.0, CI 1.0–1.0). A constant rating carries zero discriminative signal: it cannot distinguish SFT from RL, cannot rank candidates, and cannot validate the audit scores. The paired diffs (SFT −86.98, RL +10.0, mean −38.49, p=1.0, n=2) are computed against a degenerate judge and should not be read as evidence of agreement or disagreement. The single-judge design (`naiss-se/hemma-gemma-4-12b-v0.8-flow`) is a hard limitation: every quality signal in this paper derives from one model, with no independent judge or human evaluation.

## 5. Limitations and not-evaluated items

- Small n: 2–3 candidates per category (SFT 2–3, DPO 2–3, RL 2–4); audit CIs are wide (exp_02 DPO audit CI 0.0–93.0).
- Single judge model; no independent judge, no human evaluation; exp_03 judge ratings degenerate (all 1.0).
- DPO/RL suites effectively unusable: DPO 250/250 rows invalid (99.6% duplicates); RL gate crashed (IndexError) with 0 valid rows in exp_01/02.
- Not evaluated / not re-verified: the RL-format plain-vs-boxed ablation (Figure 2) is absent from the current JSONs; no human preference labels; no cross-judge agreement; no uncertainty beyond the reported CIs; Figure 1/2 images have no underlying data files and are unverifiable.

## 6. Conclusion

The SFT suite is the only suite with a clean, gate-passing publish record (95.73–96.98, grade A, pushed in both exp_01 and exp_02). DPO is blocked by a quality gate that found 100% invalid rows and 99.6% duplicates (exp_02 governs; exp_01's pushed record is stale). RL is unpublished: 100 cleaned rows exist in exp_03 but the gate crashed (IndexError), and exp_01/02 recorded zero usable rows. The suite should not be represented as complete; SFT is ready, DPO and RL require re-curation — starting with genuinely Swedish-language candidates that actually yield rows (the Swedish social-insurance candidate scored 0.0 and contributed nothing) and with a fixed posttrain evaluator before any RL publication attempt.

## Reconciliation of conflicting records

- **DPO publish state.** Exp 1 records `dpo.pushed=true` (81.75, B, ready); Exp 2 records `pushed=false` (66.76, D, needs_cleaning, gate blocked). **Exp 2 governs**: it is the later, gate-enforced record, and its receipt documents the actual block. The exp_01 record is stale and must not be cited as evidence of a published DPO suite.
- **RL row counts.** Exp 1: `n_rows_deduped=0`. Exp 2: `n_rows_clean=0` (row-count gate blocked, 0 < min_rows=100). Exp 3: `rl_rows_clean=100`, but the publish receipt shows the gate crashed (IndexError), so `publish_rl.pushed=false` with score 0.0. The 100 cleaned rows are real but were never published and never passed the gate.
- **SFT publish state.** Both exp_01 (95.73, A, ready) and exp_02 (96.98, A, ready) record `pushed=true`; consistent.