1. **Provenance/numbering mismatch:** The paper's "Experiment 2 (confidence calibration)" is actually `exp_03` in the JSON, and the paper's "Experiment 3 (stylometric)" is `exp_02`. The abstract/§3/§4 never state this mapping explicitly; a reader cross-checking `exp_02_summary.json` vs. `exp_03_summary.json` will find the labels swapped. Fix: state the JSON file ↔ paper-section mapping once in §3.

2. **Exp 1 numbers check out** (freeform 0.0361 [0.0062,0.0679]; constrained 0.1476 [0.0470,0.2618]; JSON 0.1878 [0.0694,0.3439]; exact F1 0.1217/0.2755/0.4033; novelty 0.9656/0.7067/0.8451; p = 0.1448/0.0678/0.4431; h1_confirmed=false). However, the per-prompt table in §4.1 truncates prompt 3's JSON F1 ("JSON 0") while the JSON records 0.25 — fix the truncated cell.

3. **Unsupported causal claim:** §1/§4 imply decoding discipline "improves" set-F1, but the paired permutation tests do not reach p<0.05 (0.1448, 0.0678) and JSON vs. constrained-list is p=0.4431. The paper does disclose h1_confirmed=false, but the abstract/§4 still lead with "JSON-schema decoding yields the highest F1" as if it were an effect; keep the null framing throughout and avoid causal language ("improves", "discipline").

4. **Confidence experiment:** numbers match (with_confidence F1 0.8393 [0.6637,0.9554], exact 0.381, novelty 0.1292, mean conf 0.6336, r=−0.0048, gap −0.2819; without_confidence F1 0.6351 [0.4137,0.8339], novelty 0.1625; paired diff +0.2042, p=0.159). Missing: the exact-F1 paired diff (+0.1165, p=0.0982) is not reported; the paired-diff CI is absent; parse-failure rates (8.3% with-confidence vs. 25% without) are not discussed despite being a plausible confound for the F1 gap. Add these.

5. **Missing limitations/CIs:** No CI for the +0.2042 paired F1 difference; no multiple-comparison correction across the three permutation tests; n=12 prompts (n=11 for confidence) is small; bootstrap CIs are reported for means but not for the paired differences. Add a limitations paragraph and CIs/p-values for all paired contrasts.

6. **H3:** correctly marked untested — keep it out of the abstract's hypothesis list or label it "untested" there too (currently H3 is listed as a tested hypothesis in §1).

7. **n_llm_calls discrepancy:** Exp 1 planned 36 calls but recorded 37; unexplained. Either reconcile (extra call?) or note it.

8. **Stylistic/secondary experiment:** exp_02 (gemma-4-12b variants) is reported without any link to the set-valued question and without a paired-diff CI for the headline metrics in the paper body (only in JSON). Keep it clearly labeled as out-of-scope (as done) and do not let it inform the set-valued conclusions.

9. **Binned calibration:** low bin n=2, mid n=4, high n=5 — tiny bins; the "flat confidence" claim rests on r=−0.0048 (n=11) and bin means (0.35→0.9286, 0.575→0.9286, 0.794→0.9). Report the correlation's CI and note the small-n fragility.