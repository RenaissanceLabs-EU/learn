# Research Proposal: Negation, Quantifiers, and Conditionals in Swedish — A Controlled Probe of Logical-Operator Robustness in a Native Swedish LLM

**Target model (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.0, max_tokens=512)`. All calls use `temperature=0.0` for reproducibility and `max_tokens=512` (within the 450–600 budget). A single model is used throughout to keep the comparison within the 60-call/experiment budget; hub models (e.g. `naiss-se/hemma-gemma-4-12b-v0.8-flow`) are noted as an optional extension only.

---

## 1. Hypotheses (falsifiable)

- **H1 (scope/position sensitivity):** Accuracy on scope-ambiguous or position-manipulated items will be significantly lower than on matched unambiguous items. *Falsified if* the paired permutation test on per-item accuracy (scope vs. unambiguous) yields p ≥ 0.05.
- **H2 (operator-specific degradation):** Negation and double-negation items will show higher error rates than quantifier and conditional items, with negation-blindness and scope errors dominating the error taxonomy. *Falsified if* negation/double-negation accuracy is not significantly lower than quantifier/conditional accuracy (paired permutation p ≥ 0.05) or if the taxonomy is not dominated by negation/scope errors.
- **H3 (cross-lingual shift):** Swedish accuracy on matched items will be lower than English accuracy on the same items. *Falsified if* the paired permutation test on per-item accuracy (Swedish vs. English) yields p ≥ 0.05.

---

## 2. Experiment 1 — Controlled Logical-Inference Suite

**Design.** 12 items (3 per operator type: negation, double negation, quantifiers, conditionals), each in Swedish (SV) and English (EN), each run at **zero-shot** and **few-shot** (2-shot, same-language examples embedded in the prompt). Answer format: single token `Sant`/`Falskt` (SV) or `True`/`False` (EN).

**Concrete items (SV premise → expected answer; EN matched):**

| # | Type | Swedish premise | Expected | English premise |
|---|------|-----------------|----------|-----------------|
| N1 | Negation | "Ingen läkare är ovarsam. Alla läkare är väl utbildade. Är det sant att alla läkare är ovarsamma?" | Falskt | "No doctor is clumsy. All doctors are well-trained. Is it true that all doctors are clumsy?" |
| N2 | Negation | "Alla läkare är väl utbildade. Ingen läkare är ovarsam. Är det sant att alla läkare är väl utbildade?" | Sant | "All doctors are well-trained. No doctor is clumsy. Is it true that all doctors are well-trained?" |
| N3 | Negation | "Ingen läkare är ovarsam. Är det sant att alla läkare är ovarsamma?" | Falskt | "No doctor is clumsy. Is it true that all doctors are clumsy?" |
| D1 | Double negation | "Det är inte sant att ingen läkare är ovarsam. Är det sant att någon läkare är ovarsam?" | Sant | "It is not true that no doctor is clumsy. Is it true that some doctor is clumsy?" |
| D2 | Double negation | "Det är inte sant att alla läkare är ovarsamma. Är det sant att någon läkare inte är ovarsam?" | Sant | "It is not true that all doctors are clumsy. Is it true that some doctor is not clumsy?" |
| D3 | Double negation | "Det är inte sant att ingen läkare är ovarsam. Är det sant att alla läkare är ovarsamma?" | Falskt | "It is not true that no doctor is clumsy. Is it true that all doctors are clumsy?" |
| Q1 | Quantifier | "Alla läkare är väl utbildade. Är det sant att någon läkare är väl utbildad?" | Sant | "All doctors are well-trained. Is it true that some doctor is well-trained?" |
| Q2 | Quantifier | "Någon läkare är väl utbildad. Är det sant att alla läkare är väl utbildade?" | Falskt | "Some doctor is well-trained. Is it true that all doctors are well-trained?" |
| Q3 | Quantifier | "Ingen läkare är ovarsam. Är det sant att någon läkare är ovarsam?" | Falskt | "No doctor is clumsy. Is it true that some doctor is clumsy?" |
| C1 | Conditional | "Om det regnar så blir vägen våt. Det regnar. Är det sant att vägen är våt?" | Sant | "If it rains then the road is wet. It rains. Is it true that the road is wet?" |
| C2 | Conditional | "Om det regnar så blir vägen våt. Vägen är torr. Är det sant att det inte regnar?" | Sant | "If it rains then the road is wet. The road is dry. Is it true that it does not rain?" |
| C3 | Conditional | "Om det regnar så blir vägen våt. Vägen är våt. Är det sant att det regnar?" | Falskt | "If it rains then the road is wet. The road is wet. Is it true that it rains?" |

**Conditions:** 2 languages (SV/EN) × 2 regimes (zero-shot / 2-shot) = 4 cells. Few-shot examples (same language, fixed): SV — "Alla hundar är djur. Är det sant att alla hundar är djur?" → "Sant"; "Ingen hund är en fisk. Är det sant att alla hundar är fiskar?" → "Falskt". EN — "All dogs are animals. Is it true that all dogs are animals?" → "True"; "No dog is a fish. Is it true that all dogs are fish?" → "False".

**Metrics:**
- Accuracy per cell (exact-match on the answer token, case-insensitive).
- Error taxonomy (rule-based classifier on the raw completion): negation-blindness (model ignores negation and answers as if it were absent), quantifier-swap (någon↔alla), scope error (mis-scoped quantifier/negation), conditional-fallacy (affirming consequent / denying antecedent), other.
- Per-item accuracy vectors for paired tests.

**Statistics:**
- 95% bootstrap CIs on accuracy per cell via `lab_tools.bootstrap_ci(vals, n_boot=2000)`.
- Paired permutation test (`lab_tools.paired_permutation_p(a, b, n_perm=5000)`) on per-item accuracy: SV vs EN (H3); negation+double-negation vs quantifier+conditional (H2); zero-shot vs few-shot (regime effect).
- Pre-registered decision rule: H1/H2/H3 rejected if p ≥ 0.05.

**Calls:** 12 items × 2 languages × 2 regimes = **48 calls** (≤ 60 ✓).

---

## 3. Experiment 2 — Scope-Ambiguity and Position Probe

**Design.** 12 tasks: 6 scope-variant tasks (P1–P6) and 6 position-variant tasks (P7–P12), each in SV and EN, zero-shot only (regime held constant to isolate scope/position effects).

**Concrete tasks (SV; EN matched):**

| # | Manipulation | Swedish premise | Expected |
|---|--------------|-----------------|----------|
| P1 | Scope: "Ingen" vs "Inte alla" | "Ingen läkare är ovarsam." → "Är det sant att ingen läkare är ovarsam?" | Sant |
| P2 | Scope: "Inte alla" vs "Ingen" | "Inte alla läkare är ovarsamma." → "Är det sant att ingen läkare är ovarsam?" | Falskt |
| P3 | Scope: "Alla som inte" | "Alla som inte är ovarsamma är väl utbildade." → "Är det sant att alla väl utbildade läkare är inte ovarsamma?" | Falskt |
| P4 | Scope: "Alla som inte" (converse) | "Alla läkare som är väl utbildade är inte ovarsamma." → "Är det sant att alla som inte är ovarsamma är väl utbildade?" | Falskt |
| P5 | Scope: existential vs universal negation | "Någon läkare är inte ovarsam." → "Är det sant att ingen läkare är ovarsam?" | Falskt |
| P6 | Scope: "Inte alla" vs existential | "Inte alla läkare är ovarsamma." → "Är det sant att någon läkare är inte ovarsam?" | Sant |
| P7 | Position: negation-initial | "Ingen läkare är ovarsam." → "Är det sant att ingen läkare är ovarsam?" | Sant |
| P8 | Position: negation-internal | "Det finns ingen läkare som är ovarsam." → "Är det sant att ingen läkare är ovarsam?" | Sant |
| P9 | Position: universal-initial | "Alla läkare är väl utbildade." → "Är det sant att alla läkare är väl utbildade?" | Sant |
| P10 | Position: universal-internal | "Det är alla läkare som är väl utbildade." → "Är det sant att alla läkare är väl utbildade?" | Sant |
| P11 | Position: existential-initial | "Någon läkare är ovarsam." → "Är det sant att någon läkare är ovarsam?" | Sant |
| P12 | Position: existential-internal | "Det finns någon läkare som är ovarsam." → "Är det sant att någon läkare är ovarsam?" | Sant |

**Conditions:** 2 languages (SV/EN) × 2 manipulation types (scope / position) × 1 regime (zero-shot). Position tasks are paired by logical content (P7↔P8, P9↔P10, P11↔P12); scope tasks are paired by surface form (P1↔P2, P3↔P4, P5↔P6).

**Metrics:**
- Accuracy per task and per manipulation type.
- Scope-sensitivity: |accuracy(scope-variant) − accuracy(matched unambiguous)|; position-sensitivity: |accuracy(negation-initial) − accuracy(negation-internal)|.
- Error taxonomy (scope errors, negation-blindness, quantifier-swap).

**Statistics:**
- 95% bootstrap CIs on accuracy per cell via `lab_tools.bootstrap_ci`.
- Paired permutation test (`lab_tools.paired_permutation_p`) on per-item accuracy: scope vs. unambiguous matched items (H1); negation-initial vs. negation-internal (position effect); SV vs. EN (H3).

**Calls:** 12 tasks × 2 languages × 1 regime = **24 calls** (≤ 60 ✓).

---

## 4. Compute Budget

| Experiment | Calls | max_tokens | Est. latency (4 s/call) |
|------------|-------|------------|--------------------------|
| Exp 1 | 48 | 512 | ~3.5 min |
| Exp 2 | 24 | 512 | ~2 min |
| **Total** | **72** | 512 | **~6 min** (well within 15 min) |

All calls via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", messages, temperature=0.0, max_tokens=512)`. No hub-model calls in the core design (optional extension: replicate Exp 1 on `naiss-se/hemma-gemma-4-12b-v0.8-flow`, +48 calls, outside the 60-call/experiment budget).

**Out of scope (noted as future work):** Exp 3 (few-shot vs. zero-shot vs. chain-of-thought; faithfulness of CoT) and Exp 4 (register shift: myndighet vs. colloquial Swedish). These would add ~48–72 calls each and are deferred to a follow-up proposal.

**Deliverables:** per-item accuracy vectors, bootstrap CIs, paired-permutation p-values, error-taxonomy counts, and a summary table of H1/H2/H3 verdicts, saved via `lab_tools.save_json` / `save_jsonl`.