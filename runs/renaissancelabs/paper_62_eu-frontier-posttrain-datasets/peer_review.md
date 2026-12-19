1. **Exp 1 group counts inconsistent:** Table lists 9 underrepresented rows (c4, fine-news, wikipedia, aoiandroid, PleIAs, HPLT, openfoodfacts, MAVOS-DD, manu) but JSON reports n_underrepresented=8, n_high_resource=3 (sums to 11, not n_datasets=12). Fix: reconcile counts or state which row is unclassified.

2. **Null-score handling misstated:** Paper says `ksolovev/fine-news` (null score) is "excluded from the mean," but the reported under-mean 28.6375 equals (76.35+87.4+65.35)/8 = 229.10/8, i.e., the null is effectively counted as 0 over n=8. Excluding it would give 229.10/7 ≈ 32.73. Fix the text or the mean.

3. **Exp 2 language labels contradict Exp 1:** wikimedia/wikipedia listed as pl in Exp 2 (nl in Exp 1); PleIAs/common_corpus as pl (it in Exp 1); openfoodfacts/product-database as cs (hu in Exp 1). Fix table or JSON.

4. **License purity contradiction:** Exp 2 reports license_purity_pass_rate = 1.0, yet Exp 1 flags aoiandroid/android-times-articles (`other`) and openfoodfacts/product-database (agpl-3.0) as non-permissive, and the paper itself calls them license-failing. Either the purity metric is miscomputed or the claim is wrong.

5. **Exp 3 Phase A wording:** Paper says "0 of 4 zero-score datasets changed" — correct — but also implies real-score datasets are unaffected; actually all 4 real-score datasets drop to 64.65 under sft (87.4→64.65, 76.35→64.65, 65.35→64.65), a large dtype-sensitive shift. Report this explicitly; it undercuts the "not a config bug" framing.

6. **Missing CIs/uncertainty:** Spearman ρ values (0.3273, 0.4727, −0.8) reported without CIs; Exp 2 dedup mean (0.0246) and compliance mean (0.3636) lack CIs; Exp 1 high-resource group is degenerate (n=3, all 0.0) — the +28.6375 gap should be labeled uninformative, not a "gap in favor of underrepresented languages."

7. **Causal/overclaim risk:** "Cleaning did not lift scores" is fine, but "License purity is the binding constraint" is an inference not directly tested (no license-filtered re-audit); rephrase as a hypothesis. Also "H1 not observed" is stated as "underrepresented languages win" — the honest reading is both groups are unusable; keep that framing.

8. **Provenance:** Exp 2 uses a different dataset set than Exp 1 (adds Salesforce/wikitext, 3dcodeverse; drops fine-news/MAVOS-DD/etc.) — the paper notes this, but the 28.6375 vs 20.8273 comparison should be explicitly marked non-comparable in the abstract, not just in Limitations.