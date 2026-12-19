1. **RL v0.1 score contradiction**: Iteration 4/Abstract imply RL v0.1 published at score 97.05 / grade A (Exp 1 RL: 97.05, A, ready), but Exp 2 `v01.rl` reports composite 0.0 / grade F / score 0.0. The paper never reconciles these; the v0.1→v0.2 RL delta of 0.0 is computed against a 0.0 baseline, not the 97.05 published score. Fix: state which baseline is used and why.

2. **Repo identity mismatch**: Exp 1 audits `eu-frontier-sft/dpo/rl`; Exp 2 remediation/publish uses `svenska-rlvr-suite-v1`, `sv-foundry-sft-v1`, `sv-foundry-dpo-v1` (publish receipts still point at `eu-frontier-*`). The paper never maps these; the "same repos" framing is unsupported. Fix: add an explicit repo-alias table.

3. **Language-tagging contradiction**: Exp 1 reports RL language_shares {en:0.875, sv:0.125} (n=16), while Exp 2 `lang_share_v01.rl` reports n_lang_tagged=0, n_rows=150, shares={}. Cannot simultaneously be "the only language-tagged repo" and "0 tagged". Fix: report both and explain the discrepancy (sample vs full-file).

4. **License inconsistency**: Exp 1 shows license=null / license_norm="missing" / license_pass=false for all three repos; Exp 2 shows RL apache-2.0 (permissive) and SFT/DPO cc0-1.0 (non-permissive). Fix: use Exp 2 values consistently and note Exp 1's null result as an audit gap.

5. **Contamination inconsistency**: Exp 1 contamination pairs are all null (SFT/DPO missing from Hub); Exp 2 `contamination_v01` shows all three pairs "ready". The abstract's "all three pairwise 13-gram overlaps are null" is only true for Exp 1. Fix: state which audit is authoritative and why.

6. **Unverifiable Iteration 2/3/4 numbers**: 135-candidate sweep, 16/16 audits, score mean 0.0 CI [0.0,0.0], 0/16 pass; DPO mean 45.7856 CI [26.2906,65.8844], std 42.6438, 6/16 pass, grade dist F:7/D:3/B:3/A:3; RL 16 tasks, oracle CI [1.0,1.0], strict/loose means, p=1.0 — none appear in the provided JSON. Fix: cite the underlying receipts or mark as unverified.

7. **RL v0.2 "blocked" is a tooling crash, not a quality verdict**: receipt shows `IndexError` in `eval_posttrain` (`answers.most_common(1)[0]` on empty list). Presenting this as "score 0.0, grade F" conflates a code bug with a quality failure. Fix: label it as an eval error and exclude from quality-gating conclusions.

8. **Missing CIs / uncertainty**: v0.1→v0.2 deltas (−27.1, −17.7, 0.0) have no bootstrap CI; SFT v0.2 and DPO v0.2 report `ci: null`; only the ablation (Exp 3) carries a CI. Fix: add bootstrap CIs for deltas and v0.2 composites, or state they are unavailable.

9. **Minor wording**: Abstract calls RL delta "negative" but it is 0.0; also "RL 0.0" is not a regression. Fix: say "non-positive".

10. **Causal framing**: The augmentation hypothesis is correctly reported as falsified (mean diff 0.0307, CI [−0.4271,0.4792], p=0.9151), but the Introduction still frames dedup+augmentation as a quality lever; keep the falsification explicit and avoid implying the remediation "worked". Also note n=8 pairs (small) and that Exp 3 uses a single model (`hemma-gemma-4-12b-v0.8-flow`) — generalization is unsupported.

11. **Dedup claim**: "dedup removed 0 rows (150→150)" is consistent, but Exp 2 SFT receipt shows 39.6% exact-duplicate rows (99/250) and 40% invalid/empty rows — the dedup stage did not remove them. Fix: reconcile "dedup removed 0" with the 39.6% duplicate rate (dedup ran on a different file/stage?).