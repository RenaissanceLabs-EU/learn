1. **Exp 2 item count mismatch**: Paper says "12 items (one per claim type × 4)" — that is 16 items, not 12. JSON (`n_items: 12`, per_type n=6 each = 3 items × 2 conditions per type) implies 3 items per claim type. Fix the text to "3 items per claim type".

2. **H1 accuracy-monotonicity flag ignored**: The paper states accuracy falls monotonically (0.917 → 0.250 → 0.000) and only flags the `abstention_trend.monotone_increasing=false` flag. The JSON also reports `accuracy_monotone_decreasing: false` (computed on the S1→S3 ordering). Either report both flags or explain why the raw means are used instead.

3. **Overclaim in Discussion/Abstract**: "the model never cites the official-style passage" / "never cites the official label" — JSON's `official_mention` measures mention of the official label, not citation of the passage; the paper itself notes this in limitation (vii) but the Discussion still says "never cites". Rephrase to "never mentions the official label".

4. **Causal claim**: "accuracy is a function of which passage is correct" (§5) is a strong causal/functional claim from a single-run, synthetic, n=12 design. Soften to "accuracy tracks which passage is content-consistent" and note the design cannot exclude confounds (e.g., passage position, length).

5. **Exp 2 per-type n**: Paper says "all 1.000 (n = 6 each)" — consistent with JSON (n=6 per type across both conditions), but the table/text should clarify n=6 is records across both conditions, not items.

6. **Missing CIs in Exp 3 table**: Abstention and official-mention columns show no CIs (JSON gives [0,0]); add them or note they are degenerate. Exp 2 CIs are degenerate [1.000,1.000] — fine, but worth one sentence noting zero variance.

7. **Exp 1 S1 degenerate CI**: Accuracy CI [0.000,0.000] and citation n=0 are acknowledged; add that S1 abstention CI [1.000,1.000] is also degenerate and that S1/S2 non-significance (p=0.2541) means the monotonic-accuracy claim rests on S1-vs-S3 and S2-vs-S3 only.

8. **Missing variance/seed info**: Single run per item at temperature 0.4; no multi-seed or repeated-run variance reported (acknowledged in limitations but not quantified). Recommend reporting per-item variance or a repeated-run check before claiming stability.

9. **Figures unverifiable**: Figure 1/2 are referenced but not provided; captions claim per-strength and per-cell accuracy/abstention — verify the rendered figures match the JSON values (e.g., S2 abstention 0.667, cell A accuracy 0.250).

10. **Abstract phrasing**: "Overall accuracy across all experiments is 0.75 (Exp 3) and 0.389 (Exp 1)" omits Exp 2 (1.000) and reads as if these are the only two numbers; restate as per-experiment accuracies (Exp 1: 0.389, Exp 2: 1.000, Exp 3: 0.750).