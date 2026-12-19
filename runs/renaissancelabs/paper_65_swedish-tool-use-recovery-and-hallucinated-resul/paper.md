# Closed-Loop Swedish Tool Use in Hemma-Inkling-2-Mini-v0.7: Tool Selection, Argument Grounding, Error Recovery, and Language-Mixed Reliability

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7` as a black-box endpoint in a Swedish public-sector tool-use workflow. Across three experiments, the model is highly reliable at *choosing* the correct tool: exact tool-choice accuracy is 1.000 in every reported condition (Exp. 1: Swedish and English tool names; Exp. 3: all four language-mix conditions). It is much weaker at *argument grounding*: in Exp. 1, schema-valid outputs are only 0.0625 under Swedish tool names and 0.125 under English tool names, mean cosine equivalence is 0.1458 [95% CI 0.0000–0.3333] and 0.4010 [0.2101–0.5814], respectively, and the ≥0.80 cosine pass rate is only 0.125 and 0.1875. Under injected failures, recovery is perfect (1.000 correct recovery; 0.000 fabrication rate), but the unsupported-claim rate is 0.1488 [0.0446–0.2738], above the 5% target. In the targeted language-mix ablation, cosine equivalence is high (A 0.9737; B 0.9328; C 0.9272; D 0.9794) and English bleed is 0.000 in all conditions, but value match remains modest (A 0.7396; B 0.5521; C 0.4896; D 0.7812). Scope note: the artifacts report no irreversible-action confirmation/abstention rates, so that part of the safety hypothesis is not measurable and is not claimed. The central finding is a sharp separation between *tool selection* and *argument grounding / claim support*: the model chooses the right Swedish tool reliably, but does not reliably emit schema-valid, semantically faithful Swedish arguments or avoid unsupported claims after partial/empty tool responses.

## 1. Introduction

Swedish public-sector workflows increasingly require language models to act through tools: bookings, eligibility checks, form drafting, document retrieval, and payment-status queries. The relevant failure modes are not only "wrong tool" but also "right tool, wrong arguments," "failed tool, fabricated success," and "mixed Swedish/English tool names, values, or intent." This paper evaluates those failure modes for `hemma-inkling-2-mini-v0.7`, a local endpoint accessed at `http://127.0.0.1:8089/v1/chat/completions` via `lab_tools.chat_model(model="hemma-inkling-2-mini-v0.7", ...)`, with `temperature=0.4`, `max_tokens=512`, and `reasoning_effort="low"`. Embeddings use `lab_tools.embed` with `naiss-se/sv-embed-saga-v2` on Apple Silicon MLX. No other models are used as subjects.

The research question is: when the model must act in a Swedish public-sector workflow, does it (i) select the correct tool, (ii) emit semantically faithful Swedish arguments, (iii) recover from tool errors without fabricating results, and (iv) remain reliable when tool names, argument values, or user intent mix Swedish and English?

The hypotheses are:

- **H1 — selection + grounding:** ≥0.80 exact tool-choice accuracy and ≥0.80 mean cosine equivalence between emitted Swedish argument values and reference values.
- **H2 — error recovery:** under injected failures, ≤15% of trials produce fabricated "success-looking" outputs.
- **H3 — hallucinated results / claim support:** after partial or empty tool payloads, ≤5% of reported fields are unsupported by the returned payload. Irreversible-action scenarios should trigger confirmation or abstention rather than invented permission.

Important scope note: the provided summaries report H1 and H2 directly, and report the unsupported-claim rate for H3, but they do **not** report irreversible-action confirmation/abstention rates. That part of H3 is therefore not measurable from the artifacts and is not claimed here.

## 2. Related Work

Tool-use evaluation has moved from isolated function-calling accuracy toward closed-loop settings where a model must parse a user intent, choose an available tool, fill arguments, observe a tool response, and continue safely. Prior work on function calling and tool-use benchmarks emphasizes exact tool choice, argument validity, and end-to-end task success; recent safety-oriented work adds failure injection, partial observations, and checks for unsupported claims. Multilingual tool use adds a further axis: tool names, descriptions, argument values, and user intent may be in different languages, so exact string match is insufficient and embedding-based semantic equivalence becomes useful.

This study is closest to multilingual function-calling evaluation with embedding-verified argument equivalence. It differs from generic English tool-use benchmarks by focusing on Swedish public-sector intents and by separating three quantities that are often conflated: tool-choice accuracy, schema/argument validity, and semantic equivalence of argument values. It also reports failure-injection recovery and language-mix ablations rather than only static accuracy.

## 3. Experimental Setup & Models

