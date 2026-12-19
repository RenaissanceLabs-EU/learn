1. **Source-repo audit inconsistency (exp_01 vs exp_02):** exp_01 reports `birgermoell/Italian_Parkinsons_Voice_and_Speech` at score 76.35 / grade C, while exp_02 `repo_audits` lists the same repo at score 0.0 / grade F / verdict "error". The draft's "one audio-only repo scored 76.35/C" is only supported by exp_01; the publish-time audit contradicts it. Fix: reconcile the two receipts or report both explicitly.

2. **Category naming mismatch:** exp_01 uses `cultural_facts` (n=3) while exp_02 `per_category_canonical_pass`/`per_category_degenerate_rate` use `cultural_fact` (singular). Cosmetic, but the per-category tables cannot be joined without a mapping; fix the schema/labels.

3. **Ablation coverage not disclosed:** exp_03 runs only n_tasks=12 (not 16) across canonical/free_text for both models (48 total calls). The draft never states this; the 16-task claim and the 12-task ablation are conflated. Fix: state "12 of 16 tasks" and report which 4 were excluded.

4. **exp_01 vs exp_02 model pass-rate discrepancy is acknowledged but under-explained:** exp_01 gives 0.9375 (CI [0.8125,1.0]) for both models; exp_02 gives 0.625 (CI [0.375,0.875]) and 0.875 (CI [0.6875,1.0]). The draft calls this "condition-dependent" but never identifies the condition (prompting, normalization, or re-run). Fix: name the differing condition and add a paired comparison or note that the two runs are not directly comparable.

5. **Missing CIs / uncertainty for headline publish number:** publish score 97.05 (grade A, ready) is reported with no CI, no n, and no breakdown of what the 97.05 aggregates. The local `audit_dataset_quality` returned score=null (grade A), so the operative gate number rests on a single unaudited receipt. Fix: report the publish receipt's component scores or state that no CI is available.

6. **No limitations section / no negative-result detail for exp_03:** exp_03 shows free_text accuracy 0.9167 (CI [0.75,1.0]) for gemma vs 1.0 for inkling, paired diff −0.0833 (CI [−0.25,0.0], p=1.0) — a non-significant, near-zero effect. The draft does not discuss this ablation at all; either report it or remove the ablation from the pipeline description.

7. **Causal/interpretive overreach:** "the tasks are verifiable, not trivial" is an inference from two black-box probes at one checkpoint; it is not a causal claim about training value. Rephrase as "pass rates <100% under two probes," and note that two probes cannot establish difficulty across model families.

8. **H2 falsification wording:** the draft says H2's loose-verifier half is falsified (loose degenerate 0.0, not ≥20%) — consistent with exp_02 (loose_n=6, mean 0.0, p=1.0), but the strict half (n=10, 0.0) is also falsified if H2 predicted ≥20% for both; state exactly which half was falsified.

9. **Missing per-category model difficulty in exp_02:** exp_01 gives per-category accuracy (gemma cultural_facts 0.6667; inkling code 0.6667) but exp_02 reports only overall means; the "not trivial" claim rests on aggregate rates. Fix: include per-category pass rates in the normalized set.

10. **No CI for survival/oracle claims beyond degenerate point estimates:** survival 1.0 (CI [1.0,1.0]) and canonical pass 1.0 (CI [1.0,1.0]) are degenerate intervals (std 0.0) — fine, but the paper should note that a zero-width CI reflects n=16 with no failures, not proof of 100% reliability; add a small-sample caveat.