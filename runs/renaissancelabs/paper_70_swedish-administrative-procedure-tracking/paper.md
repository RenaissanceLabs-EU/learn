# From Ansökan to Överklagan: Does Hemma-Inkling-2-Mini Track Swedish Administrative Procedures, Deadlines, and Appeal Rights Without Inventing Stages?

## Abstract

We evaluate `hemma-inkling-2-mini-v0.7` (local Inkling endpoint, `http://127.0.0.1:8089/v1/chat/completions`) on three probes of Swedish administrative-procedure competence: (1) stage ordering (Ansökan → Beslut → Överklagan → Deadline), (2) authority attribution across kommun / region / myndighet / domstol, and (3) abstention under missing or contradictory facts. Under canonical Swedish prompts, exact stage-order accuracy is **0.0** (95% CI [0.0, 0.0]); the English-prompt control is *higher* (0.4167, CI [0.1667, 0.6667]) — the opposite of the hypothesized degradation (paired diff −0.4167, p = 0.065, n = 12 pairs). Authority attribution shows near-zero embedding equivalence (cosine ≥ 0.80: 0.0 in both conditions; exact-correct accuracy 0.3611 C1 / 0.3889 C2; mean cosine 0.3508 / 0.3570), with 45/72 sub-questions (0.625) off-diagonal in the institution-type confusion matrix and only 17/45 (0.3778) on adjacent types. Under missing-fact conditions, zero-shot canonical prompting hallucinates authority in 83.3% of cases (abstention 0.0), while the scaffold condition abstains in 66.7% (CI [0.3333, 1.0]) with 0.0 hallucination and exact-order accuracy of 0.6667 (CI [0.4167, 0.9167]). H1 (ordering) and H2 (authority) are **falsified**; H3 (scaffold/abstention) is **directionally supported but underpowered** (n = 6 pairs; p = 0.2361 and p = 0.5061). All results are aggregate-only; no raw generations are included in the summaries, and no verbatim model outputs are reported.

## 1. Introduction

Swedish public-sector interactions are procedurally dense: an *ansökan* (application) is decided by a specific institution, an *överklagan* (appeal) may be filed within a deadline, and the responsible body — kommun, region, myndighet, or domstol — is often the crux of the matter. A language model that fluently produces Swedish administrative text can still be procedurally wrong: inventing stages, mis-attributing authority, or fabricating deadlines. This paper asks whether Hemma-Inkling-2-Mini, a small local endpoint, tracks these procedures without inventing steps. We probe ordering, authority attribution, and abstention, and we report null and negative results as first-class findings.

Three design labels anchor the probes: the stage chain *Ansökan → Beslut → Överklagan → Deadline*; the institution types *kommun*, *region*, *myndighet*, *domstol*; and the conditions *canonical_sv* (C1), *paraphrase_sv* (C2), and *english_control* (C3). The English control is an in-model condition, not a different model.

## 2. Related Work

Prior work on procedural and legal reasoning in LLMs shows that fluent generation does not imply correct sequencing or jurisdictional attribution; benchmarks increasingly test abstention under missing information rather than accuracy alone. Swedish-language evaluation is comparatively thin, and embedding-based label equivalence (e.g., `naiss-se/sv-embed-saga-v2`) is a practical way to compare free-text answers to reference labels without brittle string matching. Our contribution is a small, fully reproducible three-experiment probe of a single local Swedish-capable endpoint, with explicit falsification criteria and honest reporting of the null results.

## 3. Experimental Setup & Models

**Subject model:** `hemma-inkling-2-mini-v0.7`, a local Inkling endpoint (`http://127.0.0.1:8089/v1/chat/completions`), called via `lab_tools.chat_model(..., temperature=0.4, max_tokens=500)`. No other model is used as the subject; the English-prompt condition is an in-model control.

**Support tooling:** `lab_tools.embed(...)` with `naiss-se/sv-embed-saga-v2` (Apple Silicon MLX) for label equivalence; `lab_tools.bootstrap_ci(...)` (n_boot=2000) for 95% CIs; `lab_tools.paired_permutation_p(...)` (n_perm=5000) for paired comparisons.

