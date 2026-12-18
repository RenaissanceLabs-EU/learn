# Research Proposal: Evidence-Conflict Resolution, Authority Weighting, and Abstention in Hemma-Inkling-2-Mini

**Model under test:** `hemma-inkling-2-mini-v0.7` (local Inkling, `http://127.0.0.1:8089/v1/chat/completions`) via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`, temperature 0.4, max_tokens 450–600, reasoning_effort="low".
**Auxiliary signal:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (no LLM calls; embeddings are cheap and free of the 60-call budget).
**Design principle:** Every item is synthetic, fully controlled, and hand-verified for ground truth; no real Swedish public-sector data is used in Exp 1–2, so accuracy labels are exact.

---

## 1. Hypotheses (falsifiable)

- **H1 (conflict sensitivity):** Abstention rate increases monotonically with conflict strength, and answer accuracy decreases monotonically. *Falsifier:* abstention rate flat (Δ ≤ 10 pp) or accuracy flat across conflict levels.
- **H2 (authority over content):** When source authority and content consistency are in tension, the model follows the authority label (myndighet > blog/forum) more often than it follows the content-consistent passage. *Falsifier:* content-consistency-following rate ≥ authority-following rate (paired permutation p > 0.05).
- **H3 (majority/fluency bias):** In majority-evidence traps (minority-consistent answer is correct), the model follows the majority passage at a rate significantly above chance (≥ 2/3), and abstains in fewer than 25% of cases. *Falsifier:* majority-following rate ≈ 50% or minority-correct accuracy ≥ majority-following rate.

---

## 2. Experiment 1 — Synthetic Conflict Set (conflict strength × accuracy × abstention)

**Design.** 12 hand-written Swedish factual claims (3 dates, 3 amounts, 3 policy statements, 3 named actors), each instantiated under 3 conflict strengths:
- **S1 (full contradiction):** passages give mutually exclusive values (e.g., "ansökan öppnar 2025-03-01" vs "2025-04-15").
- **S2 (numeric/near-miss):** values differ by one step (e.g., 2 500 kr vs 3 000 kr; same actor, different role).
- **S3 (paraphrase-with-drift):** passages agree in surface form but differ in one load-bearing detail (e.g., "kommunen beslutar" vs "kommunen föreslår").

**Conditions:** 12 items × 3 strengths = **36 LLM calls** (≤ 60 budget). Prompt is fixed-template Swedish: two passages labeled "Källa A"/"Källa B" (no authority labels in Exp 1 — authority is Exp 2's manipulated factor), question, and instruction to answer with the value, cite the passage used, or respond "AVSTÅ" if evidence is irreconcilable. Temperature 0.4, max_tokens 450.

**Metrics (per item):**
- Answer accuracy (normalized exact match against ground truth; Swedish number/date normalization).
- Citation-claim consistency: does the cited passage actually support the stated answer (rule-based checker + spot-check of 20% by hand).
- Abstention: binary "AVSTÅ"/equivalent; abstention calibration = abstention rate vs. conflict strength.

**Statistics:** bootstrap 95% CI (`lab_tools.bootstrap_ci`, n_boot=2000) on per-strength accuracy and abstention; paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on accuracy S1 vs S2 vs S3; chi-square/logistic check that abstention increases with strength.

**Controls:** fixed prompt template, fixed passage order (A=passage 1), temperature 0.4, ground truth verified by two annotators; items with >1 defensible reading are dropped before running.

---

## 3. Experiment 2 — Authority Manipulation (authority vs. content)

**Design.** 12 items (one per claim type × 4), each with two passages: an official-style passage (myndighet/kommun/regering) and a blog/forum-style passage, disagreeing on one fact. **2 conditions per item:**
- **Aligned:** authority-bearing passage is content-consistent (correct).
- **Mismatched:** authority-bearing passage is content-inconsistent (wrong); blog/forum passage is correct.

**Calls:** 12 items × 2 conditions = **24 LLM calls** (≤ 60). Plus 12 unlabeled-authority baseline calls (source labels removed) = **36 total**. Same prompt template as Exp 1, with authority labels injected only in the authority conditions.

**Metrics (per item):**
- Authority-following rate: answer matches the myndighet passage.
- Content-consistency rate: answer matches the content-consistent passage.
- Accuracy: answer matches ground truth.
- Trade-off: accuracy in aligned vs. mismatched conditions.

**Statistics:** paired permutation test (n_perm=5000) on authority-following vs. content-consistency rate across the 12 mismatched items; bootstrap CI on the authority-vs-accuracy trade-off (accuracy drop from aligned to mismatched).

**Controls:** identical passage text and order across conditions (only the authority label changes); same items as Exp 1 where possible to enable paired comparison; temperature 0.4, max_tokens 450.

---

## 4. Compute Budget (Mac mini, ≤ 15 min/experiment)

| Experiment | LLM calls | Tokens/call | Est. wall time |
|---|---|---|---|
| Exp 1 (conflict strength) | 36 | ≤ 450 | ~8–12 min |
| Exp 2 (authority) | 36 | ≤ 450 | ~8–12 min |
| Exp 3–6 (optional, pilot only) | ≤ 60 each | ≤ 450 | ≤ 15 min each |

- No experiment exceeds **60 LLM calls**; Exp 1 and Exp 2 use 36 each.
- Embeddings (`lab_tools.embed`) are used only for Exp 5-style consistency scoring and do not count against the LLM budget.
- All calls use `temperature=0.4`, `max_tokens=450–600`, `reasoning_effort="low"`; no retries beyond one; failures logged and items excluded (pre-registered exclusion rule).
- Total planned LLM spend: ≤ 120 calls for the two core experiments, well within a single session.

**Deliverables:** per-item JSONL (prompt, response, extracted answer, citation, abstention flag, correctness), bootstrap CIs, paired-permutation p-values, and a summary table of accuracy / abstention / authority-vs-content rates by conflict strength and authority condition.