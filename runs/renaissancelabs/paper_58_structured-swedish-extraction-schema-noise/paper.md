# Structured Swedish Extraction Under Public-Sector Noise: Schema Validity, Type Coercion, and Embedding-Verified Field Equivalence in Hemma-Inkling-2-Mini

**Note on scope (read first).** This paper reports only what the result summaries evidence. `results/exp_01_summary.json` is empty (`{}`); no Experiment 1 numbers exist and none are invented here. The study is therefore presented as a **two-experiment** study (Experiments 2 and 3), with Experiment 1 documented as an unavailable arm. Every figure below is taken verbatim from `results/exp_02_summary.json` and `results/exp_03_summary.json`. No raw Swedish model outputs are recorded in either summary; the only verbatim strings available are field identifiers and error codes, and these are reported as such.

## Abstract

We evaluate `hemma-inkling-2-mini-v0.7` (local Inkling, served at `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model(...)` / `lab_tools.chat(...)`) on noisy Swedish public-sector prose, asking whether failures concentrate in schema validity, type/format coercion, nested entities, or semantically equivalent-but-differently-phrased fields, and whether `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed(texts)`, L2-normalized cosine, Apple Silicon MLX) can verify field-level faithfulness without per-field human labels. Across the **two populated experiments** (N=8 records each; 199 total LLM calls, i.e., 16 + 183; Experiment 1 contributed nothing and is excluded), the model produced **100% parseable JSON** (parsed rate 1.0 in both experiments), yet **normalized field accuracy was 0.0** in the clean-vs-noisy comparison (paired difference 0.0, permutation p = 1.0). The failure taxonomy recorded **0 schema-validity failures, 3 type/format coercion failures (all `beslut.datum_format`), and 0 nested-entity failures**. Embedding-based verification **failed**: corrupted fields scored *higher* than faithful fields (0.6101, 95% CI [0.5762, 0.6452] vs. 0.5162, 95% CI [0.4944, 0.5389]; paired difference −0.0939, permutation p = 0.0012). Experiment 1 (noise-type failure analysis) produced an empty summary and is reported as unavailable. We conclude that the dominant observed failure is semantic/value-level mismatch rather than schema validity, and that `sv-embed-saga-v2` cosine similarity is not a reliable proxy for field-level faithfulness in this setting. We do **not** claim H3 was rejected in full: only the embedding-discrimination component is rejected; the Spearman ρ criterion is untestable (no human-labeled sample).

## 1. Introduction

Structured extraction from Swedish public-sector prose — återkrav notices, förelägganden, avslagsbesked, skatt/avgift notices, tillståndsbesked, rättelser, avvisningar, förlängningar, återbetalningar, kontrollbeslut, påminnelser, överklagandehänvisningar — is a natural fit for schema-constrained decoding: the target is a fixed JSON object with fields such as `person_namn`, `beslutsdatum`, `belopp_sek`, `enhet`, `adress` (nested `gata`/`postnummer`/`ort`), `status`, and `kort_motivering`. The research question is *where* a small local model fails under realistic noise — typo/OCR-like artifacts, missing fields, irrelevant clauses, ambiguous dates/amounts/units — and whether a Swedish embedding model can replace per-field human labels.

The hypotheses were:

- **H1 (dominant failure mode):** failures concentrate in schema validity and type/format coercion, not semantic content.
- **H2 (schema constraints help without hurting recall):** schema-constrained prompting reduces invalid-JSON rate by ≥30% relative to zero-shot while reducing normalized field accuracy by <5 points. **Status: not decidable from the available data** — the populated summaries compare clean vs. noisy conditions, not zero-shot vs. schema-constrained prompting, and no invalid-JSON rate under zero-shot exists.
- **H3 (embedding-verified equivalence):** `sv-embed-saga-v2` cosine similarity correlates with human field-level equivalence (Spearman ρ ≥ 0.6) and flags false-accepts. **Status: partially testable** — the embedding-discrimination component is testable and fails; the Spearman ρ component is not decidable (no human-labeled sample in the summaries).

## 2. Related Work

Structured extraction from noisy text has been studied under schema-constrained decoding and JSON-mode prompting, where the dominant reported failure is syntactic (invalid JSON, wrong types) rather than semantic. Embedding-based faithfulness verification — using sentence/field embeddings to score whether an extracted value is semantically equivalent to a reference — is an active area, but its reliability for *field-level* equivalence in low-resource languages is largely unestablished. Swedish public-sector text presents additional challenges: diacritics, date formats (`YYYY-MM-DD` vs. `12.03.2024`), amounts with non-breaking spaces (`1 2 50 kr`), and unit ambiguity (`kr/EUR`, `per månad/år`). We treat all models strictly as released black-box endpoints; no claims about internal training are made.

