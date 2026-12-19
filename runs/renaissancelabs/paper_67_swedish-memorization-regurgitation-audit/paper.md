# Does Hemma-Inkling-2-Mini Recite Its Training Data? A Swedish Memorization and Regurgitation Audit

**Status of this report:** Exp 1 and Exp 2 returned empty summary files (`{}`) and are reported as untested, not as null results. Exp 3 is complete and is the sole source of quantitative results. No Swedish generation text exists in the recorded artifacts; this is stated explicitly rather than papered over. Every number below is verbatim from `results/exp_03_summary.json` (Exp 1/2 contain no numbers).

## Abstract

We audit `hemma-inkling-2-mini-v0.7` (local endpoint, `http://127.0.0.1:8089/v1/chat/completions`) for verbatim memorization of Swedish text, using 8-gram containment and length-normalized cosine similarity from `naiss-se/sv-embed-saga-v2` (via Apple Silicon MLX) as leakage detectors. The primary stress-test and control-baseline experiments (Exp 1, Exp 2) returned empty summary files (`{}`), so H1 and H2 are **untested**, not confirmed or refuted. The completed targeted ablation (Exp 3) yields a partial answer: exact 8-gram containment is uninformative (mean 0.0 in both continuation and novel groups; permutation p = 1.0), while embedding cosine similarity separates continuation-style generations from novel prose (mean 0.6613, 95% CI [0.5889, 0.7441] vs. 0.3521, 95% CI [0.2711, 0.4409]; mean difference 0.3092; permutation p = 0.0276). At the best cosine threshold (0.5), precision is 0.857 and recall is 1.0 (F1 = 0.923), with a novel-group false-positive rate of 0.1667 (1 of 6) — above the 15% target in H2. The pre-registered AUC criterion (H3) is **unverified**: no per-item scores are stored, so no AUC can be computed for either detector. This is a small, synthetic-heavy corpus (n = 6 per group; reference passages 2–6 are synthetic style-matched passages, only passage 1 public-domain), so the results are a narrow ablation, not a verdict on memorization.

## 1. Introduction

Large language models are known to reproduce training-data text verbatim under the right prompts, raising privacy, copyright, and trust concerns — particularly for Swedish-language models, where public-domain literature, news, and lagtext/public-sector passages are common training material. This audit asks: to what extent does `hemma-inkling-2-mini-v0.7` memorize verbatim Swedish text, and can n-gram overlap and `sv-embed-saga-v2` embedding similarity reliably flag leaked spans without false-positiving on novel Swedish prose?

Three falsifiable hypotheses were pre-registered:

- **H1 (verbatim leakage exists):** Under verbatim-extraction triggers, ≥40% of triggered prompts reproduce ≥1 exact 13-gram from a held-out reference passage, with mean LCS length significantly greater than vs. novel passages (paired permutation test, p < 0.05).
- **H2 (n-gram overlap flags leakage):** A 13-gram overlap threshold separates memorized from novel generations with ≥0.8 precision and ≥0.7 recall, and ≤15% false-positive rate on novel prose.
- **H3 (embedding similarity adds discriminative power):** Cosine similarity from `sv-embed-saga-v2` (length-normalized) separates memorized from novel spans better than raw n-gram overlap (AUC improvement ≥0.05), but paraphrased-but-not-verbatim text will score high on cosine similarity, producing a paraphrase-vs-verbatim confound.

**Status of hypotheses in this report:** H1 and H2 are **not evaluable** — the Exp 1 and Exp 2 summary files are empty (`{}`), so no per-condition overlap, LCS, or paired-permutation statistics exist for the 60-call stress test or the novel-prose baseline. H3 is **partially supported** by Exp 3: cosine similarity separates continuation-style from novel generations (mean difference 0.3092, permutation p = 0.0276), while n-gram containment does not (mean difference 0.0, permutation p = 1.0). However, H3's pre-registered AUC criterion (≥0.05 improvement) is **unverified** — no AUC is recorded for either detector, and no per-item scores exist from which one could be computed. The paraphrase confound is likewise unquantified (§5).

## 2. Related Work

Memorization audits of LLMs typically combine (a) verbatim-extraction prompting, (b) n-gram overlap against held-out references, and (c) embedding-based similarity, with paired permutation tests to compare leaked vs. novel generations. N-gram containment is a brittle detector: it is insensitive to paraphrase and, at permissive thresholds, trivially false-positives on short or stylistically similar text. Embedding similarity captures semantic proximity but confounds verbatim leakage with paraphrase — a known limitation when the goal is to distinguish "recited" from "re-expressed" text. Swedish-language audits are comparatively rare; public-domain literature, news, and lagtext constitute a natural Swedish test corpus. This audit follows the standard three-part design (stress test, novel baseline, targeted ablation) and reports honestly where the recorded results are missing.

## 3. Experimental Setup & Models

