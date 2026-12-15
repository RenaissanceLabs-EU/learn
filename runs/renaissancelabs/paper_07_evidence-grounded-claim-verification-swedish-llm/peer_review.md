# Peer Review & Provenance Audit

## Provenance check (numbers vs. JSON)

**Verified accurate:** Exp. 1 Swedish/English AUROC/AUPRC (0.9418/0.9458/0.7897; 0.9447/0.9149/0.8374; EN all 1.0000), similarity distributions and CIs (SV sup 0.7185 [0.6745,0.7604]; SV unsup 0.4220 [0.3521,0.4917]; EN sup 0.8731 [0.8373,0.8952]; EN unsup 0.3752 [0.3419,0.4179]), bootstrap CI for sim−F1 (mean 0.0014, [−0.0655, 0.0733], n_boot=2000), p=0.0002 (both arms, all/SV), judge agreement 1.000/κ=1.000 (n=10). Exp. 2: same-evidence AUROC 0.9152/0.9167, AUPRC 0.8979/0.9627, cross-evidence 0.9152/0.9444, cross AUPRC 0.8759/0.9798, overconfidence 0.9433/0.8625 (supported 0.9864/0.9889), rates 15/26 vs 4/13. Exp. 3: rates 0.825 both, AUROC 0.6710/0.6926, factual-only 0.6710/0.6774, n_meta 0/2, conf means, sim distributions/CIs, permutation p 0.36473/0.71986.

**Unverifiable / not in JSON (truncated):** Exp. 2 similarity distributions (SV sup 0.7803 [0.7317,0.8203] n=11; SV unsup 0.4128 [0.3043,0.5308] n=15; EN sup 0.8770 [0.8565,0.8978] n=9; EN unsup 0.6205 [0.4204,0.8073] n=4); p=1.0 (AUROC gap), p=0.018 (rate difference), p=0.4909 (overconfidence); EN per-task NaN claims (task 9 zero claims; tasks