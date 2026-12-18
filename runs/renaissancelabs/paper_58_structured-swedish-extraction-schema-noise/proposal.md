# Research Proposal: Structured Swedish Extraction Under Public-Sector Noise

**Target model:** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model(...)` / `lab_tools.chat(...)`
**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(texts)` (L2-normalized cosine; not counted as an LLM call)
**Date/setting:** Internal benchmark, Mac mini, ≤60 LLM calls per experiment, `max_tokens=450–600`, temperature 0.4 (0.7 for self-consistency sampling).

---

## 1. Hypotheses

- **H1 (dominant failure mode):** Under noise, `hemma-inkling-2-mini-v0.7` fails primarily on *schema validity and type/format coercion* (invalid JSON, wrong types, unparseable dates/amounts), not on semantic content. Falsifiable: if ≥50% of failures are semantically wrong-but-valid fields (normalized field mismatch with valid JSON), H1 is rejected.
- **H2 (schema constraints help without hurting recall):** Schema-constrained prompting reduces invalid-JSON rate by ≥30% relative to zero-shot while reducing normalized field accuracy by <5 points (paired bootstrap CI on the difference excludes 0 or stays within ±5 pts). Falsifiable: if validity gain <30% or accuracy loss >5 pts, H2 is rejected.
- **H3 (embedding-verified equivalence):** `sv-embed-saga-v2` cosine similarity between extracted and ground-truth field values correlates with human field-level equivalence (Spearman ρ ≥ 0.6 on a stratified human-labeled sample), and embedding-based acceptance flags a large fraction of false-accepts (wording differs, meaning differs). Falsifiable: if ρ < 0.6, embedding-only verification is not a reliable proxy and per-field human labels are required.

---

## 2. Experiment 1 — Noise-Type Failure Analysis (N=12 records × 5 conditions = 60 calls)

**Model:** `hemma-inkling-2-mini-v0.7` (exact ID as named in the Research Question).

**Benchmark construction (hand-authored, seeded):** 12 Myndighet-like Swedish notices, each with a known JSON ground truth:
`{person_namn, beslutsdatum, belopp_sek, enhet, adress:{gata, postnummer, ort}, status, kort_motivering}`.

Concrete record types (12): återkrav notice, föreläggande, avslagsbesked, skatt/avgift notice, tillståndsbesked, rättelse, avvisning, förlängning, återbetalning, kontrollbeslut, påminnelse, överklagandehänvisning.

**Conditions (5 × 12 = 60 calls):**
1. Clean baseline (verbatim notice)
2. Typo/OCR-like artifacts (e.g., "beslutsdatum: 12.03.2024" → "beslutsdatum: 12.03.2024", "belopp: 1 2 50 kr", stray punctuation)
3. Missing fields (1–2 fields deleted from the notice)
4. Irrelevant clauses (2–3 distractor sentences about unrelated matters inserted)
5. Ambiguous dates/amounts/units (e.g., "i mars", "ca 2 000", "kr/EUR", "per månad/år")

**Prompt (zero-shot, schema in system message):**
> System: "Du extraherar fält från svensk myndighetsprosa. Svara ENDAST med giltig JSON enligt schemat. Om ett fält saknas/är tvetydigt, sätt det till null och ange 'okandt' i 'okandt_falt'."
> User: `<notice text>` + schema (field names, types, enums for `status`, date format `YYYY-MM-DD`, amount in SEK as number).

**Metrics per record:**
- Schema validity: JSON parses AND validates against the JSON schema (boolean).
- Exact match: string-equality after normalization (case, diacritics, whitespace, date-format, number formatting).
- Normalized field match: per-field boolean; mean over fields.
- Abstention: fraction of fields correctly set to null/`okandt` on missing/ambiguous inputs.

**Statistics:**
- `lab_tools.bootstrap_ci(vals, n_boot=2000)` for each metric per condition (95% CI).
- `lab_tools.paired_permutation_p(clean_scores, noise_scores, n_perm=5000)` for each noise type vs. clean baseline (paired by record).
- Failure-mode decomposition: classify each failure as invalid-JSON / type-coercion / semantic-mismatch / abstention-error; report proportions with bootstrap CIs.

---

## 3. Experiment 2 — Prompting Conditions (N=6 records × 4 conditions + self-consistency = 48 calls)

**Model:** `hemma-inkling-2-mini-v0.7`. **Records:** 6 fixed clean records (subset of Exp 1) + 3 records for self-consistency.

**Conditions (48 LLM calls):**
| Condition | Calls | Detail |
|---|---|---|
| Zero-shot | 6 | Schema in system prompt, temp 0.4 |
| Few-shot | 6 | 2 hand-written exemplars (clean→JSON), temp 0.4 |
| Schema-constrained | 6 | Strict schema + "return only JSON, no prose", temp 0.4 |
| Retrieval-augmented few-shot | 6 | Retrieve 2 exemplars via `lab_tools.embed` (cosine over exemplar pool), temp 0.4 |
| Self-consistency | 24 | 3 records × 8 samples (temp 0.7), majority vote over normalized JSON |

**Metrics:** schema validity rate, normalized field accuracy, semantic recall (fraction of non-null ground-truth fields correctly extracted), abstention correctness.

**Statistics:**
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000): each condition vs. zero-shot, per metric.
- Self-consistency: majority-vote accuracy vs. single-sample accuracy on the 3 records (paired permutation).
- H2 test: validity gain of schema-constrained vs. zero-shot (paired bootstrap CI on the difference); accuracy loss <5 pts required.

---

## 4. Compute Budget (Mac mini, ≤15 min/experiment)

| Experiment | LLM calls | max_tokens | Approx. time |
|---|---|---|---|
| Exp 1 (noise × 5 conditions) | 60 | 600 | ~12–14 min |
| Exp 2 (5 conditions) | 48 | 600 | ~10–12 min |
| Embeddings (RAG retrieval, Exp 4 validation) | 0 (non-LLM) | — | seconds |

Self-consistency uses 8 samples × 3 records (24 calls) rather than 8 × 12, to stay within budget; this is the one deliberate deviation from the suggested "8 samples" design and is flagged as a limitation.

**Planned extensions (not in this budget):** Exp 3 (field-type mixed-effects model: enums, dates, money/units, nested addresses, negation, anaphora) and Exp 4/5 (human-labeled embedding-equivalence validation; selective-prediction risk-coverage with paired bootstrap CIs). These reuse the Exp 1/2 outputs; Exp 4 additionally requires ~40 human-labeled fields and ~80 embedding comparisons.

**Key risks:** (a) local model may emit prose around JSON — mitigated by "return only JSON" + parse-with-fallback; (b) 12 records is small for per-noise-type CIs — mitigated by paired design and bootstrap CIs, and by reporting effect sizes, not just p-values; (c) hand-authored benchmark may not generalize — mitigated by keeping records Myndighet-like and reporting per-record results.