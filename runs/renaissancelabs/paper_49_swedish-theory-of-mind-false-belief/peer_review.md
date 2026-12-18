1. Experiment 3 causal/format claim is unsupported: the draft repeatedly asserts the 0.000 accuracy is "more consistent with response-format/parsing or instruction-following failure" (Abstract, §4, §5, §6), but no raw outputs, parse-failure counts, or error examples are provided anywhere in the JSON or draft. This is a speculative causal attribution; either show raw responses/parse logs or downgrade to "consistent with a suite-level failure, cause unverified."

2. Experiment 3 has no chance level in the JSON (unlike Exp 1/2, which report chance 0.50). The draft itself notes this (§6) but still reports "0.000 accuracy" as a headline result without a chance baseline; add a chance estimate or explicitly state the suite is uninterpretable.

3. Experiment 2 depth accuracies (1st/2nd/counterfactual, n=4 each) have no confidence intervals in the JSON, yet the draft presents them as clean 1.000 results; with n=4, CIs are wide and the "no degradation" claim is weak. Report CIs or state they are unavailable.

4. H3's predicted mechanism ("low per-vignette prediction consistency and instability correlated with semantic drift") is untestable as reported: no per-vignette consistency metric and no embedding/cosine-drift data exist in the JSON. The draft correctly disclaims embedding claims, but H3 still frames this as a hypothesis; either remove the semantic-drift component or mark it as untested.

5. Ceiling/floor effects are under-discussed: Exp 1 and Exp 2 have zero errors, so all CIs collapse to [1.000, 1.000] and all permutation p-values are 1.000 by construction; the draft acknowledges this but should explicitly state that "no degradation detected" is not evidence of no degradation (absence of evidence), and that H1/H2 are untestable rather than refuted.

6. Minor consistency check: paper says Experiment 3 has "32 items: 16 vardaglig and 16 formal; 8 each for belief, desire, intention, and false belief" — this is internally consistent (4 types × 8 = 32), but the JSON does not show the register×type cross-tab, so the claim that each register contains 8 of each type cannot be verified from the provided data.

7. No external-model comparison and no raw per-item outputs are provided; conclusions are limited to a single black-box subject. The draft states this, but the abstract's "ceiling-level performance" framing overstates generalizability — recommend softening to "on these suites."

8. Reproducibility: the draft cites `results/exp_0X_summary.json` and figures, but no raw response files, seeds, or exact prompts are referenced; add the raw-output paths or state they are unavailable.

No numeric mismatches were found between the draft and the three JSON summaries; all reported accuracies, CIs, p-values, ECE, latency, token counts, and error counts match verbatim.