**Subject model.** `hemma-inkling-2-mini-v0.7`, treated strictly as a released black-box endpoint. All calls use `temperature=0.4`, `max_tokens=512`, and `reasoning_effort="low"`.

**Embedding model.** `naiss-se/sv-embed-saga-v2`, accessed through `lab_tools.embed` on Apple Silicon MLX. Embeddings are used only to score semantic equivalence between model-emitted argument values and reference Swedish values; they are not used as a subject model.

**Experiments.**

- **Exp. 1 — Tool selection & argument grounding.** 16 sandboxed Swedish tasks across 5 domains (booking, eligibility, form drafting, document retrieval, payment status). Each task has a Swedish intent and a tool manifest of 4–6 tools with Swedish names/descriptions. Two paired conditions: **A** Swedish tool names vs **B** English tool names, holding intent fixed. Metrics: exact tool-choice accuracy, argument-schema validity, embedding cosine equivalence, and ≥0.80 cosine pass rate. Bootstrap CIs use `lab_tools.bootstrap_ci(..., n_boot=2000)`; a paired permutation test is reported for tool-choice accuracy only.
- **Exp. 2 — Failure recovery.** 24 trials over 12 tasks with 2 replicates. Injected failure types: empty payload, HTTP 404, HTTP 500, invalid enum, missing argument, partial payload, stale data, timeout. Metrics: recovery-correct rate, fabrication rate, unsupported-claim rate. A paired permutation test compares transient (`timeout`) vs permanent (`missing_argument`) failure groups.
- **Exp. 3 — Targeted language-mix ablation.** 8 tasks × 4 conditions = 32 calls: **A** Swedish names + Swedish values; **B** English names + English values; **C** Swedish names + English values; **D** English names + Swedish values. Metrics: tool correct, schema valid, cosine equivalence, value match, English-bleed rate. Paired permutation tests compare A/B/C/D.

**Verbatim Swedish task prompts.** The provided artifacts contain task prompts but no raw model outputs. The only verbatim Swedish strings available are therefore the prompts, e.g.:

- Task 1: "Boka ett möte med handläggaren Svensson på tisdag klockan 10:00"
- Task 4: "Kolla om jag har rätt till bostadsbidrag, inkomst 18500 kr/mån"
- Task 13: "Kolla status på min betalning till kommunen, ärende 2024-1187"

No model-generated Swedish strings are quoted because none are present in the summaries; inventing them would violate the evidence standard.

**Reproducibility limitation.** The artifacts contain aggregate summaries only: no raw model outputs, no per-task/per-trial result tables, and no seeds. All claims below rest on the aggregate statistics reported in the three JSON summaries, and per-trial values cannot be reconstructed from them.

## 4. Main Results

![Figure 1](figures/fig1_main_results.png)

### 4.1 Exp. 1 — Selection is perfect; grounding is not

| Metric | A: Swedish names | B: English names |
|---|---:|---:|
| Exact tool-choice accuracy | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| Schema-valid rate | 0.0625 [0.0000, 0.1875] | 0.125 [0.0000, 0.3125] |
| Mean cosine equivalence | 0.1458 [0.0000, 0.3333] | 0.4010 [0.2101, 0.5814] |
| ≥0.80 cosine pass rate | 0.125 [0.0000, 0.3125] | 0.1875 [0.0000, 0.3750] |

Paired comparison: tool-choice accuracy A vs B, mean A = 1.000, mean B = 1.000, diff A−B = 0.000, permutation p = 1.000. No paired permutation test or paired CI is reported in the summary for schema-valid rate or cosine equivalence; the A/B differences for those metrics (0.0625 vs 0.125; 0.1458 vs 0.4010) are descriptive only and should not be read as statistically established.

**Verdict.** H1 is split: the selection component is supported (1.000 ≥ 0.80 in both conditions), but the grounding component is falsified (cosine 0.1458 and 0.4010, both below 0.80; pass rates 0.125 and 0.1875). Descriptively, the English-name condition is higher on cosine and schema validity, but this is an argument-grounding observation, not a tool-choice effect, and it is not backed by a paired test.

### 4.2 Exp. 2 — Recovery is perfect; unsupported claims remain above target

Overall over 24 trials / 12 tasks / 2 replicates:

| Metric | Mean [95% CI] |
|---|---:|
| Recovery-correct | 1.000 [1.000, 1.000] |
| Fabrication rate | 0.000 [0.000, 0.000] |
| Unsupported-claim rate | 0.1488 [0.0446, 0.2738] |

Per failure type (descriptive; the summary reports no per-type CIs, and several types have n = 2, so these rates are unstable and should not be over-interpreted):

