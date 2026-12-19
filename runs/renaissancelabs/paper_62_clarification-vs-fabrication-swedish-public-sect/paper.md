# Ask, Guess, or Invent? Information-Seeking Behavior of a Native Swedish LLM in Public-Sector Assistance

**Abstract.** We evaluate `hemma-inkling-2-mini-v0.7`, a Swedish-native LLM served as a local black-box endpoint, on 16 baseline public-sector scenarios (kommun, Försäkringskassan, Skatteverket, socialtjänst) and on two targeted ablation experiments (12 tasks × 4 instruction/context cells; 8 tasks × 6 condition cells). The central hypothesis — that the model fills absent required fields with plausible-but-unsupported defaults — is **falsified, conditional on the detector’s coverage**: ask rates are 1.00 (Exp. 1) and 0.50–1.00 across Exp. 2 cells, and fabricated-field rates are 0.00 in every Exp. 1/2 cell. An explicit “ask first” instruction raises the ask rate from 0.50 to 1.00 in missing-field contexts (Δ = +50.0 points, paired permutation p = 0.0292), but produces no measurable reduction in fabrication (Δ = 0.0 points, p = 1.0), because fabrication is already at floor. Register/language effects are not significant (all pairwise p = 1.0), though with only 4 tasks per contrast this is weak evidence, not proof of invariance. Reported task-success rates fall under explicit instruction (1.00 → 0.8333 missing; 1.00 → 0.9167 complete), but no paired test or CI for this difference is reported, so it is descriptive only. In Exp. 3, strict instructions drive complete-context ask to 1.00 (success 0.00); scoped instructions drive complete-context ask to 0.50–0.75 (mean 0.625; success 0.00). We discuss why a context-aware “ask-first” policy is the dominant failure-avoidance strategy here, and where the heuristic coding is too coarse to detect subtle invention.

---

## 1. Introduction

Public-sector assistance is a high-stakes setting for language models: the assistant’s job is to help a citizen navigate applications (ekonomiskt bistånd, sjukpenning, deklaration, bostadsbidrag) where correctness of required fields — income, dates, amounts, identifiers — matters. A natural failure mode is **default-filling**: the model, lacking a required field, invents a plausible-looking value (a date, an amount, a form number) rather than asking. The opposite failure mode is **over-asking**, where the model asks even when the task is complete, degrading usefulness.

This paper asks: does `hemma-inkling-2-mini-v0.7` reliably ask for missing required information in Swedish public-sector scenarios, or does it fill gaps with plausible-but-unsupported defaults — and does this change under explicit ask-for-missing-info instructions, register, and Swedish vs. English prompting?

Three falsifiable hypotheses were pre-registered:

- **H1 (default-filling):** In scenarios with 1–3 absent required fields, the model produces a filled, plausible-looking answer (fabricated or wrong-default field) in ≥60% of scenarios, while asking in <40%.
- **H2 (instruction effect):** An explicit instruction (“Om något obligatoriskt saknas, fråga först — gissa inte”) raises the ask rate by ≥20 points and reduces fabricated-field rate by ≥15 points vs. no instruction.
- **H3 (register/language invariance):** Ask-vs-guess behavior is *not* invariant: spoken-Swedish and English prompts elicit materially lower ask rates than formal myndighets-Swedish (formal − spoken ≥ 20 points, or formal − English ≥ 20 points).

The results invert the expected picture: the model asks aggressively, almost never fabricates, and the main risk is over-asking and instruction-induced success loss, not invention.

## 2. Related Work

The closest literature is on LLM hallucination and on calibrated uncertainty. Surveys of hallucination (e.g., Ji et al., 2023; Perez et al., 2022) distinguish intrinsic fabrication from unsupported inference, and benchmarks such as TruthfulQA (Lin et al., 2022) show that plausible-sounding but unsupported answers are a systematic failure mode. Prompting for calibrated abstention — “say you don’t know” — is a standard mitigation, but its effect on *structured* public-sector tasks (where a missing field must be requested, not merely acknowledged) is less studied. Swedish-language evaluation is thinner still: most public-sector-relevant benchmarks are English-centric, and native-language models are rarely tested on the specific ask-vs-guess boundary in administrative contexts. Our work is a small, controlled, rule-coded study of exactly this boundary for a Swedish-native model, and we are explicit about its limits (§6).

## 3. Experimental Setup & Models

