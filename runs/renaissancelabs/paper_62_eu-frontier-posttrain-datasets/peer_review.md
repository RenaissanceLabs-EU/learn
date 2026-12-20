1. **Discovery vs. assembly candidate count mismatch:** exp_01 reports `n_candidates_unique=245`, but exp_02 reports `n_candidates=200` (and `n_audited=8`). The paper never reconciles why assembly considered 200 of 245; state the filtering step or report both numbers explicitly.

2. **H3 split not reconciled with coverage dict:** language_coverage shows 4 non-English tags (ca, es, eu, gl), yet the H3 test uses n_eu=1 vs n_en_only=4. The paper flags this but does not explain how the 4 non-English tags map to the test's EU/non-EU split (e.g., is `es`/`ca`/`gl` counted as "en_only"?). Report the exact classification rule.

3. **DPO side-note double-counting:** `gr-zayd/gemini-small-dpo-pairs` appears with search-hit score 0.481 (shapes []) and audited score 0.0 (grade F, critical_flags null). The paper presents both but never explains the discrepancy (search-hit score vs. audit score); clarify which is authoritative and why.

4. **No confidence interval for the 25.0% pass rate** (2/8). Report a Wilson/Clopper-Pearson interval; the wide score CI [8.1687, 64.285] is reported but the pass-rate uncertainty is not.

5. **Unsupported causal framing:** the abstract/§5 describe the boxed-vs-plain ablation as testing whether an explicit `\boxed{}` instruction improves exact-match accuracy, but n_prompts=0, llm_calls=0, and both conditions are null — the claim is untestable. The paper does acknowledge this; ensure no sentence elsewhere implies a positive or negative result for the ablation.

6. **"Only candidate above the 80 gate alongside one other"** — 2 passed, but the paper does not name the two passing candidates or their scores; report them (one is the 94.63 EU-tagged candidate; the other is unidentified).

7. **Missing provenance/reproducibility details:** no exact query list, no seed for discovery, no code/config hashes for the three JSONs; the "verbatim" claim is unverifiable beyond the JSON summaries. Add a reproducibility appendix.

8. **Figures unverifiable:** Figure 1 and Figure 2 are referenced but no underlying data/captions are provided; either supply the figure data or remove the references.

9. **Minor:** H1 falsifier wording ("fewer than 12 candidates") is technically satisfied (245 ≥ 12) while the pass-rate prong fails; the verdict is correct but the falsifier is mis-specified — restate it as "<12 audited or >40% failing audit."

10. **No publish-gate evidence:** the paper correctly states the gate was not run; keep this prominent — do not let the abstract's "not supported" framing be read as a publishable-suite result. No `eu-frontier-*` repo should be claimed as created or re-published.