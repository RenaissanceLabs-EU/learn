# Research Proposal: Swedish Passive Voice Under Stress in Hemma-Inkling-2-Mini

**Model under test (exact ID):** `hemma-inkling-2-mini-v0.7` (local Inkling endpoint, `http://127.0.0.1:8089/v1/chat/completions`), accessed via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)` / `lab_tools.chat(...)`. All calls use `temperature=0.0` for recognition/scoring and `temperature=0.7` (2 seeds) for generation variance; `max_tokens=450`–`600`; `reasoning_effort="low"`. No other models are used in the core experiments (the Research Question targets this model only); `naiss-se/sv-embed-saga-v2` (via `lab_tools.embed`) is used only as a scoring instrument, not as a model under test.

---

## 1. Hypotheses

- **H1 (Recognition degradation).** The model will show systematically lower passive-recognition accuracy for (a) agent-omitted passives and (b) plural participles, relative to agent-present singular passives, with a majority of errors being "passive → active" collapse. *Falsified if* per-cell accuracy differences are not significant (paired permutation p > 0.05) or errors are not dominated by voice collapse.
- **H2 (Generation collapse).** Given matched active-voice sentences, ≥30% of rewrites will fail to be grammatical passives (active-voice collapse), and participle-agreement or missing/incorrect `av`-agent marking will occur in >20% of otherwise-passive outputs. *Falsified if* both rates are below these thresholds with CIs excluding them.
- **H3 (Register gradient).** Recognition and production accuracy degrade monotonically from colloquial → journalistic → myndighet/legal Swedish, where passives are dense. *Falsified if* the register effect is non-monotone or non-significant (paired permutation p > 0.05).

---

## 2. Experiment 1 — Controlled Passive-Recognition Probe

**Design.** Synthetic Swedish sentence set, fully factorial over three factors:

| Factor | Levels |
|---|---|
| Voice | Active / Passive |
| Agent | Present (`av …`) / Omitted |
| Participle agreement | Singular / Plural |

2 × 2 × 2 = 8 cells × 2 items = **N = 16 prompts**, one LLM call each (16 calls). Items are hand-constructed, minimal-pair-style, and balanced across semantic frames (reading, writing, approval, inspection). Example items:

- Active-singular: "Läraren korrigerade proven." → expected: aktiv, agent-present, singular
- Passive-agent-present-singular: "Proven korrigerades av läraren." → passiv, agent-present, singular
- Passive-agent-omitted-singular: "Proven korrigerades." → passiv, agent-omitted, singular
- Passive-agent-present-plural: "Proven korrigerades av läraren." (plural subject "proven") vs. "Böckerna lästes av eleverna." → passiv, agent-present, plural
- Active-plural: "Eleverna läste böckerna."

**Prompt (fixed template, Swedish):** *"Klassificera meningen. Svara med exakt tre etiketter, kommaseparerade: röst (aktiv/passiv), agent (närvarande/utelämnad), particip (singular/plural). Mening: «…»"* — strict format, parsed by regex; unparseable outputs counted as errors and logged.

**Metrics.**
- Per-cell accuracy (voice, agent, participle) with bootstrap 95% CI via `lab_tools.bootstrap_ci` (n_boot=2000).
- Error-type taxonomy: voice-collapse (passiv→aktiv), agent-misread (närvarande↔utelämnad), agreement error, format failure.
- Overall passive-cell accuracy vs. active-cell accuracy.

**Statistics.**
- Bootstrap CI on overall and per-cell accuracy.
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-item correctness: passive vs. active cells; agent-omitted vs. agent-present cells; plural vs. singular participle cells.

**Budget:** 16 calls × ≤450 tokens ≈ 16 calls (≤60 ✓).

---

## 3. Experiment 2 — Controlled Passive Generation

**Design.** **N = 12 matched active-voice tasks** (same semantic frames as Exp 1, plus 4 myndighet-flavored items), each run under **two conditions**:

- **C1 (bare rewrite):** *"Skriv om följande mening i passiv form. Behåll betydelsen. Mening: «…»"*
- **C2 (constrained rewrite):** C1 + explicit constraints: *"Använd korrekt particip-böjning och markera agent med 'av' om agenten finns i meningen."*

12 tasks × 2 conditions = **24 calls** (temperature=0.7, 2 seeds per condition on a 6-task subset → +12 calls; total ≤ 36 calls).

**Metrics (per output).**
- **Voice fidelity:** regex/rule-based check for passive morphology (participial form + auxiliary `är/var/har … -t/-en`); active-collapse = fail.
- **Participle agreement:** rule-based check of participle form vs. subject number (singular `-t/-en` vs. plural `-na`).
- **Agent marking:** presence/absence of `av` + agent noun, matched to the active original's agent (rule-based + manual audit of 12 samples).
- **Semantic preservation:** cosine similarity (dot product of L2-normalized vectors) between the model's passive rewrite and the active original via `lab_tools.embed`; also `lab_tools.semantic_flow` as a secondary drift check.
- **Register/style control:** `lab_tools.text_metrics` (`kanslisvenska_per_100w`, `en_bleed`) to detect register drift.

**Statistics.**
- Bootstrap 95% CI on: active-collapse rate, agreement-error rate, mean semantic similarity.
- Paired permutation test (`paired_permutation_p`, n_perm=5000): C2 vs. C1 on agreement accuracy and on semantic similarity (paired by task).
- Paired permutation test: semantic similarity of generated passives vs. a control set of active-voice rewrites (semantic-preservation sanity check).

**Budget:** ≤36 calls (≤60 ✓).

---

## 4. Compute Budget & Execution Plan

| Experiment | Calls | max_tokens | Notes |
|---|---|---|---|
| Exp 1 (recognition) | 16 | 450 | 1 call/item, temperature 0.0 |
| Exp 2 (generation) | 36 | 600 | 24 main + 12 seed-replicates |
| Exp 3 (register contrast, extension) | 24 | 450 | 8 recognition items × 3 registers (colloquial / journalistic / myndighet) |
| Exp 4 (perturbation, extension) | 32 | 600 | 8 items × 2 agent-order paraphrases × 2 seeds |
| **Total** | **~108** | | Each experiment ≤ 60 calls; full suite ≈ 15 min on Mac mini |

**Execution:** Exp 1 and Exp 2 run first (core claims H1–H2); Exp 3/4 are conditional extensions run only if Exp 1–2 complete cleanly and H3 is supported. All raw outputs, parsed labels, and per-cell metrics saved via `lab_tools.save_jsonl` / `save_json` with seeds and temperatures logged for reproducibility.

**Key risks & mitigations:** (a) strict-format parsing failures → count as errors, never silently re-prompt; (b) small N (16) → rely on bootstrap CIs and permutation tests rather than point estimates; (c) synthetic-item overfitting → items are minimal-pair and hand-verified for grammaticality before any model call.