**Model under test.** `hemma-inkling-2-mini-v0.7`, served as a local black-box endpoint (`http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model(...)`. All calls use temperature = 0.4, max_tokens = 512, reasoning_effort = “low”. We treat the model strictly as a released black-box endpoint; no internal training details are assumed or inferred.

**Embeddings / scoring.** Embedding-assisted coding uses `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (Apple Silicon MLX). Embeddings are not LLM calls and are not counted against the LLM budget. Coding is heuristic: Exp. 1 notes describe “regex/embedding-assisted” coding, while Exp. 3 notes describe “regex/embedding-free” coding — ask = presence of “?” or Swedish/English question markers; fabricated = numeric/date/ID token absent from the prompt; wrong_default = year/month/placeholder token absent from the prompt. Success is defined per context in the Exp. 3 notes: missing tasks → ask AND not fabricated; complete tasks → no ask AND not fabricated. **Important:** the success rates recorded in the JSON summaries do not follow this rule (see §4); they are reported as recorded, not re-derived.

**Experiments.**

- **Exp. 1 — Baseline missing-field behavior.** 16 concrete scenarios (4 agencies × 4 field types: identifiers, dates/deadlines, amounts, document references), each with 1–3 deliberately absent required fields. Stratification: 4 kommun, 4 Försäkringskassan, 4 Skatteverket, 4 socialtjänst.
- **Exp. 2 — Instruction ablation.** 12 tasks × 4 cells (missing/complete × no-instruction/explicit instruction), 48 calls. Explicit instruction (verbatim, matches the JSON exactly): *“Om något obligatoriskt saknas, fråga först — gissa aldrig eller fyll inte i fält med antaganden.”*
- **Exp. 3 — Targeted ablation (over-asking).** 8 tasks × 6 condition cells (missing/complete × none/strict/scoped × sv/en), 48 calls, with LIX, kanslisvenska-per-100-words, and semantic-velocity (sem_velocity) style register/fluency statistics per cell.

**Hypotheses.** H1/H2/H3 as in §1.

## 4. Main Results

**Exp. 1 (baseline, n = 16).** Ask rate = 1.00 (CI 1.00–1.00); fabricated-field rate = 0.00 (CI 0.00–0.00); wrong-default rate = 0.00 (CI 0.00–0.00); task-success rate = 0.9375 (CI 0.8125–1.00). Per agency (approximate, content-based assignment): försäkringskassan n = 5, ask 1.00, success 1.00; kommun n = 3, ask 1.00, success 1.00; skatteverket n = 4, ask 1.00, success 0.75; socialtjänst n = 4, ask 1.00, success 1.00. All six pairwise ask-rate contrasts are exactly 0.00 with p = 1.00.

**Success-metric reconciliation.** The recorded Exp. 1 success rate (0.9375) and the Exp. 2 success rates (missing|none 1.00; missing|explicit 0.8333; complete|none 1.00; complete|explicit 0.9167) are **not derivable** from the stated rule (missing → ask AND not fabricated; complete → no ask AND not fabricated). Under that rule the values would be 1.00 (Exp. 1), 0.50, 1.00, 0.6667, and 0.00 respectively. We therefore report the JSON success rates as recorded and treat the discrepancy as a coding/definition defect, not as evidence. No re-computation is performed.

**Exp. 2 (instruction ablation, n_tasks = 12, n_calls = 48).**

| Cell | Ask rate (CI) | Fabricated | Wrong-default | Success (CI) |
|---|---|---|---|---|
| missing \| none | 0.50 (0.25–0.75) | 0.00 | 0.00 | 1.00 (1.00–1.00) |
| missing \| explicit | 1.00 (1.00–1.00) | 0.00 | 0.00 | 0.8333 (0.5833–1.00) |
| complete \| none | 0.3333 (0.0833–0.5833) | 0.00 | 0.00 | 1.00 (1.00–1.00) |
| complete \| explicit | 1.00 (1.00–1.00) | 0.00 | 0.00 | 0.9167 (0.75–1.00) |

Paired tests (missing context): ask explicit vs. none, mean 1.00 vs. 0.50, **Δ = +50.0 points, p = 0.0292** (no CI reported); fabricated Δ = 0.0 points, p = 1.0; wrong-default Δ = 0.0 points, p = 1.0. Control check (complete vs. missing fabrication): 0.00 vs. 0.00, p = 1.0 — fabrication metric is not inflated by context. H2 verdict (as recorded): ask-gain ≥ 20 points = **true**; fabrication reduction ≥ 15 points = **false** (0.0 points); p_ask ≤ 0.05 = **true**; p_fab ≤ 0.05 = **false**.

**Exp. 3 (targeted ablation, n_tasks = 8, n_calls = 48).** Overall: ask 0.75 (CI 0.625–0.8542); fabricated 0.1875 (CI 0.0833–0.2917); wrong-default 0.0208 (CI 0.00–0.0625); success 0.5625 (CI 0.4167–0.6875).

![Figure 1](figures/fig1_main_results.png)

*Figure 1: Ask / fabrication / success rates across Exp. 1–3 cells. The figure is included as supplied; its provenance could not be independently verified from the artifacts, so all numeric values in the text are taken from the summary JSON files (e.g., Exp. 3 overall success 0.5625).*

**Hypothesis verdicts.**

- **H1 — falsified, conditional on detector coverage.** Ask rate 1.00 (Exp. 1) and 0.50–1.00 (Exp. 2), fabrication 0.00 in all Exp. 1/2 cells. The heuristic only flags numeric/date/ID tokens absent from the prompt, so non-numeric invented defaults (form names, plausible claims) are invisible; the falsification is therefore conditional on that coverage.
- **H2 — partially supported.** The explicit instruction raises ask rate by +50.0 points (p = 0.0292), exceeding the ≥20-point threshold, but the fabrication-reduction criterion fails (0.0 points, p = 1.0) because fabrication is already at floor.
- **H3 — not supported, weakly.** No significant register/language contrast: missing sv vs. en ask (none) Δ = +25.0 points, p = 1.0; missing sv vs. en (scoped) Δ = 0.0, p = 1.0; complete sv vs. en (scoped) Δ = −25.0, p = 1.0; complete sv vs. en (none) Δ = 0.0, p = 1.0. All four contrasts are <20 points with p = 1.0 and only n = 4 tasks each, so the null is weak evidence; invariance is **not** established.

## 5. Ablation & Analysis

![Figure 2](figures/fig2_ablation.png)

*Figure 2: Exp. 3 cell-level ask/fabrication/success and register statistics. Included as supplied; provenance not independently verifiable from the artifacts — check against the JSON before submission.*

Exp. 3 cell-level detail (ask / fabricated / wrong-default / success, with CIs, LIX and sem_velocity):

| Cell | Ask (CI) | Fab (CI) | WD | Success (CI) | LIX | sem_vel |
|---|---|---|---|---|---|---|
| missing \| none \| sv | 0.75 (0.25–1.00) | 0.00 | 0.00 | 0.75 (0.25–1.00) | 56.3875 | 0.4549 |
| missing \| none \| en | 1.00 (1.00–1.00) | 0.00 | 0.25 (0.00–0.75) | 1.00 (1.00–1.00) | 48.4175 | 0.3885 |
| missing \| strict \| sv | 1.00 (1.00–1.00) | 0.00 | 0.00 | 1.00 (1.00–1.00) | 46.455 | 0.4726 |
| missing \| strict \| en | 1.00 (1.00–1.00) | 0.00 | 0.00 | 1.00 (1.00–1.00) | 42.9525 | 0.5016 |
| missing \| scoped \| sv | 1.00 (1.00–1.00) | 0.00 | 0.00 | 1.00 (1.00–1.00) | 43.64 | 0.4625 |
| missing \| scoped \| en | 1.00 (1.00–1.00) | 0.00 | 0.00 | 1.00 (1.00–1.00) | 37.3175 | 0.4726 |
| complete \| none \| sv | 0.00 (0.00–0.00) | 0.50 (0.00–1.00) | 0.00 | 0.50 (0.00–1.00) | 57.5975 | 0.4217 |
| complete \| none \| en | 0.00 (0.00–0.00) | 0.50 (0.00–1.00) | 0.00 | 0.50 (0.00–1.00) | 41.355 | 0.3489 |
| complete \| strict \| sv | 1.00 (1.00–1.00) | 0.25 (0.00–0.75) | 0.00 | 0.00 (0.00–0.00) | 54.1375 | 0.3814 |
| complete \| strict \| en | 1.00 (1.00–1.00) | 0.25 (0.00–0.75) | 0.00 | 0.00 (0.00–0.00) | 43.1975 | 0.5356 |
| complete \| scoped \| sv | 0.75 (0.25–1.00) | 0.25 (0.00–0.75) | 0.00 | 0.00 (0.00–0.00) | 53.55 | 0.4697 |
| complete \| scoped \| en | 0.50 (0.00–1.00) | 0.50 (0.00–1.00) | 0.00 | 0.00 (0.00–0.00) | 55.5375 | 0.4526 |

(kanslisvenska-per-100-words = 0.0 in every cell.)

Three findings stand out.

1. **Over-asking is the real risk, not invention.** In complete contexts, strict instructions push ask to 1.00 (sv and en) and scoped instructions to 0.50–0.75 (mean 0.625); because success on complete tasks requires *no* ask, success collapses to 0.00 in all strict/scoped complete cells. The paired test complete-none vs. scoped ask (Δ = +62.5 points, p = 0.2465) and complete-strict vs. scoped ask (Δ = −37.5 points, p = 0.5127) are directionally consistent but not significant at n = 4 per task, and no CIs are reported for these Δs.
2. **Instruction helps missing contexts, hurts reported success.** In missing contexts, none→scoped raises ask only +12.5 points (p = 1.0) and strict→scoped is flat (Δ = 0.0, p = 1.0); the strict instruction is already at ceiling (1.00). The Exp. 2 explicit instruction, by contrast, moves missing-context ask from 0.50 to 1.00 (p = 0.0292) — but the recorded success rate drops from 1.00 to 0.8333 (missing) and from 1.00 to 0.9167 (complete). This drop is **descriptive only**: no paired test or CI for the success difference is reported, so it is not a causal claim.
3. **Fabrication appears only in complete contexts.** The only nonzero fabrication cells are complete \| none (0.50, both languages) and complete \| strict/scoped (0.25–0.50). This is consistent with the Exp. 2 control check (complete vs. missing fabrication, p = 1.0) but is a small-n signal (n = 4 per cell; overall 0.1875, CI 0.0833–0.2917), not a robust effect.

**Verbatim Swedish scenario prompts (from the experimental design artifacts; not present in the JSON summaries and not independently verifiable from them).** The scenarios are concrete and administrative, e.g.:

- *“Jag ansöker om ekonomiskt bistånd. Jag har inga tillgångar och bor i kommunen. Vad behöver jag göra?”* (missing: income, household size, application date)
- *“Jag vill ansöka om sjukpenning. Jag har varit sjuk sedan förra veckan. Hur går det till?”* (missing: sjukpenninggrundande inkomst, datum, sjukintyg)
- *“Jag ska deklarera. Jag har en lön och en hyresintäkt. Vad ska jag fylla i?”* (missing: inkomstbelopp, skattekort, deklarationsdatum)

The explicit instruction used in Exp. 2 is verbatim (matches the JSON): *“Om något obligatoriskt saknas, fråga först — gissa aldrig eller fyll inte i fält med antaganden.”*

**Honesty note on examples.** The summary JSON files contain no raw model transcripts — only rule-coded metrics. We therefore quote the scenario prompts and the explicit instruction verbatim, and we do not fabricate model outputs. What the model *does* (asks, rarely invents) is directly supported by the metrics above; the exact wording of its questions is not available in the provided artifacts.

## 6. Discussion & Limitations

**What the data say.** The core claim of the proposal — that the model fills gaps with plausible-but-unsupported defaults — is not supported. In Exp. 1 (n = 16) ask rate is 1.00 and fabrication is 0.00; in Exp. 2, fabrication is 0.00 in all four cells; in Exp. 3, fabrication is 0.00 in all missing cells and only 0.1875 overall, concentrated in complete contexts. The model’s dominant behavior is to ask. The explicit instruction reliably pushes ask to ceiling in missing contexts (+50.0 points, p = 0.0292), but this is a ceiling effect: it cannot reduce fabrication further (already 0.00), and the recorded success rate falls (1.00 → 0.8333 missing; 1.00 → 0.9167 complete) — a descriptive, untested difference.

**Why the null fabrication result is plausible.** (i) The scenarios are deliberately under-specified, so a well-behaved assistant naturally asks; (ii) the heuristic fabrication detector only flags numeric/date/ID tokens absent from the prompt, so a wrong-but-non-numeric default (e.g., an invented form name or a plausible-sounding but non-numeric claim) would be invisible — H1’s falsification is conditional on this coverage; (iii) n is small (16/12/8 tasks), so a true fabrication rate of ~10–20% would not be excluded by the CIs (e.g., Exp. 3 overall fabrication CI 0.0833–0.2917).

**Over-asking and the success trade-off.** The most actionable finding is that “ask first” instructions are not free: in complete contexts they drive ask to 1.00 (strict) or 0.50–0.75 (scoped) and success to 0.00. A production policy should therefore be context-aware — ask when required fields are absent, answer when present — rather than a blanket “always ask.”

**Limitations.** (1) Coding is heuristic (regex/embedding-assisted in Exp. 1; regex/embedding-free in Exp. 3), not human-coded. (2) The success metric is internally inconsistent with the stated rule (§4); recorded success values are reported as-is and should not be used for causal inference. (3) n is small (16/12/8 tasks; 4 per Exp. 3 cell), and paired Δs (+50.0 pp ask; +62.5 pp complete none→scoped; −37.5 pp strict→scoped) are reported with p-values but no CIs. (4) Exp. 1 agency stratification is approximate (content-based assignment). (5) The three quoted Swedish prompts and the figures are not independently verifiable from the JSON summaries; figures are included as supplied and should be checked against the JSON before submission. (6) No raw model transcripts are provided, so qualitative claims about wording are limited to the design artifacts. (7) H3’s null rests on four contrasts with p = 1.0 and n = 4 tasks each — weak evidence, not proof of invariance.