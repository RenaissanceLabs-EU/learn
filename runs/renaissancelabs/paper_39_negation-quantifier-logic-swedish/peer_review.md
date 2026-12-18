1. Statistical misuse: the draft repeatedly says hypotheses are "rejected" because p = 1.0 (Abstract, §4.2, §6). A non-significant permutation test means failure to reject, not rejection. Fix wording to "not confirmed / fail to reject"; note the JSON's own `hypotheses` field labels H1/H3 "rejected," which is itself a mislabel.

2. Conflated error taxonomy (Exp 2): the draft says "one Swedish quantifier-swap error and one Swedish scope failure (P9)" (Abstract, §4.2, §5). JSON shows a single P9 failure (sv=0.0, en=1.0) with `sv_quantifier_swap=1` and `sv_correct=11` — one error, not two. Fix to a single P9 quantifier-swap failure.

3. Unsupported language-specific causal claim: "The main robustness signal is concentrated in Swedish quantifier-scope and double-negation items" (Abstract) and §5's framing. Exp 3 double-negation is 0.0000 (n=4) with no per-language split, and quantifier-scope is 0.6250 (n=8) without a Swedish-only breakdown; Exp 1 double negation is 1.0000. Do not attribute these to Swedish specifically without per-language cells.

4. Missing CIs: Exp 2 per-task accuracies and Exp 3 per-type accuracies (conditional 1.0000, double negation 0.0000, negation-initial/internal 1.0000, quantifier-negation 1.0000, quantifier-scope 0.6250) have no CIs; Exp 3 overall/cell CIs exist but per-type do not. Add CIs or state they are omitted.

5. Missing multiple-comparison control: many paired tests (p=1.0) are reported without correction; with ~10 tests, p=1.0 is uninformative. Add a note on multiplicity or restrict claims.

6. Figure provenance: `figures/fig1_main_results.png` and `figures/fig2_ablation.png` are referenced but not verifiable from the JSON; confirm they exist and match the reported numbers.

7. Minor consistency: Abstract says "Experiment 3 ... 8 Swedish and 8 English calls per regime" — JSON cells are 8 per cell × 4 cells = 32, consistent, but the per-type n (conditional 8, double negation 4, etc.) should be reconciled explicitly with the 8+8 per regime.

8. Limitations are understated: single model, single endpoint, single-token format, n=4–6 per cell, no hub-model comparison — all present, but add that all p=1.0 results are underpowered (wide CIs, e.g., SV zero-shot [0.3750, 1.0000]) and that the "rejected" language should be replaced with "not supported."

9. Reproducibility: endpoint URL and `lab_tools.chat_model(...)` call are stated but no seed/prompt/item IDs are provided; add the exact prompt templates and item lists for the 48/24/32 calls.