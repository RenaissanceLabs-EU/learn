1. **Exp 2 mean score contradicts Exp 1.** The 12 audited scores in Exp 1 average (94.63+94.5+92.25+79.38+0+65.35+99.69+100+91.99+0+94.4+91.38)/12 = **75.30**, not the reported 45.3383 (CI [18.7048, 70.8115]). Either the mean is over a different (unstated) set or it is mis-computed. Fix: recompute from per-candidate scores or state the denominator.

2. **Grade distribution mismatch.** Exp 1 per-candidate grades are A×8, C×1, D×1, F×2, but Exp 2 reports F:6, A:5, D:1 (sums to 12 but wrong per-grade counts). Fix: regenerate grade distribution from Exp 1.

3. **Discovery arithmetic inconsistent.** Paper lists 10 fixed queries but claims "7 queries × 20 = 140 search rows"; 10×20 = 200. The 275−22=253 dedup is asserted, not re-derived (acknowledged, but the 140 figure is internally wrong). Fix: correct to 10×20=200 (or state 7 queries) and publish the dedup log.

4. **Condition labels violate the stated C1/C2 criteria.** C1 is defined as "EU-language tags," yet 4 of 6 C1 candidates (Universal-Chat-SFT, eternis/1en-dpo, Raviteja546, wflying) have languages=["en"] only; conversely C2 includes DDSC/europarl with languages=["da"] (Danish, an EU language). Fix: re-derive C1/C2 from the language field or restate the operational criterion.

5. **"0 audit errors" vs. Exp 1/3.** Exp 1 shows AmanPriyanshu/rlvr-guru-raw-data-extended verdict="error" (and Phase A shows wflying rl_verdict="error"); Exp 2 reports n_audit_errors=0. Fix: reconcile error accounting.

6. **SFT/DPO confound C2 mean not reproducible.** C1 mean 93.7933 = mean of {94.63, 94.5, 92.25} ✓, but C2 mean 96.8567 does not equal the mean of the matched C2 triple {99.69, 100.0, 91.99} = 97.2267 (diff would be −3.4334, not −3.0633). Also note the confound silently drops C1's European-preference-DPO (79.38) and C2's europarl (91.38) as unpaired — state this explicitly. Fix: recompute paired diff from the 3 matched pairs.

7. **Phase B paired diffs vs. condition means.** e.g. sem_efficiency: C1−C2 means = 0.1769−0.2286 = −0.0517, but reported paired diff is +0.0111 (n=2 pairs); words: means differ by +100.8, paired diff +76.0. Paired diffs are legitimate but the paper presents both without explaining the discrepancy. Fix: report only paired diffs or reconcile.

8. **Unverifiable/missing values.** Mean row count 365,255.0 has no per-candidate rows in the JSONs; "0 rows published" and target-repo provenance are asserted, not evidenced. Fix: include per-candidate row counts and publish-gate logs.

9. **Causal/overclaim risk.** "The gap is driven by RLVR candidates scoring 0.0" and "treated as a genuine schema/audit artifact" are causal claims not established by the data — Phase A verdict is literally `schema_artifact_not_confirmed`, and dtype='rl' made wflying *worse* (65.35→0.0). Fix: soften to "consistent with a schema artifact; not confirmed."

10. **Limitations understated.** n=12 of 253 pool (4.7%), C1 n=6/paired n=5, Phase B n=2 vs. 3 with 1 error, no judge pass (5 LLM calls), no CIs reported for the paired diffs themselves, and H2/H3 untested — all present but the paper should also flag that C1/C2 are not matched on license/type (e.g., C2 europarl is SFT-ish, C1 has 2 RLVR) and that permutation p-values with n=5 pairs are coarse. Fix: add paired-diff CIs and a matching-quality note.