# Research Proposal: When Does Self-Critique Help? Self-Verification vs. Best-of-N Selection in Swedish Reasoning

**Models under test:** `naiss-se/hemma-inkling-2-mini-v0.7` (reasoning/chat, via `lab_tools.chat`), `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`, for semantic-drift control).
**Hardware:** local Mac mini (`http://127.0.0.1:8089/v1/chat/completions`).

---

## 1. Hypotheses (falsifiable)

- **H1 (net gain, conditional):** Self-critique + 1 revision round improves task accuracy over zero-shot single-pass on verifiable Swedish tasks (arithmetic, grammar minimal pairs, constrained writing), with a net accuracy gain (wrong→right minus right→wrong flips) > 0 at 95% bootstrap CI excluding 0.
- **H2 (sycophantic regression):** A non-trivial fraction of correct zero-shot answers are flipped to wrong by self-critique (right→wrong flip rate > 0), and this rate is *higher* on grammar/constrained-writing tasks than on arithmetic (where verification is cheaply checkable).
- **H3 (compute-matched comparison):** Best-of-3 selection (majority vote over 3 samples, or verifier-picked) outperforms single-round self-critique at matched generation budget, and the gap is significant (paired permutation p < 0.05).

**Falsification criteria:** H1 fails if net gain ≤ 0 or CI includes 0; H2 fails if right→wrong flip rate is statistically indistinguishable from wrong→right; H3 fails if self-critique ≥ Best-of-3.

---

## 2. Experiment 1 — Controlled Comparison

**Design:** Within-task paired design, 16 tasks (4 arithmetic, 6 grammar minimal pairs, 6 constrained writing). Each task has a programmatically checkable gold answer (exact match / LIX & word-count constraint check via `lab_tools.text_metrics`).

**Conditions (compute-matched):**
- **A — Zero-shot single pass:** 1 call/task.
- **B — Self-critique + revision (1 round):** 2 calls/task (initial answer; critique+revise prompt with the initial answer embedded).
- **C — Compute-matched Best-of-3:** 3 calls/task (3 samples at temperature 0.7), selection by majority vote on extracted answer (grammar/arithmetic) or by verifier-style scoring (constrained writing: pick sample satisfying constraints, tie-break by lowest LIX).

**Sample size:** 16 tasks × 3 conditions. Calls: A=16, B=32, C=48 → **96 calls** (≤100). Temperature 0.7, `max_tokens=1024`, `reasoning_effort="low"`.

**Concrete tasks (examples):**
- *Arithmetic (4):* "Beräkna 47 × 13 − 89. Svara med bara siffran." (+ 3 more multi-step)
- *Grammar minimal pairs (6):* e.g., "Välj korrekt: 'Hon har *sett* filmen' vs 'Hon har *sett* filmen'..." — minimal pairs differing in one correct form (preteritum vs. supinum, preposition, subject-verb agreement), gold = correct form.
- *Constrained writing (6):* "Skriv en 3-meningars text om 'väder' med LIX ≤ 40 och ≤ 60 ord." (gold = constraint-satisfying output; check via `text_metrics`).

**Metrics:**
- Per-condition accuracy (exact/constraint match).
- **Flip matrix:** right→wrong, wrong→right, right→right, wrong→wrong (B vs A; C vs A).
- Net gain = P(wrong→right) − P(right→wrong).
- Semantic drift of revised answer vs. original (`embed` cosine similarity; `semantic_flow` on revisions) as a diagnostic for over-editing.

**Statistics:**
- Bootstrap 95% CI on accuracy and net gain (`lab_tools.bootstrap_ci`, n_boot=2000).
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000): B vs A and C vs A on per-task accuracy.
- McNemar-style sign test on the flip matrix (wrong→right vs. right→wrong).

---

## 3. Experiment 2 — Prompting & Reasoning-Effort Ablation

**Design:** 16 tasks (subset of Exp 1: 4 arithmetic, 6 grammar, 6 constrained writing), each run under two verification prompts:
- **Open-ended self-critique:** "Granska ditt svar och revidera om det är fel."
- **Structured checklist verification:** "Kontrollera: (1) aritmetik korrekt? (2) grammatik korrekt? (3) begränsningar uppfyllda (LIX, ordantal)? Svara med 'KORREKT' eller 'FEL: <lista>'."

**Conditions:** 2 prompts × 1 revision round × 16 tasks = **32 calls**, plus 16 zero-shot controls = **48 calls** (≤100). Optionally add `reasoning_effort="high"` for the checklist arm (16 extra calls → 64 total).

**Metrics:** right→wrong flip rate (primary — sycophancy), wrong→right rate, net gain, accuracy, `text_metrics` drift (LIX/word-count violations introduced by revision).

**Statistics:** paired permutation test on right→wrong flip rate (checklist vs. open-ended); bootstrap CI on net gain per arm; McNemar test on flips.

---

## 4. Compute Budget

| Experiment | Calls | Est. time (Mac mini) |
|---|---|---|
| Exp 1 | 96 | ~6–8 min |
| Exp 2 | 48–64 | ~4–6 min |
| **Total** | **≤ 160** | **< 20 min** |

Each experiment individually ≤ 100 calls, satisfying the < 10-minute constraint. All outputs logged via `save_jsonl` (per-task, per-condition) for reproducibility; seeds fixed where the API supports them.

**Expected deliverable:** a flip-matrix heatmap + accuracy-by-task-type plot, with the headline finding: whether self-critique's net gain is real and where it breaks down (grammar/constrained writing vs. arithmetic), and whether compute-matched Best-of-3 dominates.