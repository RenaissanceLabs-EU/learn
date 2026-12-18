1. **No numeric mismatches found** — every figure in the draft (Exp 1: 0.375/[0.125,0.625], seen 0.625/[0.25,1.0], implausible/random 0.25/[0,0.75], diffs 0.125 p=1.0, −0.25 p=0.3905; Exp 2: 0.875/[0.625,1.0], 0.25/[0,0.75], 1.0/[1.0,1.0], p=0.2406/0.0182; Exp 3: 0.0 MC, sims 0.3875/0.6747/0.6901/0.7399 with CIs, diffs −0.2873/−0.3026/+0.0652, p=0.0046/0.006/0.0008, velocity/efficiency/curvature 0.1224/0.2727/0.0943) matches the JSON exactly.

2. **Causal claim unsupported**: "The model's generation pipeline — not the embedding space — is the bottleneck" and "the embedding model encodes the compound form" are inferences, not measurements. The JSON shows compound-vs-ref similarity beats bag-of-parts (p=0.0008), but does not establish that the LLM's generation is the sole cause of the MC failure. Rephrase as correlational/descriptive.

3. **Causal claim unsupported**: "suggesting the model exploits productive suffix semantics" (Exp 2). The data only show novel-productive > chance (p=0.0182) and no separation from ungrammatical controls (p=0.2406); surface-cue exploitation is explicitly acknowledged but the productive-suffix interpretation is speculative. Flag as hypothesis, not finding.

4. **Experiment 3 MC accuracy is confounded by parsing failure**: all 12 items have `chosen: null`, so 0.0 accuracy reflects unparseable outputs, not necessarily wrong answers. The draft reports this but does not separate "model failed to answer" from "model answered wrongly"; the p=0.0008 vs chance is therefore not a clean accuracy result. Report parse-failure rate and re-score with a robust parser or report as "no parseable answers."

5. **Missing CIs/uncertainty for paired diffs**: paired diffs (−0.2873, −0.3026, +0.0652) and Exp 1/2 paired p-values are reported without effect-size CIs; only marginal CIs are given. Add bootstrap CIs for paired differences.

6. **No multiple-comparison correction**: many paired permutation tests (novel vs implausible/random/seen; gen vs bag/shuffled; compound vs bag; novel vs chance) are reported without any correction (e.g., Holm/FDR). With ~8+ tests, p=0.0008 and p=0.0182 should be flagged as nominal.

7. **Small-n controls**: n=4 for implausible/random/ungrammatical/seen conditions; CIs [0,0.75] are wide and the "floor" controls are weak. State power limitations explicitly; do not interpret p=1.0 as evidence of equivalence.

8. **No baseline for semantic velocity/efficiency/curvature**: these are reported as descriptive means with no comparison condition or CI; they are not tied to any decision. Either add a baseline or drop from main results.

9. **Missing reproducibility details**: no seeds, no per-item raw outputs, no prompt text, no exact bootstrap/permutation settings beyond `lab_tools` names, no statement of whether MC options were shuffled/position-randomized in Exp 3 (Exp 1 says so; Exp 3 does not). Add these.

10. **Figures referenced but not verifiable**: `figures/fig1_main_results.png` and `fig2_ablation.png` are cited but not shown; ensure they match the reported numbers before submission.

11. **Abstract/intro overstate falsification**: "the paper is falsified on its primary criteria" is fine, but the affix result is described as "the one positive result" while failing the pre-registered separation criterion; keep the falsification framing consistent and avoid implying the affix result is a clean success.

12. **Fixes**: (a) reframe causal language; (b) report parse-failure rate and re-score Exp 3 MC; (c) add paired-diff CIs and multiple-comparison correction; (d) add per-item tables and seeds; (e) explicitly state n=4 control limitations; (f) verify figures against JSON.