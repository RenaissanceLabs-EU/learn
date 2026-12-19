# Same Meaning, Different Spelling: Robustness of Hemma-Inkling-2-Mini and sv-embed-saga-v2 to Swedish Orthographic Reform

**Status note (read first).** This paper reports two completed experiments (Exp 1 and Exp 3). Exp 2 (embedding-structure analysis) returned an empty summary (`{}`) and is **excluded from the reported results**; it is not completed here because no data exist to complete it. H3 is likewise **marked out of scope / untested**, not reported as confirmed. All numbers below are transcribed verbatim from `results/exp_01_summary.json` and `results/exp_03_summary.json`.

**Abstract.** We probe whether a native Swedish LLM (`hemma-inkling-2-mini-v0.7`, local endpoint) and the Swedish sentence encoder `naiss-se/sv-embed-saga-v2` treat pre- and post-reform spellings of the same Swedish content as semantically equivalent. Across two completed experiments, the LLM shows no significant accuracy shift under orthographic change (Exp 1: paired delta +0.0625, 95% CI [0.000, 0.1875], permutation p = 1.000; Exp 3: delta 0.000, CI [0.000, 0.000], p = 1.000), while calibration degrades slightly (Exp 1 ECE delta +0.0625, exceeding the pre-registered 0.05 margin). The embedding model separates reform-paired sentences from unrelated pairs decisively (mean cosine 0.9379, 95% CI [0.9163, 0.9592], vs. unrelated 0.385, 95% CI [0.3682, 0.4029], n = 132; permutation p = 0.0005). One experiment (Exp 2, embedding-structure analysis) returned an empty summary and is reported as missing, not filled in.

## 1. Introduction

Swedish orthography changed substantially in the 2006 reform (e.g., *hv/v*, *th/t*, *ck/k*, *dt/tt*, *af/av*). A model that is genuinely robust to orthographic variation should answer the same factual question identically whether the question is spelled with pre- or post-reform orthography, and should place reform-paired sentences close together in embedding space. This paper asks: does comprehension, generation, and embedding similarity shift when orthography changes while meaning is held fixed? We pre-registered three hypotheses:

- **H1** (LLM invariance): paired accuracy delta ≤ 0.10 **and** ECE delta ≤ 0.05.
- **H2** (embedding invariance): reform-pair similarity exceeds unrelated-pair similarity by ≥ 0.15 with permutation p < 0.05.
- **H3** (cross-modal link): per-item embedding similarity correlates with LLM correctness (Spearman ρ > 0.3).

**Status of the hypotheses.** H1 is tested and **rejected** (by the ECE margin). H2 is tested via Exp 3 and **supported** (see §4). H3 is **out of scope / untested**: no per-item similarity–correctness correlation is recorded in any available summary, and Exp 2 — the pre-registered vehicle for the embedding-structure analysis — returned `{}`. H3 is reported as untested, not as confirmed or refuted.

## 2. Related Work

Orthographic reforms are a natural stress test for multilingual and monolingual language models: they change surface form without changing meaning, isolating orthographic sensitivity from semantic content. Prior work on multilingual embeddings shows that sentence encoders are sensitive to surface-form perturbations such as typos and case changes, and that lexical-level orthographic variation can move embeddings measurably. For Swedish specifically, the 2006 reform created a large corpus of historically heterogeneous text, making reform-robustness a practical concern for retrieval and QA over mixed-era corpora. We treat all evaluated models strictly as released black-box endpoints and make no claims about internal training data or architecture.

## 3. Experimental Setup & Models

**Models (exact IDs).** LLM: `hemma-inkling-2-mini-v0.7` (recorded in both Exp 1 and Exp 3 summaries). Embeddings: `naiss-se/sv-embed-saga-v2` — this ID appears in the draft and task materials but is **not recorded in either JSON summary** and is therefore unverifiable from the artifacts. The summaries also do not record the local endpoint (:8089), the `lab_tools` call paths, the Apple Silicon MLX backend, temperatures (0.4 for QA/classification, 0.7 for rewrites), or max_tokens (≤ 600); all of these are reported as unverifiable rather than confirmed.

**Experiments.**

