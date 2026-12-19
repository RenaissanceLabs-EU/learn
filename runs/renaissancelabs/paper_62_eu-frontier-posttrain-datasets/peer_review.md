1. **Lift arithmetic inconsistent (Exp 2).** Pre-clean mean 25.9443 → post-clean mean 0.0 implies a lift of ≈ −25.94, not the reported −90.805 (CI [−92.95, −88.66]). Either the lift is computed on a different quantity or the number is wrong; recompute and report the definition.

2. **Abstract gap mislabeled.** Abstract reports "−10.55 mean gap" (unpaired 33.535 vs 44.0875) while §4.1 reports paired mean diff −21.64 (paired n = 4, p = 0.4923). State which gap is meant; do not present both as the same quantity.

3. **Unsupported causal claim.** "Cleaning destroyed format conformance" / "cleaning actively harms the audited score" is a causal mechanism not established by the data (only pre/post means). Rephrase as descriptive ("post-clean score collapsed") and note the mechanism is unverified.

4. **Overstated license-screen claim.** §5 says the license screen is "the only reliable filter," but license-clean `nvidia/Granary-v2` (pl/nl/fr) and `efederici/smol-software-harbor` scored 0.0. License purity is necessary-ish but not sufficient; revise.

5. **Exp 3 mislabel.** "both 0.0 for all 5 target datasets" — the 5 per-dataset rows include 2 Swedish controls (`svenska-rl`, `reward-sh`); only 3 are underrepresented targets. Clarify the denominator.

6. **H3 denominator mixing.** "2/7 published, below the 3/8 target" mixes n=7 (selected) with an 8-dataset target; state the actual H3 criterion and denominator.

7. **Missing/degenerate uncertainty.** Post-clean CI [0.0, 0.0] and dedup fraction 0.95% are descriptive with no CI; paired n = 4 (Exp 1) and n = 7 (Exp 2) are small — add CIs/permutation tests or explicitly mark as descriptive. `lift_p_paired` is null in JSON; report that.

8. **Judge-verdict asymmetry.** HelpSteer3 (×2) is `partially_valid` yet counted as "ready"/published-eligible; state how partially_valid rows are treated in the publish gate.

9. **Figures unverifiable.** `figures/fig1_main_results.png` and `fig2_ablation.png` are referenced but not checked against the JSON; confirm they match the reported means/CIs.

10. **Provenance.** Appendix A prior-iteration numbers are explicitly not re-verified — keep that caveat prominent and do not let them be cited as current results.