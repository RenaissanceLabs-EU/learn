1. **Call-budget contradiction:** §3/§7 state "≤60 LLM calls per experiment," but Exp 3 reports `total_llm_calls: 183` (and Exp 2 reports 16). Either the budget claim or the reported counts is wrong; fix the budget statement or the per-experiment accounting.

2. **Unsupported Exp 1 parameters:** §4 states "N=12 × 5 conditions = 60 calls" for Experiment 1, but `results/exp_01_summary.json` is `{}` — no N, conditions, or call count is evidenced. Remove the N=12×5=60 claim or mark it as unverified.

3. **Abstract/§4 totals:** "199 total LLM calls" is arithmetically correct (16+183) and consistent with the JSONs — keep, but note it excludes Exp 1 entirely, so the "two populated experiments" framing is accurate; do not imply Exp 1 contributed.

4. **H2 is correctly marked untestable** — good — but the Introduction still lists H2 as a hypothesis with a ≥30%/<5-point criterion; the paper never tests it. Either drop H2 or explicitly label it "not decidable from available data" in the hypotheses section, not only in §5.

5. **H3 overclaim risk:** the draft rejects H3 based on the paired difference (−0.0939, p=0.0012), which is valid, but the Spearman ρ ≥ 0.6 criterion is never computed (no human-labeled sample). The draft says this — keep it prominent; do not let the abstract imply H3 was "rejected" in full when only the embedding-discrimination part is rejected.

6. **Speculative causal claim:** §6 attributes the corrupted>faithful gap to "corrupted-but-plausible Swedish values being closer in embedding space" — this is an untested post-hoc explanation. Rephrase as a hypothesis, not a finding.

7. **Missing raw outputs / scoring audit:** Exp 2's 0.0 accuracy across every field (with parsed rate 1.0) is suspicious and may reflect a normalization/scoring mismatch rather than model failure; the summaries contain no raw outputs, so this cannot be verified. Add a scoring-sanity check (e.g., manual inspection of a few records) or state it as an open risk — the draft gestures at this but does not commit to a fix.

8. **Small-sample caveat understated:** N=8 records (Exp 2/3), 53 fields, and a null Exp 1 mean all conclusions rest on tiny samples; the 95% CIs for embedding similarity (e.g., [0.4944, 0.5389]) are reported but no CIs exist for the 0.0 field accuracies or the taxonomy counts (0/3/0). Report CIs or exact-count uncertainty for the taxonomy and field means.

9. **Minor inconsistency:** §4 says "`semantic_flow_mean` is null in both populated summaries (n = 0)," but Exp 3's JSON has no `semantic_flow_n` field (only Exp 2 does, =0). State the null as "reported null; n not recorded" for Exp 3.

10. **Figures:** fig1/fig2 are referenced but not regenerated or verified against the JSON; either regenerate/verify them or remove the figure references to avoid unverifiable claims.