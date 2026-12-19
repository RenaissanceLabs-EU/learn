1. **Abstract/§4.2 self-rating range mismatch.** The draft claims "mean self-rating 0.25–0.42", but Exp 2 per-round self-ratings are 0.1667, 0.1667, 0.4167, 0.3333, 0.25 (range 0.1667–0.4167). Fix: report 0.17–0.42 (or the actual per-round values).

2. **Exp 3 fine_drift/coarse_drift for `no_anchor` are entirely absent** (NaN, n=0) while `with_anchor` reports fine_drift 1.1111 [0.0, 2.2222] and coarse_drift 0.0 [0.0, 0.0]. The draft correctly flags this, but the table presents `with_anchor` values as if comparable; fix by marking no_anchor cells as missing (not zero) and stating that no paired comparison exists (n=0, p=NaN).

3. **No inferential support for Exp 3 text-metric differences.** Words 13.963 vs. 14.2593, LIX 43.8411 vs. 43.6522, TTR 0.9572 vs. 0.9501, etc. are untested (no CIs/tests in the summary). The draft says this, but the table still visually implies a comparison; fix by removing the side-by-side framing or adding explicit "untested" labels.

4. **Missing CIs/uncertainty for Exp 2 per-round and per-register statistics.** Per-round drift/cos/self (e.g., round 5: 0.0646 / 0.9354 / 0.25) and per-register round-5 values (myndighet 0.0689/0.0; journalistic 0.0496/0.25; informal 0.0753/0.5) are reported without CIs or n-based uncertainty; n=4 per register is small. Fix: add bootstrap CIs or state n and that no uncertainty is reported.

5. **Causal language in the title/intro ("blindness", "degrades") vs. null evidence.** H1 is falsified and H2's ρ CI includes 0; the headline "model's blindness" is an interpretation, not a measured fact. Fix: soften to "weak, statistically inconclusive correlation with systematic under-rating" and keep the causal claim (instruction effect) explicitly untested.

6. **Single-model, single-embedding, single-environment limitation understated.** All numbers come from one generator (`hemma-gemma-4-12b-v0.8-flow`) and one embedder (`sv-embed-saga-v2`); the planned robustness model `hemma-inkling-2-mini-v0.7` was never run (draft acknowledges). n=12 passages / 60 items is small; chain-to-chain variability (~0.02 drift) is comparable to the signal. Fix: add an explicit limitations paragraph quantifying this and noting results are not generalizable across models/embedders.

7. **Figures unverifiable.** Figure 1 and Figure 2 are referenced but no image files/data are provided; captions claim "as specified". Fix: either attach the figures or remove the figure references and captions.

8. **Exp 1 per-register slope CI for informal is [0.0, 0.0013]** — lower bound exactly 0.0; confirm this is a bootstrap CI floor and not a truncated/degenerate interval, and state the bootstrap method. Also note the journalistic slope (0.0043, CI [0.0014, 0.0071]) is the only register with CI excluding 0 — the draft says this correctly; keep it prominent.

9. **Human-annotation null is handled honestly** (spearman_self_vs_human: null, cohens_kappa: null, status not_available) — do not add any human-anchored number; keep as null and state that H2's human-judgment arm is untested.

10. **Exp 2 vs. Exp 1 chain discrepancy is noted but not fully explained.** Exp 2 fresh chains show round-5 drift 0.0646 vs. Exp 1's 0.0438; the draft attributes this to chain-to-chain variability (~0.02). Fix: add a sentence quantifying this as the dominant source of uncertainty and noting that Exp 1 and Exp 2 are not directly comparable.