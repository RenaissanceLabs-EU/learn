1. **Prompt count mismatch**: §3 says "16 concrete prompts = 4 registers × 4 topics" but only 8 verbatim prompts are listed (2 per register). Either list all 16 or correct the count.

2. **H1/H2 are untested, not "partial"**: The JSON contains no linear-probe AUC, zero-shot-judge accuracy, or ECE anywhere. The abstract/intro present H1/H2 as pre-registered hypotheses but never evaluate them; the honest fix is to state explicitly that H1/H2 are unsupported by the data (not merely "not directly testable") and remove any implication they were tested.

3. **Exp 3 paired statistics are invalid as reported**: parse_ok_rate = 0.0625 (2/32) and the "a" arm is 0.0 on every metric, so every "diff" equals −b_mean and the p-values (0.009, 0.1236) are meaningless. The table still prints them as if valid. Fix: drop the diff/CI/p columns, report b-arm means only, and label the block "unusable."

4. **Length-matched embedding similarity = 1.0000 [1.0000, 1.0000]** is a degenerate identical-arm artifact; the paper flags it but still lists it in the same table as the other similarity estimates. Fix: remove it from the similarity table or mark it as a broken control, not evidence.

5. **Two different flow numbers**: Exp 1 reports flow diff −0.0244 (p=0.238) while Exp 2 reports paired diff +0.028 (p=0.2624) for the same metric. The JSON shows both; the paper never explains the discrepancy (different definitions/seeds?). Fix: reconcile or state the definitions explicitly.

6. **Exp 2 table lacks CIs**: JSON gives only model/human means for words, sentences, LIX, TTR, diacritics, burstiness (no CIs, no paired p-values). The paper presents these as "large gap" without uncertainty. Fix: add CIs/paired tests or mark as descriptive.

7. **Identical per-register p-values**: all four registers show p = 0.1203 for words (and several other metrics), with n=4 per register — likely a permutation-floor artifact. The paper says "underpowered" but should also note the identical p-values and avoid claiming consistency across registers.

8. **Causal overreach**: "Length is the dominant, holdout-stable feature" and "the fingerprint that survives generator-held-out prompts" are correlational; length is trivially removed by length-matching (which is exactly why the 1.0000 similarity is uninformative). Fix: rephrase as "length is the largest observed paired difference," not a causal/robust authorship signal.

9. **Holdout composition**: §3 says holdout = 2 topics + e-post register, but in-sample n=6 / holdout n=10 (16 total) is not reconciled with that split in the text. Fix: state how the 16 items map to in-sample/holdout.

10. **Missing limitations**: no raw generations, no per-item data, no generator-held-out-prompt evaluation beyond the holdout split, no cross-generator check, and no classifier (AUC) is reported. Fix: add a limitations paragraph stating the fingerprint is descriptive, not a validated detector, and that H1/H2 remain open.