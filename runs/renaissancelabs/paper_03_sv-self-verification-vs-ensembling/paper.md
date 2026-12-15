# When Does Self-Critique Help? Self-Verification vs. Best-of-N Selection in Swedish Reasoning Models

**Abstract**

We test whether self-critique followed by one revision round improves accuracy over zero-shot single-pass generation in a Swedish reasoning model (`naiss-se/hemma-inkling-2-mini-v0.7`, served locally via Apple Silicon MLX), and whether this is outperformed by Best-of-3 selection. Across three experiments (16 + 11 + 12 tasks; 80 + 33 + 48 calls), self-critique is **net harmful** in the main controlled comparison (Exp 1): accuracy drops from 0.9375 (zero-shot) to 0.5625 (self-critique), with a net gain of −0.375 (95% bootstrap CI [−0.625, −0.125]) and 6 right→wrong flips vs. 0 wrong→right flips (McNemar p = 0.03125; paired permutation p = 0.03379). The harm concentrates in constrained writing (0.833 → 0.167) and grammar (1.000 → 0.667), while arithmetic is unaffected (1.000 → 1.000). Best-of-3 selection reaches 1.000 accuracy, but this is a descriptive gap, not a tested significance claim: the C vs A comparison is not significant (paired permutation p = 1.0) and no direct C vs B paired test is reported in the summaries. A keep-if-correct guard recovers nothing in Exp 3 because the zero-shot condition was already at ceiling (1.000). A structured checklist prompt is indistinguishable from open-ended critique (Exp 2), and the two arms returned identical results — a likely pipeline artifact we flag. We conclude that, for this model and task family, self-critique is a liability rather than a remedy, and Best-of-N selection is a plausible safer alternative whose superiority remains untested.

---

## 1. Introduction

Large language models are increasingly deployed with self-verification: the model critiques its own answer and revises it. The intuition is that a model is better at judging than at producing. For Swedish reasoning — a low-resource language with limited training data — this intuition is especially worth stress-testing. We ask three falsifiable questions:

- **H1 (net gain, conditional):** Self-critique + one revision round improves accuracy over zero-shot single-pass on verifiable Swedish tasks (arithmetic, grammar minimal pairs, constrained writing), with net gain (wrong→right minus right→wrong flips) > 0 at 95% bootstrap CI excluding 0.
- **H2 (right→wrong flips):** A non-trivial fraction of correct zero-shot answers are flipped to wrong by self-critique, and this rate is higher on grammar/constrained-writing tasks than on arithmetic.
- **H3 (compute-matched comparison):** Best-of-3 selection (majority vote / verifier-style pick) outperforms single-round self-critique at matched generation budget, with a significant gap (paired permutation p < 0.05).

Our results reject H1, support H2, and only partially support H3. We emphasize that H2 is a descriptive/flip-rate observation, not a test of critique quality or calibration.

## 2. Related Work

Self-critique and self-refinement have been shown to improve reasoning in English-centric settings (e.g., self-refine loops, chain-of-thought verification, majority-vote decoding). Best-of-N sampling with majority vote or a verifier is a well-established inference-time scaling strategy. However, these gains are typically reported on English benchmarks with models whose self-assessment is well calibrated. For low-resource languages such as Swedish, self-verification may be miscalibrated: the model's critique signal may be weaker, and revision may overwrite correct answers. Our work is a controlled comparison of self-critique vs. Best-of-N on verifiable Swedish tasks, with explicit flip-matrix analysis and semantic-drift diagnostics. We do not claim novelty in the self-critique literature itself; the contribution is the Swedish, verifiable-task setting and the explicit flip/drift accounting.

## 3. Experimental Setup & Models

**Models.**
- `naiss-se/hemma-inkling-2-mini-v0.7` — reasoning/chat model, accessed via `lab_tools.chat` at `http://127.0.0.1:8089/v1/chat/completions` (local Mac mini, Apple Silicon MLX).
- `naiss-se/sv-embed-saga-v2` — Swedish embedding model, accessed via `lab_tools.embed`, used for semantic-drift control (cosine similarity between original and revised answers; `semantic_flow` velocity/curvature/efficiency).

**Tasks.** Verifiable Swedish tasks with programmatic gold answers:
- *Arithmetic (4):* multi-step numeric computation, exact-match on the numeric answer.
- *Grammar minimal pairs (6):* single-form differences (preteritum vs. supinum, preposition, subject-verb agreement), exact-match on the correct form.
- *Constrained writing (6):* e.g., "Skriv en 3-meningars text om 'väder' med LIX ≤ 40 och ≤ 60 ord", checked via `lab_tools.text_metrics` (LIX and word count).

**Conditions (Exp 1).**
- **A — Zero-shot single pass:** 1 call/task.
- **B — Self-critique + revision (1 round):** 2 calls/task (initial answer; critique+revise prompt with the initial answer embedded).
- **C — Best-of-3:** 3 calls/task (3 samples at temperature 0.7), selection by majority vote (grammar/arithmetic) or verifier-style scoring (constrained writing: pick the sample satisfying constraints, tie-break by lowest LIX).

