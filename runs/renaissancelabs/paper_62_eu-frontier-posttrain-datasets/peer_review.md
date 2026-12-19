1. **Wrong zero-score count (Abstract/§3):** JSON Exp 1 shows 9 of 12 datasets at score 0.0 (pl, it, es, pt, ro, hr, sv, fr, en), not 8. Fix to "9 of 12 (75.0%)".

2. **Exp 2 selection inconsistency:** Paper says "The 8 underrepresented + 2 worst controls ... were processed" (=10), but JSON `n_selected=7`, `publish_decisions` lists 7 repos, and `h1_language_gap` reports n_underrepresented=7 / n_control=4 (sums to 11, not 7). Reconcile the selection rule and the n's; report the actual 7 repos.

3. **Exp 2 headline gap omitted/mislabeled:** JSON h1 reports underrepresented 25.3129 (CI [0.0, 51.3086]) vs control 44.015 (CI [0.0, 88.03]), gap +18.7021 — the paper never reports this (it only cites Exp 1's +6.48). Either report it or state it is not a headline result; note the sign flips vs Exp 1 and has no paired-permutation p in the JSON.

4. **Cleaning-lift claim overstated:** "lifted the re-audited score by 0.0 points" is accurate but the abstract frames cleaning as a pipeline step with a "0.0 lift" — fine — but no CI/p for the 20.67% dedup removal itself is given; add the dedup-rate CI or mark it descriptive.

5. **Judge-vs-audit agreement (4/6, 0.6667):** supported by Exp 3, but the two "READY" repos (HelpSteer3, oasst1) disagree with the audit (READY vs HOLD) — the paper should state this explicitly rather than presenting agreement as a clean validation; also note Exp 1 judge_ready_n=2 vs Exp 2 judge_ready_count=0 (7 judged) — explain the discrepancy.

6. **dtype ablation claim needs precision:** "good repos collapse from 91.27 (auto) to 0.0 under rl" is supported (good_repos_mean auto 91.27 → rl 0.0), but the paired auto-vs-rl test (mean_diff 0.0, p=1.0, n=4) is computed on the 4 zero-score repos, not the good repos — do not attribute that p-value to the good-repo collapse. Also report sft/preference means (64.65/66.76).

7. **Missing limitations:** No limitations section; no CI for the Exp 1/2 group means beyond the bootstrap CIs given; no statement that the 12-dataset sample is small/non-random, that Exp 2's h1 gap lacks a permutation p, or that the single black-box endpoint limits generality. Add these.

8. **Carried prior-iteration numbers:** The long carried block (135-candidate sweep, Iteration 5 deltas, etc.) is explicitly marked unverified — good — but it should be moved to an appendix and excluded from any headline/abstract framing; the abstract currently reads as if all numbers are freshly verified.

9. **Publish-gate claim:** "Zero of 7 selected datasets were published (all decisions 'hold')" matches JSON (n_published=0, all hold), but `h3_gate.all_published_ge_80_no_flags=null` and `published_reaudit_scores=[]` should be reported as "gate never triggered," not as evidence the gate works.