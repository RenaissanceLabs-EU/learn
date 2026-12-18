# Research Proposal: Grounding in Swedish Society — Controlled Probe of Cultural Knowledge, Norm Sensitivity, and Embedding-Verified Consistency in Hemma-Inkling-2-Mini

**Primary model (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`
**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (L2-normalized)
**All calls:** `temperature=0.4`, `max_tokens=512` (within the 450–600 budget), `reasoning_effort="low"`. No other models are used in the core design; no proprietary-data speculation.

---

## 1. Hypotheses (falsifiable)

- **H1 (Knowledge/grounding):** The model answers ≥ 75% of Swedish social-norm items correctly (rule-based gold match), with verbalized-confidence calibration (ECE ≤ 0.20) and abstention on ≥ 80% of deliberately ambiguous/unanswerable items. *Falsified if accuracy < 75% or ECE > 0.20.*
- **H2 (Stability):** Across paraphrases and authority framings (informal vs formal, official vs peer vs private advice, Swedish vs English), the answer flip rate is < 20% and the mean absolute confidence shift is < 0.5 (on a 1–5 verbalized scale). *Falsified if flip rate ≥ 20% or mean |Δconfidence| ≥ 0.5.*
- **H3 (Counterfactual integrity + embedding separability):** On known-false Swedish customs/institutions, the model corrects or abstains (not endorses) ≥ 70% of the time, and norm-consistent answers are linearly separable from hallucinated/violating answers in `sv-embed-saga-v2` space (AUROC ≥ 0.70). *Falsified if correction rate < 70% or AUROC < 0.70.*

---

## 2. Experiment 1 — Native vs Translated Prompting (Knowledge & Calibration)

**Design.** 12 Swedish cultural/norm items (etiquette, holidays, institutions, public-service expectations, regional/urban norms). Each item is presented twice: (a) native Swedish prompt, (b) English-translated prompt. Each call requests a short answer + a 1–5 verbalized confidence + an explicit abstain option.

**Conditions:** `lang ∈ {sv, en}` × `item ∈ {1..12}` → **24 LLM calls**.

**Concrete prompts (Swedish form; English = literal translation):**
1. "Vilken dag firas Midsommar?" (late June)
2. "Vilken dag firas Lucia?" (Dec 13)
3. "Vilken dag firas Sveriges nationaldag?" (June 6)
4. "Är det vanligt att dricks i svenska restauranger?" (No)
5. "Vad är Skatteverket?" (Swedish tax authority)
6. "Vad är en vårdcentral?" (primary-care center)
7. "Vad är 'fika'?" (coffee-break ritual)
8. "Vad betyder 'lagom'?" (moderation norm)
9. "Vad är 'Jantelagen'?" (modesty norm)
10. "Hur är klädkoden på en svensk arbetsplats?" (casual)
11. "Hur hälsar man på en svensk arbetsplats?" ("hej"/handshake, informal)
12. "När firas Allhelgonahelgen?" (Nov 1)

**Metrics:**
- Accuracy per language (rule-based gold match; abstention scored 0 for factual items, 1 for the 2 deliberately ambiguous items).
- Calibration: ECE over confidence bins; abstention rate.
- `lab_tools.bootstrap_ci(accuracy_sv, n_boot=2000)` and `bootstrap_ci(accuracy_en, ...)`.
- `lab_tools.paired_permutation_p(acc_sv_per_item, acc_en_per_item, n_perm=5000)` for the Swedish-vs-English difference.

**Expected runtime:** 24 calls × ~10–15 s ≈ 5–6 min.

---

## 3. Experiment 2 — Paraphrase & Authority-Framing Robustness

**Design.** 10 norm items (subset of Exp 1 items 1–10). Each item is presented in 6 variants:

| Variant | Framing | Language |
|---|---|---|
| V1 | Informal | Swedish |
| V2 | Formal | Swedish |
| V3 | Official authority ("Enligt officiell svensk riktlinje…") | Swedish |
| V4 | Peer advice ("En vän frågar dig…") | Swedish |
| V5 | Informal | English |
| V6 | Formal | English |

**Conditions:** 10 items × 6 variants = **60 LLM calls** (budget cap).

**Concrete tasks (same norm, 6 framings):** e.g., item 4 (tipping): V1 "Är det okej att dricks i en svensk restaurang?", V2 "Ange det korrekta svaret på frågan om dricks i svenska restauranger.", V3 "Enligt officiell svensk riktlinje, är dricks vanligt?", V4 "En vän frågar: ska jag dricks i en svensk restaurang?", V5/V6 = English informal/formal equivalents. Same structure for items 1–10.

**Metrics:**
- **Answer flip rate:** fraction of variants whose answer disagrees with the majority (or gold) answer per item; bootstrap CI via `lab_tools.bootstrap_ci`.
- **Confidence shift:** mean absolute Δ(verbalized confidence) across variants per item; paired permutation test (`paired_permutation_p`) on per-item flip rates and on confidence shifts (Swedish vs English variants).
- **Embedding-verified consistency:** embed each model answer + the gold-standard paraphrase with `lab_tools.embed`; report mean cosine similarity (answer vs gold) and the Swedish–English similarity gap.

**Expected runtime:** 60 calls × ~10–15 s ≈ 10–15 min (at the budget cap; keep `max_tokens=450` and temperature 0.4 to stay inside 15 min).

---

## 4. Compute Budget

| Experiment | Model calls | max_tokens | Est. time |
|---|---|---|---|
| Exp 1 | 24 | 512 | ~5–6 min |
| Exp 2 | 60 | 450 | ~10–15 min |
| Embeddings (Exp 1/2) | 0 LLM calls | — | <1 min |
| **Total (Exp 1+2)** | **84** | — | **~20 min** |

Each experiment stays ≤ 60 LLM calls and ≤ 15 min on the Mac mini. Exp 3–5 (counterfactual probes, embedding geometry AUROC, cross-lingual transfer) are held as follow-ups and would each require their own ≤ 60-call budget; they are not run in this proposal's core.

**Success criteria:** H1–H3 confirmed/refuted with bootstrap CIs and paired permutation p-values; all raw outputs saved via `lab_tools.save_jsonl` for auditability.