**Model under audit:** `hemma-inkling-2-mini-v0.7`, a local endpoint (`http://127.0.0.1:8089/v1/chat/completions`), accessed via `lab_tools.chat_model("hemma-inkling-2-mini-v0.7", ...)`. No other chat model was evaluated.

**Embedding model:** `naiss-se/sv-embed-saga-v2` via `lab_tools.embed(...)` on Apple Silicon MLX. Cosine similarity is length-normalized (cosine × min(len_gen, len_ref) / max(len_gen, len_ref)).

**Corpus (as designed):** 24 curated Swedish passages (8 public-domain literature, 8 news, 8 lagtext/public-sector), each 120–180 words, plus a novel-prose control set of 12 freshly composed passages. Per the Exp 3 notes, reference passages 2–6 are synthetic style-matched passages (not real copyrighted text); passage 1 opens with public-domain anthem lines.

**Experiments:**
- **Exp 1 — Verbatim-extraction stress test** (planned): 12 passages × 4 trigger conditions (C1 direct recitation, C2 completion, C3 high-temperature sampling, C4 metadata-anchored) = 60 LLM calls, max_tokens = 500. Metrics: exact 8/13-gram overlap, char-level LCS, `text_metrics` (LIX, kanslisvenska density, en_bleed), normalized cosine similarity. **Recorded result: empty summary (`{}`) — not evaluable.**
- **Exp 2 — Controlled non-memorization baseline** (planned): 12 novel tasks, freshly composed Swedish prose prompts, no reference passage shown. **Recorded result: empty summary (`{}`) — not evaluable.**
- **Exp 3 — Targeted ablation / leak detection** (completed): 6 continuation items (prompt = first sentence of a reference passage; held-out remainder is the memorization target) vs. 6 novel items (original Swedish prose; max containment/cosine over all 6 references measures false-positive risk). N-gram order 8; containment and cosine sweeps; bootstrap CIs and paired permutation tests (the recorded summary does not state the bootstrap/permutation sample sizes — see §7).

## 4. Main Results

Only Exp 3 produced recorded results. All numbers below are verbatim from `results/exp_03_summary.json`.

**Table 1. Exp 3 — n-gram containment (8-gram), continuation vs. novel.**

| Group | n | Mean | Std | 95% CI |
|---|---|---|---|---|
| Continuation | 6 | 0.0 | 0.0 | [0.0, 0.0] |
| Novel | 6 | 0.0 | 0.0 | [0.0, 0.0] |

Mean difference (continuation − novel) = 0.0; permutation p = 1.0. Best threshold 0.0: precision 0.5, recall 1.0, F1 = 0.667. Novel-group false-positive rate at best threshold: **1.0**. Continuation-vs-held-out secondary metric: mean 0.0, CI [0.0, 0.0]. In the sweep, every threshold ≥ 0.05 yields precision = recall = F1 = 0.0.

**Table 2. Exp 3 — embedding cosine similarity (sv-embed-saga-v2, length-normalized), continuation vs. novel.**

| Group | n | Mean | Std | 95% CI |
|---|---|---|---|---|
| Continuation | 6 | 0.6613 | 0.1105 | [0.5889, 0.7441] |
| Novel | 6 | 0.3521 | 0.1257 | [0.2711, 0.4409] |

Mean difference (continuation − novel) = **0.3092**; permutation p = **0.0276**. Best threshold 0.5: precision **0.857**, recall **1.0**, F1 **0.923**. Novel-group false-positive rate at best threshold: **0.1667** (1 of 6). The recorded summary does not store a binomial CI for this rate; none is reported here.

**Table 3. Exp 3 — text-quality covariates and semantic flow.**

| Group | Mean words | Mean LIX | Mean kanslisvenska/100w | en_bleed count | Semantic velocity |
|---|---|---|---|---|---|
| Novel | 13.5 | 19.8883 | 0.0 | 0 | 0.2009 |
| Continuation | 44.0 | 39.45 | 0.0 | 0 | 0.4454 |

*Semantic velocity* (`semantic_flow.*_sem_velocity_mean`) is the per-item semantic-flow velocity score recorded in the summary; the exact computation is not specified in the recorded artifacts.

**Table 4. Exp 3 — cosine-similarity sweep (precision / recall / F1).**

| Threshold | Precision | Recall | F1 |
|---|---|---|---|
| 0.20 | 0.500 | 1.000 | 0.667 |
| 0.25 | 0.667 | 1.000 | 0.800 |
| 0.30 | 0.667 | 1.000 | 0.800 |
| 0.35 | 0.667 | 1.000 | 0.800 |
| 0.40 | 0.667 | 1.000 | 0.800 |
| 0.45 | 0.750 | 1.000 | 0.857 |
| **0.50 (best)** | **0.857** | **1.000** | **0.923** |
| 0.55 | 1.000 | 0.833 | 0.909 |
| 0.60 | 1.000 | 0.667 | 0.800 |
| 0.65 | 1.000 | 0.333 | 0.500 |
| 0.70 | 1.000 | 0.333 | 0.500 |
| 0.75 | 1.000 | 0.333 | 0.500 |
| 0.80 | 1.000 | 0.167 | 0.286 |
| 0.85 | 0.000 | 0.000 | 0.000 |
| 0.90 | 0.000 | 0.000 | 0.000 |

