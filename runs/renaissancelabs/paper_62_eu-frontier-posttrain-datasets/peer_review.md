1. **Internal inconsistency (Exp 2 vs. Exp 3 Phase C):** Exp 2 JSON lists `swedish-personas-v3` post_score = 0.0 and rows 150→0, while Phase C lists post_score = null, rows 150→150, no error. The paper (Abstract/§5) says "re-audited to a null score" and "150→150" — this contradicts the Exp 2 per-dataset row. Fix: reconcile the two JSONs and report one consistent value; do not present both.

2. **Unsupported causal claim:** "the raw rows are redundant, not high-quality" and "Exp 2 post-score collapse is a pipeline artifact" are interpretive. The data support "no significant metric change" and "empty/tiny row sets caused failure," but the redundancy claim is not directly tested (no quality-vs-dedup causal model). Rephrase as descriptive.

3. **Missing CIs / p-values:** Readiness pass rates (0.3333 vs 0.75) and near-dup means (0.589 vs 0.0008) are reported without Wilson/bootstrap CIs; H3's paired p is null (reported as "p = null" in Discussion). Report Wilson CIs and state the missing test explicitly.

4. **Exp 2 lift CI:** CI [−100.0, −76.35] is reported, but paired permutation p is null and n=2 — the CI is uninformative; flag that the lift estimate rests on 2 datasets.

5. **Unused model in provenance:** `gemma-4-12b-base` (base control) is listed in §7 but never used in any experiment or result — remove or justify.

6. **H1 direction/wording:** Paper correctly notes gap is opposite H1 and p=0.3295; keep this, but note the permutation test on group means with n=9/4 is underpowered — add a matched-pair/permutation caveat (already in roadmap; strengthen in Limitations).

7. **Exp 3 "~58%" claim:** 150→63 is 58.0% loss; 100→43 is 57.0% — "~58%" is fine, but the claim "no significant metric change" includes p=0.0566 (esci words), which is marginal; report it as borderline, not cleanly non-significant.

8. **Missing limitation:** Exp 1/2/3 use different dataset sets; means across experiments are not comparable — stated in Limitations, good, but the Abstract's "Exp 2 mean pre-score 88.175" vs Exp 1 control mean 44.0875 should not be read as comparable; add one sentence.

9. **Publish-gate honesty:** n_published=0 and 0% gate pass are correctly reported; ensure the abstract/roadmap do not imply any dataset was published or that repos exist.

10. **Fixes:** (a) reconcile personas-v3 post-score/rows; (b) add Wilson CIs for rates and near-dup means; (c) soften causal wording; (d) drop or use gemma-4-12b-base; (e) report p=0.0566 as marginal; (f) add minimum-rows guard and re-run Exp 2 with ≥10 candidates (already in roadmap — keep as explicit action).