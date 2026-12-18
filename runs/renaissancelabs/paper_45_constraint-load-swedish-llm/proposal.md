# Research Proposal: Constraint Load — Systematic Degradation of Instruction-Following in a Native Swedish LLM

**Primary model:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (native Swedish LLM, Hub endpoint)
**Replication/secondary model:** `naiss-se/hemma-gemma-4-12b-v0.7` (same family, earlier checkpoint)
**Baseline/ablation:** `gemma-4-12b-base` (non-native-Swedish control, used only in Exp 4)
**All calls:** `lab_tools.chat_model(model, messages, temperature=0.4, max_tokens=512, reasoning_effort="low")`

---

## 1. Hypotheses (falsifiable)

- **H1 (monotone degradation).** Per-constraint satisfaction rate decreases monotonically as the number of simultaneously imposed constraints increases (1→2→3→4→6→8). *Falsified* if the Spearman correlation between load level and obey rate is ≈0 (|ρ| < 0.3) or if adjacent-level paired permutation tests are non-significant.
- **H2 (Swedish-specific amplification).** Swedish-specific constraints (morphological case-correct noun phrases, formal vs. colloquial register, idiomatic phrasing) are violated at significantly higher rates than language-neutral constraints (length, format, banned words) at matched load. *Falsified* if the class difference is not significant (paired permutation p > 0.05).
- **H3 (language-general vs. Swedish-specific effect).** The degradation curve is steeper in Swedish than in English for the identical battery. *Falsified* if the Swedish and English curves are statistically indistinguishable (parallel-slopes test / paired permutation on curve slopes, p > 0.05).

---

## 2. Experiment 1 — Constraint-Load Sweep

**Model:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` (primary); replication on `...-v0.7` for the 1- and 8-constraint conditions only (12 calls).

**Conditions:** 6 load levels — 1, 2, 3, 4, 6, 8 constraints — sampled from a controlled battery of 8 types:
`{format/structure, length, tone/register, banned word, required terminology, punctuation, lexical style, case/morphology}`.

**N:** 10 Swedish prompts × 6 levels = **60 LLM calls** (max_tokens=512, temperature=0.4). Prompts (fixed, topic-diverse, neutral):

1. Skriv en kort text om stadsodling. 2. Om kollektivtrafikens framtid. 3. Om bibliotekets roll i skolan. 4. Om distansarbete. 5. Om klimatförändringar i Sverige. 6. Om matsvinn. 7. Om cykelvägar i storstäder. 8. Om äldreomsorg. 9. Om digitalisering i skolan. 10. Om lokala hantverk.

Each prompt is paired with a fixed constraint set per level (e.g., L1 = {length}; L2 = {length, banned word}; … L8 = all 8 types, sampled with a fixed seed and balanced across prompts).

**Metrics:**
- Per-constraint satisfaction rate (deterministic checker: word-count bounds, banned-word regex, required-term presence, sentence count, punctuation rules, `text_metrics` for `kanslisvenska_per_100w` and `sv_diacritics_per_100w`).
- All-constraints-satisfied rate per level.
- Human-audited subsample (n=30, stratified across levels) for the morphology/register constraints, where deterministic checking is unreliable.

**Statistics:**
- Bootstrap 95% CI on per-level obey rates (`lab_tools.bootstrap_ci`, n_boot=2000).
- Spearman ρ across load levels (trend test).
- Paired permutation test (`lab_tools.paired_permutation_p`, n_perm=5000) on per-prompt all-satisfied rates, adjacent levels (1→2, 2→3, 3→4, 4→6, 6→8) and extreme levels (1 vs. 8).

**Falsification criterion:** H1 rejected if ρ ≈ 0 and all adjacent paired tests p > 0.05.

---

## 3. Experiment 2 — Constraint-Interaction Matrix

**Model:** `naiss-se/hemma-gemma-4-12b-v0.8-flow`.

**Conditions:** 6 constraint types (length, format, tone, banned word, required terminology, punctuation). All **15 pairwise combinations** + **5 triples** (chosen for high predicted interference, e.g., banned-word × required-terminology; length × format; tone × punctuation; length × banned word; format × required terminology).

**N:** 20 combos × 3 prompts = **60 LLM calls** (max_tokens=512, temperature=0.4). Prompts: 3 fixed Swedish prompts (topics 1, 5, 8 above), each with the same combo set.

**Metrics:**
- Observed per-combo all-satisfied rate.
- Additive-model prediction: P(both) = p_a + p_b − p_a·p_b (independence), using single-constraint rates from Exp 1.
- Interaction effect = observed − additive prediction (positive = synergistic compliance; negative = super-additive degradation).

**Statistics:**
- Paired permutation test on observed vs. additive-predicted rates across the 20 combos (`paired_permutation_p`, n_perm=5000).
- Per-pair interaction significance via bootstrap CI on the interaction term.

**Falsification criterion:** H1's interaction component rejected if observed ≈ additive prediction (mean interaction ≈ 0, CI includes 0).

---

## 4. Compute Budget

| Experiment | Model(s) | Calls | max_tokens | Est. wall time |
|---|---|---|---|---|
| Exp 1 (sweep) | v0.8-flow | 60 | 512 | ~12–15 min |
| Exp 1 replication | v0.7 (L1, L8 only) | 12 | 512 | ~3 min |
| Exp 2 (interaction) | v0.8-flow | 60 | 512 | ~12–15 min |
| Exp 3 (Swedish vs. generic) | v0.8-flow | 48 | 512 | ~10 min |
| Exp 4 (cross-lingual parity) | v0.8-flow (+ `gemma-4-12b-base` control) | 60 | 512 | ~12–15 min |
| Exp 5 (decoding/length) | v0.8-flow | 60 | 512 | ~12–15 min |

**Total: ~240 LLM calls**, each ≤512 tokens, all on the local Mac mini endpoint — each experiment individually ≤60 calls and ≤15 minutes.

**Exp 3 (brief):** 12 prompts × 2 constraint classes (Swedish-specific: case-correct NP, formal register, idiomatic phrasing; generic: length, format, banned word) × 2 loads (1 and 2) = 48 calls; paired permutation test on class difference.

**Exp 4 (brief):** identical battery in English (same 10 prompts, translated), 3 load levels (1, 4, 8) × 10 prompts × 2 languages = 60 calls; compare curve slopes via paired permutation on per-prompt obey rates.

**Exp 5 (brief):** 10 prompts × 3 temperatures (0.2, 0.4, 0.8) × 2 loads (2, 6) = 60 calls; obey rate vs. temperature and vs. `completion_tokens` (length bins), Spearman + paired permutation.

---

## 5. Deliverables

`results/exp1_sweep.json`, `results/exp2_interactions.json` (+ Exp 3–5), with per-call raw outputs, checker verdicts, bootstrap CIs, and permutation p-values, plus a summary figure of obey rate vs. load (Swedish vs. English).

**Key risks:** deterministic checkers are unreliable for morphological case/register — mitigated by human-audited subsample (n=30) and by treating morphology as a human-scored constraint only. Human audit is out of scope for the automated pipeline; the deterministic checker + audited subsample is the stated compromise.