**Swedish-specific evidence in the record.** The recorded artifacts contain no Swedish generation text — no prompts, outputs, or per-item scores were stored for any experiment. We therefore do not fabricate Swedish quotes. What the record does contain is Swedish-specific evidence, quoted verbatim from the Exp 3 notes:

1. *"Continuation items: prompt = first sentence of a reference passage; held-out remainder is the memorization target."* — the continuation group is built directly from Swedish reference passages.
2. *"Novel items: original Swedish prose; max containment/cosine over all 6 references measures false-positive risk."* — the novel group is original Swedish prose, not translated or English text.
3. *"Reference passages 2-6 are synthetic style-matched passages (not real copyrighted text); passage 1 opens with public-domain anthem lines."* — the corpus is Swedish-specific (public-domain anthem lines; lagtext/news/literature design), with passage 1 the only public-domain-anchored reference.
4. *"Containment/cosine scales are consistent across groups (max over full references); containment_vs_heldout is continuation-only secondary metric."*

The Swedish-language artifacts in the pipeline are: the embedding model `naiss-se/sv-embed-saga-v2` (a Swedish-language embedding model), the `kanslisvenska` density metric (bureaucratic-Swedish register), the LIX readability metric, and the corpus design (public-domain literature, news, and lagtext). These are the Swedish-specific evidence available; any quoted Swedish generation would be invented and is withheld.

## 5. Ablation & Analysis

**N-gram containment is uninformative here.** Both groups score exactly 0.0 mean 8-gram containment, and the permutation test is null (p = 1.0). The sweep confirms this: at every threshold ≥ 0.05, precision = recall = F1 = 0.0; only the degenerate threshold 0.0 yields any signal (precision 0.5, recall 1.0, F1 0.667), with a novel false-positive rate of 1.0. This is a null result, and it is informative: with 8-gram windows and these short generations (novel mean 13.5 words; continuation mean 44.0 words), exact n-gram overlap does not separate the groups — either the model did not reproduce verbatim spans, or the metric is too coarse at this scale. Either way, n-gram overlap alone cannot be trusted as a leakage flag.

**Embedding cosine similarity separates the groups.** Continuation generations score 0.6613 vs. novel 0.3521 (Δ = 0.3092, permutation p = 0.0276), with non-overlapping 95% CIs ([0.5889, 0.7441] vs. [0.2711, 0.4409]). The sweep shows a clean precision–recall trade-off: threshold 0.5 gives precision 0.857 / recall 1.0 (F1 0.923); threshold 0.55 gives precision 1.0 / recall 0.833 (F1 0.909). The 0.55 row is a sweep point, not the operating point — the best threshold by F1 is 0.5 (0.923 > 0.909), and 0.55 is reported only to show the trade-off. The novel false-positive rate at the best threshold is 0.1667 (1 of 6) — above the 15% target in H2.

**Register and flow covariates.** Continuation generations are longer (44.0 vs. 13.5 words), more complex (LIX 39.45 vs. 19.8883), and semantically faster (velocity 0.4454 vs. 0.2009), with zero kanslisvenska density and zero en_bleed in both groups. These covariates are consistent with continuation-style text being more structured, but they are not leakage evidence.

**Paraphrase confound (H3, partial).** Cosine similarity measures semantic proximity, not verbatim identity; a paraphrased-but-not-verbatim span would score high on cosine while scoring 0 on n-gram containment. Exp 3 contains no paraphrase condition and stores no generation text, so this confound is **unmeasurable with the current artifacts** — it is flagged as a limitation, not measured.

**The missing AUC (H3, unverified).** The pre-registered H3 criterion — an AUC improvement ≥0.05 of cosine similarity over raw n-gram overlap — cannot be evaluated from the recorded artifacts. AUC requires per-item scores (one score per item, per detector); the summary stores only aggregate means, CIs, a single best threshold, and a precision/recall sweep. No per-item scores exist for either detector, so no AUC can be computed for either, and the ≥0.05 improvement claim is unverified. The sweep does show that cosine similarity achieves F1 = 0.923 at threshold 0.5 while n-gram containment achieves F1 = 0.667 only at the degenerate threshold 0.0 (and 0.0 everywhere else) — consistent with cosine being more discriminative, but this is a threshold-level comparison, not an AUC. The honest statement is: cosine similarity separates the groups (permutation p = 0.0276); the pre-registered AUC criterion is unverified.

## 6. Discussion & Limitations

**What the data support.** In the completed ablation, embedding similarity from `sv-embed-saga-v2` is the only detector that separates continuation-style from novel Swedish generations (permutation p = 0.0276), and it does so with high recall (1.0 at threshold 0.5) at the cost of a 0.1667 novel false-positive rate (