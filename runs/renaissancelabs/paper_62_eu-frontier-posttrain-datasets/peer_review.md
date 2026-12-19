1. **Contradiction on Grade-A readiness.** The abstract/bottom line state "no dataset in the audited pool is unambiguously Grade-A ready," yet exp_01 reports 6 A-grade datasets and 7/24 "ready" (A/B rule), and exp_02 shows one A-grade dataset each in birgermoell and RenaissanceLabsEU. Either the A-grade datasets are ready (contradicting the claim) or the rule is not applied as stated. Fix: reconcile the readiness rule with the A-grade counts and restate the conclusion.

2. **Inconsistent birgermoell grades across experiments.** exp_02 lists birgermoell grade_counts {D:1, F:1, A:1}; exp_03 lists {D:1, F:2} (no A). The paper presents both without reconciling. Fix: state which experiment is authoritative for the deep-dive and correct one of the two tables.

3. **Unreconciled LLM verdict discrepancy.** exp_01 tally: sft/dpo/rl_ready = 1/1/1 (n_verdicts 24); exp_03: 8/6/6 (n=12). The paper reports both but never explains the 8-vs-1 sft_ready gap. Fix: add a reconciliation note (different subsets/calls?) or drop one tally.

4. **Grade-score mapping check is mislabeled.** "(4+2+1)/12 = 0.5833" uses A=4, C=2, D=1 — correct for exp_03's counts (A:1, C:1, D:1), but the abstract cites exp_01 counts (F:13, A:6, D:4, B:1) where the same mapping would give (24+4+3)/24 = 1.375, not 0.5833. Fix: attribute the 0.5833 check explicitly to exp_03 only.

5. **Missing CIs / uncertainty for key claims.** Readiness counts (7/24 ready), rule-vs-LLM agreement (0.25, n=12), and per-org grade-derived means are reported without CIs or significance tests; the "descriptive, not significant" caveat is stated but no CI for the 0.25 agreement is given. Fix: add Wilson/bootstrap CIs for agreement and readiness rates.

6. **Causal/instrumentation claim asserted, not evidenced.** "The scalar score field is identically 0.0 ... a systematic instrumentation defect" is an inference from a constant field; no evidence (e.g., code inspection, version, or a known-good baseline) is provided. Fix: soften to "consistent with a pipeline defect" and cite the tool/version.

7. **Empty paired comparison presented as a gap but not as a limitation in the main results.** exp_01 paired schema-minus-dedup has n_pairs=0, mean_diff=null, p=null; this is noted in §4.1 but the roadmap/limitations do not flag it as a blocking gap for the schema-vs-dedup axis. Fix: add to Limitations explicitly.

8. **Figures are placeholders.** Both figure tags are explicitly "placeholders for the rendered figures"; no actual figures exist. Fix: render figures from the JSONs or remove the tags and the "Figure 1/2" references.

9. **Per-org readiness in exp_01 missing.** exp_01 gives only global ready/no counts (7/17) with no per-org breakdown, so the claim that "RenaissanceLabsEU and birgermoell each hold one A-grade dataset" rests solely on exp_02/03 (n=3/org). Fix: report per-org A/B counts from exp_01 or label the claim as deep-dive-only.

10. **Minor:** Abstract says "12 calls in exp_03" while §7 says "12 calls in exp_01/03" — consistent with JSON (both 12) but the abstract's "12 calls" for exp_03 is fine; ensure the n_verdicts=24 vs 12 calls distinction is explained (3 verdicts per call). Also the "no detectable score separation" phrasing in §4.2 is correct but should be explicitly tied to the degenerate score field rather than read as evidence of equal quality — it is, but the wording invites misreading.