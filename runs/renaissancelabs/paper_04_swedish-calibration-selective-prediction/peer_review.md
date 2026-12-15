# Peer Review & Provenance Audit

## Provenance check (numbers vs. JSON)

All headline figures trace to the summaries; no invented values found. Verified: Exp 1 (mean diff 0.00359, median 0.01283, CI [−0.01653, 0.01519], p=0.8923, 2000/10000, 24/36 calls); Exp 2 (SV acc 0.875 [0.708,1.000], ECE 0.0119 n=21, Brier 0.00069, conf 98.81, 3 failures; EN acc 0.9167 [0.792,1.000], ECE 0.0155 n=22, Brier 0.00081, conf 98.45, 2 failures; paired diff −0.0417 [−0.125,0.000], p=1.0); Exp 3 (all four conditions, paired diffs ±0.0833, p=1.0, 4/24→6/24 failures). Derived quantities (11.31 vs 6.79 confidence-minus-accuracy gap) are correctly labeled as derived and arithmetically correct.

## Issues to flag

1. **Internal inconsistency in Exp 3 mean-confidence diffs (must fix).** The table shows SV mean confidence 97.40 → 97.56 (Δ ≈ +0.16) and EN 97.60 → 99.22 (Δ ≈ +1.62), but the paired-comparison block reports SV Δ = **−0.111** and EN Δ = **+0.222**. These cannot both be right; the paired per-item diffs evidently differ from the difference of condition means, and the paper does not explain this. Either report the paired diffs with a clear definition or reconcile.

2. **Accuracy denominators ambiguous.** Exp 2: SV accuracy 0.875 (n=24, 3 parse failures, ece_n=21) — is accuracy over all 24 or over 21 parsed? 0.875×24 = 21.0 (all-items) vs 0.875×21 =