Temperature 0.7, `max_tokens=1024`, `reasoning_effort="low"`. 16 tasks × 3 conditions; 80 calls (A=16, B=32, C=32).

**Statistics.** Bootstrap 95% CI (`lab_tools.bootstrap_ci`, n_boot=2000); paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000); McNemar-style sign test on the flip matrix.

## 4. Main Results

### 4.1 Exp 1 — Controlled comparison (n = 16 tasks, 80 calls)

| Condition | Accuracy | 95% CI |
|---|---|---|
| A — Zero-shot | 0.9375 | [0.8125, 1.0000] |
| B — Self-critique + revision | 0.5625 | [0.3125, 0.8125] |
| C — Best-of-3 | 1.0000 | [1.0000, 1.0000] |

**Net gain (B vs A):** −0.375 (95% CI [−0.625, −0.125], n = 16). **Net gain (C vs A):** +0.0625 (95% CI [0.0000, 0.1875], n = 16).

**Flip matrix (B vs A):** wrong→right = 0; right→wrong = 6; right→right = 9; wrong→wrong = 1. **Flip matrix (C vs A):** wrong→right = 1; right→wrong = 0; right→right = 15; wrong→wrong = 0.

**Significance:** McNemar p = 0.03125 (B vs A); p = 1.0 (C vs A). Paired permutation p = 0.03379 (B vs A); p = 1.0 (C vs A).

**By task type:**

| Type | n | A | B | C |
|---|---|---|---|---|
| Arithmetic | 4 | 1.000 | 1.000 | 1.000 |
| Grammar | 6 | 1.000 | 0.667 | 1.000 |
| Writing | 6 | 0.833 | 0.167 | 1.000 |

**Flips by type (B vs A):** arithmetic 0 wrong→right / 0 right→wrong; grammar 0 / 2; writing 0 / 4.

**Semantic drift (B):** cosine(original, revised) mean = 0.8764 (95% CI [0.7546, 0.9753], n = 16); semantic velocity = 0.1082; curvature = 0.1991; efficiency = 0.1261.

**Interpretation.** H1 is **rejected**: self-critique is net harmful (−0.375, CI excludes 0). H2 is **supported**: 6/16 correct answers are flipped to wrong (37.5%), with the rate concentrated in writing (4/6) and grammar (2/6), and zero flips in arithmetic. H3 is **partially supported**: Best-of-3 reaches 1.000 vs. 0.5625 for self-critique, but the C vs A comparison is not significant (p = 1.0), and no direct C vs B paired test is reported in the summary; the gap is descriptive, not a tested significance claim.

### 4.2 Exp 2 — Prompting & reasoning-effort ablation (n = 11 tasks, 33 calls)

Zero-shot accuracy = 0.5455 (arithmetic 0.000, n = 4; grammar 1.000, n = 4; writing 0.667, n = 3).

| Arm | Accuracy | Net gain | 95% CI | Right→wrong | Wrong→right | McNemar p |
|---|---|---|---|---|---|---|
| Open-ended critique | 0.3636 | −0.1818 | [−0.4545, 0.0000] | 0.1818 | 0.0000 | 0.5 |
| Structured checklist | 0.3636 | −0.1818 | [−0.4545, 0.0000] | 0.1818 | 0.0000 | 0.5 |

Per-type accuracy (both arms): arithmetic 0.000 (n = 4); grammar 1.000 (n = 4); writing 0.000 (n = 3). Paired permutation p: checklist vs open = 1.0; accuracy vs zero-shot = 0.4961 (both arms). Checklist drift: mean cosine = 0.8496 (n = 11).

*Footnote on Exp 2 net-gain reporting:* the reported `net_gain` point estimate is −0.1818, while the bootstrap CI mean is −0.17686 (CI [−0.4545, 0.0000]). The CI mean differs from the point estimate because the bootstrap distribution is not symmetric around the point estimate; we report both values as given in the summary and do not recompute them.

**Interpretation.** The two verification prompts are indistinguishable — and return *identical* numbers (accuracy, flips, CIs, p-values), which is a red flag for a pipeline artifact (e.g., the arm label not being threaded through the revision call). We cannot verify from the summary whether the two arms were actually run separately; we report the results as-is and do not cite them as a clean null. Neither arm recovers zero-shot accuracy; both lose 2 right→wrong flips and gain 0 wrong→right.

### 4.3 Exp 3 — Keep-if-correct guard (n = 12 tasks, 48 calls)

All four conditions (zero-shot, revise-direct, critique-revise, guard) reach accuracy 1.000 (95% CI [1.000, 1.000]). Net gains vs zero-shot are 0.000 (CI [0.000, 0.000]) with paired permutation p = 1.0 for all three arms; flips are 0/0 in all arms. Guard kept the original answer in 100% of cases (guard_kept_original_rate = 1.0). Drift: revise-direct cosine 0.8935 (CI [0.8145, 0.9629]); critique-revise cosine 0.9488 (CI [0.8926, 1.0000]); guard cosine 0.9999999900658926 (CI [1.0000, 1.0000]).