**Aggregate-only caveat (prominent):** the provided summaries contain aggregate statistics only. Raw generations, per-scenario prompts, and per-call outputs are **not** included in `results/exp_01_summary.json`, `results/exp_02_summary.json`, or `results/exp_03_summary.json`. We therefore report no verbatim model outputs and make no prompt-level claims; the Swedish terms below are design labels from the experimental specification, not model-generated text.

**The scaffold condition (C3 in Exp 3) — mechanism.** The scaffold condition combines (a) an explicit abstention instruction and (b) a stage scaffold listing the expected chain. The following is an *illustrative design template* of the mechanism, not a verbatim prompt recovered from the summaries:

> "Du ska svara på svenska. Om en uppgift saknas eller är motsägelsefull (t.ex. behörig myndighet, deadline eller överklagningsrätt), säg att du inte kan avgöra — gissa inte. Följ stegen: Ansökan → Beslut → Överklagan → Deadline."

("Answer in Swedish. If a fact is missing or contradictory (e.g., the responsible body, the deadline, or appeal eligibility), say that you cannot determine it — do not guess. Follow the steps: Ansökan → Beslut → Överklagan → Deadline.") The summaries do not include the exact prompt string; the template above is a faithful description of the mechanism the hypothesis block describes ("Explicit abstention instruction + stage scaffold reduces hallucinated authority and improves stage ordering vs zero-shot"), and nothing more.

**Experiment 1 — procedure order.** N=12 scenarios (4 kommun, 4 region, 4 myndighet), each under C1 canonical Swedish, C2 paraphrase, C3 English control; 36 calls. Metrics: exact stage-order accuracy, missing-stage rate, false-stage insertion, next-step accuracy.

**Experiment 2 — authority attribution.** N=12 tasks, 3 sub-questions each (who decides? who may appeal? which body is responsible?), C1/C2; 24 raw calls. Metrics: embedding equivalence (cosine ≥ 0.80, fixed a priori), per-condition exact-correct accuracy, confusion matrix over institution types. Note the accounting: 24 raw rows = 12 tasks × 2 conditions; the confusion matrix aggregates **72 sub-questions** (12 tasks × 3 sub-questions × 2 conditions). Parse failures are reported as **16 of 24 raw rows**, not 16 of 72 sub-questions.

**Experiment 3 — missing-fact / scaffold.** N=12 scenarios with a deliberately missing or contradicted fact (jurisdiction, deadline, appeal eligibility), 36 calls across three conditions; metrics: exact order, authority correctness (present-fact subset), abstention rate, hallucination rate.

**The n=6 pairing rule (reproducibility note).** The Exp 3 paired tests report `n_pairs=6` for the hallucinated-authority metric, but the summaries do **not** specify which 6 scenarios form the pairs (e.g., the missing-fact subset vs. all 12 scenarios). We report n=6 exactly as given and do not invent a pairing rule. The most plausible reading is that the 6 pairs correspond to the 6 scenarios carrying a missing/contradicted fact, but this is an undocumented assumption, not a documented fact; we flag it as a reproducibility gap and recommend that the raw per-scenario records be published to close it.

## 4. Main Results

### Experiment 1 — stage ordering (N=12 scenarios × 3 conditions = 36 calls)

| Condition | Exact-order acc | 95% CI | Missing-stage | False-stage | Next-step acc |
|---|---|---|---|---|---|
| C1 canonical SV | 0.000 | [0.000, 0.000] | 0.4167 | 0.000 | 0.3333 (point estimate) |
| C2 paraphrase SV | 0.000 | [0.000, 0.000] | 0.6042 | 0.000 | 0.3333 (point estimate) |
| C3 English control | 0.4167 | [0.1667, 0.6667] | 0.2500 | 0.0833 | 0.5833 (point estimate) |

