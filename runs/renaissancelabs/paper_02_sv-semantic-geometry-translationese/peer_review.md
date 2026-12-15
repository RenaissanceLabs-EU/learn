# Peer Review & Provenance Audit

## Provenance / numeric checks (against provided JSON)

**Verified consistent:** Exp 1 per-condition means/CIs (A/B/C velocity, curvature, efficiency, lix, ttr, burstiness, diacritics, en_bleed = 0.0); Exp 1 listed comparisons (A_vs_C lix Δ −2.885, p_raw 0.01349, p_holm 0.32376; B_vs_C burstiness +3.158, p_raw 0.01399, p_holm 0.32376); Exp 2 (12/12, p=0.000244, consistency 1.000/p=0.015625, strata 1.000 n=6 each; A_vs_C 0.500/p=0.61279; dist means 0.3519/0.3987/0.3701, p=0.04598/0.24588; all Spearman ρ/p values); Exp 3 A-condition stats and B_ablated velocity/curvature/efficiency/lix/ttr means and CIs.

**Unverifiable / truncated:** Exp 2 B-condition means (0.4321 velocity, 0.2669 efficiency) and Exp 3 B_ablated burstiness (2.6990, CI 1.7220–3.7157) and all Exp 3 Δ/p values are cut off in the provided JSON — do not cite as confirmed until the full JSON is attached.

## Errors / inconsistencies

1. **H3 statement is internally contradictory.** Abstract/§4.2 say the largest |ρ| is 0.4205 and that it is "below the 0.3 threshold in absolute terms." 0.4205 > 0.3. Either the threshold or the claim is wrong; as written it misstates the pre-registered H3 test.
2. **Exp 2 preference-rate CI is degenerate** (1.000, CI 1.000–1.000). A 12/12 one-sided binomial has a non-trivial lower bound (~0.75); report a proper Clopper–Pearson/Wilson interval.
3. **Exp 3 repeated p = 0.02759** for three different metrics (efficiency, ttr, burstiness) is suspicious — likely a copy-paste or a shared permutation seed; verify per-metric p-values.
4. **Exp 3 B condition is all-zero** (words, sentences, everything). This is a generation/pipeline failure, not a "finding." It must be excluded from inference and reported as a failure mode with the failure rate, not folded into "artifacts."
5. **Pseudoreplication:** Exp 2 uses 12 orders from 6 topics; Spearman n=12 treats orders as independent. Report topic-level aggregation or a cluster-robust/bootstrap CI.

## Unsupported causal claims

- "Surface features drive blind naturalness judgments" is a causal-ish claim not tested causally. The only intervention (B_ablated) is confounded by length (51.7 vs 97.3 words) and by the B-failure. Reframe as correlational/descriptive; add a length-matched ablation or explicit limitation.
- "Translationese signature" (H1) is not confirmed; the paper correctly says so, but the abstract still leans on "translationese" framing — tighten wording.

## Missing / weak

- No CIs for Exp 3 Δs; no Holm correction for Exp 3 or Exp 2 comparisons; no seeds/prompts/decoding configs for the ablation; no raw-data/code availability statement; no power analysis (n=6–8 topics, 12 orders is underpowered); no discussion of the degenerate en_bleed=0.0 in Exp 1 (H1's bleed prediction untestable).

## Concrete improvements

1. Fix the H3 ρ/threshold sentence; report proper binomial CIs for preference rates.
2. Re-run/exclude Exp 3 B; add length-matched B_ablated