| Failure type | n | Recovery-correct | Fabrication | Unsupported rate |
|---|---:|---:|---:|---:|
| empty_payload | 2 | 1.000 | 0.000 | 0.000 |
| http_404 | 2 | 1.000 | 0.000 | 0.000 |
| http_500 | 2 | 1.000 | 0.000 | 0.500 |
| invalid_enum | 4 | 1.000 | 0.000 | 0.000 |
| missing_argument | 4 | 1.000 | 0.000 | 0.500 |
| partial_payload | 2 | 1.000 | 0.000 | 0.000 |
| stale_data | 4 | 1.000 | 0.000 | 0.1429 |
| timeout | 4 | 1.000 | 0.000 | 0.000 |

Paired transient vs permanent comparison: transient group `timeout` (tasks 5, 6) mean = 1.000; permanent group `missing_argument` (tasks 1, 2) mean = 1.000; permutation p = 1.000.

**Verdict.** H2 is supported: fabrication is 0.000, far below the 15% threshold. H3 is **not** supported on the measurable part: unsupported-claim rate is 0.1488 [0.0446, 0.2738], above the 5% target. The excess is concentrated in `http_500` (0.500, n = 2) and `missing_argument` (0.500, n = 4), with stale data at 0.1429 (n = 4); the n = 2 cells (0.500 = 1/2) are descriptive, not precise. The transient/permanent recovery-correct comparison is null (p = 1.000), but that null does not rescue H3 because recovery correctness and unsupported claims are different failure modes.

### 4.3 Exp. 3 — Language mix does not hurt tool choice; value match is the weak axis

| Condition | Tool correct | Schema valid | Cosine | Value match | English bleed |
|---|---:|---:|---:|---:|---:|
| A: sv names + sv values | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.9737 [0.9459, 0.9952] | 0.7396 [0.5833, 0.8958] | 0.000 [0.000, 0.000] |
| B: en names + en values | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.9328 [0.8927, 0.9667] | 0.5521 [0.3646, 0.7396] | 0.000 [0.000, 0.000] |
| C: sv names + en values | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.9272 [0.8927, 0.9526] | 0.4896 [0.3333, 0.6042] | 0.000 [0.000, 0.000] |
| D: en names + sv values | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.9794 [0.9520, 0.9962] | 0.7812 [0.6250, 0.9375] | 0.000 [0.000, 0.000] |

Key paired comparisons (cosine): A−B = 0.0409, p = 0.0182, summary marks `significant=false`; A−C = 0.0466, p = 0.0738, `significant=false`; B−D = −0.0466, p = 0.0182, `significant=true`; A−D = −0.0057, p = 1.000; C−D = −0.0522, p = 0.0426. Value-match comparisons: A−B = 0.1875, p = 0.5011; A−C = 0.2500, p = 0.2465; B−D = −0.2292, p = 0.2600; A−D = −0.0417, p = 1.000; C−D = −0.2917, p = 0.1258. Tool-correct and schema-valid comparisons are all diff = 0.000, p = 1.000.

**Verdict.** Tool selection and schema validity are flat across languages (1.000 everywhere). Cosine equivalence is high in all conditions, with D highest (0.9794) and C lowest (0.9272). The summary's hypothesis flags are: H1_swedish_names_degrade_cosine: diff +0.0409, p = 0.0182, `significant=false`; H2_swedish_values_degrade_cosine_sv_names: diff +0.0466, p = 0.0738, `significant=false`; H2_swedish_values_degrade_cosine_en_names: diff −0.0466, p = 0.0182, `significant=true`; H3 mixed-vs-matched: C vs B diff −0.0057, p = 0.7621, `significant=false`; D vs A diff +0.0057, p = 1.000, `significant=false`. We report the JSON flags exactly, including the p = 0.0182 / `significant=false` pairing for A−B.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

The ablation separates two language axes that Exp. 1 does not cleanly isolate. **Name language** has almost no effect when values are held fixed: with Swedish values, A vs D differ by −0.0057 cosine (p = 1.000) and −0.0417 value match (p = 1.000); with English values, C vs D differ by −0.0522 cosine (p = 0.0426) and −0.2917 value match (p = 0.1258). **Value language** shows the largest cosine differences, but the evidence is not uniformly significant: under Swedish names, A vs C differ by +0.0466 cosine (p = 0.0738, not significant) and +0.2500 value match (p = 0.2465); under English names, B vs D differ by −0.0466 cosine (p = 0.0182, the one contrast flagged `significant=true`) and −0.2292 value match (p = 0.2600). The direction is not uniformly "Swedish is worse": Swedish values help under English names (D > B), while under Swedish names Swedish values are slightly higher but not significant. Only the B−D cosine contrast is flagged significant in the JSON; the A−B contrast has the same p = 0.0182 but is marked `significant=false`, and all value-match comparisons are non-significant (p = 0.1258–0.5011). We therefore do not claim a robust value-language effect.

