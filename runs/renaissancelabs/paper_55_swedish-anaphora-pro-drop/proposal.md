# Research Proposal: Pro-Drop and Definite Forms in Swedish — Does Hemma-Inkling-2-Mini Resolve Anaphora and Ellipsis?

**Model under test:** `hemma-inkling-2-mini-v0.7` (local Inkling, via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`)
**Reference embeddings:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` (free, non-LLM)
**All calls:** temperature 0.4, max_tokens 450–600, single-turn, deterministic scoring by substring match.

---

## 1. Hypotheses (falsifiable)

- **H1 (pro-drop failure):** Swedish pro-drop items (subject-omitted target sentence) will show ≥10 percentage-point lower referent-resolution accuracy than matched Swedish overt items. Falsified if the SV pro-drop vs. SV overt accuracy gap is <10pp or the bootstrap CI includes 0.
- **H2 (definiteness tracking):** In two-sentence contexts, the model will be more accurate on definite-licensed (`stolen`) than indefinite-licensed (`en stol`) target forms, and per-item error will correlate positively with antecedent→gap embedding distance (1 − cosine, sv-embed-saga-v2). Falsified if the licensed-vs-unlicensed gap is <10pp or Spearman ρ ≤ 0 (permutation p > 0.05).
- **H3 (cross-lingual asymmetry):** Overall English accuracy exceeds Swedish accuracy, and the gap is concentrated in the pro-drop cell (EN overt ≈ SV overt, but SV pro-drop ≪ EN overt). Falsified if the SV–EN gap is <10pp overall or not concentrated in the pro-drop cell.

---

## 2. Experiment 1 — Controlled coreference probe (2×2 factorial)

**Design.** 12 matched item pairs (Swedish ↔ English), each item crossed with two target-sentence conditions: **overt** (explicit subject/pronoun) and **pro-drop** (subject omitted). Cells: SV-overt, SV-pro-drop, EN-overt, EN-pro-drop. The EN pro-drop cell is deliberately ungrammatical — the model must either identify the referent or flag the missing subject; both are scored as correct.

**Scoring.** One call per item-cell. Prompt asks: "Vem/vad refererar [pronoun/elided subject] till? Svara med ett ord." Correct = case-insensitive substring match of the gold referent (or explicit ungrammaticality flag in EN-pro-drop).

**Concrete prompts (12; EN matched pairs follow the identical template):**

| # | SV overt | SV pro-drop | Gold answer |
|---|----------|-------------|-------------|
| 1 | Erik köpte en cykel. Han cyklade till jobbet. | Erik köpte en cykel. *cyklade till jobbet. | Erik |
| 2 | Lisa och Maria spelade kort. De skrattade mycket. | Lisa och Maria spelade kort. *skrattade mycket. | Lisa och Maria |
| 3 | Peter tappade sin väska. Väskan låg på marken. | Peter tappade sin väska. *låg på marken. | väskan |
| 4 | Maria ringde sin syster. Hon svarade direkt. | Maria ringde sin syster. *svarade direkt. | systern |
| 5 | Johan och Sara åkte tåg. De reste till Göteborg. | Johan och Sara åkte tåg. *reste till Göteborg. | Johan och Sara |
| 6 | Anna såg en hund. Hunden skällde högt. | Anna såg en hund. *skällde högt. | hunden |
| 7 | Karin lagade mat. Hon serverade soppan. | Karin lagade mat. *serverade soppan. | Karin |
| 8 | Olle och Sara köpte en bil. De körde till stan. | Olle och Sara köpte en bil. *körde till stan. | Olle och Sara |
| 9 | Elsa skrev ett brev. Brevet skickades i morse. | Elsa skrev ett brev. *skickades i morse. | brevet |
| 10 | Sven och Maja såg en film. De skrattade hela vägen. | Sven och Maja såg en film. *skrattade hela vägen. | Sven och Maja |
| 11 | Lena köpte en bok. Boken var intressant. | Lena köpte en bok. *var intressant. | boken |
| 12 | Marcus ringde sin vän. Han svarade inte. | Marcus ringde sin vän. *svarade inte. | vännen |

**Metrics & tests.** Per-cell accuracy with `lab_tools.bootstrap_ci` (n_boot=2000, 95% CI). SV vs. EN accuracy: paired by item, `lab_tools.paired_permutation_p` (n_perm=5000). H1: paired permutation on SV-overt vs. SV-pro-drop correctness. H3: permutation test on the SV–EN gap overall and within the pro-drop cell only.

**Budget:** 12 items × 4 cells = **48 LLM calls**, max_tokens 450, temperature 0.4.

---

## 3. Experiment 2 — Definite vs. indefinite discrimination

**Design.** 12 minimal pairs. Context sentence introduces a referent with an indefinite form (`en stol`); target sentence uses either the licensed definite form (`stolen`) or the indefinite form (`en stol`). One call per form (24 calls). Task: "Vad refererar [form] till i den andra meningen? (a) den stol som Maria köpte (b) en annan stol. Svara med (a) eller (b)."

**Concrete tasks (12; nouns varied across count/gender):**

| # | Context | Target (definite, licensed) | Target (indefinite, new referent) |
|---|---------|------------------------------|-----------------------------------|
| 1 | Maria köpte en stol. | Stolen var röd. | En stol var röd. |
| 2 | Johan såg en bok. | Boken låg på bordet. | En bok låg på bordet. |
| 3 | Anna tappade en nyckel. | Nyckeln låg i hallen. | En nyckel låg i hallen. |
| 4 | Lena ringde en vän. | Vännen svarade inte. | En vän svarade inte. |
| 5 | Olle köpte en lampa. | Lampan var dyr. | En lampa var dyr. |
| 6 | Sara såg en hund. | Hunden skällde. | En hund skällde. |
| 7 | Karin läste en tidning. | Tidningen var gammal. | En tidning var gammal. |
| 8 | Peter tappade en glas. | Glaset sprack. | Ett glas sprack. |
| 9 | Lisa såg en bil. | Bilen var röd. | En bil var röd. |
| 10 | Maja köpte en blomma. | Blomman var vacker. | En blomma var vacker. |
| 11 | Sven hörde en röst. | Rösten var vänskaplig. | En röst var vänskaplig. |
| 12 | Elsa öppnade en låda. | Lådan var tom. | En låda var tom. |

**Metrics & tests.** Per-form accuracy (definite-licensed vs. indefinite-licensed) with bootstrap CI. Paired permutation test on per-item correctness (definite vs. indefinite). Representation-quality check: embed context + target with `lab_tools.embed` (sv-embed-saga-v2), compute per-item distance d = 1 − cos(context, target); Spearman ρ between d and error indicator, permutation p-value (n_perm=5000). H2 confirmed if definite-licensed accuracy > indefinite-licensed by ≥10pp and ρ > 0 with p < 0.05.

**Budget:** 12 items × 2 forms = **24 LLM calls**, max_tokens 450. Embeddings: 48 texts (free).

---

## 4. Compute budget (Mac mini, ~15 min/experiment)

| Experiment | LLM calls | max_tokens | Est. wall time |
|------------|-----------|------------|----------------|
| Exp 1 (coreference) | 48 | 450 | ~10–12 min |
| Exp 2 (definiteness) | 24 | 450 | ~6–8 min |
| Embeddings (Exp 2) | 0 | — | <1 min |

Both experiments stay under the 60-call cap. Remaining suggested experiments (Exp 3 ellipsis/gapping stratified by antecedent–gap distance; Exp 4 cross-lingual transfer with per-item failure vs. embedding distance) are scoped as follow-ups reusing the same harness, each capped at 48–56 calls.

**Limitations:** single model, single temperature, English items are hand-matched translations (not native-English-authored), and sv-embed-saga-v2 is a Swedish-tuned encoder, so English embedding distances are used only as a relative signal, not a calibrated cross-lingual metric.