# Peer Review & Provenance Audit

## Provenance check (draft vs. JSON)

**Exp 1 (order bias):** Numbers match — 6 permutations × (acc 0.0, macro-F1 0.0, n=12, n_errors=12, CI [0,0]); `mean_task_delta` = 0.0; all 12 task deltas (sent_01–04, top_01–04, int_01–04) = 0.0; 15 pair tests all mean_diff 0.0 / p 1.0 / p_holm 1.0. One unsupported line: “By task type, intent, sentiment, and topic are all 0.0 for every permutation” is not an explicit JSON field (only task-level deltas); it is an inference, not a reported summary.

**Exp 2 (balance/recency):** Matches — n=72, overall acc 0.0, CI [0,0], parse_failures=72; by_balance 50/50/70/30/90/10 each n=24, acc 0.0; by_order majority_last/minority_last n=36, acc 0.0; pred_majority_rate 0.0 both; paired comparison n_pairs=36, mean_diff 0.0, permutation_p 1.0; logistic coefficients [-18.3263, -1.7572, -5.1431], log_loss 9.999999722180686e-10. All as reported.

**Exp 3 (formats):** Matches — all four formats n=12, acc 1.0, CI [1,1], parse_rate 1.0, errors 0; latencies 2.0641/2.0415/1.9212/3.1578 s; parse methods json/bare_word/bare_word/answer_tag; 6 pair tests all null; by_type all 1.0; parse_failure_examples empty.

No numeric mismatches found.

## Unsupported / overstated claims

1. **Causal attribution to the pipeline is not evidenced.** The draft repeatedly concludes the zero-accuracy results are “tied to the prompt/parsing pipeline” and that the model is not generally incapable of Swedish classification. This is an inference: Exp 1 reports only `n_errors` (not parse-failure counts), Exp 2 reports parse failures but no raw outputs, and Exp 3’s success does not isolate which prompt/parser component failed. This should be reframed as a hypothesis, not a conclusion.
2. **“H1 is falsified”** overstates a null. With all permutations at 0.0 accuracy, the test has no power; the correct statement is “H1 is untestable/not supported,” not falsified.
3. **Logistic regression** is presented with coefficients and log_loss but no SEs/CIs and with zero positive outcomes; it is degenerate (intercept ≈ -18.3, log_loss ≈ 1e-9). It must be labeled descriptive-only, as the draft does, but should be removed or clearly quarantined from any bias claim.
4. **H3** is named but entirely absent; the embedding model is never used in any reported summary. Do not imply the similarity-mediation hypothesis was “not testable from the provided summaries” as a finding — it is simply unreported.

## Missing / weak elements

- No raw generations or parse-failure examples for Exp 1/2 (Exp 3’s are empty); failure mode is uninspectable.
- No CIs for Exp 3 latency, Exp 1 task deltas, or Exp 2 logistic coefficients; all accuracy CIs are degenerate [0,0]/[1,1].
- No power analysis; n=12 tasks / 72 records is small.
- No explicit pre-registered decision rule, parser spec, seeds, or exact-match definition.
- Reproducibility statement is truncated (“lab_too…”) and omits code/config/data availability.
- Figures are linked but not provided; do not cite them as evidence.

## Required revisions

1. Rewrite the central claim as “measurement-pipeline failure suspected,” with raw outputs/parse-failure examples added or the claim removed.
2. Fix Exp 1 by reporting parse-failure counts and inspecting a sample of raw outputs; rerun Exp 1/2 with the working format from Exp 3.
3. Add embedding-similarity analysis (or drop H3 entirely).
4. Add CIs/SEs for latency and logistic coefficients, or remove them; add a power statement.
5. Complete the reproducibility statement and provide the figures or remove the links.

**Verdict:** Do not accept as a results paper. Acceptable only as a clearly labeled pipeline-failure report after the above fixes; the current draft risks being read as evidence about Swedish ICL robustness when it is not.