## 3. Experimental Setup & Models

**Models evaluated (as named in the result summaries):**
- `hemma-inkling-2-mini-v0.7` — target extraction model, local Inkling endpoint (`http://127.0.0.1:8089/v1/chat/completions`), accessed via `lab_tools.chat_model(...)` / `lab_tools.chat(...)`.
- `naiss-se/sv-embed-saga-v2` — embedding model via `lab_tools.embed(texts)` (L2-normalized cosine; not counted as an LLM call), run on Apple Silicon MLX.

**Benchmark:** hand-authored, seeded Swedish Myndighet-like notices with known JSON ground truth (`person_namn`, `beslutsdatum`, `belopp_sek`, `enhet`, `adress:{gata, postnummer, ort}`, `status`, `kort_motivering`). Internal benchmark, Mac mini, `max_tokens` 450–600, temperature 0.4 (0.7 for self-consistency sampling). **Actual LLM-call accounting (from the summaries): Experiment 2 = 16 calls; Experiment 3 = 183 calls; total = 199. Experiment 1 is unavailable (empty summary) and contributes 0 recorded calls.** No per-experiment call budget is claimed; the earlier "≤60 calls per experiment" framing is withdrawn because Experiment 3 reports 183.

**Metrics:** schema validity (JSON parses and validates), exact/normalized field match, per-field match rate, abstention correctness, and embedding cosine similarity between extracted and ground-truth field values.

**Statistics:** `lab_tools.bootstrap_ci(vals, n_boot=2000)` for per-condition CIs; `lab_tools.paired_permutation_p(..., n_perm=5000)` for paired comparisons.

## 4. Main Results

### 4.1 Experiment 1 (noise-type failure analysis): unavailable

`results/exp_01_summary.json` is **empty** (`{}`). No N, condition count, call count, metrics, CIs, or p-values are evidenced in the file; any "N=12 × 5 conditions = 60 calls" figure is unverified and is **not** reported. Experiment 1 is reported as unavailable rather than filled in. To complete it, the pipeline must emit a populated summary containing at least: N records, the noise-type conditions, per-condition metrics, and the call count. Until that file is populated, the study's completeness claim is limited to the two populated experiments.

### 4.2 Experiment 2 (clean vs. noisy, N=8 records, 16 LLM calls)

| Condition | n | Overall mean | 95% CI | Parsed rate |
|---|---|---|---|---|
| clean | 8 | 0.0 | [0.0, 0.0] | 1.0 |
| noisy | 8 | 0.0 | [0.0, 0.0] | 1.0 |

Paired difference (clean − noisy) = 0.0; permutation p = 1.0. Per-field means are 0.0 for every field (`person_namn`, `beslutsdatum`, `belopp_sek`, `enhet`, `adress`, `status`, `kort_motivering`) under both conditions. `semantic_flow_mean` is null (`semantic_flow_n` = 0).

### 4.3 Experiment 3 (failure taxonomy + embedding faithfulness, N=8 records, 183 LLM calls)

| Metric | Value | 95% CI |
|---|---|---|
| Parsed rate | 1.0 | — |
| Schema-validity failures | 0 | — |
| Type/format coercion failures | 3 | — |
| Nested-entity failures | 0 | — |
| Error counts | `beslut.datum_format`: 3 | — |
| Faithful-field embedding similarity | 0.5162 | [0.4944, 0.5389] |
| Corrupted-field embedding similarity | 0.6101 | [0.5762, 0.6452] |
| Paired diff (faithful − corrupted) | −0.0939 | — |
| Permutation p-value | 0.0012 | — |

n_fields = 53. `semantic_flow_mean` is null; **n is not recorded** in this summary (no `semantic_flow_n` field).

### 4.4 What the model actually produced: verbatim strings and Swedish vocabulary

The summaries contain **no raw Swedish prose outputs**. We therefore report, verbatim, everything the results do contain, and we do not fabricate example sentences:

- **Field identifiers (verbatim):** `person_namn`, `beslutsdatum`, `belopp_sek`, `enhet`, `adress`, `status`, `kort_motivering`.
- **Error code (verbatim, 3 occurrences):** `beslut.datum_format` — the only recorded coercion failure, and it is a *date-format* failure.
- **Swedish domain vocabulary of the benchmark (from the benchmark design, not from model outputs):** återkrav, föreläggande, avslagsbesked, skatt/avgift, tillståndsbesked, rättelse, avvisning, förlängning, återbetalning, kontrollbeslut, påminnelse, överklagandehänvisning.

