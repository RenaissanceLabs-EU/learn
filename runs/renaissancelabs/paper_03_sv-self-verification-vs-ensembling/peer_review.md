# Peer Review & Provenance Audit

## Provenance check (paper vs. JSON)

All headline numbers trace to the JSON: Exp 1 accuracies (A 0.9375 [0.8125,1.0]; B 0.5625 [0.3125,0.8125]; C 1.0), net gains (−0.375 [−0.625,−0.125]; +0.0625 [0.0,0.1875]), flip matrices (B: 0/6/9/1; C: 1/0/15/0), McNemar 0.03125 / permutation 0.03379, by-type accuracies, drift (cosine 0.8764 [0.7546,0.9753]; velocity 0.1082; curvature 0.1991; efficiency 0.1261). Exp 2: zero-shot 0.5455; both arms 0.3636, net −0.1818, CI [−0.4545,0.0], McNemar 0.5, permutation 0.4961, checklist cosine 0.8496, 33 calls. Exp 3: all arms 1.0, net 0.0, guard kept-original 1.0, drift values, 48 calls. Task/call sums (16+11+12 tasks; 80+33+48 calls) are consistent.

Minor discrepancies / notes:
- Exp 2 reports net_gain = −0.1818 but net_gain_ci.mean = −0.17686 — the CI mean does not equal the point estimate; worth a footnote or recomputation.
- Exp 3 guard cosine 0.9999999900658926 is effectively 1.0 (likely identical text); fine, but the guard's "cosine" is uninformative.
- Exp 2 per-type accuracy for both arms is identical (arithmetic 0.0, grammar 1.0, writing 0.0) — consistent with the flagged pipeline artifact, but the paper should state whether the two arms were actually run separately.

## Unsupported causal claims

- "Self-critique is net harmful" is supported (paired test, CI excludes 0). But the causal story — "critique is miscalibrated and over-edits correct answers," "sycophantic regression," "the model's critique signal is weaker" — is interpretive, not tested. No calibration analysis, no critique-quality scoring, no ablation of critique content. Reframe as correlational ("revised answers are close to originals yet wrong").
- "Best-of-3 wins" / "selection is robust" is descriptive only; no direct C vs B paired test is reported (acknowledged, but the abstract/intro still lean on it). H3 is only partially supported — do not present Best-of-N as established superior.