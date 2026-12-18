# Research Proposal: Systematic Generalization in a Native Swedish LLM

**Title:** Systematic Generalization in a Native Swedish LLM: Novel Compounds, Affixes, and Compositional Binding
**Research Question:** Can `hemma-inkling-2-mini-v0.7` correctly interpret, generate, and embed Swedish expressions whose parts are familiar but whose internal structure is novel, and does `naiss-se/sv-embed-saga-v2` recover their compositional meaning better than a bag-of-parts baseline?
**Falsification criteria (pre-registered):** The paper is falsified if (a) novel-compound/affix accuracy is no better than chance (bootstrap 95% CI includes chance), or (b) embedding-based definition matching does not beat part-based and shuffled controls (paired permutation p ≥ 0.05).

---

## 1. Hypotheses (falsifiable)

- **H1 (Interpretation):** Zero-shot definition matching on *novel* compounds (familiar parts, novel internal structure) exceeds chance (25% for 4-way) and exceeds semantically implausible/random controls. *Falsifier:* novel-compound accuracy CI includes chance, or novel ≈ implausible/random.
- **H2 (Productive morphology):** Novel base+affix forms (productive suffixes, unseen base–affix pairings) are classified/role-assigned significantly above chance and above novel-but-ungrammatical controls. *Falsifier:* no significant separation from chance or from ungrammatical controls.
- **H3 (Compositional embedding):** Cosine similarity between a novel compound's embedding and its intended definition exceeds (i) bag-of-parts averaging and (ii) shuffled-definition controls. *Falsifier:* no significant advantage over either baseline.

---

## 2. Experiment 1 — Novel Compound Definition Matching

**Model:** `hemma-inkling-2-mini-v0.7` (local, `:8089`) via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`, temperature=0.4, max_tokens=450.
**Conditions (N=32 prompts, one item per prompt):**
- 16 **novel** compounds: familiar noun+noun / verb+noun pairings with explicit meanings (e.g., novel noun+noun compounds with a defined meaning, constructed so the meaning is not a memorized dictionary entry).
- 8 **seen** compounds (known Swedish compounds) — positive control.
- 4 **implausible** compounds (parts familiar, semantics contradictory) — negative control.
- 4 **random strings** (pseudo-compounds) — floor control.

**Prompt template (one per item):** Swedish 4-way multiple choice: "Vad betyder ordet '<compound>'? A) <correct definition> B) <plausible paraphrase> C) <unrelated definition> D) <random definition>. Svara med en bokstav." Options shuffled per item; correct-option position randomized.

**Metrics:** accuracy per condition; bootstrap 95% CI via `lab_tools.bootstrap_ci`; paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) of novel vs. implausible and novel vs. random.

**Budget:** 32 LLM calls ≤ 60. Expected runtime well under 15 min.

---

## 3. Experiment 2 — Productive Morphology (Affixes)

**Model:** `hemma-inkling-2-mini-v0.7`, temperature=0.4, max_tokens=450.
**Conditions (N=16 prompts):**
- 8 **novel productive** forms: unseen base + productive affix (e.g., novel noun + `-ning`, noun + `-ig`, verb + `-are`), each paired with a defined semantic role (e.g., "denotes an agent/instrument/state").
- 4 **novel ungrammatical** forms (unproductive or mismatched affix) — negative control.
- 4 **seen** forms — positive control.

**Prompt template:** "Ordet '<form>' är bildat med suffixet '<affix>'. Vilken semantisk roll har det? A) <correct role> B) <plausible role> C) <unrelated role> D) <ungrammatical/none>. Svara med en bokstav."

**Metrics:** accuracy per condition; bootstrap CI; paired permutation novel-productive vs. ungrammatical and vs. chance (2-way chance = 50% if binary role/none, else 25%).

**Budget:** 16 LLM calls ≤ 60.

---

## 4. Experiment 3 — Embedding-Based Definition Matching

**Model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed` (no LLM calls).
**Design:** For each of 32 novel compounds (reuse Exp 1 items), embed: the compound, the intended definition, 1 plausible paraphrase, 1 random definition, and a bag-of-parts representation (mean of embeddings of the individual parts, L2-normalized).
**Metrics:** cosine similarity of compound→correct definition vs. compound→paraphrase, compound→random, and compound→bag-of-parts. Paired permutation test (n_perm=5000) of correct-definition similarity vs. bag-of-parts and vs. shuffled definitions.

**Budget:** 0 LLM calls (embedding-only).

---

## 5. Experiment 4 — Generation Test

**Model:** `hemma-inkling-2-mini-v0.7`, temperature=0.4, max_tokens=450.
**Design:** 16 prompts, one per defined meaning (novel compound/affixed form): "Skapa ett svenskt ord för: <definition>. Svara med bara ordet." Score each generation by (a) embedding similarity to the target definition (`sv-embed-saga-v2`), (b) rule-based morphology/orthography checks (affix presence, part-of-speech plausibility, Swedish diacritics), and (c) LLM adjudication (16 calls) for correctness/errors.

**Budget:** 16 generation calls + 16 adjudication calls = 32 ≤ 60.

---

## 6. Experiment 5 — Controls and Robustness

- **Cross-lingual:** replicate Exp 1 on English translations of the same 16 novel compounds (16 calls) — tests whether Swedish-specific vs. general compositional behavior.
- **Seen vs. unseen roots:** split Exp 1 items by root familiarity; compare accuracy.
- **Embedding ablations:** bag-of-parts vs. full-compound vs. shuffle (no LLM calls).
- **Calibration & variance:** temperature=0.4 with 3 seeds on a 8-item subset (24 calls); report inter-seed accuracy variance and confidence calibration (predicted vs. empirical accuracy).
- **Pre-registered rejection criterion:** if novel-compound accuracy CI includes chance (H1), or novel-productive affix accuracy CI includes chance (H2), or embedding similarity advantage is not significant (H3), the systematic-generalization claim is rejected.

**Budget:** 16 (English) + 24 (seeds) = 40 LLM calls ≤ 60.

---

## 7. Compute Budget Summary

| Experiment | LLM calls | max_tokens | Embedding calls |
|---|---|---|---|
| Exp 1 | 32 | 450 | — |
| Exp 2 | 16 | 450 | — |
| Exp 3 | 0 | — | ~160 texts |
| Exp 4 | 32 | 450 | ~48 texts |
| Exp 5 | 40 | 450 | ~64 texts |
| **Total** | **120** | | |

Each experiment individually ≤ 60 LLM calls, well within 15 minutes on the Mac mini.

---

## 8. Expected Outcomes and Interpretation

- **Support for systematic generalization:** novel-compound accuracy > chance and > implausible controls (H1); novel productive affix forms > ungrammatical (H2); embedding similarity to correct definitions > bag-of-parts and shuffle (H3).
- **Falsification:** any of the three criteria failing → the paper's central claim is rejected, and results are reported as such rather than reframed.

**Limitations:** models are treated strictly as released black-box endpoints; no claims about internal training methods. Swedish morphology is rich; rule-based checks are approximate. LLM adjudication introduces a secondary model bias, mitigated by reporting adjudicator agreement.