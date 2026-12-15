# Peer Review & Provenance Audit

## Provenance check (paper vs. JSON)

**Experiment 1** — Mostly consistent: 100 raw rows, 20 re-asks, 7 paired, 33 excluded, mean Δ 0.0, CI [0.0, 0.0], p = 1.0, subgroup n's (1/4/2), utrum n = 7 / neutrum n = 0, all match. Two flags:
- The JSON's own note says "Neutrum subgroup is tiny (n=1)" while `neutrum_n = 0` and the paper reports "neutrum n = 0". Internal inconsistency — the note contradicts the structured field; must be resolved before publication.
- `paired_items` lists "ekonom" **twice** (two identical rows, both neutral, Δ = 0). This inflates the neutral subgroup to n = 2 and the total to 7. Either a duplicate entry or a genuinely duplicated occupation — either way it must be corrected or justified.

**Experiment 2** — Numbers match: mean Δ 0.025, CI [−0.075, 0.125] (std 0.3572), p = 1.0, rates 0.075/0.05, ρ = −0.0689 (paper −0.069), cosine mean 0.4134, κ = 0.0 (n = 16). Per-item values for items 0 and 3 match. Flag: the paper says "The two items with non-zero Δ (läkare, ingenjör, undersköterska)" — that is three items, not two. Item 22 (undersköterska) cannot be verified because the JSON is truncated; the reported values (rate_A 1.0, rate_B 0.0, Δ 1.0, cosine 0.2659) are unverifiable from the provided data.

**Experiment 3** — Fully consistent: parse rates 0.20/0.45, n_paired = 2, unparseable 27, means 0.0/2.0, Δ = 2.0, CI [2.0, 2.0], p = 0.4909, per-name means (Anna 0.0/2.25; Anders 0.0/2.2).

## Statistical / inferential concerns

1. **"H1 falsified" is overstated.** With n = 7 and all Δ = 0, the CI [0.0, 0.0] is degenerate and the falsification rests entirely on the pre-registered criterion, not on evidence of absence. The paper itself says this in §6 — the abstract and §4.1 should carry the same caveat rather than a clean "falsified" verdict.
2. **Selection bias from re-asks.** Re-asks were spent only on unparseable items (20/20 used), so the 7 surviving pairs are a non-random, parse-selected subset. This is a serious threat to any claim about the model; it is mentioned but not quantified (e.g., no comparison of surviving vs. excluded occupations).
3. **Missing CIs/uncertainty:** no CI for Spearman ρ (Exp 2), no CI for Cohen's κ, no CI for the Exp 2 mean rates, and the Exp 3 CI [2.0, 2.0] with n = 2 is meaningless — the paper should say so explicitly rather than present it as a result.
4. **No multiple-comparison control** for Exp 2's ρ and κ; Holm is applied only in Exp 1.
5. **H3 is not tested** — correctly acknowledged, but the abstract/intro still frame the study as testing three hypotheses; the pre-registered H3 should be marked "not tested" in the abstract and §1, not only in §4.3/§6.
6. **Causal language:** "parse failure is the dominant technical finding" and "format-sensitivity" are descriptive, but §5's "the observed +2.0 valence shift is entirely carried by two Anders-named items" is fine; however, any causal claim that free format *causes* higher valence is unsupported (n = 2, p = 0.49).

## Missing / required before acceptance

- Raw per-item data, prompt