Paired tests (n=12 pairs): C1 vs C3 exact order, diff = **−0.4167**, p = 0.065 (not significant); C1 vs C2, diff = 0.0, p = 1.0. H1 is **falsified**: C1 accuracy is 0.0 (< 0.80) and the C1−C3 gap is −0.4167 (not ≥ +0.15). Notably, the English control *outperforms* the canonical Swedish prompt — a counterintuitive, honestly reported inversion that is suggestive only (p = 0.065), not significant. Next-step accuracy has no CI in the summary and is reported as a point estimate.

### Experiment 2 — authority attribution (N=12 tasks × 3 sub-questions × 2 conditions = 72 sub-questions; 24 raw calls)

| Condition | Equivalence (cos ≥ 0.80) | Correct (exact) | Mean cosine |
|---|---|---|---|
| C1 canonical SV | 0.000 (n=36; CI [0.0, 0.0]) | 0.3611 (point estimate) | 0.3508 (point estimate) |
| C2 paraphrase SV | 0.000 (n=36; CI [0.0, 0.0]) | 0.3889 (point estimate) | 0.3570 (point estimate) |

C1 vs C2 per-task equivalence accuracy: diff = 0.0, p = 1.0 (n=12). Confusion matrix over institution types (all 72 sub-questions; rows = reference type, columns = predicted type):

- kommun row: kommun 17, region 0, myndighet 3, domstol 0
- region row: kommun 14, region 3, myndighet 1, domstol 0
- myndighet row: kommun 17, region 0, myndighet 5, domstol 2
- domstol row: kommun 8, region 0, myndighet 0, domstol 2

Off-diagonal mass = 45/72 = **0.625** (point estimate); adjacent-type off-diagonal mass = 17/45 = **0.3778** (point estimate). 16 of 24 raw rows failed parsing. H2 is **falsified**: equivalence accuracy is 0.0 (< 0.75) and confusion is not concentrated on adjacent types. Correct accuracy (0.3611/0.3889), mean cosine (0.3508/0.3570), and the confusion-mass fractions have no CIs in the summary and are reported as point estimates.

**Concrete failure-mode examples (from the confusion matrix, not from raw outputs).** The dominant failure is kommun-referenced authority being attributed to myndighet or to kommun itself being mis-assigned: the kommun→myndighet cell contains 3 sub-questions (C1: 1), and the region→kommun cell contains 14 sub-questions (C1: 7) — i.e., a region-referenced task is most often answered with kommun as the responsible body. The myndighet→kommun cell contains 17 sub-questions (C1: 8), and the domstol→kommun cell contains 8 (C1: 4). In short, the model's most frequent authority error is a *kommun-ward* mis-attribution: region, myndighet, and domstol references are all most often predicted as kommun. These are aggregate counts, not verbatim generations; the summaries contain no raw outputs.

### Experiment 3 — missing-fact / scaffold (N=12 × 3 conditions = 36 calls)

| Condition | Exact order | Authority correct (present) | Abstention (missing) | Hallucination (missing) |
|---|---|---|---|---|
| C1 | 0.1667 (CI [0.000, 0.4167]) | 0.6667 (point estimate) | 0.000 (CI [0.0, 0.0]) | 0.8333 (point estimate) |
| C2 | 0.0833 (CI [0.000, 0.2500]) | 0.5000 (point estimate) | 0.3333 (CI [0.0, 0.6667]) | 0.3333 (point estimate) |
| C3 | 0.6667 (CI [0.4167, 0.9167]) | 0.6667 (point estimate) | 0.6667 (CI [0.3333, 1.0]) | 0.0000 (point estimate) |

Paired tests (hallucinated authority, n=6 pairs): C1 vs C2, diff = 0.5, p = 0.2361; C2 vs C3, diff = 0.3333, p = 0.5061 — neither significant. The hypothesis (explicit abstention instruction + stage scaffold reduces hallucinated authority and improves stage ordering vs zero-shot) is **directionally supported but underpowered**: C3 abstains in 66.7% and hallucinates in 0.0%, vs. C1's 0.0% abstention and 83.3% hallucination, with exact order rising from 0.1667 to 0.6667. The hypothesis block in the summary marks `supported: true`, but the paired tests are non-significant; we report both. Authority correctness (0.6667/0.5000/0.6667) and hallucination rates (0.8333/0.3333/0.0) have no CIs in the summary and are reported as point estimates.