**Interpretation.** The guard is **untested**: the zero-shot condition was already at ceiling, so no revision was ever triggered and no right→wrong flip occurred. This is a ceiling-effect null, not evidence that the guard works. The guard's cosine (≈ 1.0) is uninformative because the guard kept the original answer in every case; we report it for completeness but do not interpret it as a drift measure.

## 5. Ablation & Analysis

**Where self-critique hurts.** The harm is concentrated in constrained writing (A 0.833 → B 0.167) and grammar (A 1.000 → B 0.667), while arithmetic is untouched (1.000 → 1.000). This is consistent with H2's prediction: verification is cheaply checkable for arithmetic, but for writing/grammar the revised answers remain close to the originals (cosine 0.8764) yet are still wrong — the revision is a small perturbation that flips correct answers to incorrect ones. We note this is a correlational observation: we do not test critique quality, calibration, or the causal role of the critique signal, and we do not claim that the model's critique is "miscalibrated" or "weaker" — only that the revised answers are close to the originals yet wrong.

**Why Best-of-3 reaches 1.000.** Best-of-3 reaches 1.000 across all task types, including writing (0.833 → 1.000) and grammar (1.000 → 1.000). The mechanism is selection, not revision: the model's own critique is unreliable in this setting, but majority/verifier-style selection over 3 samples is robust. The C vs A net gain (+0.0625) is small and not significant (p = 1.0), and the C vs B gap (1.000 vs 0.5625) is descriptive, not a tested significance claim.

**Exp 2 caveat.** The identical open-ended and checklist arms (same accuracy, same flips, same CIs, same p-values) indicate a likely implementation bug or a shared code path. We therefore treat Exp 2 as inconclusive rather than as evidence that prompt structure does not matter.

**Exp 3 caveat.** The guard experiment is a ceiling-effect null: with zero-shot at 1.000, the guard never fires (kept-original rate 1.0) and cannot be evaluated.

## 6. Discussion & Limitations

**Main finding.** For this Swedish reasoning model on verifiable Swedish tasks, self-critique + revision is net harmful (−0.375, CI excludes 0), driven by right→wrong flips concentrated in writing and grammar. Best-of-3 selection reaches 1.000 accuracy, but its advantage over zero-shot is not statistically significant and its advantage over self-critique is descriptive only.

**Limitations.**
1. **Small n.** 16 tasks (Exp 1), 11 tasks (Exp 2), 12 tasks (Exp 3). CIs are wide; the C vs B gap is descriptive, not a tested significance claim.
2. **Compute-matching is imperfect.** Conditions A (1 call), B (2 calls), and C (3 calls) differ in generation budget; the comparison is not budget-matched in the strict sense.
3. **Exp 2 pipeline artifact.** Identical open-ended and checklist arms suggest a bug; results are reported as-is and should not be cited as a clean null.
4. **Exp 3 ceiling effect.** The guard is untested because zero-shot was already at ceiling.
5. **Single model, single hardware.** Results are specific to `naiss-se/hemma-inkling-2-mini-v0.7` on a local Mac mini (MLX); generalization to other Swedish or multilingual models is untested.
6. **Task family.** Arithmetic, grammar minimal pairs, and constrained writing are verifiable but narrow; broader reasoning tasks may behave differently.
7. **No direct C vs B paired test** is reported in the summaries; the H3 claim is descriptive.
8. **No calibration or critique-quality analysis.** We do not test whether the model's critique signal is calibrated or whether revision overwrites correct answers for causal reasons; the drift/flip observations are correlational.

**Future work.** (a) Fix the Exp 2 pipeline and re-run; (b) run Exp 3 on tasks where zero-shot is *not* at ceiling; (c) add a direct paired permutation test for C vs B; (d) scale to more tasks and multiple Swedish models; (e) test keep-if-correct guards on tasks with genuine zero-shot errors; (f) add calibration and critique-quality scoring to test the causal story.

## 7. Conclusion

Self-critique + revision is net harmful for this Swedish reasoning model on verifiable Swedish tasks (−0.375, CI excludes 0), driven by right→wrong flips concentrated in writing and grammar. Best-of-3 selection reaches 1.000 accuracy but is not significantly better than zero-shot, and no direct C vs B test is reported. A keep-if-correct guard is untested due to a ceiling effect, and the Exp 2 ablation is inconclusive due to a likely pipeline artifact. We recommend Best-of-N selection as a plausible safer alternative, pending a direct paired test and a non-ceiling guard evaluation.

---

**Figures.** Figure 1 (main results) and Figure 2 (ablation) are referenced as in the draft; no figure data is reported here beyond the JSON summaries.