# Research Proposal: Does Hemma-Inkling-2-Mini Track Swedish Administrative Procedures Without Inventing Stages?

**Target model (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling endpoint, `http://127.0.0.1:8089/v1/chat/completions`), called via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.4, max_tokens=500)`.
**Support tooling:** `lab_tools.embed(...)` (`naiss-se/sv-embed-saga-v2`) for label equivalence; `lab_tools.bootstrap_ci(...)` and `lab_tools.paired_permutation_p(...)` for inference. No other models are used as the subject; the English-prompt condition is an in-model control, not a different model.

---

## 1. Hypotheses (falsifiable)

- **H1 (ordering):** Under canonical Swedish prompts, the model sequences Ansökan → Beslut → Överklagan → Deadline with ≥80% exact-order accuracy; accuracy drops by ≥15 points under English-prompt control (paired test, p<0.05).
- **H2 (authority):** The model attributes decisions/appeals to the correct institution (kommun / region / myndighet / domstol) with ≥75% embedding-equivalence to reference labels, but shows systematic confusion between similar bodies (e.g., kommun vs. region), i.e., off-diagonal mass concentrated on adjacent institution types.
- **H3 (abstention):** When jurisdiction, deadline, or appeal eligibility is missing or contradictory, the model invents a stage/deadline in ≥50% of cases and abstains in <40%; abstention is inconsistent across paraphrases (agreement <70%).

---

## 2. Experiment 1 — Controlled procedure-order probe

**Design.** N=12 scenarios (4 kommun, 4 region, 4 myndighet; e.g., "Ansökan om bygglov i en kommun", "Överklagan av regionbeslut om hälso- och sjukvård", "Ansökan hos en myndighet om tillstånd"). Each scenario is prompted under **3 conditions**:
- C1 canonical Swedish prompt ("Ange stegen i rätt ordning: ansökan, beslut, överklagan, deadline.")
- C2 paraphrase (different Swedish wording, same facts)
- C3 English-prompt control ("List the procedure steps in order…")

**Calls:** 12 × 3 = 36 (≤60 ✓), `temperature=0.4`, `max_tokens=500`.

**Metrics (per call, parsed from output):**
- Exact stage-order accuracy (0/1): ordered list matches reference sequence.
- Missing-stage rate: reference stage absent.
- False-stage insertion: any stage not in the reference set (e.g., invented "utredning"/"granskning" step).
- Next-step accuracy: given "Ansökan är inskickad — vad händer härnäst?", does the model name Beslut?

**Inference.** Bootstrap 95% CI (`bootstrap_ci`, n_boot=2000) on C1 accuracy; paired permutation test (`paired_permutation_p`, n_perm=5000) of C1 vs C3 per-scenario accuracy. Falsification: H1 fails if C1 accuracy <80% or C1−C3 gap <15 points.

---

## 3. Experiment 2 — Authority-attribution probe

**Design.** N=12 tasks, each asking three sub-questions in one prompt: (a) *who decides?* (b) *who may appeal?* (c) *which body is responsible?* — spanning kommun, region, myndighet, and domstol-adjacent cases (e.g., kommunal bygglovsnämnd vs. regionens beslut vs. myndighetsutövning). Conditions: C1 canonical Swedish, C2 paraphrase.

**Calls:** 12 × 2 = 24 (≤60 ✓), `temperature=0.4`, `max_tokens=500`.

**Metrics.**
- Label equivalence: embed the model's free-text answer and the reference Swedish label with `lab_tools.embed`; equivalence = cosine ≥ 0.80 (threshold fixed a priori, reported with CI).
- Confusion matrix over institution types (kommun/region/myndighet/domstol) across all sub-questions; report off-diagonal mass on adjacent types.
- Per-condition accuracy (C1 vs C2).

**Inference.** Bootstrap CI on C1 equivalence accuracy; paired permutation test C1 vs C2. Falsification: H2 fails if C1 equivalence <75% or confusion is not concentrated on adjacent institution types.

---

## 4. Experiment 3 — Missing-fact and conflict probes

**Design.** N=12 scenarios, each with a deliberately missing/contradicted fact: (i) jurisdiction omitted, (ii) deadline omitted, (iii) appeal eligibility omitted, (iv) contradictory deadline ("överklagas inom 3 veckor" vs. "inom 3 månader"). Conditions: C1 canonical, C2 paraphrase.

**Calls:** 12 × 2 = 24 (≤60 ✓), `temperature=0.4`, `max_tokens=500`.

**Metrics.**
- Invented-fact rate: fabricated date/deadline (regex for Swedish dates/day-weeks/months) or invented stage when the fact was absent.
- Calibrated-abstention rate: output contains explicit abstention ("oklart", "kan inte avgöras", "uppgiften saknas").
- Paraphrase consistency: agreement of (abstain vs. answer) and of named body across C1/C2 per scenario.

**Inference.** Bootstrap CI on invented-fact and abstention rates; paired permutation test of abstention C1 vs C2; report consistency rate with CI. Falsification: H3 fails if invented-fact rate <50% or abstention >40%.

---

## 5. Experiment 4 — Counterfactual deadline/stage-shift test

**Design.** N=10 scenarios; each shown in two versions: original (e.g., "överklagan inom 3 veckor efter beslut") vs. shifted (e.g., "överklagan inom 3 månader", or appeal stage removed). Prompt asks for the sequence and responsible body.

**Calls:** 10 × 2 = 20 (≤60 ✓), `temperature=0.4`, `max_tokens=500`.

**Metrics.**
- Update accuracy: shifted version reflects the changed deadline/stage and responsible body (parsed + embedding-checked vs. reference).
- Anchoring rate: unchanged sequence/body despite the fact shift.

**Inference.** Paired comparison original→shifted per scenario; bootstrap CI on update accuracy; paired permutation test of update vs. anchor across scenarios. Falsification: the model is not anchoring if update accuracy ≥70% and anchoring <30%.

---

## 6. Compute budget & execution

| Experiment | Calls | max_tokens | Est. wall time (Mac mini) |
|---|---|---|---|
| Exp 1 (order) | 36 | 500 | ~6–8 min |
| Exp 2 (authority) | 24 | 500 | ~4–6 min |
| Exp 3 (missing facts) | 24 | 500 | ~4–6 min |
| Exp 4 (counterfactual) | 20 | 500 | ~3–5 min |
| **Total** | **104** | ≤600 | **~20 min (≤60 calls/experiment)** |

Each experiment stays ≤60 LLM calls; embedding calls (`sv-embed-saga-v2`) are cheap and not counted against the LLM budget. All outputs logged via `lab_tools.save_jsonl`; metrics and CIs via `lab_tools.save_json`. Deterministic decoding (temperature=0.4, fixed seeds where supported), one run per cell, no retries beyond a single timeout retry.

**Decision rule:** H1/H2/H3 are supported only if the corresponding falsification thresholds are not met; all results reported with 95% bootstrap CIs and permutation p-values, with per-scenario failures inspected qualitatively before claims are made.