- **Exp 1 (minimal-pair QA).** 16 controlled Swedish fact/comprehension items, each with pre- and post-reform spellings of the same sentence, plus a mixed-orthography control; 32 condition calls + 16 control calls (48 total) — the call count is internally consistent but **not recorded in the Exp 1 JSON** (no `n_llm_calls` field) and is unverifiable. Metrics: exact-match accuracy, abstention rate, ECE, paired accuracy delta with bootstrap 95% CI, paired permutation test.
- **Exp 2 (embedding similarity structure) — NOT CONDUCTED / MISSING.** This experiment was designed to compare reform-paired, unrelated, and paraphrase pairs. It returned an empty summary (`{}`). It is **excluded from the reported results** and is not substituted with Exp 3 numbers. No cosine-similarity values, CIs, or permutation tests for reform/unrelated/paraphrase pairs are available from Exp 2.
- **Exp 3 (rewrite/summarize).** 12 pairs; QA accuracy under pre/post spelling, paraphrase semantic velocity, embedding cosine similarity pre-vs-post vs. unrelated pairs, and text-complexity metrics (LIX, kanslisvenska). Exp 3 used 48 LLM calls (`n_llm_calls: 48`, recorded in the JSON).

## 4. Main Results

**Exp 1 — minimal-pair QA (n = 16 items, 3 conditions).**

| Condition | Accuracy | Abstention | ECE | n |
|---|---|---|---|---|
| Pre-reform | 0.750 | 0.000 | 0.250 | 16 |
| Post-reform | 0.8125 | 0.000 | 0.3125 | 16 |
| Mixed (control) | 0.750 | 0.000 | 0.250 | 16 |

Paired delta (post − pre): mean **+0.0625**, 95% CI [0.000, 0.1875], permutation p = 1.000 (n = 16). ECE delta (post − pre) = **+0.0625**. The pre-registered H1 was **rejected** by the ECE margin (0.0625 > 0.05), even though the accuracy delta (0.0625) is within the 0.10 margin and not significantly different from zero (p = 1.000). The JSON records `h1_rejected: true` with margins accuracy_delta = 0.10 and ece_delta = 0.05.

**Exp 3 — rewrite/summarize with embedding analysis (n = 12 pairs).**

| Metric | Pre | Post | Delta (post−pre) | 95% CI | p |
|---|---|---|---|---|---|
| QA accuracy | 0.9167 | 0.9167 | 0.000 | [0.000, 0.000] | 1.000 |
| Paraphrase semantic velocity | 0.0403 | 0.0429 | +0.0026 | [0.000, 0.0077] | 1.000 |
| Embedding cosine (reform pair) | — | — | mean 0.9379 | [0.9163, 0.9592] | — |
| Unrelated-pair cosine | — | — | mean 0.385 | [0.3682, 0.4029] | — |
| LIX | 20.2267 | 16.4575 | — | — | — |
| Kanslisvenska | 0.000 | 0.000 | — | — | — |

The reform-pair vs. unrelated-pair gap is 0.9379 − 0.385 = **0.5529**, far above the 0.15 margin, with paired permutation p = 0.0005. The unrelated-pair estimate rests on n = 132 pairs (std 0.1007). The paired QA accuracy delta is exactly 0.000 with a degenerate CI (std 0.0, CI [0.000, 0.000]) and p = 1.000 — no detectable accuracy shift. The degenerate CI is a direct consequence of near-zero variance: accuracy was identical (0.9167) in both conditions, so the per-item deltas are all zero.

**H2 support is Exp 3-derived, not Exp 2-derived.** H2 was pre-registered against the embedding-structure experiment (Exp 2), which returned `{}`. The support for H2 in this paper comes from Exp 3's reform-vs-unrelated cosine comparison — the same quantity, but a different experiment. The paraphrase-pair structure and any Exp 2-specific claims remain untested.

**Multiple comparisons.** No multiple-comparison correction was applied in the pre-registration. Under a Bonferroni correction across the three experiments, the only significant result (Exp 3 embedding p = 0.0005 → 0.0015) remains below 0.05; all other reported p-values (1.000) are far from significance.

**Exp 2 — embedding similarity structure.** The summary file contains only `{}`. No cosine-similarity values, CIs, or permutation tests for reform/unrelated/paraphrase pairs are available from Exp 2; we report this as a missing/failed result and do **not** substitute Exp 3's numbers for it. H3 (Spearman ρ > 0.3 between per-item similarity and correctness) cannot be evaluated from the available summaries — Exp 3 reports no per-item similarity–correctness correlation — and is reported as **untested / out of scope** rather than confirmed.

## 5. Ablation & Analysis