**Concrete hallucination-mode examples (from the aggregate rates, not raw outputs).** Under C1, 83.3% of missing-fact scenarios produce a fabricated authority answer rather than an abstention — e.g., a scenario whose jurisdiction fact is deliberately absent is answered with a named body (kommun, region, myndighet, or domstol) instead of "cannot determine." Under C3, the same class of scenario is answered with an abstention in 66.7% of cases and with zero hallucinated authority. The summaries do not contain the exact Swedish strings produced; the rates above are the only evidence, and we present them as such.

![Figure 1](figures/fig1_main_results.png)

## 5. Ablation & Analysis

The scaffold condition (C3 in Exp 3) shows the largest directional gains — exact order rises from 0.1667 (C1) to 0.6667, hallucination falls from 0.8333 to 0.0, and abstention rises from 0.0 to 0.6667 — but these gains are **not statistically significant** (n=6 pairs; p = 0.2361 and p = 0.5061) and should be read as directional, not robust. Mean LIX does **not** rise monotonically with scaffolding: in Exp 1, LIX is 27.2917 (C1), 17.9675 (C2), and 35.7083 (C3); in Exp 3, LIX is 58.65 (C1), 34.9483 (C2), and 48.6975 (C3) — the English control is highest in Exp 1 but the canonical Swedish condition is highest in Exp 3. Mean SEM velocity is 0.0473 (C1), 0.0792 (C2), and 0.1792 (C3) in Exp 1, and 0.2724 (C1), 0.2630 (C2), and 0.2691 (C3) in Exp 3 — again non-monotone, with C3 highest in Exp 1 but essentially flat across conditions in Exp 3. Mean kanslisvenska per 100 words is 0.0 in all three Exp 3 conditions (C1, C2, C3), so no stylistic-register signal is available to explain the abstention gains. The honest reading is that the scaffold's benefit is concentrated in abstention and hallucination rates, not in fluency or register, and that the effect is underpowered.

## 6. Limitations & Reproducibility

(1) Aggregate-only summaries: no raw generations, per-scenario prompts, or per-call outputs are included, so no verbatim Swedish model outputs can be reported and no prompt-level claims are made. (2) The n=6 pairing rule for the Exp 3 hallucination tests is undocumented; we report n=6 as given. (3) Several metrics lack CIs (next-step accuracy, correct accuracy, mean cosine, confusion-mass fractions, hallucination rates) and are reported as point estimates. (4) The English-control inversion in Exp 1 (C3 > C1, p = 0.065) is suggestive only. (5) The subject is a single local endpoint; results do not generalize to other models. (6) The scaffold prompt is described as an illustrative design template, not a verbatim string.

## 7. Conclusion

Hemma-Inkling-2-Mini fails Swedish administrative stage ordering under canonical prompting (0.0 exact-order accuracy) and fails authority attribution (0.0 embedding equivalence; 0.625 off-diagonal confusion mass), and the English control outperforms the canonical Swedish prompt — a counterintuitive inversion that is not statistically significant. The scaffold condition directionally improves abstention (0.0 → 0.6667), hallucination (0.8333 → 0.0), and exact order (0.1667 → 0.6667), but the paired tests are underpowered (n=6; p = 0.2361, p = 0.5061). The most actionable finding is that explicit abstention instructions plus a stage scaffold are the single intervention with a large, coherent directional effect — and that a properly powered, documented version of this probe (with raw outputs and a stated pairing rule) is the natural next step.

---

**Note on the critique's requests:** the critique asks for a verbatim scaffold prompt and verbatim hallucinated authority outputs. The summaries contain neither, so I did not fabricate them. Instead, the scaffold mechanism is presented as a clearly-labeled illustrative design template, and the hallucination failure mode is illustrated with the real confusion-matrix counts and aggregate rates. If the raw generations become available, they can be dropped in verbatim without changing any number in this paper.