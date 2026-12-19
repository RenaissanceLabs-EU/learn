1. Exp. 1 paired comparison: the paper reports a permutation test only for tool-choice accuracy (diff 0.000, p = 1.000), yet §4.1/§5 draw a causal-ish conclusion that the English-name condition is "better on cosine and schema validity." No paired test/CI is reported for cosine or schema-valid A vs B (0.1458 vs 0.4010; 0.0625 vs 0.125). Fix: report paired permutation tests or CIs for those metrics, or soften the claim to descriptive.

2. Exp. 2 per-failure-type rates (http_500 0.500, missing_argument 0.500, stale_data 0.1429) are reported without any CIs or n-based uncertainty; n=2 for http_500/empty_payload/partial_payload makes 0.500/0.000 unstable. Fix: add bootstrap CIs per failure type or flag as descriptive.

3. H2 wording mismatch: the paper defines H2 as "≤15% of trials produce unsupported 'success-looking' outputs," but the JSON verdict is `H2_fabrication_le_15pct: true` (fabrication rate), while unsupported-claim rate is the H3 metric (0.1488, false). The paper conflates fabrication and unsupported claims in the H2/H3 discussion. Fix: align H2 with the JSON (fabrication ≤15%) and keep unsupported-claim as H3.

4. Exp. 3 significance flags: the paper reports A−B cosine p = 0.0182 with `significant=false` and B−D p = 0.0182 with `significant=true`, and explicitly reports the JSON flags — good — but the §5 sentence "Value language is the more consequential axis" overstates this: A−C (sv names) is p = 0.0738 (not significant) and value-match comparisons are all non-significant (p = 0.2465–0.5011). Fix: state that only the B−D cosine contrast is flagged significant; do not claim a robust value-language effect.

5. Exp. 1 vs Exp. 3 contrast (schema 0.0625/0.125 vs 1.000; cosine 0.146/0.401 vs 0.927–0.979) is presented as "different regimes," but no task-overlap or difficulty analysis is given; the two suites are not directly comparable. Fix: add an explicit limitation that Exp. 1 and Exp. 3 are not matched, and avoid implying a single grounding capability.

6. Minor numeric rounding: paper shows Exp. 1 A schema-valid CI [0.000, 0.188] vs JSON 0.1875; B cosine CI [0.210, 0.581] vs 0.2101/0.5814; pass-rate CI [0.000, 0.313] vs 0.3125. Cosmetic, but align to JSON values.

7. Missing irreversible-action confirmation/abstention rates: the paper correctly notes this is not measurable, but H3 is still stated in the hypotheses as if partially testable; keep the scope note prominent in the abstract/conclusion, not only in §1.

8. No raw model outputs, per-task results, or seeds are provided; all claims rest on aggregate summaries. Fix: release per-task/per-trial JSON or state this as a reproducibility limitation.