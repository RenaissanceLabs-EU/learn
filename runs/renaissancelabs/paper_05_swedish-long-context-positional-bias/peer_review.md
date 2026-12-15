# Peer Review & Provenance Audit

## Provenance / internal consistency

1. **Exp 2 per-language-position claim is contradicted by the JSON.** The draft states (§4.2) that "per-language-position accuracy is 1.0 at all 8 positions … for all three languages." But the JSON's `task_means.back = [0.0,0.0,0.0,0.0,0.0]` and `h2_language_comparisons.sv_vs_back.back_mean = 0.0` imply back-translated per-position accuracy is 0.0, not 1.0. The truncated JSON does not show the back per-position block, so this cannot be verified — it must be corrected or the back per-position block supplied.
2. **Exp 2 headline reporting is self-contradictory.** §4.2 reports "back 1.0 (n = 50