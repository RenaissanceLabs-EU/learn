1. Unsupported call count: Section 3 says Exp 1 has “28 total generation/judge-related calls as summarized,” but no such count appears in `exp_01_summary.json` (only n_queries=8, n_answerable=4, n_underspecified=4). Remove or source it.

2. Cross-experiment inconsistency: the same `v0.8-flow` direct/protocol conditions report different LIX and semantic-efficiency values in Exp 2 vs Exp 3 (direct LIX 41.2737 vs 41.5412; protocol LIX 35.1638 vs 30.8837; direct sem-eff 0.1255 vs 0.0811; protocol sem-eff 0.1547 vs 0.1915). The draft does not explain why; either reconcile or state that Exp 2 and Exp 3 are not directly comparable.

3. Overstated causal/calibration claim: the abstract and Section 5 say the protocol “improves heuristic question/abstention rates from 0.5 to 1.0,” but the paired p-values are 0.124 (question and abstain), so this is not significant. Only LIX and semantic-efficiency gains are significant (p=0.009). Rephrase as “directionally increases, not significant.”

4. Missing CIs/uncertainty: Exp 1 LIX means (34.6362/37.055) have no CI; answer-accuracy proxy (0.25 vs 0.0) has no CI or paired p; Exp 3 question/abstain rates (0.5→1.0) have no CIs; Exp 2 LIX/sem-eff CIs are reported but no paired p for LIX (only sem-eff p=0.6417). Add CIs or explicitly mark unavailable.

5. Warmth evidence is thin and uneven: Exp 1 warmth is available only for flow (n=2, mean 4.0, CI [4.0,4.0]) and null for base; Exp 2 warmth/robotic-tone are null with n_paired=0. Do not present warmth/robotic-tone as established; keep as provisional.

6. Judge-failure scope: Exp 2 judge failures are 8 direct + 8 protocol = 16, but the draft should state explicitly that this removes all judge-based warmth/robotic/hallucination/abstention-F1 evidence for Exp 2, not merely “judge calls failed.”

7. Heuristic vs judge mismatch: Exp 3 is judge-free while Exp 1 is judge-based; the draft notes this but should avoid merging them into a single “calibration” conclusion. Keep them as separate evidence streams.

8. Proposal/execution mismatch is acknowledged but not fully handled: planned 14 queries vs executed 8; ensure no table or figure implies the planned design.

9. No ground-truth labels: answer-accuracy proxy and hallucination/abstention are judge/heuristic proxies; keep the explicit caveat and avoid “proof of robust calibration” language (already partially present—strengthen in abstract/conclusion).

10. Figures: `figures/fig1_main_results.png` and `figures/fig2_ablation.png` are referenced but no numeric values are verified against them; confirm the figures encode the same numbers or remove/replace them.