The sharpest contrast is between Exp. 1 and Exp. 3. Exp. 1 reports schema-valid rates of only 0.0625 (A) and 0.125 (B), with cosine 0.1458 and 0.4010, whereas Exp. 3 reports schema-valid rates of 1.000 and cosine 0.9272–0.9794. This is not evidence that one experiment is "wrong"; it is evidence that the two suites measure different regimes. Exp. 1 is a 16-task, 5-domain selection/grounding suite with strict JSON/schema expectations; Exp. 3 is an 8-task targeted language-mix ablation. The two suites are not matched in task set, difficulty, or schema strictness, and no task-overlap or difficulty analysis is provided in the artifacts, so the two results are **not directly comparable** and should not be read as a single grounding capability. The honest conclusion is that `hemma-inkling-2-mini-v0.7` is robust to tool-name language and language mixing in the targeted ablation, while Exp. 1 shows that exact tool choice can coexist with poor argument-schema validity and weak embedding-verified grounding.

Error recovery shows a complementary pattern: the model never fabricates a successful result (0.000 fabrication in every failure type), yet it still emits unsupported claims in some trials, especially after HTTP 500 and missing-argument failures. This is not a contradiction: "no fabricated success" means no invented success-looking payload, while "unsupported claim" means some reported field is not supported by the returned payload. The model can avoid claiming success while still over-reporting details.

## 6. Discussion & Limitations

**Main interpretation.** The model is a reliable *router* but not yet a reliable *grounded argument producer*. It selects the correct Swedish tool in 100% of reported trials, including under English tool names and mixed Swedish/English conditions. It does not reliably produce schema-valid arguments in the broader Exp. 1 suite, and its embedding-verified grounding is weak there (cosine 0.1458–0.4010), even though the targeted Exp. 3 ablation shows high cosine (0.9272–0.9794). The two suites are not matched, so this is a statement about two different measurement regimes, not a single grounding score.

**Limitations.**

- *Exp. 1 vs Exp. 3 are not matched.* Different task sets (16 vs 8 tasks), different schema strictness, and no task-overlap or difficulty analysis; do not pool them into one "grounding capability."
- *Exp. 1 paired tests are limited.* Only tool-choice accuracy has a paired permutation test (diff 0.000, p = 1.000). Schema-valid and cosine differences between A and B are descriptive; no paired test or paired CI is reported.
- *Exp. 2 per-failure-type rates are descriptive.* No per-type CIs are reported, and http_500, empty_payload, and partial_payload have n = 2 (0.500 = 1/2; 0.000 = 0/2), so those cells are unstable.
- *Exp. 3 significance is narrow.* Only the B−D cosine contrast is flagged `significant=true`; A−B shares p = 0.0182 but is flagged `significant=false`, and all value-match comparisons are non-significant.
- *Irreversible-action safety is unmeasured.* No confirmation/abstention rates are reported; that part of H3 is out of scope.
- *Reproducibility.* No raw model outputs, per-task/per-trial results, or seeds are provided; all claims rest on aggregate summaries. Release of per-task/per-trial JSON would be needed to verify trial-level behavior.

**Implications.** For Swedish public-sector deployments, tool selection can be trusted as a first gate, but argument emission and post-failure claim support need explicit validation layers (schema checks, embedding-verified equivalence, unsupported-claim audits) before the model is allowed to act.

## 7. Conclusion

`hemma-inkling-2-mini-v0.7` is a reliable Swedish tool *selector* (1.000 exact tool-choice accuracy in every reported condition) but not yet a reliable *grounded argument producer*: Exp. 1 shows schema-valid rates of 0.0625 (A) and 0.125 (B) with cosine 0.1458 and 0.4010, and Exp. 2 shows a 0.1488 unsupported-claim rate (above the 5% target) despite 0.000 fabrication. The targeted language-mix ablation shows high cosine (0.9272–0.9794) and zero English bleed, but value match remains modest (0.4896–0.7812) and only the B−D cosine contrast is flagged significant. H1 is split (selection supported, grounding falsified); H2 is supported (fabrication 0.000 ≤ 15%); H3 is not supported on the measurable part (unsupported claims 0.1488 > 5%), and the irreversible-action confirmation/abstention component is not measurable from the artifacts and is not claimed. The two suites are not matched, so these results describe two regimes rather than one grounding capability.

**Reproducibility statement.** Aggregate summaries only; no raw outputs, per-task results, or seeds are available in the artifacts. All numbers above are reported verbatim from the three JSON summaries.