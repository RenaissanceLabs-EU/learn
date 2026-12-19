1. **Confounded ablations (Exp 3).** The register and prompt-condition tables are numerically identical (formal = explicit = 0.0% passive / 1.0 collapse; informal = neutral = 0.25 / 0.833). This implies register and condition are perfectly aliased (formal items always explicit, informal always neutral), so the two ablations are redundant and the explicit-vs-neutral paired test (p = 0.2577) is not an independent contrast. Fix: re-balance the design (cross register × condition) or drop one ablation and report the confound.

2. **H1 per-cell claim unsupported.** The paper says "no per-cell or per-metric difference is significant," but the JSON contains only paired metric-level diffs (voice−agent, voice−participle, agent−participle, exact−voice), all p = 1.0 — there is no per-cell (Voice × Agent × Participle) breakdown. Fix: add per-cell accuracy to the summary or reword the claim to metric-level only.

3. **Exp 1 text-metrics n = 81 vs N = 16.** `text_metrics_mean = 9.942` with `text_metrics_n = 81` is unexplained (5.06 metrics per item). Fix: state what the 81 units are (tokens? sentences? per-label?) or fix the n.

4. **Seed/temperature inconsistency.** Setup says generation uses "temperature=0.7 (2 seeds)" and Reproducibility says "Seed 0"; both JSONs report `seed: 0`. Either the 2-seed claim is wrong or the seed is not recorded. Fix: report both seeds or drop the 2-seed claim.

5. **Degenerate CIs in per-frame exact accuracy.** Approval/reading = 0.00 [0.00, 0.00] and inspection/writing = 1.00 [1.00, 1.00] (n = 4 each) — zero-width CIs are not informative and should be flagged as such; do not present them as evidence of a frame effect.

6. **Missing CIs/tests for register gradient.** Formal-vs-informal paired diffs are n = 0 / p = null; the paper is honest about this, but the abstract/H3 wording ("partially support H3 directionally") should be softened to "untested," and the formal-vs-informal contrast should be re-run with paired data or dropped.

7. **Exp 2 handling is consistent but under-specified.** Empty `{}` summary is reported as failed run (good), but the paper never states why it failed or whether any calls were made; add a one-line failure note and confirm no metrics leak into any claim.

8. **No raw outputs / no verbatim generations.** Acknowledged in Limitations, but the abstract and §3 present Swedish examples as "verbatim from the design" — keep them clearly labeled as synthetic probe items, not model outputs (already done, but the abstract's "Across two completed experiments" phrasing should not imply Exp 2 contributed data).

9. **Small-N caveat understated.** N = 16 (recognition) and n = 12/24 (generation) with wide CIs (e.g., agent-omitted passive 8.3% [0.00, 0.25]) means several "significant-looking" contrasts (e.g., av-agent 91.7% vs omitted 8.3%) are not formally tested; add a paired omitted-vs-av test or mark the contrast as descriptive.

10. **Minor numeric checks pass** (all headline means/CIs match the JSON: 56.25/50.0/56.25/50.0 recognition; 12.5/12.5/50.0/91.7/4.2 generation; formal 100% collapse n = 12; explicit−neutral passive −0.25 p = 0.2577). No mismatched figures found, but the register/condition aliasing (item 1) is the main substantive defect.