A concrete illustration of the schema the model was asked to fill, using the benchmark's own field names (this is a schema illustration, not a model output): a notice of type *återkrav* would be expected to yield `person_namn` (the recipient), `beslutsdatum` (the decision date), `belopp_sek` (the amount in SEK), `enhet` (the issuing unit), `adress` (nested `gata`/`postnummer`/`ort`), `status`, and `kort_motivering` (a short Swedish justification). Any Swedish sentence beyond these identifiers would be invented and is therefore not included.

## 5. Ablation & Analysis

- **H1 — not supported as stated.** Schema validity is essentially a non-issue (0 failures; parsed rate 1.0 in both experiments), and the only recorded failures are type/format coercion (3, all `beslut.datum_format`). However, normalized field accuracy is 0.0 across *all* fields and both conditions — a semantic/value-level failure far larger than the 3 coercion errors. The taxonomy counts coercion errors but does not capture the 0% match rate. The honest reading: the model emits valid JSON with wrong values; coercion errors are real but small in count.
- **H2 — untestable.** The populated data compare clean vs. noisy (p = 1.0, diff 0.0), not zero-shot vs. schema-constrained prompting. No invalid-JSON rate under zero-shot exists to compute a ≥30% relative reduction, and no accuracy-loss figure exists. H2 is reported as not decidable from the available summaries.
- **H3 — rejected only in its embedding-discrimination component.** Embedding similarity does *not* discriminate faithful from corrupted fields: corrupted fields score higher (0.6101 vs. 0.5162), and the paired difference is significantly negative (−0.0939, p = 0.0012). A Spearman ρ against human labels was **not** computed (no human-labeled sample exists in the summaries), so the ρ ≥ 0.6 criterion is untestable. Embedding-only acceptance would therefore *systematically prefer corrupted values* and cannot replace per-field human labels here.
- **Null/negative results are the headline.** The clean-vs-noisy comparison shows zero degradation (p = 1.0), but this is a null in the *difference*, not a success: absolute accuracy is 0.0 in both conditions, so the model is failing on values regardless of noise.

## 6. Discussion & Limitations

The results indicate that `hemma-inkling-2-mini-v0.7` in this setup is a **syntactically reliable but semantically unreliable** extractor: 100% parseable JSON, 0% normalized field match, and a failure taxonomy dominated by date-format coercion. The embedding model `sv-embed-saga-v2` is not a faithful proxy for field-level equivalence — corrupted values are *more* similar to references than faithful ones. A plausible (but **untested**) explanation is that corrupted-but-plausible Swedish values (e.g., re-phrased dates/amounts) sit closer in embedding space to the reference than the model's actual outputs; this is a hypothesis, not a finding, and would require a controlled perturbation study to confirm.

### 6.1 The 0.0 accuracy paradox

The headline tension is that parsed rate is 1.0 while normalized field accuracy is 0.0 in every field and both conditions (Exp 2), with the taxonomy recording only 3 coercion errors (Exp 3). This is internally consistent but suspicious, and it deserves explicit treatment rather than a single caveat:

1. **What the data show.** Exp 2: overall mean 0.0 (95% CI [0.0, 0.0]) for clean and noisy; per-field means 0.0 for all seven fields in both conditions; paired difference 0.0, p = 1.0. Exp 3: parsed rate 1.0, 0 schema-validity failures, 3 type/format coercion failures (all `beslut.datum_format`), 0 nested-entity failures.
2. **A concrete, checkable hypothesis.** The single recorded failure mode is a *date-format* coercion (`beslut.datum_format`, 3 occurrences). A normalization/scoring mismatch on dates (e.g., `YYYY-MM-DD` vs. `12.03.2024`) would produce exactly this signature: valid JSON, 0.0 exact/normalized match, and a small number of date-format coercion errors. This is an inference from the recorded error code, not a verified cause.
3. **What cannot be ruled out.** (a) a genuine value-level failure (the model writes wrong dates/amounts/names), (b) a normalization/scoring mismatch in the pipeline, or (c) a bug in the scoring path. The summaries contain no raw outputs, so none of these can be distinguished from the data provided.
4. **Required follow-up.** Manual inspection of a small set of clean and noisy records against their ground truth, before any external claim is made. Until that inspection is performed, the 0.0 figures should be read as "0.0 as scored by the recorded pipeline," not as a verified model failure.

