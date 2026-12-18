1. **Exp 1 n_perturbed vs n_tasks mismatch**: JSON reports `n_tasks=12` but `n_perturbed=11`, while the paper/abstract present sensitivity as n=12 and never explain the one unperturbed task. Fix: report n_perturbed explicitly, state how the unperturbed task enters the sensitivity denominator, or reconcile.

2. **Exp 1 correctness CIs missing**: baseline (0.75), corrupted (0.5833), no-op (0.6667) are reported without CIs, unlike the sensitivity/no-op rates. Fix: add bootstrap CIs (n_boot=2000) for these three metrics.

3. **Exp 3 semantic-velocity means lack CIs/uncertainty**: 0.4614 vs 0.4338 are reported with no CI or paired test; the paper presents them as descriptive but never interprets them. Fix: add CIs or drop them from the results table.

4. **Causal overreach in abstract/Discussion**: "the model is highly sensitive to *which* reasoning path is presented" and "traces are causally load-bearing at the level of the reasoning strategy" are causal claims resting on a single substitution arm with n=12 and a 41.7% same-answer control; the same-answer control itself shifts 41.7% of answers, so the 0.5833 paired difference is partly control noise. Fix: soften to "consistent with" language and report the control-adjusted effect with CI; note that the substitution design confounds answer-content with path-structure.

5. **H1 falsification threshold vs control**: H1 is falsified because sensitivity (16.7%) < 25%, but the no-op control is 25.0% — i.e., sensitivity is *below* the control, meaning the intervention adds no signal beyond paraphrase noise. The paper acknowledges this in Limitations but the abstract/H1 framing still reads as a clean falsification. Fix: state explicitly that H1 is untestable/confounded by control noise, not merely falsified.

6. **Exp 2 baseline correctness (1.0) vs Exp 1 (0.75)**: acknowledged in Limitations (iii) but never reconciled — different task/prompt configurations mean cross-experiment comparisons are weak. Fix: state whether the same 12 tasks/prompts were used and add a per-task overlap check.

7. **No CI for paired difference 0.5833** in Exp 2 (only p=0.0158). Fix: report bootstrap CI for the diff−same paired difference.

8. **Single model, single temperature/effort, single endpoint**: generalization is untested; the "native Swedish" framing is not supported by any comparison to non-native Swedish models. Fix: scope claims to this model and note the absence of cross-model replication.

9. **Embedding model unused**: `naiss-se/sv-embed-saga-v2` is described as part of the evaluation stack but contributes no quantitative results; semantic-velocity means in Exp 3 are unexplained (no definition of "semantic velocity" or which embedding is used). Fix: define the metric or remove it.

10. **Small-sample nulls**: Exp 1 (p=1.0) and Exp 3 (p=1.0) are absence-of-evidence, not evidence of absence; CIs are wide (e.g., [0.0, 0.4167]). Fix: add power/precision framing and avoid "falsified" language for H1/H3.