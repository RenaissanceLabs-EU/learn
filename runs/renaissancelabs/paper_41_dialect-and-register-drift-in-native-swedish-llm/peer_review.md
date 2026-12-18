1. **H1 interpretation is internally inconsistent.** The JSON `h1_verdict` reports `rejected_h1: false` for all three dialect conditions, yet the paper states the dialect-accuracy-gap hypothesis is "falsified/not supported." Under the paper's own falsification rule (difference ≤5 pp with CI including 0), H1 is falsified — but the summary field says `rejected_h1: false`. The paper should reconcile these (e.g., report `rejected_h1` as the summary's verdict and state the falsification logic explicitly) rather than assert both.

2. **Exp 2 semantic-flow CI ranges are slightly misstated.** Paper says sem_velocity CI [0.0, 0.1475] and sem_efficiency CI [0.0, 0.3942]; the JSON gives 0.1472 (standard/skaenska/informal) and 0.3926 (standard/skaenska/informal), with only Göteborgska at 0.1475/0.3942. Use per-register values or the correct range.

3. **"Answer-register condition changes output geometry/consistency" is overstated.** The JSON verdict says this, but the paired permutation tests for answer condition are p = 1.0 (Göteborgska and Skånskan), and no CI or p-value is reported for the Lix/consistency differences (e.g., Lix 38.5 vs 51.125). The large Lix gap is untested; report it as descriptive, not as a significant effect.

4. **H3 drift component is unmeasured.** The paper claims H3 is falsified/not supported, but the JSON contains only abstention rates (all 0.0); no register-drift or tone-collapse rate is reported anywhere. Either add the drift metric or narrow the claim to abstention only.

5. **Missing CIs/uncertainty for text-level metrics.** Exp 1 text metrics (Lix, words) and Exp 3 Lix/words are reported as bare means with no CIs or tests; Exp 3 consistency has a CI but Lix/words do not. Add bootstrap CIs or state that these are descriptive.

6. **Figures unverifiable.** `figures/fig1_main_results.png` and `figures/fig2_ablation.png` are referenced but not provided; do not claim they are "exactly those in the three summary files" without the files.

7. **Minor:** Paper says Exp 2 sem_curvature CI [0.0, 0.2513] — Göteborgska is 0.2491; use per-register values. Also confirm the "48 calls" Exp 1/2 arithmetic (12×4=48) and Exp 3 (8×5=40) are stated consistently — they are, but the paper should note the 5-condition design explicitly.

8. **Causal language:** "register control ... is the more sensitive lever" and "answer-register condition changes ... consistency" imply causal/register-control effects; the design is observational and the permutation tests are null. Rephrase as descriptive associations.

9. **Limitations are present but thin:** add explicit note that Exp 1 accuracy is near ceiling (0.9167) and that the small n (12/8) limits power; the paper does mention this — strengthen by noting the geometric effect (p=0.0008) is also based on n=12 and should not be over-interpreted.