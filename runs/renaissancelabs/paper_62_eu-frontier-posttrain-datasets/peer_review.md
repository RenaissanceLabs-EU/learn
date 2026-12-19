1. **Figure 2 caption is truncated mid-sentence** ("baseline 92.14 vs.") — must be completed or removed before submission; also neither figure is verifiable against the JSON receipts (no figure-level data check possible).

2. **H1/H3 untested but partially implied as results**: the abstract correctly flags the gated-audit crash, but §4.3 still reports "quality_gain_delta = −92.14" prominently; it must be labeled strictly as a tooling artifact (it is, in text) — fix the figure/caption so the −92.14 is never visually presented as a measured regression.

3. **Position-swap ablation is degenerate and must not be cited as evidence**: consistency 0.0 with n_judged_both_sides = 0 and flip rate 1.0 is uninformative (no both-side judgments exist). The "12/12 chosen preferred" (exp_02) is un-swapped and should be explicitly labeled as biased/unreliable — the paper does say this, but the abstract's "three honest negative results" framing should be repeated in the conclusion, not just §4.3.

4. **Missing critical-flag reporting for exp_02/exp_03**: "zero critical flags" is only verified for exp_01 (critical_flags_total = 0). The gated JSONL (318 rows / 12 rows) has no critical-flag receipt; do not claim zero critical flags for the v0.1 set.

5. **Per-org means with n=1 have null CIs** (BramVanroy, haoranxu, lmarena-ai, LiquidAI, RyokoAI, facebook, tahmedge, CohereLabsCommunity, openeurollm, Archangel-system) — the per-org table presents these as point estimates without uncertainty; add a footnote or drop the CI column for n=1 orgs.

6. **Paired permutation p = 1.0 (exp_01) and p = 1.0 (openeurollm vs baseline, exp_02)** are uninformative/suspicious — p=1.0 means the observed statistic is at the extreme of the null; verify the permutation implementation and report the observed statistic, not just p.

7. **Two different baseline means are used without explicit reconciliation**: exp_01 mean 45.7856 (n=16) vs exp_02 baseline 55.533 (n=10). State clearly that exp_02's baseline is the 10-candidate subset, not the 16-candidate pool, to avoid conflation.

8. **Grade-A target (≥85/100) is not operationalizable** — the paper admits no numeric grade_score exists in receipts; remove the ≥85 target from the publish gate description or replace it with the grade-letter rule (A/B ⇒ ready) consistently across §3, §4, and H3.

9. **H3 retention claim**: 33.5% (318/950) is below the 80% target — this is stated, but the paper never quantifies language/domain diversity of the gated set (no per-language breakdown of the 318 rows), so the "no language >60%" sub-condition is unverifiable; add the per-language distribution or mark H3 fully untested.

10. **Missing limitations section**: no statement on small n (16 candidates, 12 gated pairs, 4-candidate ablation), single-judge (`hemma-inkling-2-mini-v0.7`) bias, unrecorded LLM-call count for exp_02, and the absence of any published artifact. Add an explicit limitations paragraph and a concrete fix list (fix `dataset_quality.py` `KeyError: 'posttrain'`, re-run gated audit, produce both-side judge judgments, execute publish gate).

11. **Minor**: abstract says "top-6 candidates (all ≥80.17)" — verified correct (80.17 is the min). Top-10 table verdicts match JSON (tahmedge verdict null). No numeric mismatches found between the draft and the three JSON summaries; all reported means/CIs/p-values check out.