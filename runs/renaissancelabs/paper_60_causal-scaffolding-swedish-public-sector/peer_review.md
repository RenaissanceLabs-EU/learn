1. **Exp 1 numbers check out** (accuracy 0.6000 [0.3333, 0.8667], per-type accuracies, confusion matrix, abstention 3→9, confidence 0.7487 [0.6487, 0.8200], familiarity 0.5833 vs 0.6667, diff −0.0833 p=1.0000, text/semantic-flow metrics, latency 9.6811 s) — all match `exp_01_summary.json`. No numeric mismatch found.

2. **Exp 2 numbers check out** (Q-obs 0.6667, Q-do 0.8333, Q-cf 0.5833; p=0.6299/1.0000; cosine 0.7719; Spearman 0.1829; latency 12.132 s; 13,408 tokens) — all match `exp_02_summary.json`. However, the mean cosine 0.7719 and Spearman 0.1829 are reported **without CIs or p-values**; add a bootstrap CI for cosine and a permutation/bootstrap CI for Spearman before leaning on the fluency-decoupling claim.

3. **Exp 3 numbers check out** (obs_cue 0.3333, int_cue 0.0000, neutral 0.4167; diffs 0.3333/−0.0833/−0.4167 with p=0.1246/1.0000/0.0638; per-gold observation 0.0000 across cues; confounder 0.6667/0.0000/0.8333; degenerate text metrics) — all match `exp_03_summary.json`. Paired differences have **no CIs**, only permutation p-values; report CIs or note their absence.

4. **Unsupported causal framing:** "The cue ablation is the strongest causal-scaffolding signal" and "int_cue collapses to intervention-like behavior" are interpretive. The data support a cue-conditioned prediction-shift observation, not a causal mechanism; soften to "cue-conditioned prediction shift" and avoid claiming the model has an internal causal scaffold.

5. **H2 remains untestable** — the draft correctly says so, but the abstract/intro still list H2 as a hypothesis; keep it explicitly marked "not tested" throughout and do not imply confounding-strength gradients from the 5/5/5 design.

6. **Missing arms:** no register/myndighets-style or English-translation arms, no Exp 4/5 summaries, no raw outputs/seeds — the draft is honest about this, but the abstract and H3 should not be read as testing register/language robustness; keep the "not tested" caveat prominent.

7. **Small-sample caveats:** Exp 1 n=15 (per-type n=3) yields degenerate CIs (observation [0,0], counterfactual [1,1]); Exp 3 n=12/36 with degenerate text metrics (words 1.0000, LIX 101.0000, sem_velocity 0.0000). State that Exp 3 text/semantic metrics reflect terse/single-token outputs and are not prose-fluency evidence.

8. **Figures referenced but not provided** (`figures/fig1_main_results.png`, `figures/fig2_ablation.png`) — either include them or remove the references; do not cite them as evidence.

9. **Fixes:** add bootstrap CIs for Exp 2 cosine/Spearman and Exp 3 paired diffs; add per-confounding-strength accuracy (or explicitly drop H2); add a raw-output appendix or state reproducibility limits; revise the "causal-scaffolding signal" wording to descriptive cue-sensitivity language.