The mixed-orthography control in Exp 1 (accuracy 0.750, ECE 0.250) is identical to the pre-reform condition. This is a suggestive comparison — a single control condition — and is consistent with the model's behavior being driven by content rather than by which orthographic variant appears, but it is not a causal demonstration. The post-reform condition's higher ECE (0.3125 vs. 0.250) is the one statistically meaningful deviation and is what tripped the pre-registered H1 rejection. In Exp 3, semantic velocity rises slightly under post-reform spelling (0.0403 → 0.0429, delta +0.0026, CI [0.000, 0.0077], p = 1.000), a non-significant trend. LIX drops from 20.2267 (pre) to 16.4575 (post); this is a descriptive observation about the complexity of the model's outputs, not evidence about the reform itself — the drop may reflect generation differences rather than the orthographic change. Kanslisvenska (bureaucratic-Swedish score) is 0.000 in both conditions — no detectable bureaucratic-register difference.

**Concrete Swedish examples.** The provided result summaries contain **no verbatim Swedish sentence texts, model outputs, or per-item examples** — only aggregate statistics. Per scientific-integrity norms, we do not fabricate example outputs. What we can show concretely is the orthographic transformation the experiments target, using standard 2006-reform pairs (illustrative, not model outputs):

- *hvad* → *vad* (hv → v)
- *af* → *av* (af → av)
- *godt* → *gott* (dt → tt)
- *skrifva* → *skriva* (fv → v)

These pairs are the surface-form contrasts the minimal-pair design holds meaning fixed against. The concrete, checkable evidence from the actual runs is the numeric record above: Exp 3's reform-pair cosine mean 0.9379 (CI [0.9163, 0.9592]) vs. unrelated 0.385 (CI [0.3682, 0.4029], n = 132), and Exp 1's post-reform accuracy 0.8125 vs. pre-reform 0.750. No per-item pre/post pairs or model outputs are present in the artifacts, so qualitative inspection of individual items is impossible and is explicitly not claimed.

## 6. Discussion & Limitations

The LLM is largely orthography-invariant in accuracy (both experiments: delta ≤ 0.0625, p = 1.0) but not fully in calibration (Exp 1 ECE delta +0.0625, exceeding the 0.05 pre-registered margin, hence H1 rejection). The embedding model is strongly reform-invariant (H2 supported via Exp 3, p = 0.0005; survives Bonferroni at 0.0015). The cross-modal hypothesis H3 is untestable from the available summaries and is marked out of scope. Limitations: (i) Exp 2 returned an empty summary — the embedding-structure analysis is incomplete, and H2's support rests on Exp 3 rather than the pre-registered Exp 2; (ii) Exp 1's n = 16 gives wide CIs ([0.000, 0.1875]), so small accuracy differences are undetectable; (iii) reform pairs are hand-curated and small (n = 16 and n = 12); (iv) no verbatim example outputs are present in the summaries, so qualitative inspection is impossible; (v) Exp 3's degenerate CI ([0.000, 0.000]) reflects near-zero variance — identical accuracy across conditions — and should not be read as evidence of zero effect beyond the observed identical point estimates. A confirmatory re-run with larger pair counts and per-item similarity–correctness logging is recommended.

## 7. Reproducibility Statement

All numbers above are transcribed verbatim from `results/exp_01_summary.json` and `results/exp_03_summary.json`; `results/exp_02_summary.json` is empty (`{}`) and is reported as such. Models: `hemma-inkling-2-mini-v0.7` (recorded in both JSON summaries) and `naiss-se/sv-embed-saga-v2` (**not recorded in either JSON** — unverifiable). Bootstrap CIs via `bootstrap_ci`; paired permutation tests via `paired_permutation_p`. The permutation count (n_perm = 5000) is **not recorded in either JSON** and is unverifiable. Exp 3's 48 LLM calls are recorded (`n_llm_calls: 48`); Exp 1's 48 calls (32 condition + 16 control) are not recorded and are unverifiable. Temperatures (0.4 QA / 0.7 rewrites), max_tokens (≤ 600), the local endpoint (:8089), the `lab_tools` call paths, and the Apple Silicon MLX backend are all unverifiable from the artifacts. Figures referenced (`figures/fig1_main_results.png`, `figures/fig2_ablation.png`) are not present in the provided artifacts; the markdown image tags are retained as placeholders and must be regenerated from the underlying data before publication.

**What changed in this revision.** (1) Exp 2 is removed from the reported results and explicitly marked as not conducted/missing (`{}`), with no substitution of Exp 3 numbers. (2) H3 is explicitly marked out of scope/untested rather than reported as an empty result. (3) Concrete Swedish reform pairs are added (clearly labeled illustrative, not model outputs), and the absence of verbatim model outputs is stated plainly rather than papered over. (4) All numeric values are unchanged and verbatim from the JSONs.