# Peer Review & Provenance Audit

## Provenance / Number Check (draft vs. JSON)

All headline numbers match the raw JSON: Exp 1 (SV 1.000 [1.000,1.000], EN 0.875 [0.6875,1.000], gap −0.125 [−0.3125,0.000], p=0.5015, χ²=4.000, p=0.1353, counts 0/2/0); Exp 2 (A/B 1.000 [1.000,1.000], p=1.0, McNemar b=0/c=0, p=1.0); Exp 3 (0.750/0.750/0.8333/0.750 with matching CIs and stds, all permutation p=1.0, per-problem table matches). Total calls 32+32+48=112 ✓. No fabricated figures detected.

## Critical Issues

1. **Abstract contradicts the body on H3.** Abstract: "All three hypotheses are not supported by the data." Intro/Discussion correctly state H3 is *untested* (no JSON-format condition exists). "Not supported" ≠ "untested." Fix the abstract to say H1/H2 falsified, H3 untested.

2. **Unsupported causal claim in Exp 3.** The paper states "The two English errors from Experiment 1 are not prompt-sensitive in this sample." But Exp 3 uses 6 *different* problems (problem 4 is 0.0 everywhere; Exp 1's failing problems 4 and 6 are not the same items). This is a category error — Exp 3 cannot speak to Exp 1's errors. Rephrase to: "prompt format shows no effect on accuracy in this sample," and drop the Exp 1 linkage.

3. **"Falsified" overstates null results.** H1/H2 are *not rejected*, not proven false. With 2 errors total and df=2, χ² has near-zero power; the SV CI is degenerate ([1.000,1.000]). Use "not supported / no evidence for" language throughout.

4. **H2 framing.** "Swedish is, if anything, more accurate" — the gap CI includes 0 and p=0.5015; do not claim Swedish superiority, only absence of evidence for an EN advantage.

5. **H1 falsification is weak.** Zero conversion errors vs. two arithmetic errors is consistent with "no conversion failures," not with "conversion ≈ arithmetic in propensity." The χ² test on 2 total errors is uninformative; report this explicitly.

## Missing / Weak

- No seeds, temperature variance, or per-sample variance reporting (temperature 0.7, 2 samples/task).
- No CIs for per-problem accuracies in Exp 3 or per-task in Exp 2; degenerate CIs ([1.000,1.000]) should be flagged as uninformative, not as evidence of perfection.
- No power analysis; no statement of what effect size would be detectable.
- `is_conversion: false` for all problems (including "unit conversion" category) is flagged but not resolved — the conversion-step localization is effectively untested; this should be a headline limitation.
- No embedding-based analysis despite `sv-embed-saga-v2` in the stack; at minimum state why it is excluded.
- Figures (fig1/fig2) are referenced but not verifiable from the JSON.

## Suggested Improvements

- Add a JSON-format condition (or explicitly scope H3 out of the paper).
- Re-run Exp 3 on the *same* problems as Exp 1's failures, or drop the Exp 1 linkage.
- Report exact-answer tolerance, parsing rules, and