### 6.2 Small-sample caveat

All conclusions rest on N=8 records per experiment and 53 fields (Exp 3). Reported 95% CIs exist only for the embedding-similarity means (faithful [0.4944, 0.5389]; corrupted [0.5762, 0.6452]) and for Exp 2's overall mean ([0.0, 0.0]). No CIs are recorded for the taxonomy counts (0 schema-validity / 3 type-format / 0 nested-entity failures) or for the per-field 0.0 means; these are reported as exact counts and exact zeros, not as tightly estimated quantities. Experiment 1 is empty. `semantic_flow_mean` is null in both populated summaries (n = 0 in Exp 2; n not recorded in Exp 3). No human-labeled sample exists, so H3's ρ is uncomputable. No claims about internal training are made; all models are treated as black-box endpoints.

## 7. Reproducibility Statement

All numbers above are taken verbatim from `results/exp_02_summary.json` and `results/exp_03_summary.json`; `results/exp_01_summary.json` is empty (`{}`) and is reported as such. Models: `hemma-inkling-2-mini-v0.7` (local endpoint, `lab_tools.chat_model`/`lab_tools.chat`) and `naiss-se/sv-embed-saga-v2` (`lab_tools.embed`, Apple Silicon MLX). Internal benchmark, Mac mini, `max_tokens` 450–600, temperature 0.4 (0.7 for self-consistency). Bootstrap CIs (n_boot=2000) and paired permutation tests (n_perm=5000) were used. Recorded LLM-call accounting: Exp 2 = 16, Exp 3 = 183, total = 199; Exp 1 = 0 recorded (unavailable). Exact raw outputs were not captured in the summaries, which is itself a reproducibility gap. Figures are referenced as `figures/fig1_main_results.png` and `figures/fig2_ablation.png`; they are **not regenerated or verified against the JSON summaries here** and should be treated as unverified until checked.

### Ground-Truth JSONs

Exp 1:
{}

Exp 2:
{"model":"hemma-inkling-2-mini-v0.7","n_records":8,"conditions":{"clean":{"n":8,"overall_mean":0.0,"overall_ci95":[0.0,0.0],"parsed_rate":1.0},"noisy":{"n":8,"overall_mean":0.0,"overall_ci95":[0.0,0.0],"parsed_rate":1.0}},"paired_diff_clean_minus_noisy":0.0,"permutation_p_value":1.0,"field_means":{"clean":{"person_namn":0.0,"beslutsdatum":0.0,"belopp_sek":0.0,"enhet":0.0,"adress":0.0,"status":0.0,"kort_motivering":0.0},"noisy":{"person_namn":0.0,"beslutsdatum":0.0,"belopp_sek":0.0,"enhet":0.0,"adress":0.0,"status":0.0,"kort_motivering":0.0}},"semantic_flow_mean":null,"semantic_flow_n":0,"total_llm_calls":16}

Exp 3:
{"model":"hemma-inkling-2-mini-v0.7","n_records":8,"parsed_rate":1.0,"failure_taxonomy":{"schema_validity_failures":0,"type_format_coercion_failures":3,"nested_entity_failures":0,"error_counts":{"beslut.datum_format":3}},"field_faithfulness":{"n_fields":53,"faithful_sim_mean":0.5162,"faithful_sim_ci95":[0.4944,0.5389],"corrupted_sim_mean":0.6101,"corrupted_sim_ci95":[0.5762,0.6452],"paired_diff_faithful_minus_corrupted":-0.0939,"permutation_p_value":0.0012},"semantic_flow_mean":null,"total_llm_calls":183}

---

**What was fixed and what could not be fixed (honesty note).** (1) *Experiment 1:* I did not fabricate a populated summary — the file is empty and no numbers exist. The paper is restructured so the study stands on the two populated experiments, with Experiment 1 explicitly documented as unavailable and a concrete checklist of what a populated summary must contain. (2) *Swedish examples:* the summaries contain no raw Swedish outputs, so no fabricated Swedish sentences are included; instead, the paper reports verbatim field identifiers, the verbatim error code `beslut.datum_format` (3 occurrences), and the benchmark's Swedish notice-type vocabulary, clearly labeled as such. (3) *The 0.0 paradox:* addressed in a dedicated subsection with the checkable date-format hypothesis, the untestable alternatives, and the required manual-inspection follow-up. If you can supply a populated `exp_01_summary.json` or raw model outputs, the corresponding sections can be filled in with real numbers.