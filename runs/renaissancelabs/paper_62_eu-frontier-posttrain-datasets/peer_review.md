1. Query-count inconsistency: §3/§1 state "12 queries (SFT/DPO/RL × sv/de/fr/es/it/pl/nl/en)" — that is 3 targets × 8 languages = 24, not 12. Either the language set or the count is wrong; fix the text or the query list.

2. exp_01 vs exp_02 candidate counts (168 vs 70) and audit-score means (42.1425 vs 54.5225) are reported as an "unexplained discrepancy" — this is a provenance hole, not a finding. Fix: reconcile the two artifacts (same 12 queries, same dedupe rule) before claiming either number; do not present both as verified.

3. Publish-gate contradiction: exp_02 `h3` = {sft:false, dpo:false, rl:false} while all three repos were pushed with score ≥75, ≥100 rows, 0 critical flags. The paper flags this but still lists repos as "pushed ✓" and "ready" — fix the gate logic or explicitly label the pushes as gate-bypassed; do not imply H3 passed.

4. exp_03 re-audit scores contradict exp_02 publish scores (SFT 97.77 vs 94.92; DPO 99.9 vs 81.65; RL 64.65/needs_cleaning vs 94.94/ready). The RL repo flips from "ready" to "needs_cleaning" — the paper reports this but does not explain it; add a re-audit provenance note or re-run.

5. Unsupported causal/interpretive claim: "deterministic audit scores systematically overstate row-level completeness" and "the two judges are not interchangeable" are interpretations, not measured causal effects. The data support disagreement (pooled Δ −4.4706, p=0.0006); the causal framing should be softened to "audit scores do not capture row-level completeness."

6. Judge-agreement sample is tiny (n=6/repo, pooled n=17; RL n_paired=5 despite 6 rows used). Pearson for SFT is null; RL Pearson −0.5976 with n=5 is unstable. Report per-repo CIs (already present) and add a limitation that pooled inference rests on 17 paired rows; do not generalize to the full repos.

7. Missing CIs/uncertainty: exp_01 grade/verdict distributions and the 168-vs-70 candidate counts carry no uncertainty; exp_02 lift CIs are degenerate ([0,0]) because std=0 — state that lift is exactly 0 by construction, not "no significant lift."

8. Coverage claim overreach: "sovereign in mechanism but not content" is fair, but §1/§7 imply the suite targets EU languages; the audited pool is 100% English RL candidates (en:12) and no sv rows were produced. State plainly that the SFT/DPO repos were assembled from a pool exp_01 does not show as SFT/DPO-targeted, and that the Swedish signals are org-listing aggregates only.

9. Spot-check ratings (5/10, 6/10, 6/10) are single-row, single-judge, unverified by a second judge — label them as illustrative, not evidence of repo quality.

10. Reproducibility gap: §7 says all numbers derive from exp_01/02/03 (Iteration 14/15 content) but the paper is "Iteration 16" with no fresh artifacts; the abstract/§6 acknowledge this — keep the "no Iteration 16 numbers" caveat in the abstract and remove any implication of a fresh publish-gate re-run.