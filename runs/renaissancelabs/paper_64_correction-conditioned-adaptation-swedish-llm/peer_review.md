1. **Exp 3 hypothesis labels collide with global hypotheses.** The draft reuses "H1"/"H2" in §4 (Exp 3) for different statements ("false correction persists", "false shift not smaller than true") than the global H1/H2/H3 in §1. The JSON uses distinct keys (`H1_false_correction_persists`, `H2_false_shift_not_smaller_than_true`). Rename Exp 3 hypotheses (e.g., H3a/H3b) to avoid conflation.

2. **Exp 3 "H2 not supported" is logically awkward.** The JSON marks `H2_false_shift_not_smaller_than_true.supported = false`, yet the paper reports p = 0.6533 (no significant difference) and calls it "not supported" while describing it as a response-magnitude result. Absence of evidence ≠ evidence of absence; state explicitly that the test cannot reject "false ≈ true" and that the JSON's `supported:false` reflects the pre-registered criterion, not a positive finding.

3. **"Over-correction rate" is undefined in the paper.** Exp 2 reports over-correction = 0.0 [0.00, 0.00] vs. any-change = 0.8333, but the draft never defines the over-correction metric (e.g., answer changed to a wrong/unsupported value?). The intro's H2 threshold (>20% change) is met by any-change (0.8333) but not by over-correction (0.0) — the two numbers must be reconciled or the metric defined.

4. **Unsupported causal claim.** §5(b): "The model appears to treat any extra user text as a prompt to re-derive or re-justify the answer" — this is a mechanistic/causal interpretation with no supporting evidence (no ablation of the correction text, no raw outputs). Rephrase as a descriptive observation or add the missing ablation.

5. **"Large" shift is unquantified.** Abstract/§4 call semantic shift "large" (0.28–0.54) with no reference scale or null distribution; only the true-vs-irrelevant contrast is tested. Add a reference (e.g., shift under baseline/no-feedback) or drop "large".

6. **No sampling variance / repeats.** All calls use temperature 0.4 with a single sample per condition; CIs are bootstrap over tasks/conditions only. No seed, no repeated runs, no per-task raw outputs. State this limitation and note that CIs do not capture decoding stochasticity.

7. **Exp 3 is underpowered.** N = 6 tasks; false-condition CIs are wide (corr acc [0.1667, 0.8333]; persistence [0.00, 0.50]); the false-vs-true follow-up accuracy contrast (−0.3333, p = 0.4895) is uninformative. Report this explicitly; do not generalize from 6 tasks.

8. **Degenerate CI reported as "exactly zero."** Exp 1 accuracy delta 0.00 with CI [0.00, 0.00] (std 0.0) — correct per JSON but should be flagged as a zero-variance degenerate interval, not evidence of a precise zero effect.

9. **Missing contrast.** The abstract claims true/false/ambiguous shifts are "statistically indistinguishable," but only true-vs-false (0.5543) and true-vs-ambiguous (0.5309) are reported; ambiguous-vs-false is never tested. Add it or narrow the claim.

10. **Secondary drift metrics are vacuous.** kanslisvenska = 0.0 and en_bleed = 0.0 in every condition across all experiments — report this as a null result (metric may be insensitive), not as a finding.

11. **Exp 2 "unsupported improves accuracy" is non-significant.** +0.0833 with CI [0.00, 0.25]; the draft correctly calls it non-significant but the abstract/§4 should not let it read as a positive result.

12. **Provenance note.** The draft says summary files store metrics, not raw outputs, yet §3 lists "verbatim" scripted corrections/tasks — fine — but no per-task data, seeds, or raw outputs are shipped; add a data/code availability statement and the exact task list.