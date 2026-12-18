1. **Internal inconsistency in Exp 1 long-distance mean.** JSON reports `long_distance_mean = 0.3889` for the paired long set {W4, W5, A4, A5}, but those prompts have accuracies 0.0, 0.0, 0.0, 0.3333 (per-prompt mean = 0.0833; per-call mean = 1/12 ≈ 0.0833). 0.3889 is not derivable from the reported per-prompt values. Fix: recompute or correct the JSON/paper.

2. **Misstated Spearman threshold.** §5 says ρ = −0.345 is "below the |ρ| < 0.2 null threshold." |−0.345| = 0.345, which is *above* 0.2. Fix: state that ρ is moderate/non-trivial but the paired permutation test is non-significant (p = 0.1256), not that it is below threshold.

3. **Exp 1 per-prompt/bin arithmetic is otherwise consistent** (overall 0.6667; bins 1.0 / 0.4167 / 0.5833; family means 0.6667) — verified against JSON; no change needed, but the long-set mean in item 1 must be resolved before publication.

4. **Exp 2 numbers match JSON exactly** (holiday n=18, acc 0.0, within-1 0.1667 [0.0, 0.3333], fabrication 0.0; ordinary n=6, acc 0.0, within-1 0.0; diff 0.0, p = 1.0, n_pairs = 3, h2_falsified = true). However, the paper says "falsifying the holiday-specific-deficit hypothesis" — this is a strong causal/hypothesis-level claim from a single paired comparison with n_pairs = 3; soften to "does not support a holiday-specific deficit" and note the small pair count.

5. **Exp 3 numbers match JSON** (direct 1.0 [1.0,1.0], anchored 0.75 [0.5,1.0], diff −0.25, p = 0.2429, n_pairs = 12, overall 0.875, per-holiday values). Missing: a CI for overall accuracy 0.875 and for per-holiday accuracies (n=4 each); add CIs or mark as descriptive.

6. **Missing confidence intervals / uncertainty elsewhere.** Exp 1 per-prompt accuracies (n=3 each) are reported without CIs; Exp 2 per-reference accuracies (n=6 each) lack CIs; Exp 3 per-holiday accuracies lack CIs. Add bootstrap CIs or explicitly label as point estimates.

7. **Unsupported causal/mechanistic claims.** §5/§6 attribute the Exp 2 vs Exp 3 holiday contrast to "task/query context" and "phrasing and task context appear to matter more" — this is an interpretive claim not directly tested by the summaries (no cross-experiment paired test). Rephrase as a hypothesis, not a finding.

8. **Phrasing-sensitivity criterion unverifiable.** The paper notes the >20% paraphrase-disagreement criterion cannot be verified because no paraphrase-disagreement rate is reported; keep this as an explicit limitation (already done) but do not imply the 0.25 gap confirms phrasing sensitivity — it is non-significant (p = 0.2429).

9. **Scope/model mismatch is handled honestly** (only `hemma-inkling-2-mini-v0.7` evaluated; `naiss-se/sv-embed-saga-v2` excluded). Keep this, but remove any implication that the embedding model is part of the temporal-grounding evaluation; it is contextual only.

10. **Small-sample caveats understated.** n = 36/24/24 calls with 3 reps per prompt; several CIs are degenerate ([1.0,1.0], [0.0,0.0]). Add a limitations sentence quantifying effective sample sizes and noting that degenerate CIs reflect zero variance, not proof of perfection.

11. **Figures are placeholders.** Figures 1 and 2 are referenced but no image data is provided; either supply the figures or remove the references and captions.

12. **Reproducibility gap.** The draft cites `results/exp_0{1,2,3}_summary.json` but does not state the exact prompt templates, anchor dates, or holiday list beyond the three hardcoded 2025 holidays; Experiment 3 per-holiday names (Nyårsdagen, Svenska flaggans dag, Midsommarafton, Alla helgons dag, Lucia, Juldagen) are not reconciled with the hardcoded holiday list in §3. Provide the full prompt/holiday manifest.