1. **Unverifiable Iteration 1 baseline.** The Iteration 1 numbers (24 audited; F:13/A:6/D:4/B:1; ready 7, Wilson CI [0.15, 0.49]; deep-dive mean grade-derived 0.5833, CI [0.0, 1.3333], std 1.2401, paired diff p = 0.257; LLM verdicts sft_ready=8/dpo=6/rl=6, agreement 0.25) appear in no provided JSON receipt. They are labeled "preserved" but cannot be checked against ground truth — either include the Iteration 1 JSON or mark the table as unverified.

2. **Internal inconsistency in Iteration 1 LLM verdicts.** The text reports "24 LLM verdicts (sft_ready = 1, dpo_ready = 1, rl_ready = 1) across 12 LLM calls in exp_01" — 12 calls cannot yield 24 verdicts unless each call emits 2+ verdicts, and the counts (1/1/1) contradict the table's "sft_ready = 8, dpo_ready = 6, rl_ready = 6". The paper flags this as unresolved; it must be resolved or the two numbers reconciled before publication.

3. **exp_02 verdict coverage is incomplete and unreported.** Verdict counts sum to 4/12 (birgermoell 2/3, naiss-se 1/3, RenaissanceLabsEU 1/3, openeurollm 0/3 — the latter explicitly empty). The claim "2/12 ready" silently ignores 8 missing verdicts; report n_verdicts and the missing-verdict rate.

4. **Grade-derived scale inconsistency across iterations.** Iteration 1 reports mean grade-derived score 0.5833 (CI [0.0, 1.3333]); Iteration 2 reports grade_based_mean = 25.0 with F:8. These are different scales/definitions with no mapping given, and Iteration 2's 25.0 has no CI. State the grade→score mapping and add a CI for the Iteration 2 grade-derived mean.

5. **Causal framing overstated.** "The score field is a technical failure, not a scientific finding" and "consistent with a scoring function that expects metadata absent from these datasources" are root-cause hypotheses not established by the JSON (all summaries show only uniform zeros). Rephrase as "consistent with a broken/uninformative scorer; root cause undetermined."

6. **Missing confidence intervals / uncertainty.** Iteration 2 grade_based_mean (25.0), the 8/8 confound, and the 0.25 rule-vs-LLM agreement (only Iteration 1 has a Wilson CI) lack CIs; exp_03's LLM judge mean 0.0 has CI [0.0, 0.0] but pearson = null is reported without explanation of why (zero variance).

7. **Figures are unverified artifacts.** fig1/fig2 are referenced but the paper admits they are not independently verified; either render them from the JSON receipts and attach them, or remove the figure claims.

8. **H1 falsification is correctly stated but the gate is mis-specified.** H1 (≥8/16 ≥75/100) is falsified (0/16), but the readiness rule (grade A/B ⇒ ready) and the Grade-A target (≥85/100, 0 critical flags) are never operationalized against the JSON — no critical_flags or grade_score ≥3 counts are reported for exp_01/02/03, so "2/12 ready" cannot be reproduced from the receipts.

9. **Missing limitations/fixes:** no human-label validation of the single LLM judge (`naiss-se/hemma-gemma-4-12b-v0.8-flow`), no per-language CIs (n=1 for ara/sv/it), and no statement of what "unknown" language means. Add these and a concrete fix: re-run audits after fixing the scorer, report grade-derived CIs, and publish the Iteration 1 receipts.